"""
Tournament API - Main Application

Run with: uvicorn main:app --reload
Docs at: http://localhost:8000/docs

Owen: This is the entry point. Wire up the routes from the routes/ folder!
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers (you'll create these)
# from routes import players, tournaments, matches

app = FastAPI(
    title="Tennis Tournament API",
    description="API for managing tennis tournaments, players, and matches",
    version="1.0.0"
)

# Enable CORS (so frontend can call this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    """Root endpoint with API info."""
    return {
        "message": "Welcome to the Tennis Tournament API!",
        "docs": "/docs",
        "endpoints": {
            "players": "/players",
            "tournaments": "/tournaments",
            "matches": "/matches"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


# TODO: Include routers
# app.include_router(players.router)
# app.include_router(tournaments.router)
# app.include_router(matches.router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
