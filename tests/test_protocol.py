"""Comprehensive unit tests for DFHack binary RPC protocol and Async/Sync clients."""

from __future__ import annotations

import asyncio
import contextlib
import inspect
import json
import pickle
import re
import struct
import subprocess
import sys
import tomllib
from collections.abc import Awaitable, Callable
from pathlib import Path

import pytest

from dfhack_remote import (
    PROTOBUF_GENCODE_VERSION,
    RPC_METHODS,
    AsyncDFHackClient,
    CommandResult,
    DFHackBindError,
    DFHackConnectionError,
    DFHackLuaError,
    DFHackProtocolError,
    DFHackRpcError,
    DFHackTimeoutError,
    RpcReplyCode,
    SyncDFHackClient,
    TextFragment,
)
from dfhack_remote._generated.proto import CoreProtocol_pb2, RemoteFortressReader_pb2
from dfhack_remote.protocol import (
    BIND_METHOD_ID,
    HANDSHAKE_QUERY_MAGIC,
    HANDSHAKE_REPLY_MAGIC,
    PROTOCOL_VERSION,
    RUN_COMMAND_ID,
    decode_handshake,
    decode_header,
    encode_handshake,
    encode_header,
    encode_quit,
)

HandlerFn = Callable[[asyncio.StreamReader, asyncio.StreamWriter], Awaitable[None]]


def test_handshake_and_header_roundtrip() -> None:
    raw = encode_handshake()
    assert len(raw) == 12
    assert raw[:8] == HANDSHAKE_QUERY_MAGIC
    magic, version = decode_handshake(raw)
    assert magic == HANDSHAKE_QUERY_MAGIC
    assert version == PROTOCOL_VERSION

    hdr = encode_header(42, 1024)
    assert len(hdr) == 8
    assert decode_header(hdr) == (42, 1024)

    fail_hdr = encode_header(RpcReplyCode.FAIL, CommandResult.LINK_FAILURE)
    assert decode_header(fail_hdr) == (RpcReplyCode.FAIL, CommandResult.LINK_FAILURE)

    assert decode_header(encode_quit()) == (RpcReplyCode.QUIT, 0)


class MockDFHackServer:
    """In-process mock DFHack TCP server for deterministic protocol testing."""

    def __init__(self, handler_fn: HandlerFn | None = None) -> None:
        self._handler_fn = handler_fn or self._default_handler
        self._server: asyncio.Server | None = None
        self._client_tasks: set[asyncio.Task[None]] = set()
        self.port: int = 0
        self.bind_calls: list[CoreProtocol_pb2.CoreBindRequest] = []
        self.received_commands: list[tuple[str, list[str]]] = []
        self.suspend_depth: int = 0
        self.resume_calls: int = 0
        self.received_quit: bool = False
        self.connection_count: int = 0

    async def __aenter__(self) -> MockDFHackServer:
        self._server = await asyncio.start_server(self._on_client, "127.0.0.1", 0)
        sock = self._server.sockets[0]
        self.port = sock.getsockname()[1]
        return self

    async def __aexit__(self, *args: object) -> None:
        if self._server is not None:
            self._server.close()
            for task in list(self._client_tasks):
                task.cancel()
            if self._client_tasks:
                await asyncio.gather(*self._client_tasks, return_exceptions=True)
            await self._server.wait_closed()

    async def _on_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        task = asyncio.current_task()
        if task is not None:
            self._client_tasks.add(task)
        self.connection_count += 1
        try:
            await self._handler_fn(reader, writer)
        except (asyncio.CancelledError, asyncio.IncompleteReadError, ConnectionResetError):
            pass
        finally:
            if task is not None:
                self._client_tasks.discard(task)
            writer.close()
            with contextlib.suppress(Exception):
                await writer.wait_closed()

    @staticmethod
    async def send_frame(writer: asyncio.StreamWriter, msg_id: int, payload: bytes) -> None:
        writer.write(encode_header(msg_id, len(payload)) + payload)
        await writer.drain()

    @staticmethod
    async def send_text(
        writer: asyncio.StreamWriter,
        text: str,
        color: CoreProtocol_pb2.CoreTextFragment.Color = CoreProtocol_pb2.CoreTextFragment.COLOR_GREY,
    ) -> None:
        note = CoreProtocol_pb2.CoreTextNotification()
        frag = note.fragments.add()
        frag.text = text
        frag.color = color
        await MockDFHackServer.send_frame(writer, RpcReplyCode.TEXT, note.SerializeToString())

    async def _default_handler(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        hs = await reader.readexactly(12)
        magic, version = decode_handshake(hs)
        assert magic == HANDSHAKE_QUERY_MAGIC
        assert version == PROTOCOL_VERSION
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        await writer.drain()

        next_id = 10
        bound: dict[int, tuple[str, str]] = {}

        while True:
            hdr_bytes = await reader.readexactly(8)
            msg_id, size = decode_header(hdr_bytes)
            if msg_id == RpcReplyCode.QUIT:
                self.received_quit = True
                return

            payload = await reader.readexactly(size) if size > 0 else b""

            if msg_id == BIND_METHOD_ID:
                bind_req = CoreProtocol_pb2.CoreBindRequest.FromString(payload)
                self.bind_calls.append(bind_req)
                if bind_req.method == "MissingMethod":
                    await self.send_text(
                        writer,
                        "RPC method not found\n",
                        color=CoreProtocol_pb2.CoreTextFragment.COLOR_LIGHTRED,
                    )
                    writer.write(encode_header(RpcReplyCode.FAIL, CommandResult.FAILURE))
                    await writer.drain()
                    continue
                assigned = next_id
                next_id += 1
                bound[assigned] = (bind_req.plugin, bind_req.method)
                reply = CoreProtocol_pb2.CoreBindReply(assigned_id=assigned)
                await self.send_frame(writer, RpcReplyCode.RESULT, reply.SerializeToString())
            elif msg_id == RUN_COMMAND_ID:
                cmd_req = CoreProtocol_pb2.CoreRunCommandRequest.FromString(payload)
                self.received_commands.append((cmd_req.command, list(cmd_req.arguments)))
                if cmd_req.command == "failcmd":
                    await self.send_text(
                        writer,
                        "boom!\n",
                        color=CoreProtocol_pb2.CoreTextFragment.COLOR_LIGHTRED,
                    )
                    writer.write(encode_header(RpcReplyCode.FAIL, CommandResult.WRONG_USAGE))
                    await writer.drain()
                elif (
                    cmd_req.command == "lua"
                    and cmd_req.arguments
                    and "__DFJSON_START_" in cmd_req.arguments[0]
                ):
                    # Simulate sentinel-wrapped JSON response with noisy stdout before and after
                    code_arg = cmd_req.arguments[0]
                    start_m = re.search(r"__DFJSON_START_[0-9a-f]+__", code_arg)
                    end_m = re.search(r"__DFJSON_END_[0-9a-f]+__", code_arg)
                    assert start_m and end_m
                    if "TRIGGER_LUA_ERR" in code_arg:
                        env = {"ok": False, "error": "attempt to index nil value"}
                    else:
                        env = {"ok": True, "value": {"answer": 42, "items": ["a", "b"]}}
                    await self.send_text(writer, "noisy debug line\n")
                    await self.send_text(writer, f"{start_m.group(0)}{json.dumps(env)}{end_m.group(0)}\n")
                    await self.send_text(writer, "trailing warning\n")
                    await self.send_frame(
                        writer,
                        RpcReplyCode.RESULT,
                        CoreProtocol_pb2.EmptyMessage().SerializeToString(),
                    )
                else:
                    await self.send_text(writer, f"ran {cmd_req.command}:")
                    await self.send_text(writer, " ".join(cmd_req.arguments))
                    await self.send_frame(
                        writer,
                        RpcReplyCode.RESULT,
                        CoreProtocol_pb2.EmptyMessage().SerializeToString(),
                    )
            else:
                plugin, method = bound[msg_id]
                if plugin == "" and method == "GetVersion":
                    await self.send_text(writer, "info line\n")
                    out = CoreProtocol_pb2.StringMessage(value="53.17-r2")
                    await self.send_frame(writer, RpcReplyCode.RESULT, out.SerializeToString())
                elif plugin == "" and method == "CoreSuspend":
                    self.suspend_depth += 1
                    out_int = CoreProtocol_pb2.IntMessage(value=self.suspend_depth)
                    await self.send_frame(writer, RpcReplyCode.RESULT, out_int.SerializeToString())
                elif plugin == "" and method == "CoreResume":
                    self.resume_calls += 1
                    if self.suspend_depth <= 0:
                        writer.write(encode_header(RpcReplyCode.FAIL, CommandResult.WRONG_USAGE))
                        await writer.drain()
                    else:
                        self.suspend_depth -= 1
                        out_int = CoreProtocol_pb2.IntMessage(value=self.suspend_depth)
                        await self.send_frame(writer, RpcReplyCode.RESULT, out_int.SerializeToString())
                elif plugin == "RemoteFortressReader" and method == "GetPauseState":
                    out_bool = RemoteFortressReader_pb2.SingleBool(Value=True)
                    await self.send_frame(writer, RpcReplyCode.RESULT, out_bool.SerializeToString())
                else:
                    writer.write(encode_header(RpcReplyCode.FAIL, CommandResult.NOT_IMPLEMENTED))
                    await writer.drain()


@pytest.mark.asyncio
async def test_async_client_bind_cache_text_callback_and_quit() -> None:
    seen_fragments: list[TextFragment] = []
    async with MockDFHackServer() as srv:
        async with AsyncDFHackClient("127.0.0.1", srv.port, on_text=seen_fragments.append) as client:
            # cached_property returns stable stub instance
            assert client.core is client.core
            assert client.remote_fortress_reader is client.remote_fortress_reader

            r1 = await client.core.get_version(timeout=5.0)
            assert r1.value == "53.17-r2"
            assert r1.text == "info line\n"
            assert len(srv.bind_calls) == 1

            # Second call reuses cached method ID
            r2 = await client.core.get_version()
            assert r2.value == "53.17-r2"
            assert len(srv.bind_calls) == 1

            paused = await client.remote_fortress_reader.get_pause_state()
            assert paused.value is True

            cmd_reply = await client.run_command("echo", "hello", "df")
            assert cmd_reply.value is None
            assert cmd_reply.text == "ran echo:hello df"
            assert len(seen_fragments) >= 4

        await asyncio.sleep(0.02)
        assert srv.received_quit


@pytest.mark.asyncio
async def test_async_client_rpc_fail_keeps_stream_healthy_and_bind_error() -> None:
    async with (
        MockDFHackServer() as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        with pytest.raises(DFHackRpcError) as exc_info:
            await client.run_command("failcmd")
        assert exc_info.value.result == CommandResult.WRONG_USAGE
        assert "boom!" in exc_info.value.text

        # Stream must remain synchronized and usable after RPC_REPLY_FAIL
        assert client.is_connected
        assert (await client.core.get_version()).value == "53.17-r2"

        with pytest.raises(DFHackBindError):
            await client.call(
                "",
                "MissingMethod",
                CoreProtocol_pb2.EmptyMessage(),
                CoreProtocol_pb2.EmptyMessage,
            )


@pytest.mark.asyncio
async def test_bad_handshake_raises_protocol_error() -> None:
    async def bad_hs(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(b"NOTDFHK!\x01\x00\x00\x00")
        await writer.drain()

    async with MockDFHackServer(handler_fn=bad_hs) as srv:
        client = AsyncDFHackClient("127.0.0.1", srv.port)
        with pytest.raises(DFHackProtocolError):
            await client.connect()
        assert not client.is_connected
        await client.close()


@pytest.mark.asyncio
async def test_total_rpc_timeout_across_trickling_text_frames() -> None:
    """Timeout must bound total RPC duration even if server keeps emitting RPC_REPLY_TEXT frames."""

    async def trickle_text(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        await writer.drain()
        hdr = await reader.readexactly(8)
        _, size = decode_header(hdr)
        if size > 0:
            await reader.readexactly(size)
        for i in range(50):
            await MockDFHackServer.send_text(writer, f"tick {i}\n")
            await asyncio.sleep(0.05)

    async with (
        MockDFHackServer(handler_fn=trickle_text) as srv,
        AsyncDFHackClient("127.0.0.1", srv.port, timeout=0.18) as client,
    ):
        with pytest.raises(DFHackTimeoutError):
            await client.run_command("slow")
        assert not client.is_connected


@pytest.mark.asyncio
async def test_cancellation_mid_rpc_aborts_socket_and_recovers_cleanly() -> None:
    """Cancelling an in-flight RPC must immediately drop the socket so the next call stays aligned."""
    first_conn_seen = asyncio.Event()
    conn_counter = 0

    async def stall_first_then_serve(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        nonlocal conn_counter
        conn_counter += 1
        my_conn = conn_counter
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        await writer.drain()

        while True:
            hdr = await reader.readexactly(8)
            msg_id, size = decode_header(hdr)
            if msg_id == RpcReplyCode.QUIT:
                return
            payload = await reader.readexactly(size) if size > 0 else b""
            if my_conn == 1:
                # Send partial text frame then stall forever (simulating in-flight cancellation)
                await MockDFHackServer.send_text(writer, "stale partial output\n")
                first_conn_seen.set()
                await asyncio.sleep(10)
            else:
                req = CoreProtocol_pb2.CoreRunCommandRequest.FromString(payload)
                await MockDFHackServer.send_text(writer, f"clean:{req.command}")
                await MockDFHackServer.send_frame(
                    writer, RpcReplyCode.RESULT, CoreProtocol_pb2.EmptyMessage().SerializeToString()
                )

    async with (
        MockDFHackServer(handler_fn=stall_first_then_serve) as srv,
        AsyncDFHackClient("127.0.0.1", srv.port, timeout=5.0) as client,
    ):
        task = asyncio.create_task(client.run_command("hung"))
        await asyncio.wait_for(first_conn_seen.wait(), timeout=2.0)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task

        # Dirty socket MUST already be dropped synchronously
        assert not client.is_connected

        # Next call auto-reconnects on a fresh TCP stream and gets an uncorrupted reply
        fresh = await client.run_command("fresh_cmd")
        assert fresh.text == "clean:fresh_cmd"
        assert srv.connection_count == 2


@pytest.mark.asyncio
async def test_concurrent_gather_serialized_cleanly() -> None:
    async with (
        MockDFHackServer() as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        results = await asyncio.gather(*(client.run_command(f"cmd{i}", str(i)) for i in range(12)))
        for i, res in enumerate(results):
            assert res.text == f"ran cmd{i}:{i}"


@pytest.mark.asyncio
async def test_one_byte_tcp_fragmentation() -> None:
    """Verify readexactly handles extreme 1-byte-at-a-time TCP fragmentation."""

    async def one_byte_server(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        hs_reply = struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION)
        for b in hs_reply:
            writer.write(bytes([b]))
            await writer.drain()
            await asyncio.sleep(0)

        hdr = await reader.readexactly(8)
        _, size = decode_header(hdr)
        if size > 0:
            await reader.readexactly(size)

        note = CoreProtocol_pb2.CoreTextNotification()
        note.fragments.add().text = "fragmented-ok"
        note_bytes = note.SerializeToString()
        empty_bytes = CoreProtocol_pb2.EmptyMessage().SerializeToString()
        wire = (
            encode_header(RpcReplyCode.TEXT, len(note_bytes))
            + note_bytes
            + encode_header(RpcReplyCode.RESULT, len(empty_bytes))
            + empty_bytes
        )
        for b in wire:
            writer.write(bytes([b]))
            await writer.drain()
            await asyncio.sleep(0)

    async with (
        MockDFHackServer(handler_fn=one_byte_server) as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        reply = await client.run_command("frag")
        assert reply.text == "fragmented-ok"


@pytest.mark.asyncio
async def test_malformed_frames_negative_size_and_oversized_text() -> None:
    async def neg_size_handler(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        await writer.drain()
        hdr = await reader.readexactly(8)
        _, size = decode_header(hdr)
        if size > 0:
            await reader.readexactly(size)
        writer.write(encode_header(RpcReplyCode.RESULT, -5))
        await writer.drain()

    async with (
        MockDFHackServer(handler_fn=neg_size_handler) as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        with pytest.raises(DFHackProtocolError):
            await client.run_command("bad")
        assert not client.is_connected

    async def huge_text_handler(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        await writer.drain()
        hdr = await reader.readexactly(8)
        _, size = decode_header(hdr)
        if size > 0:
            await reader.readexactly(size)
        await MockDFHackServer.send_text(writer, "x" * 200)
        await MockDFHackServer.send_frame(
            writer, RpcReplyCode.RESULT, CoreProtocol_pb2.EmptyMessage().SerializeToString()
        )

    async with (
        MockDFHackServer(handler_fn=huge_text_handler) as srv,
        AsyncDFHackClient("127.0.0.1", srv.port, max_text_bytes=100) as client,
    ):
        with pytest.raises(DFHackProtocolError, match="max_text_bytes"):
            await client.run_command("spam")
        assert not client.is_connected


@pytest.mark.asyncio
async def test_bindings_key_includes_signature_and_disconnect_clears_cache() -> None:
    async with (
        MockDFHackServer() as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        await client.core.get_version()
        assert len(srv.bind_calls) == 1

        # Calling same method name with a different output signature must NOT hit the cached ID
        await client.call("", "GetVersion", CoreProtocol_pb2.EmptyMessage(), CoreProtocol_pb2.EmptyMessage)
        assert len(srv.bind_calls) == 2

        # disconnect() keeps client reusable and clears bindings cache
        await client.disconnect()
        assert not client.is_connected
        assert not client.is_closed
        await client.core.get_version()
        assert len(srv.bind_calls) == 3


@pytest.mark.asyncio
async def test_proto2_required_field_encode_error_wrapped() -> None:
    async with (
        MockDFHackServer() as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        # Missing required field `command` on CoreRunCommandRequest
        incomplete = CoreProtocol_pb2.CoreRunCommandRequest()
        with pytest.raises(DFHackProtocolError, match="serialize"):
            await client.core.run_command(incomplete)
        # Should fail locally before corrupting the socket
        assert client.is_connected


@pytest.mark.asyncio
async def test_suspend_context_manager_resumes_on_exception() -> None:
    async with (
        MockDFHackServer() as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        with pytest.raises(RuntimeError, match="user boom"):
            async with client.suspend() as depth:
                assert depth == 1
                assert srv.suspend_depth == 1
                raise RuntimeError("user boom")
        assert srv.suspend_depth == 0


@pytest.mark.asyncio
async def test_suspend_skips_resume_after_disconnect_and_reconnect() -> None:
    """If the connection drops and reconnects inside suspend(), exit must not resume the new conn."""
    async with (
        MockDFHackServer() as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        async with client.suspend() as depth:
            assert depth == 1
            # Simulate old connection dropping (DFHack ~CoreService resets depth to 0 on disconnect)
            await client.disconnect()
            srv.suspend_depth = 0
            # Subsequent RPC inside block auto-reconnects on a new connection generation
            assert (await client.core.get_version()).value == "53.17-r2"
            assert client.is_connected

        # Exiting suspend() must NOT send CoreResume on the new connection (would fail CR_WRONG_USAGE)
        assert srv.resume_calls == 0
        assert client.is_connected
        assert (await client.core.get_version()).value == "53.17-r2"


@pytest.mark.asyncio
async def test_sync_client_close_unblocks_concurrent_long_rpc() -> None:
    """Calling SyncDFHackClient.close() from Thread B must immediately unblock Thread A's long RPC."""
    import concurrent.futures
    import threading
    import time

    rpc_started = asyncio.Event()

    async def hang_rpc(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        await writer.drain()
        hdr = await reader.readexactly(8)
        _, size = decode_header(hdr)
        if size > 0:
            await reader.readexactly(size)
        rpc_started.set()
        await asyncio.sleep(30)

    async with MockDFHackServer(handler_fn=hang_rpc) as srv:
        sync_client = SyncDFHackClient("127.0.0.1", srv.port, timeout=30.0)
        await asyncio.to_thread(sync_client.connect)

        err_box: list[BaseException] = []

        def thread_a() -> None:
            try:
                sync_client.run_command("hang_forever")
            except BaseException as exc:  # noqa: BLE001
                err_box.append(exc)

        worker = threading.Thread(target=thread_a)
        worker.start()

        await asyncio.wait_for(rpc_started.wait(), timeout=2.0)

        t0 = time.perf_counter()
        await asyncio.to_thread(sync_client.close)
        await asyncio.to_thread(worker.join, 3.0)
        elapsed = time.perf_counter() - t0

        assert not worker.is_alive(), "Thread A hung instead of unblocking when close() was called"
        assert elapsed < 3.0
        assert len(err_box) == 1
        assert isinstance(err_box[0], (DFHackConnectionError, concurrent.futures.CancelledError))


@pytest.mark.asyncio
async def test_eval_lua_wrapping_and_eval_lua_json_sentinel_and_errors() -> None:
    async with (
        MockDFHackServer() as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        await client.eval_lua("-f not_a_flag")
        assert srv.received_commands[-1][0] == "lua"
        assert srv.received_commands[-1][1][0].startswith("do\n")

        with pytest.raises(ValueError):
            await client.eval_lua("   ")

        parsed = await client.eval_lua_json("return {answer = 42}")
        assert parsed == {"answer": 42, "items": ["a", "b"]}

        with pytest.raises(DFHackLuaError, match="attempt to index nil"):
            await client.eval_lua_json("TRIGGER_LUA_ERR")


@pytest.mark.asyncio
async def test_close_is_terminal_for_async_and_sync() -> None:
    async with MockDFHackServer() as srv:
        client = AsyncDFHackClient("127.0.0.1", srv.port)
        await client.connect()
        await client.close()
        await client.close()  # idempotent
        assert client.is_closed
        with pytest.raises(DFHackConnectionError, match="closed"):
            await client.run_command("ls")

    # Immediate close right after construction must not race or leak loop/thread
    sync_client = SyncDFHackClient("127.0.0.1", 1)
    sync_client.close()
    sync_client.close()  # idempotent
    assert sync_client.is_closed
    assert not sync_client.is_connected
    with pytest.raises(DFHackConnectionError, match="closed"):
        sync_client.connect()


def test_invalid_env_port_raises_connection_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DFHACK_PORT", "not_a_number")
    with pytest.raises(DFHackConnectionError, match="DFHACK_PORT"):
        AsyncDFHackClient()

    monkeypatch.setenv("DFHACK_PORT", "70000")
    with pytest.raises(DFHackConnectionError, match="1..65535"):
        AsyncDFHackClient()


def test_sync_client_roundtrip_disconnect_and_suspend() -> None:
    async def run_server_and_sync_test() -> None:
        async with MockDFHackServer() as srv:

            def sync_work() -> tuple[str, str, int]:
                with SyncDFHackClient("127.0.0.1", srv.port) as client:
                    assert client.is_connected
                    ver = client.core.get_version(timeout=5.0).value
                    out = client.run_command("hi", "there").text
                    with client.suspend() as depth:
                        assert depth == 1
                    client.disconnect()
                    assert not client.is_connected
                    # Reconnect after disconnect works
                    assert client.core.get_version().value == "53.17-r2"
                    return ver, out, srv.suspend_depth

            ver, out, depth = await asyncio.to_thread(sync_work)
            assert ver == "53.17-r2"
            assert out == "ran hi:there"
            assert depth == 0

    asyncio.run(run_server_and_sync_test())


def test_gencode_version_matches_pyproject_and_stubs_have_timeout() -> None:
    pyproject_path = Path(__file__).resolve().parents[1] / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
    deps: list[str] = data["project"]["dependencies"]
    major, minor, patch = PROTOBUF_GENCODE_VERSION
    expected_spec = f"protobuf>={major}.{minor}.{patch},<{major + 1}"
    assert expected_spec in deps, f"Expected {expected_spec!r} in {deps!r}"

    # Every generated async/sync stub method must expose a keyword-only `timeout` parameter
    from dfhack_remote._generated import stubs

    assert len(RPC_METHODS) == 52
    for stub_cls in (
        stubs.AsyncCoreStub,
        stubs.SyncCoreStub,
        stubs.AsyncRemoteFortressReaderStub,
        stubs.SyncRemoteFortressReaderStub,
    ):
        for name, fn in inspect.getmembers(stub_cls, predicate=inspect.isfunction):
            if name.startswith("_"):
                continue
            sig = inspect.signature(fn)
            assert "timeout" in sig.parameters, f"{stub_cls.__name__}.{name} missing timeout param"
            assert sig.parameters["timeout"].kind == inspect.Parameter.KEYWORD_ONLY


@pytest.mark.asyncio
async def test_raw_cp437_bytes_in_core_text_fragment_decodes_cleanly() -> None:
    """Raw DF CP437 bytes inside proto2 string CoreTextFragment must not crash on .encode()."""

    async def cp437_handler(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        await writer.drain()
        hdr = await reader.readexactly(8)
        _, size = decode_header(hdr)
        if size > 0:
            await reader.readexactly(size)
        # Hand-craft wire-encoded CoreTextNotification with non-UTF8 CP437 bytes (0x93 = 'ô')
        raw_text = b"Logem Ushatt\x93sed"
        frag_wire = b"\x0a" + bytes([len(raw_text)]) + raw_text
        note_wire = b"\x0a" + bytes([len(frag_wire)]) + frag_wire
        writer.write(encode_header(RpcReplyCode.TEXT, len(note_wire)) + note_wire)
        writer.write(encode_header(RpcReplyCode.RESULT, 0))
        await writer.drain()
        try:
            qhdr = await reader.readexactly(8)
            if decode_header(qhdr)[0] == RpcReplyCode.QUIT:
                return
        except asyncio.IncompleteReadError:
            pass

    async with (
        MockDFHackServer(handler_fn=cp437_handler) as srv,
        AsyncDFHackClient("127.0.0.1", srv.port) as client,
    ):
        reply = await client.run_command("ls")
        assert reply.text == "Logem Ushattôsed"


@pytest.mark.asyncio
async def test_failed_sync_enter_stops_worker() -> None:
    async def bad(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", b"Invalid!", PROTOCOL_VERSION))
        await writer.drain()

    async with MockDFHackServer(bad) as server:
        def run() -> None:
            client = SyncDFHackClient("127.0.0.1", server.port)
            try:
                with pytest.raises(DFHackProtocolError), client:
                    pass
                assert client.is_closed and not client._thread.is_alive()
            finally:
                client.close()

        await asyncio.to_thread(run)


@pytest.mark.asyncio
async def test_callback_rpc_exception_cannot_desync_next_request() -> None:
    def fail(_: TextFragment) -> None:
        raise DFHackRpcError(1, method="callback")

    async with (
        MockDFHackServer() as server,
        AsyncDFHackClient("127.0.0.1", server.port) as client,
    ):
        with pytest.raises(DFHackRpcError, match="callback"):
            await client.run_command("failcmd", on_text=fail)
        assert not client.is_connected
        assert (await client.core.get_version()).value == "53.17-r2"
        assert server.connection_count == 2


@pytest.mark.asyncio
@pytest.mark.parametrize("assigned", [None, -1, 0, 1, 32768, 5])
async def test_reject_invalid_bind_or_missing_required_result(assigned: int | None) -> None:
    async def bad(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readexactly(12)
        writer.write(struct.pack("<8si", HANDSHAKE_REPLY_MAGIC, PROTOCOL_VERSION))
        bind = b""
        if assigned is not None:
            bind = CoreProtocol_pb2.CoreBindReply(assigned_id=assigned).SerializeToString()
        for body in (bind, b""):
            _, size = decode_header(await reader.readexactly(8))
            await reader.readexactly(size)
            await MockDFHackServer.send_frame(writer, RpcReplyCode.RESULT, body)

    async with (
        MockDFHackServer(bad) as server,
        AsyncDFHackClient("127.0.0.1", server.port) as client,
    ):
        match = "required fields" if assigned in (None, 5) else "Invalid method ID"
        with pytest.raises(DFHackProtocolError, match=match):
            await client.core.get_version()
        assert not client.is_connected


def test_generated_message_pickle() -> None:
    message = CoreProtocol_pb2.StringMessage(value="sample")
    assert pickle.loads(pickle.dumps(message)) == message


@pytest.mark.asyncio
async def test_sync_reentry_rejected_without_deadlock() -> None:
    # A wedged event loop cannot enforce its own timeout. Bound the child externally.
    script = """
import sys
from dfhack_remote import DFHackConnectionError, DFHackRpcError, SyncDFHackClient
with SyncDFHackClient("127.0.0.1", int(sys.argv[1])) as c:
    def callback(_):
        assert c.is_connected
        for fn in (c.core.get_version, c.close):
            try:
                fn()
            except DFHackConnectionError as exc:
                assert "on_text" in str(exc)
            else:
                raise AssertionError("Reentry was not rejected")
        print("rejected")
    try:
        c.run_command("failcmd", on_text=callback)
    except DFHackRpcError:
        pass
    assert c.core.get_version().value
"""
    async with MockDFHackServer() as server:
        result = await asyncio.to_thread(
            subprocess.run, [sys.executable, "-c", script, str(server.port)],
            check=True, capture_output=True, text=True, timeout=10,
        )
        assert "rejected" in result.stdout
