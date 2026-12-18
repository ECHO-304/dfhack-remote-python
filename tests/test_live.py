"""Live integration tests against a running Dwarf Fortress + DFHack instance.

Opt-in via ``DFHACK_LIVE=1`` so default test runs never probe port 5000 or spam DFHack's
console with bare socket disconnects. Never mutates saves or game state.
"""

from __future__ import annotations

import os

import pytest

from dfhack_remote import (
    RPC_METHODS,
    AsyncDFHackClient,
    DFHackLuaError,
    SyncDFHackClient,
)
from dfhack_remote._generated.proto import CoreProtocol_pb2

pytestmark = pytest.mark.skipif(
    os.environ.get("DFHACK_LIVE") != "1",
    reason="Set DFHACK_LIVE=1 to run live integration tests against a running DFHack instance",
)


@pytest.mark.asyncio
async def test_live_core_versions_and_safe_lua() -> None:
    async with AsyncDFHackClient() as client:
        dfhack_ver = (await client.core.get_version()).value
        df_ver = (await client.core.get_df_version()).value
        assert dfhack_ver
        assert df_ver

        # Verify leading `-` and comment do not trip DFHack's `lua` flag parser
        lua_reply = await client.eval_lua("-- comment\nprint(dfhack.getDFVersion())")
        assert df_ver in lua_reply.value

        # Verify sentinel JSON decoding with noisy stdout
        parsed = await client.eval_lua_json("print('noise'); return {df = dfhack.getDFVersion(), n = 7}")
        assert parsed == {"df": df_ver, "n": 7}

        with pytest.raises(DFHackLuaError, match="live_boom"):
            await client.eval_lua_json("error('live_boom')")


@pytest.mark.asyncio
async def test_live_remote_fortress_reader_readonly() -> None:
    async with AsyncDFHackClient() as client:
        version_info = (await client.remote_fortress_reader.get_version_info()).value
        assert version_info.dfhack_version
        paused = (await client.remote_fortress_reader.get_pause_state()).value
        assert isinstance(paused, bool)


@pytest.mark.asyncio
async def test_live_bind_all_generated_rpc_methods() -> None:
    """Verify every generated RPC method descriptor binds cleanly against live DFHack."""
    async with AsyncDFHackClient() as client:
        for desc in RPC_METHODS:
            req = CoreProtocol_pb2.CoreBindRequest(
                method=desc.name,
                input_msg=desc.input_type,
                output_msg=desc.output_type,
            )
            if desc.plugin:
                req.plugin = desc.plugin
            reply = await client.core.bind_method(req)
            assert reply.value.assigned_id >= 0


def test_live_sync_client() -> None:
    with SyncDFHackClient() as client:
        assert client.core.get_version().value
