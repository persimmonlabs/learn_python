# Environment Variables and Secrets

## The Problem

```python
# DON'T DO THIS!
API_KEY = "sk-abc123secret456"
DATABASE_URL = "postgresql://user:password@localhost/db"
```

Committing secrets to git = security disaster.

## The Solution: Environment Variables

```python
import os

API_KEY = os.getenv("API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")
```

Values come from the environment, not your code.

## Using python-dotenv

For local development, store secrets in `.env`:

```bash
# .env (NEVER commit this file!)
API_KEY=sk-abc123secret456
DATABASE_URL=postgresql://user:password@localhost/db
DEBUG=true
```

Load them in Python:

```python
from dotenv import load_dotenv
import os

load_dotenv()  # Load .env file

API_KEY = os.getenv("API_KEY")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
```

## Configuration Class Pattern

```python
# config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    api_key: str
    database_url: str
    debug: bool = False
    poll_interval: int = 30

    class Config:
        env_file = ".env"

settings = Settings()
```

Usage:
```python
from config import settings

if settings.debug:
    print("Debug mode enabled")
```

## .env.example

Create this to show what variables are needed:

```bash
# .env.example (commit this!)
API_KEY=your_api_key_here
DATABASE_URL=postgresql://user:pass@localhost/db
DEBUG=false
POLL_INTERVAL=30
```

New developers copy this to `.env` and fill in values.

## .gitignore

Always include:

```
# .gitignore
.env
.env.local
*.env
```

## Key Patterns

1. **Never hardcode secrets**
2. **Use .env for local development**
3. **Provide .env.example for documentation**
4. **Use a Settings class for validation**
5. **Default to safe values (DEBUG=false)**

---

**Next**: Read `concepts/03_logging_like_a_pro.md` →
