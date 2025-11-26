# Python for Owen: Tennis Analytics Platform

Welcome to your Python learning journey! You'll build **3 real tennis projects** while picking up Python along the way.

## Why This Approach?

You already know how to code (MATLAB, TypeScript, vibe-coding). You don't need to sit through "what is a variable?" lectures. Instead, you'll **build things** and learn Python-specific patterns as you need them.

## The Projects

| Project | Days | What You'll Build |
|---------|------|-------------------|
| **Match Stats CLI** | 2-5 | Parse match scores, calculate player statistics |
| **Tournament API** | 6-10 | FastAPI backend for managing tournaments |
| **Live Tracker** | 11-14 | Real-time match tracking service |

## Getting Started

### 1. Setup Python Environment

```bash
# Create a virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install pytest fastapi uvicorn pydantic python-dotenv httpx
```

### 2. Run Tests

Every exercise has tests. Your goal: **make them pass**.

```bash
# Run a specific test
pytest 01_match_stats_cli/tests/test_ex01.py -v

# Run all tests in a project
pytest 01_match_stats_cli/ -v

# Run everything
pytest --tb=short
```

### 3. Learning Flow

For each project:
1. Read the project README
2. Go through the **concepts/** folder (short, focused explanations)
3. Complete the **exercises/** (make tests pass!)
4. Build the **project/** (put it all together)

## When You're Stuck

**Don't just Google the answer.** Use the Socratic method:

1. Open `HINT_PROMPT.md`
2. Copy the prompt template
3. Paste it into ChatGPT with YOUR question
4. The AI will **guide you** to the answer, not give it to you

This forces you to think, which is how you actually learn.

## Track Your Progress

Check off completed items in `PROGRESS.md` as you go.

## File Structure

```
learn_python/
├── 00_quick_start/     # Day 1: MATLAB → Python (1-2 hrs)
├── 01_match_stats_cli/ # Days 2-5: Project Alpha
├── 02_tournament_api/  # Days 6-10: Project Beta
├── 03_live_tracker/    # Days 11-14: Project Gamma
├── appendix/           # Reference materials
├── HINT_PROMPT.md      # Your AI tutor prompt
└── PROGRESS.md         # Track completion
```

## The Rules

1. **No copy-pasting solutions** - Type everything yourself
2. **Tests must pass** - Green checkmarks mean you understood it
3. **Use the hint system** - When stuck, use HINT_PROMPT.md first
4. **Ask "why"** - Don't just make it work, understand WHY it works

---

Ready? Start with `00_quick_start/README.md` to translate your MATLAB brain to Python.

Let's build some tennis apps! 🎾
