# Day 1: MATLAB → Python Translation

**Time: 1-2 hours**

You know MATLAB. Python is similar but different. This module maps your existing knowledge to Python syntax.

## The Philosophy

You're not "learning programming" - you're learning Python's dialect. Think of it like knowing Spanish and learning Portuguese. Same concepts, different words.

## What's the Same

| Concept | MATLAB | Python |
|---------|--------|--------|
| Variables | `x = 5` | `x = 5` |
| Arrays/Lists | `[1, 2, 3]` | `[1, 2, 3]` |
| Functions | `function y = f(x)` | `def f(x):` |
| If statements | `if x > 0` | `if x > 0:` |
| For loops | `for i = 1:10` | `for i in range(10):` |
| Comments | `% comment` | `# comment` |

## What's Different

### 1. Indentation is EVERYTHING

MATLAB uses `end` to close blocks. Python uses **indentation**.

```matlab
% MATLAB
if x > 0
    disp('positive')
else
    disp('not positive')
end
```

```python
# Python
if x > 0:
    print('positive')
else:
    print('not positive')
```

**No `end` keyword.** The indentation tells Python where the block ends.

### 2. Indexing Starts at 0

```matlab
% MATLAB (1-indexed)
arr = [10, 20, 30]
arr(1)  % Returns 10
```

```python
# Python (0-indexed)
arr = [10, 20, 30]
arr[0]  # Returns 10
```

### 3. Lists vs Arrays

MATLAB arrays are for numbers. Python lists can hold **anything**.

```python
# This is totally valid in Python
mixed = [1, "hello", 3.14, True, [1, 2, 3]]
```

### 4. Dictionaries (No MATLAB Equivalent)

This is Python's superpower. Key-value pairs.

```python
player = {
    "name": "Federer",
    "ranking": 3,
    "grand_slams": 20
}

print(player["name"])  # "Federer"
```

This is like a struct in MATLAB, but more flexible.

### 5. Functions Return with `return`

```matlab
% MATLAB
function y = square(x)
    y = x^2;
end
```

```python
# Python
def square(x):
    return x ** 2
```

### 6. Power Operator

```matlab
% MATLAB
x^2  % x squared
```

```python
# Python
x ** 2  # x squared (double asterisk!)
```

### 7. String Formatting (f-strings)

```python
name = "Nadal"
wins = 22

# f-string (the f is important!)
message = f"{name} has {wins} Grand Slams"
print(message)  # "Nadal has 22 Grand Slams"
```

This is like MATLAB's `sprintf`, but cleaner.

### 8. No Semicolon Madness

MATLAB needs `;` to suppress output. Python doesn't care.

```python
x = 5  # No semicolon needed
y = 10  # Still no semicolon
```

## Your Task

Open `matlab_to_python.py` and complete the exercises. Each one translates a MATLAB concept to Python.

Run the tests:
```bash
pytest 00_quick_start/test_quick_start.py -v
```

All tests should pass in about an hour if you're comfortable with MATLAB.

## Quick Reference

| MATLAB | Python |
|--------|--------|
| `%` | `#` (comment) |
| `~=` | `!=` (not equal) |
| `&&` | `and` |
| `\|\|` | `or` |
| `~` | `not` |
| `end` | (use indentation) |
| `length(arr)` | `len(arr)` |
| `size(arr)` | `len(arr)` or `arr.shape` (numpy) |
| `arr(1:3)` | `arr[0:3]` or `arr[:3]` |
| `arr(end)` | `arr[-1]` |
| `disp()` | `print()` |
| `sprintf()` | `f"..."` |
| `struct` | `dict` |
| `cell` | `list` |
| `true/false` | `True/False` (capitalized!) |
| `NaN` | `None` or `float('nan')` |

---

Next: After passing the tests, move to `01_match_stats_cli/` to start building!
