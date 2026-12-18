#!/usr/bin/env python3
"""Download DFHack .proto files for a given release tag and generate Python bindings + typed stubs.

Usage:
    uv run --locked python scripts/codegen-proto.py --tag 53.17-r2
"""

from __future__ import annotations

import argparse
import hashlib
import importlib
import io
import os
import re
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

from grpc_tools import protoc

REPO_ROOT = Path(__file__).resolve().parent.parent
PKG_ROOT = REPO_ROOT
PKG_SRC_DIR = PKG_ROOT / "src"
PKG_DIR = PKG_SRC_DIR / "dfhack_remote"
GENERATED_DIR = PKG_DIR / "_generated"

DEFAULT_TAG = "53.17-r2"
ARCHIVE_URL_TEMPLATE = "https://github.com/DFHack/dfhack/archive/refs/tags/{tag}.zip"

PLUGIN_RE = re.compile(r"^\s*//\s*Plugin:\s*(\w+)\s*$")
RPC_RE = re.compile(r"^\s*//\s*RPC\s+(\w+)\s*:\s*(\w+)\s*->\s*(\w+)\s*$")
RUNTIME_VER_RE = re.compile(
    r"ValidateProtobufRuntimeVersion\(\s*"
    r"_runtime_version\.Domain\.\w+,\s*(\d+),\s*(\d+),\s*(\d+),"
)


@dataclass(frozen=True)
class RpcSpec:
    name: str
    input_type: str
    output_type: str
    source_proto: str


@dataclass(frozen=True)
class MessageMeta:
    pb2_module: str
    full_name: str
    has_required_fields: bool


@dataclass
class PluginSpec:
    plugin_name: str  # "" for Core
    rpcs: list[RpcSpec] = field(default_factory=list)

    @property
    def attr_name(self) -> str:
        return "core" if not self.plugin_name else _to_snake_case(self.plugin_name)

    @property
    def class_base(self) -> str:
        return "Core" if not self.plugin_name else _to_pascal_case(self.plugin_name)


def _to_snake_case(name: str) -> str:
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def _to_pascal_case(name: str) -> str:
    if "_" in name:
        return "".join(part.capitalize() for part in name.split("_") if part)
    return name[0].upper() + name[1:] if name else name


def _proto_stem_to_module(proto_filename: str) -> str:
    return f"{Path(proto_filename).stem}_pb2"


def download_and_extract_protos(
    tag: str, dest_dir: Path, cache_dir: Path | None = None
) -> tuple[list[Path], str]:
    """Download DFHack archive atomically, return extracted .proto paths and archive SHA256."""
    cached_zip = (cache_dir / f"dfhack-{tag}.zip") if cache_dir else None

    if cached_zip and cached_zip.exists():
        print(f"Using cached archive: {cached_zip}")
        zip_bytes = cached_zip.read_bytes()
    else:
        url = ARCHIVE_URL_TEMPLATE.format(tag=tag)
        print(f"Downloading {url} ...")
        req = urllib.request.Request(url, headers={"User-Agent": "dfhack-remote-codegen/0.1"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            zip_bytes = resp.read()
        if cached_zip:
            cached_zip.parent.mkdir(parents=True, exist_ok=True)
            tmp_path = cached_zip.with_suffix(".zip.tmp")
            tmp_path.write_bytes(zip_bytes)
            os.replace(tmp_path, cached_zip)

    archive_sha256 = hashlib.sha256(zip_bytes).hexdigest()
    extracted: list[Path] = []
    seen_names: dict[str, str] = {}

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for info in zf.infolist():
            if info.is_dir() or not info.filename.endswith(".proto"):
                continue
            parts = info.filename.split("/", 1)
            if len(parts) < 2:
                continue
            rel = parts[1]
            # Extract DFHack's own library & plugin protos (skip depends/ and example/skeleton protos)
            if not (rel.startswith("library/proto/") or rel.startswith("plugins/")):
                continue
            if (
                rel.startswith(("plugins/devel/", "plugins/skeleton/", "plugins/examples/"))
                or Path(rel).name == "example.proto"
            ):
                continue

            fname = Path(rel).name
            if fname in seen_names:
                raise RuntimeError(f"Duplicate proto filename {fname}: {seen_names[fname]} vs {rel}")
            seen_names[fname] = rel

            out_file = dest_dir / fname
            out_file.write_bytes(zf.read(info))
            extracted.append(out_file)

    extracted.sort(key=lambda p: p.name)
    if not extracted:
        raise RuntimeError(f"No .proto files extracted from DFHack tag {tag}")
    print(f"Extracted {len(extracted)} .proto files (sha256={archive_sha256[:12]}...)")
    return extracted, archive_sha256


def compile_protos(proto_dir: Path, proto_files: list[Path], out_dir: Path) -> tuple[int, int, int]:
    """Invoke protoc via grpc_tools to generate *_pb2.py + *_pb2.pyi, return gencode version."""
    out_dir.mkdir(parents=True)

    args = [
        "protoc",
        f"-I{proto_dir}",
        f"--python_out={out_dir}",
        f"--pyi_out={out_dir}",
        *(str(p) for p in proto_files),
    ]
    rc = protoc.main(args)
    if rc != 0:
        raise RuntimeError(f"protoc failed with exit code {rc}")

    # Rewrite top-level sibling *_pb2 imports to package-relative imports
    pb2_stems = sorted(p.stem + "_pb2" for p in proto_files)
    stems_alt = "|".join(re.escape(s) for s in pb2_stems)
    import_as_re = re.compile(rf"^import\s+({stems_alt})\s+as\s+(\w+)\s*$", re.MULTILINE)
    import_plain_re = re.compile(rf"^import\s+({stems_alt})\s*$", re.MULTILINE)
    from_import_re = re.compile(rf"^from\s+({stems_alt})\s+import\s+", re.MULTILINE)

    gencode_version: tuple[int, int, int] | None = None

    for gen_file in sorted(out_dir.glob("*_pb2.py*")):
        text = gen_file.read_text(encoding="utf-8")
        if gen_file.suffix == ".py" and gencode_version is None:
            m = RUNTIME_VER_RE.search(text)
            if m:
                gencode_version = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        text = import_as_re.sub(r"from . import \1 as \2", text)
        text = import_plain_re.sub(r"from . import \1", text)
        text = from_import_re.sub(r"from .\1 import ", text)
        if gen_file.suffix == ".py":
            # protoc assumes top-level modules. Pickle needs the actual package path.
            marker = f"BuildTopDescriptorsAndMessages(DESCRIPTOR, '{gen_file.stem}',"
            if text.count(marker) != 1:
                raise RuntimeError(f"Unexpected protobuf module declaration in {gen_file.name}")
            text = text.replace(marker, "BuildTopDescriptorsAndMessages(DESCRIPTOR, __name__,")
        gen_file.write_text(text, encoding="utf-8", newline="\n")

    if gencode_version is None:
        raise RuntimeError("Could not detect Protobuf gencode version from generated *_pb2.py files")
    return gencode_version


def parse_rpc_annotations(proto_files: list[Path]) -> list[PluginSpec]:
    """Parse `// Plugin:` and `// RPC` annotations from raw .proto comment lines."""
    plugins_map: dict[str, PluginSpec] = {}

    for proto in proto_files:
        text = proto.read_text(encoding="utf-8", errors="replace")
        plugin_name = ""
        rpcs: list[RpcSpec] = []

        for line in text.splitlines():
            if m := PLUGIN_RE.match(line):
                plugin_name = m.group(1)
            elif m := RPC_RE.match(line):
                rpcs.append(
                    RpcSpec(
                        name=m.group(1),
                        input_type=m.group(2),
                        output_type=m.group(3),
                        source_proto=proto.name,
                    )
                )

        if rpcs:
            spec = plugins_map.setdefault(plugin_name, PluginSpec(plugin_name=plugin_name))
            spec.rpcs.extend(rpcs)

    plugins = sorted(plugins_map.values(), key=lambda p: p.plugin_name)
    for p in plugins:
        p.rpcs.sort(key=lambda r: r.name)
    return plugins


def introspect_compiled_descriptors(
    proto_files: list[Path],
) -> tuple[dict[str, dict[str, MessageMeta]], dict[str, MessageMeta]]:
    """Load compiled *_pb2 modules and extract exact message metadata from DESCRIPTOR."""
    importlib.invalidate_caches()

    by_proto: dict[str, dict[str, MessageMeta]] = {}
    for proto in proto_files:
        mod_name = _proto_stem_to_module(proto.name)
        fqn = f"staged.proto.{mod_name}"
        mod = importlib.import_module(fqn)
        file_desc = mod.DESCRIPTOR
        msg_map: dict[str, MessageMeta] = {}
        for msg_name, msg_desc in file_desc.message_types_by_name.items():
            has_req = any(f.is_required for f in msg_desc.fields)
            msg_map[msg_name] = MessageMeta(
                pb2_module=mod_name,
                full_name=msg_desc.full_name,
                has_required_fields=has_req,
            )
        by_proto[proto.name] = msg_map

    # Global fallback prefers CoreProtocol / BasicApi / Basic for shared types like EmptyMessage
    global_map: dict[str, MessageMeta] = {}
    priority = ["CoreProtocol.proto", "BasicApi.proto", "Basic.proto"]
    ordered = [p for p in priority if p in by_proto] + [p.name for p in proto_files if p.name not in priority]
    for pname in ordered:
        for msg_name, meta in by_proto[pname].items():
            global_map.setdefault(msg_name, meta)

    return by_proto, global_map


def resolve_message(
    msg_name: str,
    source_proto: str,
    by_proto: dict[str, dict[str, MessageMeta]],
    global_map: dict[str, MessageMeta],
) -> MessageMeta:
    if msg_name in by_proto.get(source_proto, {}):
        return by_proto[source_proto][msg_name]
    if msg_name in global_map:
        return global_map[msg_name]
    raise RuntimeError(f"Could not resolve protobuf message '{msg_name}' referenced in {source_proto}")


def generate_proto_init(
    proto_files: list[Path],
    tag: str,
    archive_sha256: str,
    gencode_version: tuple[int, int, int],
) -> str:
    modules = sorted(_proto_stem_to_module(p.name) for p in proto_files)
    ver_str = ".".join(str(v) for v in gencode_version)
    lines = [
        '"""Auto-generated DFHack protobuf modules. Do not edit manually."""',
        "",
        "from __future__ import annotations",
        "",
        f'DFHACK_PROTO_TAG = "{tag}"',
        f'DFHACK_ARCHIVE_SHA256 = "{archive_sha256}"',
        f"PROTOBUF_GENCODE_VERSION: tuple[int, int, int] = {gencode_version!r}",
        f'PROTOBUF_GENCODE_VERSION_STR = "{ver_str}"',
        "",
    ]
    for mod in modules:
        lines.append(f"from . import {mod}")
    lines.append("")
    lines.append("__all__ = [")
    lines.append('    "DFHACK_ARCHIVE_SHA256",')
    lines.append('    "DFHACK_PROTO_TAG",')
    lines.append('    "PROTOBUF_GENCODE_VERSION",')
    lines.append('    "PROTOBUF_GENCODE_VERSION_STR",')
    for mod in modules:
        lines.append(f'    "{mod}",')
    lines.append("]")
    lines.append("")
    return "\n".join(lines)


def generate_stubs(
    plugins: list[PluginSpec],
    by_proto: dict[str, dict[str, MessageMeta]],
    global_map: dict[str, MessageMeta],
    tag: str,
) -> str:
    """Generate strictly typed async and sync plugin stub classes with timeout support."""
    needed_modules: set[str] = set()
    resolved_rpcs: dict[tuple[str, str], tuple[MessageMeta, MessageMeta]] = {}

    for plugin in plugins:
        for rpc in plugin.rpcs:
            in_meta = resolve_message(rpc.input_type, rpc.source_proto, by_proto, global_map)
            out_meta = resolve_message(rpc.output_type, rpc.source_proto, by_proto, global_map)
            needed_modules.add(in_meta.pb2_module)
            needed_modules.add(out_meta.pb2_module)
            resolved_rpcs[(plugin.plugin_name, rpc.name)] = (in_meta, out_meta)

    lines: list[str] = [
        '"""Auto-generated typed DFHack RPC stubs. Do not edit manually."""',
        "",
        "from __future__ import annotations",
        "",
        "from dataclasses import dataclass",
        "from functools import cached_property",
        "from typing import Protocol, TypeVar",
        "",
        "from google.protobuf.message import Message",
        "",
        "from dfhack_remote.protocol import RpcReply",
        "",
    ]
    for mod in sorted(needed_modules):
        lines.append(f"from .proto import {mod}")

    lines.extend(
        [
            "",
            'DFHACK_PROTO_TAG = "' + tag + '"',
            "",
            '_TMessage = TypeVar("_TMessage", bound=Message)',
            "",
            "",
            "class _AsyncRpcCaller(Protocol):",
            "    async def call(",
            "        self,",
            "        plugin: str,",
            "        method: str,",
            "        request: Message,",
            "        response_cls: type[_TMessage],",
            "        *,",
            "        timeout: float | None = None,",
            "    ) -> RpcReply[_TMessage]: ...",
            "",
            "",
            "class _SyncRpcCaller(Protocol):",
            "    def call(",
            "        self,",
            "        plugin: str,",
            "        method: str,",
            "        request: Message,",
            "        response_cls: type[_TMessage],",
            "        *,",
            "        timeout: float | None = None,",
            "    ) -> RpcReply[_TMessage]: ...",
            "",
            "",
            "@dataclass(frozen=True, slots=True)",
            "class RpcDescriptor:",
            '    """Metadata describing a DFHack RPC endpoint."""',
            "",
            "    plugin: str",
            "    name: str",
            "    input_type: str",
            "    output_type: str",
            "",
            "",
            "RPC_METHODS: tuple[RpcDescriptor, ...] = (",
        ]
    )

    for plugin in plugins:
        for rpc in plugin.rpcs:
            in_meta, out_meta = resolved_rpcs[(plugin.plugin_name, rpc.name)]
            lines.append(
                f'    RpcDescriptor(plugin="{plugin.plugin_name}", name="{rpc.name}", '
                f'input_type="{in_meta.full_name}", output_type="{out_meta.full_name}"),'
            )
    lines.append(")")
    lines.append("")

    for mode in ("Async", "Sync"):
        is_async = mode == "Async"
        caller_proto = "_AsyncRpcCaller" if is_async else "_SyncRpcCaller"
        async_kw = "async " if is_async else ""
        await_kw = "await " if is_async else ""

        for plugin in plugins:
            cls_name = f"{mode}{plugin.class_base}Stub"
            lines.extend(
                [
                    "",
                    f"class {cls_name}:",
                    f'    """{mode} RPC stub for DFHack plugin `{plugin.plugin_name or "core"}`."""',
                    "",
                    f"    def __init__(self, client: {caller_proto}) -> None:",
                    "        self._client = client",
                    "",
                ]
            )

            for rpc in plugin.rpcs:
                in_meta, out_meta = resolved_rpcs[(plugin.plugin_name, rpc.name)]
                method_name = _to_snake_case(rpc.name)
                in_cls = f"{in_meta.pb2_module}.{rpc.input_type}"
                out_cls = f"{out_meta.pb2_module}.{rpc.output_type}"

                if rpc.input_type == "EmptyMessage":
                    param_sig = "self, *, timeout: float | None = None"
                    req_expr = f"{in_cls}()"
                elif rpc.input_type == "IntMessage":
                    param_sig = f"self, value: int | {in_cls}, *, timeout: float | None = None"
                    req_expr = f"{in_cls}(value=value) if isinstance(value, int) else value"
                elif rpc.input_type == "StringMessage":
                    param_sig = f"self, value: str | {in_cls}, *, timeout: float | None = None"
                    req_expr = f"{in_cls}(value=value) if isinstance(value, str) else value"
                elif rpc.input_type == "SingleBool":
                    param_sig = f"self, value: bool | {in_cls}, *, timeout: float | None = None"
                    req_expr = f"{in_cls}(Value=value) if isinstance(value, bool) else value"
                elif in_meta.has_required_fields:
                    param_sig = f"self, request: {in_cls}, *, timeout: float | None = None"
                    req_expr = "request"
                else:
                    param_sig = f"self, request: {in_cls} | None = None, *, timeout: float | None = None"
                    req_expr = f"request if request is not None else {in_cls}()"

                if rpc.output_type == "EmptyMessage":
                    ret_type = "RpcReply[None]"
                    unwrap_line = "        return RpcReply(value=None, fragments=raw.fragments)"
                elif rpc.output_type == "IntMessage":
                    ret_type = "RpcReply[int]"
                    unwrap_line = "        return RpcReply(value=raw.value.value, fragments=raw.fragments)"
                elif rpc.output_type == "StringMessage":
                    ret_type = "RpcReply[str]"
                    unwrap_line = "        return RpcReply(value=raw.value.value, fragments=raw.fragments)"
                elif rpc.output_type == "SingleBool":
                    ret_type = "RpcReply[bool]"
                    unwrap_line = "        return RpcReply(value=raw.value.Value, fragments=raw.fragments)"
                else:
                    ret_type = f"RpcReply[{out_cls}]"
                    unwrap_line = "        return raw"

                plugin_label = plugin.plugin_name or "core"
                extra_note = ""
                if plugin.plugin_name == "" and rpc.name in ("RunCommand", "RunLua"):
                    extra_note = f" Prefer `client.{method_name}(...)` for convenience."
                doc_line = (
                    f'        """RPC `{plugin_label}::{rpc.name}`'
                    f' ({rpc.input_type} -> {rpc.output_type}).{extra_note}"""'
                )
                call_line = (
                    f"        raw = {await_kw}self._client.call("
                    f'"{plugin.plugin_name}", "{rpc.name}", req, {out_cls}, timeout=timeout)'
                )
                lines.extend(
                    [
                        f"    {async_kw}def {method_name}({param_sig}) -> {ret_type}:",
                        doc_line,
                        f"        req = {req_expr}",
                        call_line,
                        unwrap_line,
                        "",
                    ]
                )

        mixin_cls = f"{mode}PluginStubsMixin"
        lines.extend(
            [
                "",
                f"class {mixin_cls}:",
                f'    """Typed cached_property accessors for all generated {mode.lower()} DFHack stubs."""',
                "",
            ]
        )
        for plugin in plugins:
            stub_cls = f"{mode}{plugin.class_base}Stub"
            lines.extend(
                [
                    "    @cached_property",
                    f"    def {plugin.attr_name}(self: {caller_proto}) -> {stub_cls}:",
                    f'        """Stub for DFHack plugin `{plugin.plugin_name or "core"}`."""',
                    f"        return {stub_cls}(self)",
                    "",
                ]
            )

    return "\n".join(lines)


def verify_pyproject_protobuf_pin(gencode_version: tuple[int, int, int]) -> None:
    """Fail if pyproject.toml protobuf range disagrees with gencode."""
    major, minor, patch = gencode_version
    expected_prefix = f"protobuf>={major}.{minor}.{patch},<{major + 1}"
    pyproject_text = (PKG_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    if expected_prefix not in pyproject_text:
        raise RuntimeError(
            f"pyproject.toml must pin '{expected_prefix}' "
            f"to match generated protobuf runtime version {major}.{minor}.{patch}"
        )


def install_bindings(staged: Path) -> None:
    """Swap in validated bindings, restoring the old package if the swap fails."""
    previous = staged.parent / "previous"
    candidate = staged
    if os.name == "nt":
        # A rename on Windows can preserve the private temporary directory's ACL.
        # Create a sibling of the destination so new files inherit the package ACL.
        candidate = GENERATED_DIR.with_name(f".{staged.parent.name}")
        candidate.mkdir()

    try:
        if candidate != staged:
            shutil.copytree(
                staged, candidate, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__")
            )
        if GENERATED_DIR.exists():
            GENERATED_DIR.rename(previous)
        try:
            candidate.rename(GENERATED_DIR)
        except BaseException:
            if previous.exists():
                previous.rename(GENERATED_DIR)
            raise
    except BaseException:
        if candidate != staged:
            shutil.rmtree(candidate)
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Python protobuf bindings and stubs from DFHack.")
    parser.add_argument("--tag", default=DEFAULT_TAG, help=f"DFHack release tag (default: {DEFAULT_TAG})")
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=REPO_ROOT / ".cache" / "dfhack-protos",
        help="Local cache directory for downloaded DFHack archive",
    )
    args = parser.parse_args()

    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.tag):
        parser.error("Expected a DFHack release tag")
    with tempfile.TemporaryDirectory(prefix="dfhack-proto-", dir=PKG_ROOT) as tmp:
        staged = Path(tmp) / "staged"
        proto_dir = Path(tmp) / "protos"
        proto_dir.mkdir(parents=True, exist_ok=True)

        proto_files, archive_sha256 = download_and_extract_protos(
            args.tag, proto_dir, cache_dir=args.cache_dir
        )
        gencode_version = compile_protos(proto_dir, proto_files, staged / "proto")
        verify_pyproject_protobuf_pin(gencode_version)

        (staged / "__init__.py").write_text(
            '"""Auto-generated DFHack protobuf definitions and RPC stubs."""\n',
            encoding="utf-8",
            newline="\n",
        )
        (staged / "proto" / "__init__.py").write_text(
            generate_proto_init(proto_files, args.tag, archive_sha256, gencode_version),
            encoding="utf-8",
            newline="\n",
        )

        # Introspect compiled protobuf DESCRIPTORs directly (exact package names + required fields)
        sys.path.insert(0, tmp)
        try:
            by_proto, global_map = introspect_compiled_descriptors(proto_files)
        finally:
            sys.path.pop(0)
        plugins = parse_rpc_annotations(proto_files)

        (staged / "stubs.py").write_text(
            generate_stubs(plugins, by_proto, global_map, args.tag),
            encoding="utf-8",
            newline="\n",
        )

        # All generation and validation happens before touching the installed bindings.
        install_bindings(staged)

    total_rpcs = sum(len(p.rpcs) for p in plugins)
    ver_str = ".".join(str(v) for v in gencode_version)
    print(f"Generated {len(plugins)} plugin stubs ({total_rpcs} RPC methods) for DFHack {args.tag}.")
    print(f"Protobuf gencode version: {ver_str} (verified against pyproject.toml)")
    for p in plugins:
        print(f"  - {p.plugin_name or 'core'} (.{p.attr_name}): {len(p.rpcs)} methods")


if __name__ == "__main__":
    main()
