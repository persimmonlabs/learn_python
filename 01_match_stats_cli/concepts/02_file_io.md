# File I/O (Reading and Writing Files)

## The Big Idea

Every real application reads or writes files. Config files, data files, logs. You need to do this **correctly** or you'll create bugs that are hard to track down.

## The Wrong Way (Don't Do This)

```python
# BAD - file might stay open if something crashes
f = open("matches.json", "r")
data = f.read()
f.close()  # This might never run if an error occurs above!
```

## The Right Way: Context Managers

```python
# GOOD - file automatically closes, even if there's an error
with open("matches.json", "r") as f:
    data = f.read()
# File is closed here, no matter what
```

**A-ha moment**: The `with` statement is why experienced Python devs don't worry about file handles. Python cleans up automatically.

## File Modes

| Mode | Meaning | Notes |
|------|---------|-------|
| `"r"` | Read | File must exist |
| `"w"` | Write | Creates file, **overwrites** if exists |
| `"a"` | Append | Creates file, adds to end if exists |
| `"r+"` | Read and Write | File must exist |
| `"rb"` | Read Binary | For images, videos, etc. |
| `"wb"` | Write Binary | For images, videos, etc. |

## Reading Text Files

```python
# Read entire file as one string
with open("data.txt", "r") as f:
    content = f.read()

# Read all lines into a list
with open("data.txt", "r") as f:
    lines = f.readlines()  # ["line1\n", "line2\n", ...]

# Read line by line (memory efficient for big files)
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())  # .strip() removes \n
```

## Writing Text Files

```python
# Write a string
with open("output.txt", "w") as f:
    f.write("Hello, tennis!\n")
    f.write("Another line\n")

# Write multiple lines at once
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("output.txt", "w") as f:
    f.writelines(lines)
```

## JSON Files (Your Most Common Case)

```python
import json

# Read JSON file into dictionary
with open("matches.json", "r") as f:
    matches = json.load(f)  # Note: load() not loads()

# Write dictionary to JSON file
with open("output.json", "w") as f:
    json.dump(matches, f, indent=2)  # indent makes it readable
```

**A-ha moment**: `json.load()` is for files, `json.loads()` is for strings. The 's' stands for 'string'.

## File Paths Done Right

Never hardcode paths with slashes. Different operating systems use different separators.

```python
import os

# BAD - only works on Unix
path = "data/matches/2024/wimbledon.json"

# GOOD - works everywhere
path = os.path.join("data", "matches", "2024", "wimbledon.json")

# Even better - modern Python
from pathlib import Path
path = Path("data") / "matches" / "2024" / "wimbledon.json"
```

## Checking If Files Exist

```python
import os

# Check if file exists
if os.path.exists("matches.json"):
    print("File found!")

# Check if it's a file (not a directory)
if os.path.isfile("matches.json"):
    print("It's a file!")

# Check if directory exists
if os.path.isdir("data"):
    print("Directory found!")
```

## Common Patterns

### Read JSON, process, write JSON

```python
import json

# Load
with open("matches.json", "r") as f:
    matches = json.load(f)

# Process
for match in matches:
    match["processed"] = True

# Save
with open("matches_processed.json", "w") as f:
    json.dump(matches, f, indent=2)
```

### Create directory if it doesn't exist

```python
import os

output_dir = "results"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Or one-liner
os.makedirs("results", exist_ok=True)
```

### Get all JSON files in a directory

```python
import os
import glob

# Using os
json_files = [f for f in os.listdir("data") if f.endswith(".json")]

# Using glob (simpler)
json_files = glob.glob("data/*.json")
```

## Error Handling with Files

```python
import json

try:
    with open("matches.json", "r") as f:
        matches = json.load(f)
except FileNotFoundError:
    print("File not found! Using empty list.")
    matches = []
except json.JSONDecodeError:
    print("Invalid JSON! Using empty list.")
    matches = []
```

## Why This Matters

In the real world:
- You'll read config from JSON files
- You'll write logs
- You'll cache API responses to files
- You'll read CSV data for analysis

If you don't use `with`, you'll eventually have a file that stays locked, and you'll spend hours debugging why your app can't write to it.

---

**Next**: Read `concepts/03_string_formatting.md` →
