"""
helpers.py — shared utility functions: jittered sleep, retry decorator,
and safe Playwright wait wrapper.
"""

import asyncio
import functools
from src.utils.logger import get_logger

logger = get_logger(__name__)


async def safe_wait(page, ms: int) -> None:
    """
    Waits a fixed number of milliseconds using Playwright's built-in timer.
    Preferred over asyncio.sleep for in-page timing to respect page context.
    """
    await page.wait_for_timeout(ms)


def retry_sync(attempts: int = 3, delay: float = 2.0):
    """Decorator for synchronous functions with retry logic."""
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(1, attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    logger.warning(f"Retry {attempt}/{attempts} for {fn.__name__}: {e}")
                    import time; time.sleep(delay)
            raise last_exc
        return wrapper
    return decorator


async def retry_async(coro_fn, attempts: int = 3, delay: float = 2.0):
    """
    Retries an async callable up to `attempts` times with `delay` seconds between.
    Usage: await retry_async(lambda: page.reload(...), attempts=3)
    """
    last_exc = None
    for attempt in range(1, attempts + 1):
        try:
            return await coro_fn()
        except Exception as e:
            last_exc = e
            logger.warning(f"Async retry {attempt}/{attempts}: {e}")
            await asyncio.sleep(delay)
    raise last_exc
