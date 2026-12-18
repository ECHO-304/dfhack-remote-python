import asyncio

from dfhack_remote import AsyncDFHackClient


async def main() -> None:
    async with AsyncDFHackClient() as client:
        reply = await client.remote_fortress_reader.get_map_info(timeout=10)
        info = reply.value
        print("Map blocks", info.block_size_x, info.block_size_y, info.block_size_z)


asyncio.run(main())
