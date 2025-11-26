"""
Player Models

Owen: Define Pydantic models for Player CRUD operations.
These are your TypeScript interfaces in Python form!
"""

from pydantic import BaseModel, Field
from typing import Optional


class PlayerBase(BaseModel):
    """Base player fields shared by create/update."""
    name: str = Field(..., min_length=1, max_length=100)
    country: str = Field(..., min_length=3, max_length=3)
    ranking: int = Field(..., ge=1, le=2000)


class PlayerCreate(PlayerBase):
    """Request model for creating a player."""
    pass


class PlayerUpdate(BaseModel):
    """Request model for partial updates."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    country: Optional[str] = Field(None, min_length=3, max_length=3)
    ranking: Optional[int] = Field(None, ge=1, le=2000)


class PlayerResponse(PlayerBase):
    """Response model for a player."""
    id: int
    wins: int = 0
    losses: int = 0

    @property
    def win_rate(self) -> float:
        total = self.wins + self.losses
        return (self.wins / total * 100) if total > 0 else 0.0

    class Config:
        orm_mode = True


class PlayerDB:
    """
    In-memory player "database".

    Owen: This simulates a database. In a real app, you'd use SQLAlchemy/PostgreSQL.
    """

    def __init__(self):
        self._players: dict[int, dict] = {}
        self._next_id: int = 1

    def create(self, player: PlayerCreate) -> dict:
        """Create a new player."""
        # TODO: Implement
        pass

    def get(self, player_id: int) -> Optional[dict]:
        """Get player by ID."""
        # TODO: Implement
        pass

    def get_all(self) -> list[dict]:
        """Get all players."""
        # TODO: Implement
        pass

    def update(self, player_id: int, updates: PlayerUpdate) -> Optional[dict]:
        """Update a player."""
        # TODO: Implement
        pass

    def delete(self, player_id: int) -> bool:
        """Delete a player."""
        # TODO: Implement
        pass

    def record_win(self, player_id: int) -> Optional[dict]:
        """Record a win for a player."""
        # TODO: Implement
        pass

    def record_loss(self, player_id: int) -> Optional[dict]:
        """Record a loss for a player."""
        # TODO: Implement
        pass


# Global instance (simple dependency injection)
player_db = PlayerDB()
