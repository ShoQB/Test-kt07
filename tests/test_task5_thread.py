import pytest
from src.thread_runner import async_task, run_async_in_thread


@pytest.mark.asyncio
async def test_run_async_in_thread(event_loop):
    result = await run_async_in_thread(async_task(21))
    assert result == 42