# FastAPI Basics

## What is FastAPI?

FastAPI is a modern Python web framework for building APIs. It's:
- Fast (async by default)
- Type-safe (uses Python type hints)
- Self-documenting (generates OpenAPI docs automatically)

If you've used Express.js, this will feel familiar.

## Hello World

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, Tennis!"}
```

Run it:
```bash
uvicorn main:app --reload
```

Open http://localhost:8000 - you'll see the JSON response.
Open http://localhost:8000/docs - automatic API documentation!

## Routes and Methods

```python
# GET - retrieve data
@app.get("/players")
def list_players():
    return [{"name": "Djokovic"}, {"name": "Nadal"}]

# POST - create data
@app.post("/players")
def create_player(name: str):
    return {"created": name}

# PUT - update data
@app.put("/players/{player_id}")
def update_player(player_id: int, name: str):
    return {"updated": player_id, "new_name": name}

# DELETE - remove data
@app.delete("/players/{player_id}")
def delete_player(player_id: int):
    return {"deleted": player_id}
```

## Path Parameters

```python
@app.get("/players/{player_id}")
def get_player(player_id: int):
    # player_id is automatically extracted from the URL
    # and converted to int!
    return {"player_id": player_id}
```

Call: `GET /players/42` → `{"player_id": 42}`

## Query Parameters

```python
@app.get("/players")
def list_players(surface: str = None, limit: int = 10):
    # surface and limit come from ?surface=clay&limit=5
    return {"surface": surface, "limit": limit}
```

Call: `GET /players?surface=clay&limit=5` → `{"surface": "clay", "limit": 5}`

## Request Body (POST/PUT)

```python
from pydantic import BaseModel

class PlayerCreate(BaseModel):
    name: str
    country: str
    ranking: int

@app.post("/players")
def create_player(player: PlayerCreate):
    # player is automatically parsed from JSON body
    return {"created": player.name, "ranking": player.ranking}
```

Call:
```bash
POST /players
Content-Type: application/json

{"name": "Sinner", "country": "ITA", "ranking": 1}
```

## Status Codes

```python
from fastapi import HTTPException, status

@app.get("/players/{player_id}")
def get_player(player_id: int):
    player = find_player(player_id)
    if not player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Player not found"
        )
    return player

@app.post("/players", status_code=status.HTTP_201_CREATED)
def create_player(player: PlayerCreate):
    # Returns 201 Created instead of 200 OK
    return {"created": player.name}
```

## Response Models

```python
class PlayerResponse(BaseModel):
    id: int
    name: str
    ranking: int

@app.get("/players/{player_id}", response_model=PlayerResponse)
def get_player(player_id: int):
    # FastAPI will validate the response matches PlayerResponse
    return {"id": player_id, "name": "Djokovic", "ranking": 1}
```

## Organizing Routes

For bigger apps, split routes into separate files:

```python
# routes/players.py
from fastapi import APIRouter

router = APIRouter(prefix="/players", tags=["Players"])

@router.get("/")
def list_players():
    return []

@router.get("/{player_id}")
def get_player(player_id: int):
    return {"id": player_id}

# main.py
from fastapi import FastAPI
from routes import players

app = FastAPI()
app.include_router(players.router)
```

## Quick Comparison: Express vs FastAPI

### Express.js
```javascript
app.get('/players/:id', (req, res) => {
    const id = parseInt(req.params.id);
    res.json({ id });
});
```

### FastAPI
```python
@app.get("/players/{player_id}")
def get_player(player_id: int):
    return {"id": player_id}
```

Key differences:
- FastAPI uses decorators instead of `app.get(path, callback)`
- Type hints provide automatic validation
- No need to parse params manually

## The Magic of /docs

Visit http://localhost:8000/docs after starting your app.

FastAPI automatically generates:
- Interactive API documentation
- Try-it-out functionality
- Request/response examples
- Schema definitions

This comes free with Pydantic models!

---

**Key Takeaway**: FastAPI is Express.js for Python, but with automatic validation and documentation.

**Next**: Read `concepts/03_pydantic_models.md` to understand data validation →
