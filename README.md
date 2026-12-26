# python-asyncio-worker-pool

Process an iterable with a fixed number of async workers and return results in input order.

TaskGroup cancels sibling workers on failure and propagates an ExceptionGroup. Results accumulate in memory.

## Run locally

1. Clone and enter the repository.
   ```sh
   git clone https://github.com/jawadahmed91/python-asyncio-worker-pool.git
   cd python-asyncio-worker-pool
   ```
2. Create a Python 3.11+ environment on Linux or macOS. Only the standard library is needed.
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Run `python -m unittest discover -s tests -v` and then `python demo.py`.

## Add to an existing project

1. Copy the entire `async_pool/` folder beside your application's entry script.
2. Save this example as `check_integration.py` beside that folder.

   ```python
   import asyncio
   from async_pool import map_async

   async def normalize(value):
       await asyncio.sleep(0)
       return value.strip()

   print(asyncio.run(map_async(normalize, [" a ", " b "], limit=2)))
   ```

3. Run `python check_integration.py` from your project root. Replace normalize with your async client operation. Inside an existing coroutine use `await map_async(operation, items, limit=2)` directly and size the limit to your connection pool.
4. Copy `tests/test_example.py` to `tests/test_async_pool.py` and run `python -m unittest discover -s tests -p 'test_async_pool.py'`.
