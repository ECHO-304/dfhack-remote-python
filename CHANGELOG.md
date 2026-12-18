# Changelog

## 0.1.0.post1

- Correct the PyPI installation instructions and move the Git install command to the development section.
- Show typed RPC coverage and example output. The client code and dependencies are unchanged.

## 0.1.0

- Provide synchronous and asynchronous clients for DFHack's TCP interface.
- Include typed Core and RemoteFortressReader bindings generated from DFHack 53.17-r2.
  All 52 RPC signatures were verified against DFHack 53.18-r1 on Windows.
- Support text callbacks, console commands, Lua JSON results and scoped suspension.
- Handle fragmented frames, timeouts, cancellation and reconnection without replaying commands.
