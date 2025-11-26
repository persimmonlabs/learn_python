"""
Exercise 4: Your First FastAPI Endpoints

Build basic CRUD endpoints for players.
This introduces you to FastAPI's routing and request handling.

Run tests: pytest 02_tournament_api/tests/test_ex04.py -v
Run server: uvicorn ex04_first_endpoint:app --reload
Then visit: http://localhost:8000/docs
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional

# Create the FastAPI app
app = FastAPI(
    title="Tennis API",
    description="API for managing tennis players",
    version="1.0.0"
)

# =============================================================================
# Pydantic Models (like TypeScript interfaces!)
# =============================================================================

class PlayerCreate(BaseModel):
    """Schema for creating a new player (input)."""
    name: str
    country: str
    ranking: int


class PlayerResponse(BaseModel):
    """Schema for player responses (output)."""
    id: int
    name: str
    country: str
    ranking: int
    wins: int = 0
    losses: int = 0


class PlayerUpdate(BaseModel):
    """Schema for updating a player (partial updates allowed)."""
    name: Optional[str] = None
    country: Optional[str] = None
    ranking: Optional[int] = None


# =============================================================================
# In-Memory Database (simple dict for now)
# =============================================================================

# This acts as our "database" - a dict of id -> player data
players_db: dict = {}
next_id: int = 1


# =============================================================================
# Helper Functions
# =============================================================================

def get_player_or_404(player_id: int) -> dict:
    """
    Get a player by ID or raise 404.

    Args:
        player_id: The player ID to find

    Returns:
        The player dict

    Raises:
        HTTPException: 404 if not found
    """
    # YOUR CODE HERE
    # Check if player_id exists in players_db
    # If not, raise HTTPException with status_code=404
    # If yes, return the player
    pass


# =============================================================================
# Endpoints - YOUR CODE HERE!
# =============================================================================

@app.get("/")
def root():
    """Root endpoint - just returns a welcome message."""
    return {"message": "Welcome to the Tennis API!", "docs": "/docs"}


@app.get("/players", response_model=List[PlayerResponse])
def list_players():
    """
    List all players.

    Returns:
        List of all players in the database
    """
    # YOUR CODE HERE
    # Return all players from players_db as a list
    pass


@app.get("/players/{player_id}", response_model=PlayerResponse)
def get_player(player_id: int):
    """
    Get a specific player by ID.

    Args:
        player_id: The player's ID (from URL path)

    Returns:
        The player data

    Raises:
        404 if player not found
    """
    # YOUR CODE HERE
    # Use get_player_or_404 to get the player
    pass


@app.post("/players", response_model=PlayerResponse, status_code=status.HTTP_201_CREATED)
def create_player(player: PlayerCreate):
    """
    Create a new player.

    Args:
        player: Player data from request body

    Returns:
        The created player with assigned ID
    """
    global next_id
    # YOUR CODE HERE
    # 1. Create a new player dict with id=next_id
    # 2. Add wins=0, losses=0
    # 3. Store in players_db[next_id]
    # 4. Increment next_id
    # 5. Return the created player
    pass


@app.put("/players/{player_id}", response_model=PlayerResponse)
def update_player(player_id: int, player: PlayerCreate):
    """
    Update a player (full update - all fields required).

    Args:
        player_id: ID of player to update
        player: New player data

    Returns:
        Updated player data
    """
    # YOUR CODE HERE
    # 1. Get the existing player (404 if not found)
    # 2. Update all fields from the request
    # 3. Return the updated player
    pass


@app.patch("/players/{player_id}", response_model=PlayerResponse)
def partial_update_player(player_id: int, updates: PlayerUpdate):
    """
    Partially update a player (only provided fields).

    Args:
        player_id: ID of player to update
        updates: Fields to update (only non-None values)

    Returns:
        Updated player data
    """
    # YOUR CODE HERE
    # 1. Get existing player
    # 2. Only update fields that are not None in updates
    # 3. Return updated player
    pass


@app.delete("/players/{player_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_player(player_id: int):
    """
    Delete a player.

    Args:
        player_id: ID of player to delete

    Returns:
        Nothing (204 No Content)
    """
    # YOUR CODE HERE
    # 1. Check player exists (404 if not)
    # 2. Delete from players_db
    # 3. Return nothing (FastAPI handles 204)
    pass


# =============================================================================
# Bonus Endpoints
# =============================================================================

@app.get("/players/country/{country}", response_model=List[PlayerResponse])
def get_players_by_country(country: str):
    """
    Get all players from a specific country.

    Args:
        country: 3-letter country code

    Returns:
        List of players from that country
    """
    # YOUR CODE HERE
    pass


@app.get("/players/top/{n}", response_model=List[PlayerResponse])
def get_top_players(n: int):
    """
    Get top N players by ranking.

    Args:
        n: Number of players to return

    Returns:
        Top N players sorted by ranking (ascending)
    """
    # YOUR CODE HERE
    pass


@app.post("/players/{player_id}/win")
def record_win(player_id: int):
    """
    Record a win for a player.

    Args:
        player_id: ID of the player

    Returns:
        Updated player data
    """
    # YOUR CODE HERE
    pass


@app.post("/players/{player_id}/loss")
def record_loss(player_id: int):
    """
    Record a loss for a player.

    Args:
        player_id: ID of the player

    Returns:
        Updated player data
    """
    # YOUR CODE HERE
    pass
