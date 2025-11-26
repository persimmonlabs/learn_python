"""
Player Routes

Owen: Implement these CRUD endpoints using FastAPI!
"""

from fastapi import APIRouter, HTTPException, status
from typing import List

from models.player import (
    PlayerCreate,
    PlayerUpdate,
    PlayerResponse,
    player_db
)

router = APIRouter(
    prefix="/players",
    tags=["Players"]
)


@router.get("/", response_model=List[PlayerResponse])
def list_players():
    """List all players."""
    # TODO: Return all players from player_db
    pass


@router.get("/{player_id}", response_model=PlayerResponse)
def get_player(player_id: int):
    """Get a specific player by ID."""
    # TODO: Get player or raise 404
    pass


@router.post("/", response_model=PlayerResponse, status_code=status.HTTP_201_CREATED)
def create_player(player: PlayerCreate):
    """Create a new player."""
    # TODO: Create and return player
    pass


@router.put("/{player_id}", response_model=PlayerResponse)
def update_player(player_id: int, player: PlayerCreate):
    """Full update of a player."""
    # TODO: Update player or raise 404
    pass


@router.patch("/{player_id}", response_model=PlayerResponse)
def partial_update_player(player_id: int, updates: PlayerUpdate):
    """Partial update of a player."""
    # TODO: Update only provided fields
    pass


@router.delete("/{player_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_player(player_id: int):
    """Delete a player."""
    # TODO: Delete or raise 404
    pass


@router.post("/{player_id}/win", response_model=PlayerResponse)
def record_win(player_id: int):
    """Record a win for a player."""
    # TODO: Increment wins
    pass


@router.post("/{player_id}/loss", response_model=PlayerResponse)
def record_loss(player_id: int):
    """Record a loss for a player."""
    # TODO: Increment losses
    pass
