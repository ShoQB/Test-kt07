import asyncio
from typing import Any, Coroutine, Optional
from concurrent.futures import ThreadPoolExecutor


async def async_task(x: int) -> int:
    await asyncio.sleep(0.05)
    return x * 2


def _run_coroutine_in_new_loop(coro):
    return asyncio.run(coro)


async def run_async_in_thread(
    coro: Coroutine[Any, Any, Any],
    executor: Optional[ThreadPoolExecutor] = None,
) -> Any:
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(executor, _run_coroutine_in_new_loop, coro)