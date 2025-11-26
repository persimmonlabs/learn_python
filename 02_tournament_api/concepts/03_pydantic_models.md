# Pydantic Models (Your TypeScript Interfaces!)

## The Problem

Without validation:
```python
@app.post("/players")
def create_player(data: dict):
    # Is "name" there? Is "ranking" an int? Who knows!
    name = data["name"]  # Might crash
    ranking = data["ranking"]  # Might be a string
```

## The Solution: Pydantic

```python
from pydantic import BaseModel

class PlayerCreate(BaseModel):
    name: str
    ranking: int
    country: str = "Unknown"  # Default value

@app.post("/players")
def create_player(player: PlayerCreate):
    # Pydantic already validated everything!
    # player.name is definitely a string
    # player.ranking is definitely an int
    return {"created": player.name}
```

Send invalid data:
```json
{"name": "Djokovic", "ranking": "not a number"}
```

Response:
```json
{
    "detail": [{
        "loc": ["body", "ranking"],
        "msg": "value is not a valid integer",
        "type": "type_error.integer"
    }]
}
```

Automatic validation with helpful errors!

## TypeScript ↔ Pydantic

### TypeScript
```typescript
interface Player {
    name: string;
    ranking: number;
    country?: string;
}
```

### Pydantic
```python
from pydantic import BaseModel
from typing import Optional

class Player(BaseModel):
    name: str
    ranking: int
    country: Optional[str] = None
```

They're almost identical! Your TypeScript knowledge transfers directly.

## Field Types

```python
from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class Player(BaseModel):
    # Required fields
    name: str
    ranking: int

    # Optional with default
    country: str = "Unknown"

    # Optional, can be None
    nickname: Optional[str] = None

    # Numbers with constraints (we'll cover validators later)
    win_rate: float

    # Lists
    titles: List[str] = []

    # Dates
    birth_date: Optional[date] = None

    # Boolean
    is_active: bool = True
```

## Nested Models

```python
class PlayerInfo(BaseModel):
    name: str
    country: str

class Match(BaseModel):
    player1: PlayerInfo
    player2: PlayerInfo
    score: str
    tournament: str
```

JSON:
```json
{
    "player1": {"name": "Djokovic", "country": "SRB"},
    "player2": {"name": "Nadal", "country": "ESP"},
    "score": "6-4 6-3",
    "tournament": "Wimbledon"
}
```

Pydantic validates the nested structure automatically!

## Validation Rules

```python
from pydantic import BaseModel, Field, validator

class Player(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    ranking: int = Field(..., ge=1, le=1000)  # ge=greater or equal
    win_rate: float = Field(default=0.0, ge=0.0, le=100.0)

    # Custom validator
    @validator('name')
    def name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Name cannot be empty')
        return v.strip()
```

## Input vs Output Models

Good practice: separate models for creating vs returning data.

```python
# For creating (input)
class PlayerCreate(BaseModel):
    name: str
    country: str
    ranking: int

# For returning (output)
class PlayerResponse(BaseModel):
    id: int  # Server assigns this
    name: str
    country: str
    ranking: int
    created_at: datetime  # Server sets this

# Usage
@app.post("/players", response_model=PlayerResponse)
def create_player(player: PlayerCreate):
    # Player comes in as PlayerCreate
    # Response is validated as PlayerResponse
    db_player = save_to_db(player)
    return db_player
```

## Converting to/from Dictionaries

```python
# Dictionary → Pydantic
data = {"name": "Djokovic", "ranking": 1}
player = Player(**data)  # Unpacking dictionary

# Pydantic → Dictionary
player_dict = player.dict()
# or
player_dict = player.model_dump()  # Pydantic v2
```

## Common Patterns

### Updating with partial data

```python
class PlayerUpdate(BaseModel):
    name: Optional[str] = None
    ranking: Optional[int] = None
    country: Optional[str] = None

@app.patch("/players/{player_id}")
def update_player(player_id: int, updates: PlayerUpdate):
    # Only provided fields will be non-None
    update_data = updates.dict(exclude_unset=True)
    # {"ranking": 2} if only ranking was sent
```

### Enum for limited choices

```python
from enum import Enum

class Surface(str, Enum):
    HARD = "Hard"
    CLAY = "Clay"
    GRASS = "Grass"

class Match(BaseModel):
    surface: Surface  # Only accepts Hard, Clay, or Grass
```

### Combining with classes

```python
class Player(BaseModel):
    name: str
    wins: int = 0
    losses: int = 0

    @property
    def win_rate(self) -> float:
        total = self.wins + self.losses
        return self.wins / total if total > 0 else 0.0

    def record_win(self):
        self.wins += 1

    class Config:
        # Allow modification after creation
        allow_mutation = True
```

## Why Pydantic is Amazing

1. **Type Safety**: Catches errors before they reach your code
2. **Automatic Parsing**: JSON → Python objects automatically
3. **Validation**: Rules enforced without manual checks
4. **Documentation**: FastAPI uses Pydantic for auto-docs
5. **IDE Support**: Full autocomplete and type checking

---

**Key Takeaway**: Pydantic models are TypeScript interfaces for Python. Same concept, Python syntax.

**Next**: Complete the exercises to practice classes and Pydantic →
