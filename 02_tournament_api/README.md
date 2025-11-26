# Project Beta: Tournament API

**Days 6-10 | ~16 hours**

Build a FastAPI backend for managing tennis tournaments.

## What You'll Build

A REST API that can:
- Register players with rankings and stats
- Create and manage tournaments
- Record match results
- Calculate live standings
- Query player statistics

## Why This Project?

This is where everything **clicks**:
- **Classes** - Finally understand why they exist (spoiler: they're dictionaries that can DO things)
- **Pydantic** - Your TypeScript interface knowledge pays off BIG here
- **FastAPI** - Modern Python web framework (same async you know from JS)
- **APIs** - Build what you've been consuming

## Learning Path

### Day 6: THE Classes Moment
1. Read `concepts/01_classes_finally.md` (THIS IS THE KEY!)
2. Complete `exercises/ex01_player_class.py`
3. Complete `exercises/ex02_match_class.py`
4. Complete `exercises/ex03_tournament_class.py`

### Day 7: FastAPI + Pydantic
1. Read `concepts/02_fastapi_basics.md`
2. Read `concepts/03_pydantic_models.md`
3. Complete `exercises/ex04_first_endpoint.py`
4. Complete `exercises/ex05_pydantic_validation.py`

### Day 8-9: Build the API
1. Read `concepts/04_async_intro.md`
2. Build `project/models/`
3. Build `project/routes/`
4. Wire up `project/main.py`

### Day 10: Testing + Polish
1. Read `concepts/05_testing_apis.md`
2. Write tests for your API
3. Add error handling
4. Make all tests pass!

## Running the API

```bash
# Install dependencies
pip install fastapi uvicorn pydantic

# Run the server
cd project
uvicorn main:app --reload

# Open in browser
# http://localhost:8000/docs  (automatic API docs!)
```

## Running Tests

```bash
pytest 02_tournament_api/ -v
```

## API Endpoints (What You'll Build)

```
Players:
  GET    /players              List all players
  GET    /players/{id}         Get player by ID
  POST   /players              Create new player
  PUT    /players/{id}         Update player
  DELETE /players/{id}         Delete player

Tournaments:
  GET    /tournaments          List tournaments
  GET    /tournaments/{id}     Get tournament details
  POST   /tournaments          Create tournament
  POST   /tournaments/{id}/players  Add player to tournament

Matches:
  GET    /matches              List matches
  POST   /matches              Record match result
  GET    /matches/h2h          Head-to-head query
```

## A-ha Moments You'll Have

1. **"A class is a dictionary that can DO things!"** - The moment it clicks
2. **"Pydantic IS TypeScript interfaces!"** - Same validation, Python syntax
3. **"async/await is identical to JavaScript!"** - You already know this
4. **"FastAPI generates docs automatically!"** - Visit /docs
5. **"This is why apps have /models and /routes!"** - Clean architecture

## Key Insight: Classes vs Dictionaries

**Dictionary** (from Project Alpha):
```python
player = {
    "name": "Djokovic",
    "ranking": 1,
    "wins": 95
}
# To get win rate, you need an external function
win_rate = calculate_win_rate(player)
```

**Class** (this project):
```python
player = Player(name="Djokovic", ranking=1, wins=95, losses=15)
# The object knows how to calculate its own win rate!
print(player.win_rate)  # 86.4%
player.record_win()  # Updates internally
```

The class **encapsulates** data AND behavior. That's it. That's the whole idea.

---

Start with `concepts/01_classes_finally.md` - this is the moment everything connects! →
