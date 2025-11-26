# Logging Like a Pro

## print() is for Amateurs

```python
# Amateur hour
print("Starting process...")
print(f"Processing match {match_id}")
print("Something went wrong!")
```

Problems:
- No timestamps
- No severity levels
- No way to filter
- Disappears when app restarts

## Logging Module

```python
import logging

# Configure once at startup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Use throughout your code
logger.debug("Detailed debugging info")
logger.info("Normal operation")
logger.warning("Something unexpected")
logger.error("Something failed")
logger.critical("System is down!")
```

Output:
```
2024-01-15 14:30:00 - __main__ - INFO - Normal operation
2024-01-15 14:30:01 - __main__ - ERROR - Something failed
```

## Log Levels

| Level | When to Use |
|-------|-------------|
| DEBUG | Detailed info for debugging |
| INFO | Normal operations |
| WARNING | Something unexpected but handled |
| ERROR | Something failed |
| CRITICAL | System cannot continue |

## Structured Logging

Include context in your logs:

```python
logger.info(
    "Match update processed",
    extra={
        "match_id": match.id,
        "player1": match.player1,
        "score": match.score
    }
)
```

## Different Handlers

```python
import logging
from logging.handlers import RotatingFileHandler

# Console handler
console = logging.StreamHandler()
console.setLevel(logging.INFO)

# File handler (rotates when file gets big)
file_handler = RotatingFileHandler(
    "app.log",
    maxBytes=10_000_000,  # 10MB
    backupCount=5
)
file_handler.setLevel(logging.DEBUG)

# Add both
logger.addHandler(console)
logger.addHandler(file_handler)
```

## In FastAPI

```python
import logging
from fastapi import FastAPI, Request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Request: {request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Response: {response.status_code}")
    return response
```

## When to Log What

```python
# INFO: Normal operations
logger.info(f"Processing match {match_id}")
logger.info(f"User {user_id} logged in")

# WARNING: Handled but unexpected
logger.warning(f"Rate limit approaching for API")
logger.warning(f"Match {match_id} not found, skipping")

# ERROR: Something failed
logger.error(f"Failed to fetch scores: {error}")
logger.error(f"Database connection lost", exc_info=True)

# DEBUG: Development details
logger.debug(f"Raw API response: {response}")
logger.debug(f"Cache hit for key {key}")
```

## Include Exception Info

```python
try:
    process_match(match_id)
except Exception as e:
    logger.error(f"Failed to process match {match_id}", exc_info=True)
    # exc_info=True includes the full stack trace
```

---

**Key Takeaway**: Use logging, not print(). It's the difference between "it doesn't work" and knowing exactly why.

**Next**: Read `concepts/04_background_tasks.md` →
