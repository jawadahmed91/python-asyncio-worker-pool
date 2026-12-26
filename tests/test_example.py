import asyncio
import unittest

from async_pool import map_async


class PoolTests(unittest.IsolatedAsyncioTestCase):
    async def test_limit_and_order(self):
        active = peak = 0

        async def work(number):
            nonlocal active, peak
            active += 1
            peak = max(active, peak)
            await asyncio.sleep(0)
            active -= 1
            return number * 2

        self.assertEqual(await map_async(work, range(5), 2), [0, 2, 4, 6, 8])
        self.assertEqual(peak, 2)

    async def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            await map_async(asyncio.sleep, [], 0)

    async def test_failure(self):
        async def fail(item):
            raise RuntimeError(item)

        with self.assertRaises(ExceptionGroup):
            await map_async(fail, [1])
