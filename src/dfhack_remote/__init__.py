"""Modern, typed async and sync Python RPC client for DFHack (Dwarf Fortress)."""

from __future__ import annotations

from ._generated import proto
from ._generated.proto import (
    DFHACK_ARCHIVE_SHA256,
    DFHACK_PROTO_TAG,
    PROTOBUF_GENCODE_VERSION,
    PROTOBUF_GENCODE_VERSION_STR,
)
from ._generated.stubs import RPC_METHODS, RpcDescriptor
from .client import AsyncDFHackClient, SyncDFHackClient, TextCallback
from .errors import (
    DFHackBindError,
    DFHackConnectionError,
    DFHackError,
    DFHackLuaError,
    DFHackProtocolError,
    DFHackRpcError,
    DFHackTimeoutError,
)
from .protocol import CommandResult, RpcReply, RpcReplyCode, TextFragment

__all__ = [
    "AsyncDFHackClient",
    "CommandResult",
    "DFHACK_ARCHIVE_SHA256",
    "DFHACK_PROTO_TAG",
    "DFHackBindError",
    "DFHackConnectionError",
    "DFHackError",
    "DFHackLuaError",
    "DFHackProtocolError",
    "DFHackRpcError",
    "DFHackTimeoutError",
    "PROTOBUF_GENCODE_VERSION",
    "PROTOBUF_GENCODE_VERSION_STR",
    "RPC_METHODS",
    "RpcDescriptor",
    "RpcReply",
    "RpcReplyCode",
    "SyncDFHackClient",
    "TextCallback",
    "TextFragment",
    "proto",
]
