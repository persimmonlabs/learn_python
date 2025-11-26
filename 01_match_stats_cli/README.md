# Project Alpha: Match Stats CLI

**Days 2-5 | ~12 hours**

Build a command-line tool that parses tennis match data and calculates player statistics.

## What You'll Build

A CLI that can:
- Load match history from JSON files
- Parse complex tennis scores (including tiebreaks)
- Calculate win percentages, head-to-head records, set statistics
- Generate player reports

## Why This Project?

This project nails the fundamentals you'll use in **every** Python project:
- **Dictionaries** - JSON is dictionaries. API responses are dictionaries. This is THE data structure.
- **File I/O** - Every app reads/writes files. Learn the proper way with context managers.
- **String parsing** - User input, API responses, data cleaning - strings are everywhere.
- **Error handling** - Real apps don't crash. They handle problems gracefully.

## Learning Path

### Day 2: Dictionaries & JSON
1. Read `concepts/01_dicts_and_json.md`
2. Complete `exercises/ex01_parse_score.py`
3. Complete `exercises/ex02_match_dict.py`

### Day 3: Files & Strings
1. Read `concepts/02_file_io.md`
2. Read `concepts/03_string_formatting.md`
3. Complete `exercises/ex03_load_matches.py`

### Day 4: Error Handling + Build
1. Read `concepts/04_error_handling.md`
2. Complete `exercises/ex04_stats_calculator.py`
3. Start building `project/`

### Day 5: Complete Project
1. Finish `project/match_parser.py`
2. Finish `project/stats_engine.py`
3. Wire up `project/main.py`
4. All tests pass!

## Running Tests

```bash
# Test individual exercises
pytest 01_match_stats_cli/tests/test_ex01.py -v

# Test the whole project
pytest 01_match_stats_cli/ -v
```

## Sample Data

Your tool will process matches like:

```json
{
    "player1": "Novak Djokovic",
    "player2": "Carlos Alcaraz",
    "score": "6-4 6-7(5) 6-4 6-3",
    "tournament": "Wimbledon",
    "round": "Final",
    "surface": "Grass",
    "date": "2024-07-14"
}
```

## Expected Output

When done, your CLI should work like:

```bash
python main.py stats "Djokovic"
# Output: Djokovic: 48 wins, 12 losses (80.0% win rate)

python main.py h2h "Djokovic" "Alcaraz"
# Output: Djokovic vs Alcaraz: 4-3

python main.py surface "Nadal" "Clay"
# Output: Nadal on Clay: 92.3% win rate
```

## A-ha Moments You'll Have

1. "Dictionaries ARE JSON!" - Same curly braces, same key-value pairs
2. "f-strings are so much better than concatenation"
3. "`.get()` prevents KeyError crashes"
4. "Context managers (`with`) are why files don't stay locked"
5. "List comprehensions turn 5 lines into 1"

---

Start with `concepts/01_dicts_and_json.md` →
