# Async/Await in Python

## The Good News

You already know async from JavaScript! Python's version is almost identical.

### JavaScript
```javascript
async function fetchPlayer(id) {
    const response = await fetch(`/api/players/${id}`);
    return await response.json();
}
```

### Python
```python
async def fetch_player(id: int):
    response = await http_client.get(f"/api/players/{id}")
    return response.json()
```

Same `async`, same `await`, same concept.

## When to Use Async

**Use async for I/O operations:**
- Network requests (API calls, database queries)
- File operations
- Waiting for external services

**Don't use async for:**
- CPU-intensive calculations
- Simple data manipulation
- Code that doesn't wait for anything

## FastAPI and Async

FastAPI supports both sync and async endpoints:

```python
# Sync - fine for simple operations
@app.get("/players/{id}")
def get_player(id: int):
    return {"id": id}

# Async - better for I/O operations
@app.get("/players/{id}")
async def get_player(id: int):
    player = await database.fetch_player(id)
    return player
```

FastAPI handles both correctly. Use async when you're awaiting something.

## The Rule

**If a function uses `await`, it must be `async def`.**

```python
# ❌ Wrong - using await without async
def get_data():
    result = await fetch_something()  # Error!
    return result

# ✅ Correct
async def get_data():
    result = await fetch_something()
    return result
```

## Running Multiple Async Operations

### Sequential (one after another)
```python
async def get_both_players(id1: int, id2: int):
    player1 = await fetch_player(id1)  # Wait...
    player2 = await fetch_player(id2)  # Then wait again...
    return player1, player2
# Total time: time1 + time2
```

### Concurrent (at the same time)
```python
import asyncio

async def get_both_players(id1: int, id2: int):
    player1, player2 = await asyncio.gather(
        fetch_player(id1),
        fetch_player(id2)
    )
    return player1, player2
# Total time: max(time1, time2)
```

## Common Async HTTP Client

```python
import httpx

# Create a client
async with httpx.AsyncClient() as client:
    response = await client.get("https://api.example.com/players")
    data = response.json()
```

## In FastAPI Practice

For your tournament API, you'll mostly use sync functions since you're working with in-memory data. But here's when async helps:

```python
# If you add a database later:
@app.get("/players/{id}")
async def get_player(id: int, db: AsyncSession = Depends(get_db)):
    player = await db.execute(select(Player).where(Player.id == id))
    return player.scalar_one_or_none()

# If you call external APIs:
@app.get("/players/{id}/live-ranking")
async def get_live_ranking(id: int):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://atp-api.com/ranking/{id}")
        return response.json()
```

## Key Differences from JavaScript

| JavaScript | Python |
|------------|--------|
| `async function name()` | `async def name():` |
| `await promise` | `await coroutine` |
| `Promise.all([...])` | `asyncio.gather(...)` |
| Returns Promise | Returns Coroutine |

## For This Project

Start with sync functions. They work fine:

```python
@app.get("/players")
def list_players():
    return players  # In-memory data, no need for async
```

Add async when you have actual I/O to wait for.

---

**Key Takeaway**: Async in Python = async in JavaScript. Use it for I/O operations.

**Next**: Read `concepts/05_testing_apis.md` →
