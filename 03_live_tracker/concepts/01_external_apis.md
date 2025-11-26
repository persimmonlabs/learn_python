# Working with External Data

## The Real World

In this project, we'll simulate external data sources. In real apps, this would be:
- Live score APIs
- Database queries
- Third-party services

The patterns are the same whether you're reading from a file or calling an API.

## Loading JSON Data (Our "External API")

```python
import json
from pathlib import Path

def load_live_matches():
    """Load current match data from our 'live' source."""
    data_file = Path(__file__).parent / "data" / "live_matches.json"

    with open(data_file, "r") as f:
        return json.load(f)
```

## Simulating Live Updates

We'll use a JSON file that changes over time:

```json
{
    "last_updated": "2024-01-15T14:30:00",
    "matches": [
        {
            "id": 1,
            "player1": "Djokovic",
            "player2": "Alcaraz",
            "score": "6-4 3-2",
            "status": "in_progress",
            "current_server": "player1"
        }
    ]
}
```

## Polling Pattern

Check for updates periodically:

```python
import asyncio
import json

async def poll_live_scores(interval: int = 30):
    """Poll for live score updates."""
    while True:
        matches = load_live_matches()
        for match in matches["matches"]:
            if match["status"] == "in_progress":
                process_update(match)
        await asyncio.sleep(interval)
```

## In a Real App: httpx

When you call real APIs:

```python
import httpx

async def fetch_live_scores():
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.tennis.com/live",
            headers={"Authorization": f"Bearer {API_KEY}"}
        )
        response.raise_for_status()
        return response.json()
```

For this project, we'll use JSON files to avoid API complexity. The patterns transfer directly.

---

**Next**: Read `concepts/02_env_and_secrets.md` →
