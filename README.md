# DFHack Remote for Python

Read a running Dwarf Fortress game from Python, run DFHack commands, or call
plugin RPCs. Start with a short script and use the same methods with `asyncio`
when you need a long-running client.

This is an independent community client for the [DFHack remote interface](https://docs.dfhack.org/en/stable/docs/dev/Remote.html).
It requires Python 3.12+ and only one runtime dependency, `protobuf`. The package
includes generated messages and type hints. You do not need a compiler or an
extra game plugin to query the core version.

## Install

From a checkout, run `uv sync --locked` and use `uv run python` for the examples.
For a published release, use `pip install dfhack-remote` or `uv add dfhack-remote`.

Start Dwarf Fortress with DFHack. Leave the server on localhost. The first
example works at the title screen, before you load a fortress.

## Read the game version

```python
from dfhack_remote import SyncDFHackClient

with SyncDFHackClient() as client:
    print("Dwarf Fortress", client.core.get_df_version().value)
    print("DFHack", client.core.get_version().value)
```

The client connects to `127.0.0.1:5000` by default. Pass `host=` and `port=`
to the constructor to override `DFHACK_HOST` and `DFHACK_PORT`. If the connection
fails, check the game is running and the port matches `dfhack-config/remote-server.json`.

**Keep the RPC server private.** DFHack warns that remote access can allow
arbitrary code execution. Only run commands and Lua code you trust.

## Inspect a loaded fortress with asyncio

Load a fortress first. This example reads the map dimensions in **blocks**
through the RemoteFortressReader plugin. It does not change the game.

```python
import asyncio

from dfhack_remote import AsyncDFHackClient


async def main() -> None:
    async with AsyncDFHackClient() as client:
        reply = await client.remote_fortress_reader.get_map_info(timeout=10)
        info = reply.value
        print("Map blocks", info.block_size_x, info.block_size_y, info.block_size_z)


asyncio.run(main())
```

Both examples are available as runnable scripts in [examples](examples).
For a one-off async call, await the method before accessing its `.value`.

## Choose an interface

| Task | Synchronous example | Result |
| --- | --- | --- |
| Read a typed RPC result | `client.core.get_version().value` | Python string |
| Capture console output | `client.run_command("ls").text` | Joined text |
| Keep text colors | `client.run_command("ls").fragments` | Sequence of text fragments |
| Read structured Lua data | `client.eval_lua_json("return dfhack.isWorldLoaded()")` | Python boolean |
| Call a public RPC-enabled Lua function | `client.run_lua(module, function, *args).value` | List of strings |

Use `eval_lua_json()` for scripts that return data. It reports Lua compilation,
runtime, and JSON encoding errors as `DFHackLuaError`. A plain `eval_lua()` call
captures console output, which can include a traceback even when the command
succeeds. DFHack's JSON encoder represents an empty Lua table as `[]`.

For custom plugins, `client.call(plugin, method, request, response_cls)` accepts
a Protobuf request instance and response class. Import `RPC_METHODS` and
`proto` from `dfhack_remote` to explore the included signatures and messages.

## Connection lifetime and failures

- Reuse a client for repeated calls. Requests on one connection run in order.
  `disconnect()` allows a later reconnect. `close()` and leaving a context
  manager permanently close the client.
- The connection and handshake timeout defaults to 5 seconds. The RPC timeout
  defaults to 30 seconds and covers binding and the response, including text
  frames. Waiting for the client lock and connecting are separate.
- An interrupted read can leave a command's outcome unknown. The client drops
  the connection on interrupted I/O and does not replay commands. Check game
  state before retrying a change.
- An `on_text` callback runs on the client's event loop. Keep it short. Calling
  the same synchronous client or closing it inside the callback raises
  `DFHackConnectionError`. Queue any follow-up work for after the call.
- `with client.suspend():` and `async with client.suspend():` stop the simulation
  while the connection holds the suspension. Keep the block short and use a
  dedicated client. Other tasks sharing that client can still issue requests.

Catch `DFHackError` for SDK failures. More specific exceptions include
`DFHackConnectionError` (including `DFHackTimeoutError`), `DFHackProtocolError`,
`DFHackBindError`, `DFHackRpcError` and `DFHackLuaError`. For a failed command,
inspect `DFHackRpcError.result` and `.text`.

## Compatibility and development

Bindings come from DFHack **53.17-r2**. The included 52 Core and
RemoteFortressReader signatures also bound successfully on **53.18-r1**.
A successful bind verifies method signatures. Individual plugin behavior,
Lua APIs and game data can change between versions.

```sh
uv sync --locked
uv run --locked pytest -q
uv run --locked ruff check src tests scripts examples
uv run --locked mypy --strict src tests scripts examples
uv run --locked python scripts/codegen-proto.py --tag 53.17-r2
```

Default tests use a local mock server. To check a running game, set
`DFHACK_LIVE=1` for `uv run --locked pytest -q tests/test_live.py`.
These opt-in tests query versions and pause state, evaluate sample Lua, and
bind methods without executing game-changing RPCs.

The generator downloads the tagged upstream source archive and stages fresh
bindings before replacing the old files. Review the generated diff and run the
tests before adopting a new tag.

## License

The Python client is [MIT licensed](LICENSE). Generated bindings and method
stubs derive from DFHack's Zlib-licensed definitions. See
[third-party notices](THIRD_PARTY_LICENSES).
