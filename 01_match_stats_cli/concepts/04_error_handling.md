# Error Handling

## The Big Idea

Real applications encounter errors constantly:
- Files don't exist
- APIs return garbage
- Users enter invalid data
- Networks timeout

**Good code doesn't crash.** It handles errors gracefully.

## The Basic Pattern

```python
try:
    # Code that might fail
    result = risky_operation()
except SomeError:
    # What to do if it fails
    handle_the_error()
```

## Catching Specific Errors

Different errors need different handling:

```python
try:
    with open("matches.json", "r") as f:
        data = json.load(f)
except FileNotFoundError:
    print("File doesn't exist, creating empty list")
    data = []
except json.JSONDecodeError:
    print("File is corrupted, creating empty list")
    data = []
except PermissionError:
    print("Can't read file - check permissions")
    raise  # Re-raise the error (we can't recover from this)
```

**A-ha moment**: Catch the most specific error you can. `except Exception:` catches everything, which sounds good but hides bugs.

## Common Errors You'll See

| Error | When It Happens |
|-------|-----------------|
| `FileNotFoundError` | File doesn't exist |
| `KeyError` | Dictionary key doesn't exist |
| `IndexError` | List index out of range |
| `ValueError` | Wrong type/format of value |
| `TypeError` | Wrong type for operation |
| `ZeroDivisionError` | Divided by zero |
| `json.JSONDecodeError` | Invalid JSON string |
| `AttributeError` | Object doesn't have that method |

## The Full try/except/else/finally

```python
try:
    # Try to do this
    result = process_data()
except ValueError as e:
    # If there's a ValueError, do this
    print(f"Invalid data: {e}")
    result = None
else:
    # Only runs if NO exception occurred
    print("Success!")
finally:
    # ALWAYS runs, whether or not there was an exception
    cleanup()
```

`finally` is useful for cleanup (closing connections, releasing resources).

## Raising Your Own Errors

Sometimes YOU need to signal that something's wrong:

```python
def parse_score(score):
    if not score:
        raise ValueError("Score cannot be empty")

    sets = score.split()
    if len(sets) < 2:
        raise ValueError(f"Invalid score format: {score}")

    return sets
```

## Practical Patterns

### Safe dictionary access

```python
# BAD - crashes if key missing
winner = match["winner"]

# GOOD - returns None if missing
winner = match.get("winner")

# GOOD - returns default if missing
winner = match.get("winner", "Unknown")

# GOOD - explicit check
if "winner" in match:
    winner = match["winner"]
else:
    winner = "Unknown"
```

### Safe division

```python
# BAD - crashes on zero division
win_rate = wins / total

# GOOD - handle the edge case
win_rate = wins / total if total > 0 else 0.0
```

### Safe list access

```python
# BAD - crashes if list is empty
first = items[0]

# GOOD - check first
first = items[0] if items else None

# GOOD - try/except
try:
    first = items[0]
except IndexError:
    first = None
```

### Chaining for nested access

```python
# BAD - crashes if any part is missing
tiebreak = match["score"]["sets"][1]["tiebreak"]

# GOOD - safe navigation
try:
    tiebreak = match["score"]["sets"][1]["tiebreak"]
except (KeyError, IndexError):
    tiebreak = None
```

## When NOT to Use try/except

Don't use try/except when you can **prevent** the error:

```python
# BAD - using exception for control flow
try:
    value = my_dict[key]
except KeyError:
    value = default

# GOOD - just check first
value = my_dict.get(key, default)
```

```python
# BAD
try:
    result = items[5]
except IndexError:
    result = None

# GOOD
result = items[5] if len(items) > 5 else None
```

## Error Messages Matter

When things fail, helpful messages save hours of debugging:

```python
# BAD
raise ValueError("Invalid input")

# GOOD
raise ValueError(f"Expected score format 'X-Y', got: '{score}'")
```

## Creating Custom Errors (Optional)

For your domain-specific errors:

```python
class InvalidScoreError(ValueError):
    """Raised when a tennis score is invalid."""
    pass

def parse_score(score):
    if not is_valid_score(score):
        raise InvalidScoreError(f"Invalid tennis score: {score}")
```

This makes error handling more readable:

```python
try:
    result = parse_score(user_input)
except InvalidScoreError:
    print("Please enter a valid tennis score (e.g., '6-4 6-3')")
```

## Why This Matters

Without proper error handling:
- Your CLI crashes when a file is missing
- Your API returns 500 errors instead of helpful messages
- One bad record in your data corrupts the whole analysis
- Users have no idea what went wrong

With proper error handling:
- Graceful degradation ("File not found, using defaults")
- Clear feedback ("Invalid score format, expected X-Y")
- Resilient processing (skip bad records, continue with good ones)

---

**Next**: Complete `exercises/ex04_stats_calculator.py` →
