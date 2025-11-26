# Python Cheatsheet for Owen

Quick reference for Python syntax and patterns.

## Variables & Types

```python
# Basic types
name = "Federer"        # str
ranking = 3             # int
win_rate = 0.847        # float
is_active = True        # bool (capitalized!)
nothing = None          # None (like null)

# Type checking
type(name)              # <class 'str'>
isinstance(name, str)   # True
```

## Strings

```python
# f-strings (use these!)
f"Player: {name}, Rank: {ranking}"

# Methods
"NADAL".lower()         # "nadal"
"nadal".upper()         # "NADAL"
"  nadal  ".strip()     # "nadal"
"6-4 6-3".split()       # ["6-4", "6-3"]
" ".join(["6-4", "6-3"]) # "6-4 6-3"

# Slicing
s = "Djokovic"
s[0]                    # "D"
s[-1]                   # "c"
s[0:4]                  # "Djok"
s[:4]                   # "Djok"
s[4:]                   # "ovic"
```

## Lists

```python
players = ["Djokovic", "Nadal", "Federer"]

# Access
players[0]              # "Djokovic"
players[-1]             # "Federer"

# Modify
players.append("Alcaraz")
players.insert(0, "Sinner")
players.remove("Federer")
players.pop()           # Remove and return last

# Useful
len(players)            # Length
"Nadal" in players      # True
players.index("Nadal")  # Find index
sorted(players)         # New sorted list
players.sort()          # Sort in place

# List comprehension
[p.upper() for p in players]
[p for p in players if "a" in p]
```

## Dictionaries

```python
player = {
    "name": "Djokovic",
    "ranking": 1,
    "titles": 24
}

# Access
player["name"]          # "Djokovic"
player.get("country")   # None (safe)
player.get("country", "Unknown")  # Default

# Modify
player["country"] = "SRB"
del player["titles"]

# Iterate
for key in player:
    print(key)

for key, value in player.items():
    print(f"{key}: {value}")

# Useful
player.keys()           # dict_keys
player.values()         # dict_values
"name" in player        # True
```

## Control Flow

```python
# If/elif/else
if ranking == 1:
    print("World #1")
elif ranking <= 10:
    print("Top 10")
else:
    print("Other")

# For loops
for player in players:
    print(player)

for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

for i, player in enumerate(players):
    print(f"{i}: {player}")

# While loops
while count < 10:
    count += 1

# Break and continue
for p in players:
    if p == "Nadal":
        break           # Exit loop
    if p == "Federer":
        continue        # Skip to next
```

## Functions

```python
def greet(name, greeting="Hello"):
    """Docstring: describes the function."""
    return f"{greeting}, {name}!"

# Call
greet("Owen")           # "Hello, Owen!"
greet("Owen", "Hi")     # "Hi, Owen!"

# Multiple returns
def stats(wins, losses):
    total = wins + losses
    rate = wins / total if total > 0 else 0
    return total, rate

total, rate = stats(80, 20)

# Lambda (small anonymous functions)
square = lambda x: x ** 2
players.sort(key=lambda p: p["ranking"])
```

## Classes

```python
class Player:
    def __init__(self, name, ranking):
        self.name = name
        self.ranking = ranking
        self.wins = 0

    def win_rate(self):
        return self.wins / self.total if self.total > 0 else 0

    def __str__(self):
        return f"Player({self.name})"

# Usage
p = Player("Sinner", 1)
print(p.name)
print(p.win_rate())
```

## Error Handling

```python
try:
    result = risky_operation()
except FileNotFoundError:
    print("File not found")
except ValueError as e:
    print(f"Value error: {e}")
except Exception as e:
    print(f"Unknown error: {e}")
finally:
    cleanup()
```

## File I/O

```python
# Read
with open("data.json", "r") as f:
    data = json.load(f)

# Write
with open("output.json", "w") as f:
    json.dump(data, f, indent=2)
```

## Common Imports

```python
import json                     # JSON handling
import os                       # OS operations
from pathlib import Path        # Modern paths
from typing import List, Optional  # Type hints
from datetime import datetime   # Dates/times
from enum import Enum           # Enumerations
```

## MATLAB → Python Quick Reference

| MATLAB | Python |
|--------|--------|
| `%` comment | `#` comment |
| `~=` | `!=` |
| `&&` | `and` |
| `||` | `or` |
| `~` | `not` |
| `end` | (indentation) |
| `arr(1)` | `arr[0]` |
| `arr(end)` | `arr[-1]` |
| `length(arr)` | `len(arr)` |
| `true/false` | `True/False` |
| `disp()` | `print()` |
| `sprintf()` | `f"..."` |
