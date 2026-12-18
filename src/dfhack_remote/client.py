"""Async and sync DFHack RPC clients."""

from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import os
import secrets
import socket
import threading
from collections.abc import AsyncIterator, Callable, Coroutine, Iterator
from functools import cache
from typing import Any, TypeVar, cast

from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
from google.protobuf.message import DecodeError, EncodeError, Message

from ._generated.proto import CoreProtocol_pb2
from ._generated.stubs import AsyncPluginStubsMixin, SyncPluginStubsMixin
from .errors import (
    DFHackBindError,
    DFHackConnectionError,
    DFHackLuaError,
    DFHackProtocolError,
    DFHackRpcError,
    DFHackTimeoutError,
)
from .protocol import (
    BIND_METHOD_ID,
    DEFAULT_HOST,
    DEFAULT_MAX_TEXT_BYTES,
    DEFAULT_PORT,
    HANDSHAKE_REPLY_MAGIC,
    MAX_MESSAGE_SIZE,
    PROTOCOL_VERSION,
    RUN_COMMAND_ID,
    CommandResult,
    RpcReply,
    RpcReplyCode,
    TextFragment,
    decode_handshake,
    decode_header,
    encode_handshake,
    encode_header,
    encode_quit,
)

logger = logging.getLogger(__name__)

TMessage = TypeVar("TMessage", bound=Message)
TResult = TypeVar("TResult")
TextCallback = Callable[[TextFragment], None]
BindingKey = tuple[str, str, str, str]


@cache
def _raw_text_type() -> type[CoreProtocol_pb2.CoreTextNotification]:
    """Allow legacy text bytes even with protobuf's strict pure-Python decoder."""
    schema = descriptor_pb2.FileDescriptorProto()
    CoreProtocol_pb2.DESCRIPTOR.CopyToProto(schema)
    fragment = next(m for m in schema.message_type if m.name == "CoreTextFragment")
    text = next(f for f in fragment.field if f.name == "text")
    text.type = descriptor_pb2.FieldDescriptorProto.TYPE_BYTES
    pool = descriptor_pool.DescriptorPool()
    pool.Add(schema)
    desc = pool.FindMessageTypeByName(CoreProtocol_pb2.CoreTextNotification.DESCRIPTOR.full_name)
    return cast(type[CoreProtocol_pb2.CoreTextNotification], message_factory.GetMessageClass(desc))


def _decode[M: Message](cls: type[M], body: bytes, label: str) -> M:
    try:
        msg = cls.FromString(body)
    except (DecodeError, UnicodeDecodeError) as exc:
        raise DFHackProtocolError(f"Invalid {cls.DESCRIPTOR.full_name} for {label}: {exc}") from exc
    if not msg.IsInitialized():
        raise DFHackProtocolError(f"Missing required fields in {cls.DESCRIPTOR.full_name} for {label}")
    return msg


def _resolve_host_port(host: str | None, port: int | None) -> tuple[str, int]:
    resolved_host = host if host is not None else os.environ.get("DFHACK_HOST", DEFAULT_HOST)
    if port is not None:
        resolved_port = port
    else:
        env_port = os.environ.get("DFHACK_PORT")
        if env_port:
            try:
                resolved_port = int(env_port)
            except ValueError as exc:
                raise DFHackConnectionError(f"Invalid DFHACK_PORT environment value: {env_port!r}") from exc
        else:
            resolved_port = DEFAULT_PORT

    if not (1 <= resolved_port <= 65535):
        raise DFHackConnectionError(f"Invalid DFHack port {resolved_port}; expected 1..65535")
    return resolved_host, resolved_port


def _lua_long_string(text: str) -> str:
    """Wrap arbitrary text in a Lua long-bracket literal `[==[\\n...]==]` with collision-free delimiters."""
    eq = "="
    while f"]{eq}]" in text or f"[{eq}[" in text:
        eq += "="
    # Leading newline is stripped by Lua spec; appending a trailing newline guarantees no trailing `]` touch.
    return f"[{eq}[\n{text}\n]{eq}]"


class AsyncDFHackClient(AsyncPluginStubsMixin):
    """Asynchronous TCP RPC client for DFHack.

    Serializes calls on a single connection with an internal ``asyncio.Lock`` (DFHack's wire
    protocol is sequential request/response per socket). Any timeout, protocol error, or task
    cancellation during active I/O immediately aborts the socket synchronously so frames can
    never desynchronize across subsequent calls.

    Lifecycle:
      - ``disconnect()`` closes the TCP connection while keeping the client reusable.
      - ``close()`` (and ``async with`` exit) permanently closes the client.
    """

    def __init__(
        self,
        host: str | None = None,
        port: int | None = None,
        *,
        timeout: float = 30.0,
        connect_timeout: float = 5.0,
        max_message_size: int = MAX_MESSAGE_SIZE,
        max_text_bytes: int = DEFAULT_MAX_TEXT_BYTES,
        on_text: TextCallback | None = None,
    ) -> None:
        self.host, self.port = _resolve_host_port(host, port)
        self.timeout = timeout
        self.connect_timeout = connect_timeout
        self.max_message_size = max_message_size
        self.max_text_bytes = max_text_bytes
        self.on_text = on_text

        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None
        self._bindings: dict[BindingKey, int] = {}
        self._conn_gen = 0
        self._closed = False
        self._lock = asyncio.Lock()

    @property
    def is_connected(self) -> bool:
        return (
            not self._closed
            and self._reader is not None
            and not self._reader.at_eof()
            and self._writer is not None
            and not self._writer.is_closing()
        )

    @property
    def is_closed(self) -> bool:
        return self._closed

    @property
    def conn_gen(self) -> int:
        """Monotonic connection generation counter incremented on every TCP connect."""
        return self._conn_gen

    async def __aenter__(self) -> AsyncDFHackClient:
        await self.connect()
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()

    def _ensure_not_closed(self) -> None:
        if self._closed:
            raise DFHackConnectionError("DFHack client is closed")

    def _abort_connection_unlocked(self) -> None:
        """Synchronously tear down the TCP transport without awaiting (safe under cancellation)."""
        writer = self._writer
        self._reader = None
        self._writer = None
        self._bindings.clear()
        if writer is not None:
            with contextlib.suppress(Exception):
                writer.close()

    def _abort_if_generation(self, expected_gen: int) -> None:
        """Abort the active socket only if it still belongs to ``expected_gen``."""
        if self._conn_gen == expected_gen:
            self._abort_connection_unlocked()

    async def _graceful_disconnect_unlocked(self, *, send_quit: bool) -> None:
        writer = self._writer
        self._reader = None
        self._writer = None
        self._bindings.clear()
        if writer is None:
            return
        try:
            if send_quit and not writer.is_closing():
                with contextlib.suppress(TimeoutError, OSError):
                    writer.write(encode_quit())
                    async with asyncio.timeout(1.0):
                        await writer.drain()
        finally:
            with contextlib.suppress(Exception):
                writer.close()
            with contextlib.suppress(Exception):
                async with asyncio.timeout(1.0):
                    await writer.wait_closed()

    async def connect(self) -> None:
        """Open a TCP connection to DFHack and complete the protocol handshake."""
        async with self._lock:
            self._ensure_not_closed()
            await self._connect_unlocked()

    async def _connect_unlocked(self) -> None:
        self._ensure_not_closed()
        if self.is_connected:
            return
        self._abort_connection_unlocked()

        logger.debug("Connecting to DFHack at %s:%d", self.host, self.port)
        reader: asyncio.StreamReader | None = None
        writer: asyncio.StreamWriter | None = None
        try:
            async with asyncio.timeout(self.connect_timeout):
                reader, writer = await asyncio.open_connection(self.host, self.port)

                sock = writer.get_extra_info("socket")
                if sock is not None:
                    with contextlib.suppress(OSError):
                        sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

                writer.write(encode_handshake())
                await writer.drain()
                reply_bytes = await reader.readexactly(12)
        except TimeoutError as exc:
            if writer is not None:
                with contextlib.suppress(Exception):
                    writer.close()
            raise DFHackTimeoutError(
                f"Timed out connecting/handshaking with DFHack at {self.host}:{self.port}"
            ) from exc
        except (asyncio.IncompleteReadError, OSError) as exc:
            if writer is not None:
                with contextlib.suppress(Exception):
                    writer.close()
            raise DFHackConnectionError(
                f"Could not connect to DFHack at {self.host}:{self.port}: {exc}"
            ) from exc
        except BaseException:
            if writer is not None:
                with contextlib.suppress(Exception):
                    writer.close()
            raise

        magic, version = decode_handshake(reply_bytes)
        if magic != HANDSHAKE_REPLY_MAGIC:
            with contextlib.suppress(Exception):
                writer.close()
            raise DFHackProtocolError(f"Unexpected DFHack handshake magic: {magic!r}")
        if version != PROTOCOL_VERSION:
            with contextlib.suppress(Exception):
                writer.close()
            raise DFHackProtocolError(f"Unsupported DFHack protocol version: {version}")

        self._reader = reader
        self._writer = writer
        self._conn_gen += 1
        self._bindings = {
            (
                "",
                "BindMethod",
                CoreProtocol_pb2.CoreBindRequest.DESCRIPTOR.full_name,
                CoreProtocol_pb2.CoreBindReply.DESCRIPTOR.full_name,
            ): BIND_METHOD_ID,
            (
                "",
                "RunCommand",
                CoreProtocol_pb2.CoreRunCommandRequest.DESCRIPTOR.full_name,
                CoreProtocol_pb2.EmptyMessage.DESCRIPTOR.full_name,
            ): RUN_COMMAND_ID,
        }
        logger.debug("Connected to DFHack at %s:%d", self.host, self.port)

    async def disconnect(self) -> None:
        """Gracefully close the current TCP connection while keeping the client reusable."""
        async with self._lock:
            await self._graceful_disconnect_unlocked(send_quit=True)

    async def close(self) -> None:
        """Permanently close the client (idempotent)."""
        async with self._lock:
            if self._closed:
                return
            self._closed = True
            await self._graceful_disconnect_unlocked(send_quit=True)

    async def call(
        self,
        plugin: str,
        method: str,
        request: Message,
        response_cls: type[TMessage],
        *,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[TMessage]:
        """The timeout covers binding and invocation after lock acquisition and connection."""
        reply, _ = await self._call_with_gen(
            plugin,
            method,
            request,
            response_cls,
            timeout=timeout,
            on_text=on_text,
        )
        return reply

    async def _call_with_gen(
        self,
        plugin: str,
        method: str,
        request: Message,
        response_cls: type[TMessage],
        *,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
        expected_gen: int | None = None,
    ) -> tuple[RpcReply[TMessage], int]:
        effective_timeout = self.timeout if timeout is None else timeout
        text_cb = on_text if on_text is not None else self.on_text
        input_full_name = request.DESCRIPTOR.full_name
        output_full_name = response_cls.DESCRIPTOR.full_name
        target_label = f"{plugin}::{method}" if plugin else f"core::{method}"

        # Serialize up front so proto2 missing-required errors fail before touching the socket.
        try:
            payload = request.SerializeToString()
        except EncodeError as exc:
            raise DFHackProtocolError(
                f"Failed to serialize {input_full_name} for {target_label}: {exc}"
            ) from exc

        if len(payload) > self.max_message_size:
            raise DFHackProtocolError(
                f"Outgoing request for {target_label} exceeds max_message_size ({len(payload)} bytes)"
            )

        async with self._lock:
            self._ensure_not_closed()
            if expected_gen is not None:
                if not self.is_connected or self._conn_gen != expected_gen:
                    raise DFHackConnectionError(
                        f"Connection generation changed before {target_label} "
                        f"(expected {expected_gen}, current {self._conn_gen})"
                    )
            elif not self.is_connected:
                await self._connect_unlocked()

            conn_gen = self._conn_gen
            try:
                async with asyncio.timeout(effective_timeout):
                    key: BindingKey = (plugin, method, input_full_name, output_full_name)
                    method_id = self._bindings.get(key)
                    if method_id is None:
                        method_id = await self._bind_method_unlocked(
                            plugin=plugin,
                            method=method,
                            input_msg=input_full_name,
                            output_msg=output_full_name,
                        )
                        self._bindings[key] = method_id

                    reply = await self._call_raw_unlocked(
                        method_id=method_id,
                        payload=payload,
                        response_cls=response_cls,
                        method_label=target_label,
                        on_text=text_cb,
                    )
                    return reply, conn_gen
            except TimeoutError as exc:
                self._abort_connection_unlocked()
                raise DFHackTimeoutError(f"RPC {target_label} timed out after {effective_timeout}s") from exc

    async def _bind_method_unlocked(
        self,
        *,
        plugin: str,
        method: str,
        input_msg: str,
        output_msg: str,
    ) -> int:
        bind_req = CoreProtocol_pb2.CoreBindRequest(
            method=method,
            input_msg=input_msg,
            output_msg=output_msg,
        )
        if plugin:
            bind_req.plugin = plugin
        bind_payload = bind_req.SerializeToString()
        logger.debug("Binding DFHack RPC %s::%s (%s -> %s)", plugin or "core", method, input_msg, output_msg)
        try:
            reply = await self._call_raw_unlocked(
                method_id=BIND_METHOD_ID,
                payload=bind_payload,
                response_cls=CoreProtocol_pb2.CoreBindReply,
                method_label=f"BindMethod({plugin or 'core'}::{method})",
                on_text=None,
            )
        except DFHackRpcError as exc:
            raise DFHackBindError(plugin, method, input_msg, output_msg, cause=exc) from exc
        assigned_id = int(reply.value.assigned_id)
        if not 2 <= assigned_id <= 32767:
            self._abort_connection_unlocked()
            raise DFHackProtocolError(f"Invalid method ID {assigned_id} for {plugin}::{method}")
        logger.debug("Bound DFHack RPC %s::%s -> id=%d", plugin or "core", method, assigned_id)
        return assigned_id

    async def _call_raw_unlocked(
        self,
        *,
        method_id: int,
        payload: bytes,
        response_cls: type[TMessage],
        method_label: str,
        on_text: TextCallback | None,
    ) -> RpcReply[TMessage]:
        reader = self._reader
        writer = self._writer
        if reader is None or writer is None or writer.is_closing():
            raise DFHackConnectionError(f"Not connected when calling {method_label}")

        fragments: list[TextFragment] = []
        total_text_bytes = 0

        try:
            writer.write(encode_header(method_id, len(payload)) + payload)
            await writer.drain()

            while True:
                hdr_bytes = await reader.readexactly(8)
                reply_id, size = decode_header(hdr_bytes)

                if reply_id == RpcReplyCode.TEXT:
                    body = await self._read_payload_unlocked(reader, size, method_label)
                    note = _decode(_raw_text_type(), body, method_label)
                    for frag in note.fragments:
                        raw_frag = cast(bytes, frag.text)  # _raw_text_type keeps wire bytes intact.
                        try:
                            frag_text = raw_frag.decode("utf-8")
                        except UnicodeDecodeError:
                            frag_text = raw_frag.decode("cp437")
                        total_text_bytes += len(raw_frag)
                        if total_text_bytes > self.max_text_bytes:
                            raise DFHackProtocolError(
                                f"Text output for {method_label} exceeded max_text_bytes "
                                f"({self.max_text_bytes} bytes)"
                            )
                        color = frag.color if frag.HasField("color") else None
                        tf = TextFragment(text=frag_text, color=color)
                        fragments.append(tf)
                        if on_text is not None:
                            on_text(tf)

                elif reply_id == RpcReplyCode.RESULT:
                    body = await self._read_payload_unlocked(reader, size, method_label)
                    msg = _decode(response_cls, body, method_label)
                    return RpcReply(value=msg, fragments=tuple(fragments))

                elif reply_id == RpcReplyCode.FAIL:
                    try:
                        result: CommandResult | int = CommandResult(size)
                    except ValueError:
                        result = size
                    break  # Only a wire FAIL frame terminates the RPC without dropping the socket.

                else:
                    raise DFHackProtocolError(f"Unexpected DFHack reply code {reply_id} in {method_label}")

        except (asyncio.IncompleteReadError, OSError) as exc:
            self._abort_connection_unlocked()
            raise DFHackConnectionError(f"I/O error during RPC {method_label}: {exc}") from exc
        except BaseException:
            # Covers CancelledError, TimeoutError (from outer asyncio.timeout), DFHackProtocolError, etc.
            self._abort_connection_unlocked()
            raise

        raise DFHackRpcError(result=result, fragments=tuple(fragments), method=method_label)

    async def _read_payload_unlocked(
        self,
        reader: asyncio.StreamReader,
        size: int,
        method_label: str,
    ) -> bytes:
        if size < 0 or size > self.max_message_size:
            raise DFHackProtocolError(
                f"Invalid payload size {size} in {method_label} (limit {self.max_message_size})"
            )
        if size == 0:
            return b""
        return await reader.readexactly(size)

    # --- High-level convenience methods ---

    async def _suspend_enter(self, *, timeout: float | None = None) -> tuple[int, int]:
        reply, gen = await self._call_with_gen(
            "",
            "CoreSuspend",
            CoreProtocol_pb2.EmptyMessage(),
            CoreProtocol_pb2.IntMessage,
            timeout=timeout,
        )
        return reply.value.value, gen

    async def _suspend_exit(self, expected_gen: int, *, timeout: float | None = None) -> None:
        if not self.is_connected or self._conn_gen != expected_gen:
            return
        try:
            await self._call_with_gen(
                "",
                "CoreResume",
                CoreProtocol_pb2.EmptyMessage(),
                CoreProtocol_pb2.IntMessage,
                timeout=timeout,
                expected_gen=expected_gen,
            )
        except (DFHackConnectionError, DFHackRpcError):
            if self._conn_gen == expected_gen and self.is_connected:
                logger.warning("CoreResume failed during suspend cleanup; disconnecting")
                with contextlib.suppress(Exception):
                    await self.disconnect()
        except BaseException:
            # Aborting the TCP socket causes DFHack's ~CoreService() to release coreSuspender.
            self._abort_if_generation(expected_gen)
            raise

    @contextlib.asynccontextmanager
    async def suspend(self, *, timeout: float | None = None) -> AsyncIterator[int]:
        """Suspend DF's main simulation thread via CoreSuspend/CoreResume.

        Tracks the connection generation so if the socket drops and reconnects inside the
        context block, CoreResume is not erroneously sent to the fresh connection.
        """
        depth, gen = await self._suspend_enter(timeout=timeout)
        try:
            yield depth
        finally:
            await self._suspend_exit(gen, timeout=timeout)

    async def run_command(
        self,
        command: str,
        *args: str,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[None]:
        """Run a DFHack console command and capture all emitted text fragments."""
        req = CoreProtocol_pb2.CoreRunCommandRequest(command=command, arguments=list(args))
        raw = await self.call(
            "",
            "RunCommand",
            req,
            CoreProtocol_pb2.EmptyMessage,
            timeout=timeout,
            on_text=on_text,
        )
        return RpcReply(value=None, fragments=raw.fragments)

    async def run_lua(
        self,
        module: str,
        function: str,
        *args: str,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[list[str]]:
        """Invoke a public function from an RPC-enabled DFHack Lua module (`rpc.*`)."""
        req = CoreProtocol_pb2.CoreRunLuaRequest(module=module, function=function, arguments=list(args))
        raw = await self.call(
            "",
            "RunLua",
            req,
            CoreProtocol_pb2.StringListMessage,
            timeout=timeout,
            on_text=on_text,
        )
        return RpcReply(value=list(raw.value.value), fragments=raw.fragments)

    async def eval_lua(
        self,
        code: str,
        *,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[str]:
        """Execute an arbitrary Lua chunk via DFHack's `lua` command and return captured stdout.

        Wraps ``code`` in a ``do ... end`` block so leading ``-f``/``-s`` flags or interactive
        shortcut prefixes (``!``, ``~``, ``^``, ``@``) are never misinterpreted by DFHack.

        Note:
            DFHack's built-in ``lua`` command catches runtime errors internally and prints the
            traceback to stdout while still returning ``CR_OK`` (only syntax errors return
            ``CR_FAILURE``). For programmatic calls that need reliable error detection and
            structured return values, prefer :meth:`eval_lua_json`.
        """
        if not code or not code.strip():
            raise ValueError("Lua code must not be empty")
        wrapped = f"do\n{code}\nend"
        reply = await self.run_command("lua", wrapped, timeout=timeout, on_text=on_text)
        return RpcReply(value=reply.text, fragments=reply.fragments)

    async def eval_lua_json(self, code: str, *, timeout: float | None = None) -> Any:
        """Execute a Lua chunk that ``return``s a JSON-serializable value and decode it safely.

        Runs ``code`` under ``load`` + ``pcall`` and brackets the encoded envelope with a unique
        per-call sentinel so stray ``print()`` output or DFHack notices cannot corrupt JSON parsing.
        Raises :class:`DFHackLuaError` if the Lua chunk fails to compile or raises at runtime.

        Note:
            DFHack's bundled ``json.lua`` encodes empty Lua tables (``{}``) as JSON ``[]``.
        """
        if not code or not code.strip():
            raise ValueError("Lua code must not be empty")

        token = secrets.token_hex(8)
        start_marker = f"__DFJSON_START_{token}__"
        end_marker = f"__DFJSON_END_{token}__"
        code_lit = _lua_long_string(code)

        envelope_lua = (
            "local _json = require('json')\n"
            f"local _fn, _cerr = load({code_lit}, 'eval_lua_json')\n"
            "local _ok, _res\n"
            "if not _fn then\n"
            "  _ok, _res = false, _cerr\n"
            "else\n"
            "  _ok, _res = pcall(_fn)\n"
            "end\n"
            "local _payload\n"
            "if _ok then\n"
            "  local _eok, _encoded = pcall(_json.encode, {ok = true, value = _res})\n"
            "  if _eok then _payload = _encoded\n"
            "  else _payload = _json.encode(\n"
            "    {ok = false, error = 'JSON encode error: ' .. tostring(_encoded)})\n"
            "  end\n"
            "else\n"
            "  _payload = _json.encode({ok = false, error = tostring(_res)})\n"
            "end\n"
            f"print('{start_marker}' .. _payload .. '{end_marker}')\n"
        )

        reply = await self.eval_lua(envelope_lua, timeout=timeout)
        text = reply.value
        start_idx = text.find(start_marker)
        if start_idx == -1:
            raise DFHackProtocolError(f"Missing JSON sentinel in Lua output: {text[:200]!r}")
        payload_start = start_idx + len(start_marker)
        end_idx = text.find(end_marker, payload_start)
        if end_idx == -1:
            raise DFHackProtocolError(
                f"Unterminated JSON sentinel in Lua output: {text[payload_start : payload_start + 200]!r}"
            )

        raw_json = text[payload_start:end_idx]
        try:
            envelope = json.loads(raw_json)
        except json.JSONDecodeError as exc:
            raise DFHackProtocolError(f"Invalid JSON envelope from Lua: {raw_json[:200]!r}") from exc

        if not isinstance(envelope, dict) or "ok" not in envelope:
            raise DFHackProtocolError(f"Malformed Lua JSON envelope: {raw_json[:200]!r}")
        if not envelope["ok"]:
            raise DFHackLuaError(str(envelope.get("error", "Unknown Lua error")))
        return envelope.get("value")


class SyncDFHackClient(SyncPluginStubsMixin):
    """Synchronous wrapper around :class:`AsyncDFHackClient` backed by a dedicated event-loop thread.

    Lifecycle matches :class:`AsyncDFHackClient`: ``disconnect()`` keeps the client reusable while
    ``close()`` (and ``with`` exit) permanently shuts down the client and its worker thread.
    """

    def __init__(
        self,
        host: str | None = None,
        port: int | None = None,
        *,
        timeout: float = 30.0,
        connect_timeout: float = 5.0,
        max_message_size: int = MAX_MESSAGE_SIZE,
        max_text_bytes: int = DEFAULT_MAX_TEXT_BYTES,
        on_text: TextCallback | None = None,
    ) -> None:
        self._async = AsyncDFHackClient(
            host=host,
            port=port,
            timeout=timeout,
            connect_timeout=connect_timeout,
            max_message_size=max_message_size,
            max_text_bytes=max_text_bytes,
            on_text=on_text,
        )
        self._state_lock = threading.Lock()
        self._closed = False
        self._started = threading.Event()
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(target=self._run_loop, name="dfhack-remote-sync", daemon=True)
        self._thread.start()
        if not self._started.wait(timeout=5.0):
            raise DFHackConnectionError("Failed to start background event loop for SyncDFHackClient")

    def _run_loop(self) -> None:
        asyncio.set_event_loop(self._loop)
        self._loop.call_soon(self._started.set)
        self._loop.run_forever()

    def _submit(self, coro: Coroutine[Any, Any, TResult]) -> TResult:
        if threading.current_thread() is self._thread:
            coro.close()
            raise DFHackConnectionError("Cannot call the same sync client from its on_text callback")
        with self._state_lock:
            if self._closed:
                coro.close()
                raise DFHackConnectionError("DFHack client is closed")
            future = asyncio.run_coroutine_threadsafe(coro, self._loop)
        return future.result()

    async def _check_connected(self) -> bool:
        return self._async.is_connected

    @property
    def is_connected(self) -> bool:
        if threading.current_thread() is self._thread:
            return self._async.is_connected
        with self._state_lock:
            if self._closed:
                return False
            future = asyncio.run_coroutine_threadsafe(self._check_connected(), self._loop)
        try:
            return future.result(timeout=2.0)
        except Exception:
            return False

    @property
    def is_closed(self) -> bool:
        with self._state_lock:
            return self._closed

    def __enter__(self) -> SyncDFHackClient:
        try:
            self.connect()
        except BaseException:
            self.close()
            raise
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def connect(self) -> None:
        self._submit(self._async.connect())

    def disconnect(self) -> None:
        self._submit(self._async.disconnect())

    async def _force_shutdown_on_loop(self) -> None:
        """Abort any active socket and cancel all pending tasks so blocked caller threads wake up."""
        self._async._closed = True
        self._async._abort_connection_unlocked()
        current = asyncio.current_task(self._loop)
        pending = [t for t in asyncio.all_tasks(self._loop) if t is not current and not t.done()]
        for task in pending:
            task.cancel()
        if pending:
            with contextlib.suppress(TimeoutError):
                async with asyncio.timeout(2.0):
                    await asyncio.gather(*pending, return_exceptions=True)

    def close(self) -> None:
        if threading.current_thread() is self._thread:
            raise DFHackConnectionError("Cannot close the sync client from its on_text callback")
        with self._state_lock:
            if self._closed:
                return
            self._closed = True
            # Try graceful QUIT only when no other RPC currently holds the async lock.
            graceful_future = asyncio.run_coroutine_threadsafe(self._close_or_abort(), self._loop)

        try:
            graceful_future.result(timeout=3.0)
        except Exception:
            logger.debug("Falling back to forced loop shutdown in SyncDFHackClient.close()", exc_info=True)
            with contextlib.suppress(Exception):
                force_future = asyncio.run_coroutine_threadsafe(self._force_shutdown_on_loop(), self._loop)
                force_future.result(timeout=2.0)
        finally:
            with contextlib.suppress(RuntimeError):
                self._loop.call_soon_threadsafe(self._loop.stop)
            self._thread.join(timeout=3.0)
            if not self._thread.is_alive():
                with contextlib.suppress(RuntimeError):
                    self._loop.close()
            else:
                logger.warning("SyncDFHackClient background loop thread did not exit within timeout")

    async def _close_or_abort(self) -> None:
        """Close gracefully if idle, otherwise abort socket and cancel in-flight RPC tasks immediately."""
        if not self._async._lock.locked():
            await self._async.close()
        await self._force_shutdown_on_loop()

    @contextlib.contextmanager
    def suspend(self, *, timeout: float | None = None) -> Iterator[int]:
        """Suspend DF's main simulation thread via CoreSuspend/CoreResume.

        Tracks the connection generation and aborts the socket even on ``KeyboardInterrupt`` so
        DFHack's ``~CoreService()`` automatically unfreezes the game.
        """
        depth, gen = self._submit(self._async._suspend_enter(timeout=timeout))
        try:
            yield depth
        finally:
            try:
                if not self.is_closed:
                    self._submit(self._async._suspend_exit(gen, timeout=timeout))
            except BaseException:
                with contextlib.suppress(RuntimeError):
                    self._loop.call_soon_threadsafe(self._async._abort_if_generation, gen)
                raise

    def call(
        self,
        plugin: str,
        method: str,
        request: Message,
        response_cls: type[TMessage],
        *,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[TMessage]:
        return self._submit(
            self._async.call(plugin, method, request, response_cls, timeout=timeout, on_text=on_text)
        )

    def run_command(
        self,
        command: str,
        *args: str,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[None]:
        return self._submit(self._async.run_command(command, *args, timeout=timeout, on_text=on_text))

    def run_lua(
        self,
        module: str,
        function: str,
        *args: str,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[list[str]]:
        return self._submit(self._async.run_lua(module, function, *args, timeout=timeout, on_text=on_text))

    def eval_lua(
        self,
        code: str,
        *,
        timeout: float | None = None,
        on_text: TextCallback | None = None,
    ) -> RpcReply[str]:
        return self._submit(self._async.eval_lua(code, timeout=timeout, on_text=on_text))

    def eval_lua_json(self, code: str, *, timeout: float | None = None) -> Any:
        return self._submit(self._async.eval_lua_json(code, timeout=timeout))
