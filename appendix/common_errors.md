# Common Python Errors and How to Fix Them

## IndentationError

```
IndentationError: expected an indented block
```

**Cause**: Python expects indentation after `:` (if, for, def, class)

```python
# Wrong
if True:
print("hello")

# Right
if True:
    print("hello")
```

## KeyError

```
KeyError: 'name'
```

**Cause**: Dictionary key doesn't exist

```python
# Wrong
player["name"]  # If "name" isn't a key

# Right
player.get("name")  # Returns None if missing
player.get("name", "Unknown")  # Returns default
```

## IndexError

```
IndexError: list index out of range
```

**Cause**: List index doesn't exist

```python
# Wrong
items = [1, 2, 3]
items[5]

# Right
if len(items) > 5:
    items[5]
# Or
items[5] if len(items) > 5 else None
```

## TypeError

```
TypeError: can only concatenate str (not "int") to str
```

**Cause**: Mixing types

```python
# Wrong
"Rank: " + 5

# Right
"Rank: " + str(5)
f"Rank: {5}"  # f-strings convert automatically
```

## AttributeError

```
AttributeError: 'NoneType' object has no attribute 'name'
```

**Cause**: Calling method on None

```python
# Wrong
player = find_player("Unknown")  # Returns None
print(player.name)  # Crash!

# Right
player = find_player("Unknown")
if player:
    print(player.name)
```

## NameError

```
NameError: name 'player' is not defined
```

**Cause**: Variable doesn't exist in scope

```python
# Wrong
def show():
    print(player)  # player not defined here

# Right
def show(player):
    print(player)
```

## ImportError / ModuleNotFoundError

```
ModuleNotFoundError: No module named 'fastapi'
```

**Cause**: Package not installed

```bash
pip install fastapi
```

## SyntaxError

```
SyntaxError: invalid syntax
```

**Cause**: Usually missing colon, parenthesis, or quote

```python
# Wrong
if True
    print("hi")

# Right
if True:
    print("hi")
```

## ZeroDivisionError

```
ZeroDivisionError: division by zero
```

**Cause**: Dividing by zero

```python
# Wrong
win_rate = wins / total  # total might be 0

# Right
win_rate = wins / total if total > 0 else 0.0
```

## JSONDecodeError

```
json.decoder.JSONDecodeError: Expecting value
```

**Cause**: Invalid JSON string

```python
# Wrong
json.loads("not valid json")

# Right
try:
    data = json.loads(text)
except json.JSONDecodeError:
    data = {}
```

## FileNotFoundError

```
FileNotFoundError: [Errno 2] No such file or directory
```

**Cause**: File doesn't exist

```python
# Wrong
with open("missing.json") as f:
    data = json.load(f)

# Right
try:
    with open("missing.json") as f:
        data = json.load(f)
except FileNotFoundError:
    data = []
```

## How to Debug

1. **Read the error message** - It tells you what and where
2. **Check the line number** - Error points to the problem
3. **Print variables** - `print(f"variable = {variable}")`
4. **Check types** - `print(type(variable))`
5. **Google the error** - Someone else had the same problem
