# String Formatting and Manipulation

## The Big Idea

You'll spend a shocking amount of time working with strings:
- Parsing user input
- Building API prompts
- Formatting output
- Cleaning data

Python makes this easy once you know the patterns.

## f-strings (Use These!)

```python
name = "Federer"
wins = 103

# Old way (don't do this)
message = "Player " + name + " has " + str(wins) + " titles"

# f-string (do this!)
message = f"Player {name} has {wins} titles"
```

**A-ha moment**: f-strings can contain any expression, not just variables:

```python
# Math in f-strings
total = 100
wins = 83
print(f"Win rate: {wins/total * 100}%")  # "Win rate: 83.0%"

# Method calls in f-strings
name = "nadal"
print(f"Player: {name.upper()}")  # "Player: NADAL"

# Formatting numbers
percentage = 0.8347
print(f"Win rate: {percentage:.1%}")  # "Win rate: 83.5%"
```

## Number Formatting in f-strings

```python
value = 1234.5678

f"{value:.2f}"      # "1234.57" (2 decimal places)
f"{value:,.2f}"     # "1,234.57" (with comma separator)
f"{value:10.2f}"    # "   1234.57" (padded to 10 chars)
f"{value:0>10.2f}"  # "0001234.57" (padded with zeros)

# Percentages
rate = 0.8347
f"{rate:.1%}"       # "83.5%"
f"{rate:.0%}"       # "83%"

# Integers
num = 42
f"{num:05d}"        # "00042" (5 digits, zero-padded)
```

## Essential String Methods

### Checking content

```python
score = "6-4 6-3 7-6(5)"

score.startswith("6")        # True
score.endswith(")")          # True
"tiebreak" in score          # False (case-sensitive!)
"7-6" in score               # True
```

### Splitting strings

```python
score = "6-4 6-3 7-6(5)"

# Split on whitespace (default)
sets = score.split()         # ["6-4", "6-3", "7-6(5)"]

# Split on specific character
first_set = "6-4"
games = first_set.split("-") # ["6", "4"]

# Split with limit
"a-b-c-d".split("-", 1)      # ["a", "b-c-d"] (split only once)
```

### Joining strings

```python
sets = ["6-4", "6-3", "7-6(5)"]

# Join with space
score = " ".join(sets)       # "6-4 6-3 7-6(5)"

# Join with comma
csv = ", ".join(sets)        # "6-4, 6-3, 7-6(5)"

# Join with nothing
no_spaces = "".join(sets)    # "6-46-37-6(5)"
```

**A-ha moment**: `split()` and `join()` are inverses. `" ".join(s.split()) == s`

### Cleaning strings

```python
messy = "  Federer  \n"

messy.strip()      # "Federer" (removes whitespace from both ends)
messy.lstrip()     # "Federer  \n" (left only)
messy.rstrip()     # "  Federer" (right only)

# Remove specific characters
"###Nadal###".strip("#")  # "Nadal"
```

### Changing case

```python
name = "Roger Federer"

name.lower()       # "roger federer"
name.upper()       # "ROGER FEDERER"
name.title()       # "Roger Federer"
name.capitalize()  # "Roger federer" (only first letter)
```

### Finding and replacing

```python
text = "Federer beat Nadal. Nadal was disappointed."

text.find("Nadal")           # 13 (index of first occurrence)
text.find("Djokovic")        # -1 (not found)
text.count("Nadal")          # 2
text.replace("Nadal", "Rafa") # "Federer beat Rafa. Rafa was disappointed."
```

## Parsing Tennis Scores

Here's a real example you'll implement:

```python
def parse_set_score(set_score):
    """Parse '6-4' into (6, 4) or '7-6(5)' into (7, 6, 5)"""

    if "(" in set_score:
        # Handle tiebreak: "7-6(5)"
        main_part = set_score.split("(")[0]  # "7-6"
        tiebreak = set_score.split("(")[1].rstrip(")")  # "5"

        games = main_part.split("-")
        return int(games[0]), int(games[1]), int(tiebreak)
    else:
        # Regular set: "6-4"
        games = set_score.split("-")
        return int(games[0]), int(games[1])


# Usage
parse_set_score("6-4")      # (6, 4)
parse_set_score("7-6(5)")   # (7, 6, 5)
```

## Multi-line Strings

```python
# Triple quotes for multi-line
summary = """
Match Summary
=============
Player 1: Djokovic
Player 2: Alcaraz
Score: 6-4 6-3 6-4
"""

# Or use \n explicitly
summary = "Match Summary\n=============\nScore: 6-4"
```

## String Formatting Patterns

### Building reports

```python
def format_player_stats(name, wins, losses):
    total = wins + losses
    rate = wins / total if total > 0 else 0
    return f"{name}: {wins}W-{losses}L ({rate:.1%})"

format_player_stats("Djokovic", 83, 17)
# "Djokovic: 83W-17L (83.0%)"
```

### Padding for alignment

```python
players = [("Djokovic", 24), ("Nadal", 22), ("Federer", 20)]

for name, slams in players:
    print(f"{name:<15} {slams:>3} Grand Slams")
# Djokovic         24 Grand Slams
# Nadal            22 Grand Slams
# Federer          20 Grand Slams
```

`<` = left align, `>` = right align, `^` = center

## Why This Matters

In your tennis projects:
- Parse scores like "6-4 3-6 7-6(5)"
- Format player statistics
- Build readable reports
- Clean messy input data

String manipulation is one of those skills that separates "it works" from "it works well".

---

**Next**: Complete `exercises/ex03_load_matches.py` →
