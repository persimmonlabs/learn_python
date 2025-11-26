# Production Patterns

## Retry Logic

External services fail. Handle it:

```python
import asyncio
from typing import TypeVar, Callable

T = TypeVar('T')

async def retry_with_backoff(
    func: Callable,
    max_retries: int = 3,
    base_delay: float = 1.0
) -> T:
    """Retry a function with exponential backoff."""
    for attempt in range(max_retries):
        try:
            return await func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            delay = base_delay * (2 ** attempt)
            logger.warning(f"Attempt {attempt + 1} failed, retrying in {delay}s")
            await asyncio.sleep(delay)
```

Usage:
```python
result = await retry_with_backoff(fetch_live_scores)
```

## Circuit Breaker

If a service keeps failing, stop hitting it:

```python
class CircuitBreaker:
    def __init__(self, failure_threshold=5, reset_timeout=60):
        self.failures = 0
        self.threshold = failure_threshold
        self.reset_timeout = reset_timeout
        self.last_failure = None
        self.state = "CLOSED"

    async def call(self, func):
        if self.state == "OPEN":
            if time.time() - self.last_failure > self.reset_timeout:
                self.state = "HALF_OPEN"
            else:
                raise Exception("Circuit breaker is open")

        try:
            result = await func()
            self.failures = 0
            self.state = "CLOSED"
            return result
        except Exception:
            self.failures += 1
            self.last_failure = time.time()
            if self.failures >= self.threshold:
                self.state = "OPEN"
            raise
```

## Graceful Degradation

When things fail, fail gracefully:

```python
async def get_live_scores():
    try:
        return await fetch_from_api()
    except APIError:
        logger.warning("API failed, using cached data")
        return get_cached_scores()
    except CacheError:
        logger.error("Cache also failed, returning empty")
        return []
```

## Health Checks

Let monitoring systems check your app:

```python
@app.get("/health")
async def health():
    checks = {
        "api": await check_api(),
        "database": await check_db(),
        "cache": await check_cache()
    }

    all_healthy = all(checks.values())

    return {
        "status": "healthy" if all_healthy else "degraded",
        "checks": checks
    }
```

## Rate Limiting

Don't overwhelm external services:

```python
from asyncio import Semaphore

# Max 10 concurrent requests
semaphore = Semaphore(10)

async def rate_limited_fetch(url):
    async with semaphore:
        return await fetch(url)
```

## Structured Error Responses

```python
from fastapi import HTTPException

class AppError(Exception):
    def __init__(self, code: str, message: str, status: int = 400):
        self.code = code
        self.message = message
        self.status = status

@app.exception_handler(AppError)
async def app_error_handler(request, exc):
    return JSONResponse(
        status_code=exc.status,
        content={
            "error": exc.code,
            "message": exc.message
        }
    )
```

## Summary

Production code needs:
1. **Retry logic** - Don't fail on first error
2. **Circuit breakers** - Stop cascading failures
3. **Graceful degradation** - Work with reduced functionality
4. **Health checks** - Know when things break
5. **Rate limiting** - Be a good API citizen
6. **Structured errors** - Clear, actionable error messages

---

**Now build the Live Tracker project using these patterns!**
