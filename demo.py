import asyncio
from async_pool import map_async


async def square(value):
    await asyncio.sleep(0)
    return value ** 2


print(asyncio.run(map_async(square, [2, 3, 4], limit=2)))
