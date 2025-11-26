# Dictionaries and JSON

## The Big Idea

**Dictionaries are Python's most important data structure.**

Every API response? Dictionary.
Every JSON file? Dictionary.
Every time you need to look something up by name? Dictionary.

## Creating Dictionaries

```python
# Empty dictionary
player = {}

# Dictionary with data
player = {
    "name": "Roger Federer",
    "country": "Switzerland",
    "grand_slams": 20,
    "active": False
}
```

## Accessing Values

```python
# Get a value (crashes if key doesn't exist)
name = player["name"]  # "Roger Federer"

# Get a value safely (returns None if missing)
nickname = player.get("nickname")  # None

# Get a value with a default
nickname = player.get("nickname", "Unknown")  # "Unknown"
```

**A-ha moment**: Use `.get()` when the key might not exist. Use `[]` when you're certain it does.

## Modifying Dictionaries

```python
# Add or update a key
player["ranking"] = 3

# Remove a key
del player["active"]

# Check if key exists
if "name" in player:
    print(player["name"])
```

## Iterating Over Dictionaries

```python
# Keys only
for key in player:
    print(key)

# Keys and values (most useful!)
for key, value in player.items():
    print(f"{key}: {value}")

# Just values
for value in player.values():
    print(value)
```

## Nested Dictionaries (This is JSON!)

Real data is nested. Get comfortable with this:

```python
match = {
    "players": {
        "player1": {
            "name": "Djokovic",
            "seed": 1
        },
        "player2": {
            "name": "Alcaraz",
            "seed": 2
        }
    },
    "score": {
        "sets": [
            {"player1": 6, "player2": 4},
            {"player1": 6, "player2": 7, "tiebreak": 5},
            {"player1": 6, "player2": 4}
        ]
    },
    "winner": "Djokovic"
}

# Navigate nested data
winner_name = match["players"][match["winner"]]["name"]
first_set_p1 = match["score"]["sets"][0]["player1"]
```

## Dictionary Comprehensions

Like list comprehensions, but for dicts:

```python
# Create a dictionary from two lists
names = ["Federer", "Nadal", "Djokovic"]
slams = [20, 22, 24]

player_slams = {name: slam for name, slam in zip(names, slams)}
# {"Federer": 20, "Nadal": 22, "Djokovic": 24}

# Filter a dictionary
big_three = {name: slams for name, slams in player_slams.items() if slams >= 20}
```

## JSON is Just Dictionaries

```python
import json

# String to dictionary
json_string = '{"name": "Nadal", "slams": 22}'
player = json.loads(json_string)  # Now it's a dict!

# Dictionary to string
player = {"name": "Nadal", "slams": 22}
json_string = json.dumps(player)  # Now it's a string!

# Pretty print (useful for debugging)
print(json.dumps(player, indent=2))
```

## Common Patterns

### Counting occurrences

```python
wins_by_surface = {}
for match in matches:
    surface = match["surface"]
    if surface not in wins_by_surface:
        wins_by_surface[surface] = 0
    wins_by_surface[surface] += 1

# Cleaner with .get()
wins_by_surface = {}
for match in matches:
    surface = match["surface"]
    wins_by_surface[surface] = wins_by_surface.get(surface, 0) + 1
```

### Grouping data

```python
# Group matches by tournament
matches_by_tournament = {}
for match in matches:
    tournament = match["tournament"]
    if tournament not in matches_by_tournament:
        matches_by_tournament[tournament] = []
    matches_by_tournament[tournament].append(match)
```

### Safe nested access

```python
# This will crash if any key is missing
tiebreak = match["score"]["sets"][1]["tiebreak"]

# Safer approach
tiebreak = match.get("score", {}).get("sets", [{}])[1].get("tiebreak")

# Even better: check first
if "tiebreak" in match.get("score", {}).get("sets", [{}])[1]:
    tiebreak = match["score"]["sets"][1]["tiebreak"]
```

## Why This Matters

When you work with APIs (which you will), every response looks like:

```python
response = {
    "status": "success",
    "data": {
        "matches": [
            {"player1": "...", "player2": "...", "score": "..."},
            {"player1": "...", "player2": "...", "score": "..."}
        ]
    },
    "meta": {
        "total": 100,
        "page": 1
    }
}
```

If you can navigate nested dictionaries confidently, you can work with any API.

---

**Next**: Complete `exercises/ex01_parse_score.py` and `exercises/ex02_match_dict.py`
