# Background Tasks

## The Problem

If your API endpoint does slow work:

```python
@app.post("/process")
async def process_data():
    await slow_operation()  # Takes 30 seconds
    return {"status": "done"}
```

The user waits 30 seconds. Bad UX.

## Solution: Background Tasks

```python
from fastapi import BackgroundTasks

async def slow_operation(data):
    # This runs after response is sent
    await asyncio.sleep(30)
    process(data)

@app.post("/process")
async def process_data(background_tasks: BackgroundTasks):
    background_tasks.add_task(slow_operation, data)
    return {"status": "processing"}  # Returns immediately!
```

## For Our Live Tracker

```python
from fastapi import FastAPI
import asyncio

app = FastAPI()

# Background task: poll for updates
async def poll_live_scores():
    while True:
        matches = await fetch_live_matches()
        for match in matches:
            if is_interesting(match):
                await send_notification(match)
        await asyncio.sleep(30)  # Check every 30 seconds

@app.on_event("startup")
async def start_polling():
    asyncio.create_task(poll_live_scores())
```

## Startup and Shutdown

```python
@app.on_event("startup")
async def startup():
    logger.info("Starting live tracker...")
    # Start background tasks
    # Connect to database
    # Initialize caches

@app.on_event("shutdown")
async def shutdown():
    logger.info("Shutting down...")
    # Clean up resources
    # Close connections
```

## Key Patterns

1. **Don't block the response** - Start work, return immediately
2. **Use asyncio.create_task** - For long-running background work
3. **Handle errors** - Background tasks fail silently otherwise
4. **Clean shutdown** - Stop gracefully when app stops

---

**Next**: Read `concepts/05_production_patterns.md` →
