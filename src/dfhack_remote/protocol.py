"""Low-level DFHack binary RPC framing definitions."""

from __future__ import annotations

import struct
from dataclasses import dataclass
from enum import IntEnum

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 5000

HANDSHAKE_QUERY_MAGIC = b"DFHack?\n"
HANDSHAKE_REPLY_MAGIC = b"DFHack!\n"
PROTOCOL_VERSION = 1

HANDSHAKE_STRUCT = struct.Struct("<8si")
HEADER_STRUCT = struct.Struct("<hhi")  # int16 id, int16 padding, int32 size (signed for FAIL codes)

BIND_METHOD_ID = 0
RUN_COMMAND_ID = 1

# Matches DFHack's RPCMessageHeader::MAX_MESSAGE_SIZE (64 MiB)
MAX_MESSAGE_SIZE = 64 * 1024 * 1024
DEFAULT_MAX_TEXT_BYTES = MAX_MESSAGE_SIZE


class RpcReplyCode(IntEnum):
    """Special negative header IDs used in DFHack's RPC framing protocol."""

    RESULT = -1
    FAIL = -2
    TEXT = -3
    QUIT = -4


class CommandResult(IntEnum):
    """DFHack command_result codes returned in header.size on RPC_REPLY_FAIL."""

    LINK_FAILURE = -3
    NEEDS_CONSOLE = -2
    NOT_IMPLEMENTED = -1
    OK = 0
    FAILURE = 1
    WRONG_USAGE = 2
    NOT_FOUND = 3


@dataclass(frozen=True, slots=True)
class TextFragment:
    """A single colored text fragment emitted by DFHack during an RPC call."""

    text: str
    color: int | None = None


@dataclass(frozen=True, slots=True)
class RpcReply[T]:
    """Result of a DFHack RPC call along with any captured text output fragments."""

    value: T
    fragments: tuple[TextFragment, ...] = ()

    @property
    def text(self) -> str:
        """Concatenated plain text from all captured output fragments."""
        return "".join(f.text for f in self.fragments)


def encode_handshake() -> bytes:
    """Encode the 12-byte DFHack client handshake packet."""
    return HANDSHAKE_STRUCT.pack(HANDSHAKE_QUERY_MAGIC, PROTOCOL_VERSION)


def decode_handshake(data: bytes) -> tuple[bytes, int]:
    """Decode the 12-byte DFHack server handshake reply."""
    magic, version = HANDSHAKE_STRUCT.unpack(data)
    return magic, version


def encode_header(msg_id: int, size: int) -> bytes:
    """Encode an 8-byte DFHack RPC message header."""
    return HEADER_STRUCT.pack(msg_id, 0, size)


def decode_header(data: bytes) -> tuple[int, int]:
    """Decode an 8-byte DFHack RPC header into (msg_id, size)."""
    msg_id, _padding, size = HEADER_STRUCT.unpack(data)
    return msg_id, size


def encode_quit() -> bytes:
    """Encode a clean DFHack session termination header."""
    return encode_header(RpcReplyCode.QUIT, 0)
