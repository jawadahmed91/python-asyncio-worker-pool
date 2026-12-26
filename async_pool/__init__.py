import asyncio


async def map_async(operation, items, limit=4):
    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer")
    pending = iter(items)
    results = []

    async def worker():
        for item in pending:
            index = len(results)
            results.append(None)
            results[index] = await operation(item)

    async with asyncio.TaskGroup() as group:
        for _ in range(limit):
            group.create_task(worker())
    return results
