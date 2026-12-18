"""Exception hierarchy for dfhack-remote."""

from __future__ import annotations

from .protocol import CommandResult, TextFragment


class DFHackError(Exception):
    """Base exception for all dfhack-remote errors."""


class DFHackConnectionError(DFHackError):
    """Raised when connecting to or communicating with DFHack fails."""


class DFHackTimeoutError(DFHackConnectionError):
    """Raised when a DFHack socket or RPC operation times out."""


class DFHackProtocolError(DFHackError):
    """Raised when DFHack sends unexpected handshake, framing, or protobuf data."""


class DFHackBindError(DFHackError):
    """Raised when DFHack cannot bind the requested plugin/method signature."""

    def __init__(
        self,
        plugin: str,
        method: str,
        input_msg: str,
        output_msg: str,
        cause: Exception | None = None,
    ) -> None:
        self.plugin = plugin
        self.method = method
        self.input_msg = input_msg
        self.output_msg = output_msg
        target = f"{plugin}::{method}" if plugin else f"core::{method}"
        detail = f" ({cause})" if cause else ""
        super().__init__(f"Failed to bind DFHack RPC {target} ({input_msg} -> {output_msg}){detail}")


class DFHackRpcError(DFHackError):
    """Raised when DFHack returns RPC_REPLY_FAIL for an RPC call."""

    def __init__(
        self,
        result: CommandResult | int,
        fragments: tuple[TextFragment, ...] = (),
        method: str = "",
    ) -> None:
        self.result = result
        self.fragments = fragments
        self.method = method
        text = self.text.strip()
        prefix = f"DFHack RPC error in {method}: " if method else "DFHack RPC error: "
        code_str = result.name if isinstance(result, CommandResult) else str(result)
        msg = f"{prefix}{code_str}"
        if text:
            msg = f"{msg} — {text}"
        super().__init__(msg)

    @property
    def text(self) -> str:
        """All text output fragments emitted by DFHack before failing."""
        return "".join(f.text for f in self.fragments)


class DFHackLuaError(DFHackError):
    """Raised when Lua code executed via eval_lua_json fails to compile or raises an error."""
