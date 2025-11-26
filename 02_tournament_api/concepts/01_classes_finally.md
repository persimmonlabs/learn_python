# Classes Finally Click

## The Problem with Dictionaries

In Project Alpha, you did a lot of this:

```python
player = {
    "name": "Djokovic",
    "ranking": 1,
    "wins": 95,
    "losses": 15
}

# Calculate win rate
def get_win_rate(player_dict):
    total = player_dict["wins"] + player_dict["losses"]
    return player_dict["wins"] / total if total > 0 else 0

# Use it
rate = get_win_rate(player)
```

This works. But notice:
- The data (`player`) and the behavior (`get_win_rate`) are **separate**
- You pass dictionaries to functions
- The function has to know the dictionary's structure
- If you change the dictionary, you break the function

## The Big Idea: Bundle Data + Behavior

A class is just a way to keep data and its related functions **together**.

```python
class Player:
    def __init__(self, name, ranking, wins=0, losses=0):
        self.name = name
        self.ranking = ranking
        self.wins = wins
        self.losses = losses

    def win_rate(self):
        total = self.wins + self.losses
        return self.wins / total if total > 0 else 0

    def record_win(self):
        self.wins += 1

    def record_loss(self):
        self.losses += 1
```

Now:
```python
player = Player("Djokovic", 1, wins=95, losses=15)
print(player.win_rate())    # 0.864 - the player knows its own win rate!
player.record_win()          # 96 wins now
print(player.wins)           # 96
```

## The Mental Model

Think of a class as a **blueprint** for creating objects.

```
Class = Blueprint
Object = Instance created from that blueprint

Player class = "A player has a name, ranking, wins, losses, and can calculate win rate"
player1 = Specific player: Djokovic, rank 1, 95-15
player2 = Specific player: Nadal, rank 5, 90-20
```

## Breaking Down the Syntax

```python
class Player:                              # Define the blueprint
    def __init__(self, name, ranking):     # Constructor - runs when creating
        self.name = name                   # Store data on the instance
        self.ranking = ranking             # self = "this instance"

    def describe(self):                    # Method - function on the class
        return f"{self.name} is ranked #{self.ranking}"
```

Key points:
- `class Player:` - Defines a new type
- `__init__` - Special method that runs when you create an instance
- `self` - Reference to the current instance (like `this` in JS/TS)
- Methods always take `self` as first parameter (Python passes it automatically)

## Creating and Using Objects

```python
# Create instances
djokovic = Player("Djokovic", 1)
nadal = Player("Nadal", 5)

# Access attributes
print(djokovic.name)      # "Djokovic"
print(nadal.ranking)      # 5

# Call methods
print(djokovic.describe())  # "Djokovic is ranked #1"
```

## Why This is Better

### 1. Data and behavior stay together

```python
# Dictionary approach - scattered
def calculate_win_rate(player): ...
def record_win(player): ...
def record_loss(player): ...
def get_stats_summary(player): ...

# Class approach - organized
class Player:
    def win_rate(self): ...
    def record_win(self): ...
    def record_loss(self): ...
    def stats_summary(self): ...
```

### 2. Objects know how to handle themselves

```python
# Dictionary - you manage everything
player["wins"] = player.get("wins", 0) + 1

# Class - object manages itself
player.record_win()  # Handles the logic internally
```

### 3. IDE autocomplete works!

Type `player.` and your IDE shows you all available methods. With dictionaries, you're on your own.

### 4. Validation can happen automatically

```python
class Player:
    def __init__(self, name, ranking):
        if ranking < 1:
            raise ValueError("Ranking must be positive")
        self.name = name
        self.ranking = ranking
```

## Real Example: Match Class

```python
class Match:
    def __init__(self, player1, player2, tournament, surface):
        self.player1 = player1  # Can be Player objects!
        self.player2 = player2
        self.tournament = tournament
        self.surface = surface
        self.score = None
        self.winner = None

    def record_result(self, score):
        """Record the match result and determine winner."""
        self.score = score
        # Parse score to determine winner
        sets = self._count_sets()
        if sets[0] > sets[1]:
            self.winner = self.player1
        else:
            self.winner = self.player2

    def _count_sets(self):
        """Private method - parse score and count sets."""
        p1_sets = 0
        p2_sets = 0
        for set_score in self.score.split():
            games = set_score.split("-")[0:2]
            if int(games[0]) > int(games[1].rstrip("()")):
                p1_sets += 1
            else:
                p2_sets += 1
        return p1_sets, p2_sets

    def summary(self):
        if self.winner:
            return f"{self.winner.name} def. opponent {self.score}"
        return f"{self.player1.name} vs {self.player2.name} (pending)"
```

Usage:
```python
djokovic = Player("Djokovic", 1)
nadal = Player("Nadal", 5)

match = Match(djokovic, nadal, "Wimbledon", "Grass")
match.record_result("6-4 6-3 7-6(5)")

print(match.summary())  # "Djokovic def. opponent 6-4 6-3 7-6(5)"
print(match.winner.name)  # "Djokovic"
```

## The `self` Confusion (Cleared Up)

`self` is just Python's way of saying "this instance".

```python
class Counter:
    def __init__(self):
        self.count = 0  # "this instance's count"

    def increment(self):
        self.count += 1  # "add 1 to this instance's count"

# When you call:
c = Counter()
c.increment()

# Python translates to:
Counter.increment(c)  # self = c
```

You never write `self` when calling - Python adds it automatically.

## Common Patterns

### Default values

```python
class Player:
    def __init__(self, name, ranking, wins=0, losses=0):
        self.name = name
        self.ranking = ranking
        self.wins = wins
        self.losses = losses
```

### Computed properties (without parentheses)

```python
class Player:
    @property
    def win_rate(self):
        total = self.wins + self.losses
        return self.wins / total if total > 0 else 0

# Usage
player.win_rate  # No parentheses! Looks like an attribute
```

### String representation

```python
class Player:
    def __str__(self):
        return f"Player({self.name}, #{self.ranking})"

# Now print() works nicely
print(player)  # "Player(Djokovic, #1)"
```

## The TypeScript Connection

If you know TypeScript interfaces, Pydantic (next concept) will feel familiar:

```typescript
// TypeScript
interface Player {
  name: string;
  ranking: number;
  wins?: number;
}
```

```python
# Python with Pydantic (upcoming!)
class Player(BaseModel):
    name: str
    ranking: int
    wins: int = 0
```

Almost identical! That's next.

---

**Now it should click**: A class bundles data and behavior together. Objects are instances of classes that know how to manage themselves.

**Next**: Complete `exercises/ex01_player_class.py` to practice →
