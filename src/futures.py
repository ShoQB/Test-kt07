import asyncio
from typing import Any


def make_future_with_result(value: Any, delay: float = 0.05) -> "asyncio.Future":
    loop = asyncio.get_running_loop()
    fut = loop.create_future()
    loop.call_later(delay, _set_result_if_pending, fut, value)
    return fut


def make_future_with_exception(exc: BaseException, delay: float = 0.05) -> "asyncio.Future":
    loop = asyncio.get_running_loop()
    fut = loop.create_future()
    loop.call_later(delay, _set_exception_if_pending, fut, exc)
    return fut


def _set_result_if_pending(fut, value):
    if not fut.done():
        fut.set_result(value)


def _set_exception_if_pending(fut, exc):
    if not fut.done():
        fut.set_exception(exc)