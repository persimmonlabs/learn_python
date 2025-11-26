# Project Gamma: Live Match Tracker

**Days 11-14 | ~12 hours**

Build a service that tracks live tennis matches and sends notifications.

## What You'll Build

A production-ready service that can:
- Poll simulated "live" match data from JSON files
- Track favorite players across tournaments
- Send alerts for upsets, tiebreaks, match points
- Aggregate statistics in real-time
- Handle errors gracefully with proper logging

## Why This Project?

This is **production patterns** - the stuff that separates hobbyist code from professional code:
- **Environment variables** - Never hardcode secrets again
- **Logging** - `print()` is for amateurs
- **Background tasks** - Keep your API responsive
- **Error handling** - Retry logic, graceful failures
- **Configuration** - Settings that work locally and in production

## Learning Path

### Day 11: Configuration + External Data
1. Read `concepts/01_external_apis.md`
2. Read `concepts/02_env_and_secrets.md`
3. Complete exercises on loading external data

### Day 12: Logging + Background Tasks
1. Read `concepts/03_logging_like_a_pro.md`
2. Read `concepts/04_background_tasks.md`
3. Complete exercises

### Day 13: Build the Tracker
1. Read `concepts/05_production_patterns.md`
2. Build `project/services/`
3. Wire up everything

### Day 14: Polish
1. Add comprehensive error handling
2. Add retry logic
3. Make all tests pass!

## Project Structure

```
03_live_tracker/
├── project/
│   ├── main.py           # FastAPI app with background tasks
│   ├── config.py         # Configuration from environment
│   ├── services/
│   │   ├── live_scores.py      # Fetch "live" score data
│   │   ├── notifications.py    # Send alerts
│   │   └── stats_aggregator.py # Real-time stats
│   ├── data/
│   │   └── live_matches.json   # Simulated live data
│   └── .env.example
└── tests/
```

## A-ha Moments You'll Have

1. **"Environment variables protect my secrets!"** - Why .env files matter
2. **"Logging is print() for production!"** - Levels, formatting, debugging
3. **"Background tasks don't block!"** - Async patterns
4. **"Retry logic saves the day!"** - When external services fail

---

Start with `concepts/01_external_apis.md` →
