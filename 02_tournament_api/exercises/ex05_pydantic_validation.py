"""
Exercise 5: Pydantic Validation

Learn to use Pydantic for robust data validation.
This is where your TypeScript interface knowledge pays off!

Run tests: pytest 02_tournament_api/tests/test_ex05.py -v
"""

from pydantic import BaseModel, Field, validator, root_validator
from typing import Optional, List
from enum import Enum
from datetime import date


# =============================================================================
# Part 1: Basic Models with Constraints
# =============================================================================

class Surface(str, Enum):
    """Tennis playing surfaces."""
    HARD = "Hard"
    CLAY = "Clay"
    GRASS = "Grass"
    CARPET = "Carpet"


class PlayerModel(BaseModel):
    """
    A validated player model.

    Requirements:
    - name: 1-100 characters, cannot be empty/whitespace
    - country: exactly 3 uppercase letters
    - ranking: between 1 and 2000
    - wins/losses: non-negative integers
    """

    name: str  # YOUR CODE: Add Field() with min_length, max_length
    country: str  # YOUR CODE: Add Field() with regex pattern
    ranking: int  # YOUR CODE: Add Field() with ge (>=) and le (<=)
    wins: int = 0  # YOUR CODE: Add Field() with ge
    losses: int = 0  # YOUR CODE: Add Field() with ge

    # YOUR CODE: Add a validator for 'name' that strips whitespace
    # and raises ValueError if result is empty

    class Config:
        # Make the model immutable after creation
        allow_mutation = False


class MatchModel(BaseModel):
    """
    A validated match model.

    Requirements:
    - player1_id and player2_id: positive integers, must be different
    - score: valid tennis score format
    - surface: must be a valid Surface enum
    - tournament: 1-100 characters
    - date: cannot be in the future
    """

    player1_id: int  # YOUR CODE: Add Field() with gt (>)
    player2_id: int  # YOUR CODE: Add Field() with gt (>)
    score: str
    surface: Surface
    tournament: str  # YOUR CODE: Add Field() constraints
    date: date

    # YOUR CODE: Add a root_validator that checks player1_id != player2_id

    # YOUR CODE: Add a validator for 'date' that checks it's not in the future

    # YOUR CODE: Add a validator for 'score' that checks it looks valid
    # (at least 2 sets, each set has format X-Y)


class TournamentModel(BaseModel):
    """
    A validated tournament model.

    Requirements:
    - name: 1-100 characters
    - surface: valid Surface enum
    - start_date and end_date: end must be >= start
    - prize_money: if provided, must be positive
    - max_players: must be power of 2 (4, 8, 16, 32, 64, 128)
    """

    name: str = Field(..., min_length=1, max_length=100)
    surface: Surface
    start_date: date
    end_date: date
    prize_money: Optional[int] = None
    max_players: int = 32

    # YOUR CODE: Add validator for prize_money (if provided, must be > 0)

    # YOUR CODE: Add root_validator to check end_date >= start_date

    # YOUR CODE: Add validator for max_players (must be power of 2)


# =============================================================================
# Part 2: Nested Models
# =============================================================================

class SetScore(BaseModel):
    """A single set score."""
    games_player1: int = Field(..., ge=0, le=7)
    games_player2: int = Field(..., ge=0, le=7)
    tiebreak_points: Optional[int] = Field(None, ge=0)

    # YOUR CODE: Add root_validator to ensure valid set score
    # - At least one player must have 6 or 7 games
    # - If 7-6 or 6-7, tiebreak_points must be provided
    # - If neither player has 7, the difference must be 2 (6-4, 7-5, etc)


class DetailedMatch(BaseModel):
    """A match with detailed set-by-set scores."""
    player1: PlayerModel
    player2: PlayerModel
    sets: List[SetScore] = Field(..., min_items=2, max_items=5)
    tournament: str
    surface: Surface

    @property
    def winner(self) -> PlayerModel:
        """Determine the winner based on sets won."""
        # YOUR CODE: Count sets won by each player, return winner
        pass

    @property
    def score_string(self) -> str:
        """Generate score string like '6-4 6-3'."""
        # YOUR CODE: Build score string from self.sets
        pass


# =============================================================================
# Part 3: Custom Types
# =============================================================================

class CountryCode(str):
    """A 3-letter uppercase country code."""

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not isinstance(v, str):
            raise TypeError("string required")
        if len(v) != 3:
            raise ValueError("must be exactly 3 characters")
        if not v.isupper():
            raise ValueError("must be uppercase")
        if not v.isalpha():
            raise ValueError("must be letters only")
        return v


class Ranking(int):
    """ATP/WTA ranking (1-2000)."""

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        # YOUR CODE: Validate that v is an int between 1 and 2000
        pass


# =============================================================================
# Part 4: Model with Methods
# =============================================================================

class PlayerStats(BaseModel):
    """Player with computed statistics."""
    name: str
    wins: int = 0
    losses: int = 0
    titles: int = 0

    class Config:
        # Allow modifying the model after creation
        allow_mutation = True

    @property
    def matches_played(self) -> int:
        """Total matches played."""
        return self.wins + self.losses

    @property
    def win_rate(self) -> float:
        """Win rate as percentage."""
        if self.matches_played == 0:
            return 0.0
        return (self.wins / self.matches_played) * 100

    def record_win(self, is_final: bool = False) -> None:
        """Record a win, optionally a title."""
        self.wins += 1
        if is_final:
            self.titles += 1

    def record_loss(self) -> None:
        """Record a loss."""
        self.losses += 1

    def summary(self) -> str:
        """Generate stats summary."""
        return f"{self.name}: {self.wins}-{self.losses} ({self.win_rate:.1f}%), {self.titles} titles"


# =============================================================================
# Bonus: API Request/Response Models
# =============================================================================

class PlayerCreateRequest(BaseModel):
    """Request model for creating a player."""
    name: str = Field(..., min_length=1, max_length=100)
    country: str = Field(..., regex=r"^[A-Z]{3}$")
    ranking: int = Field(..., ge=1, le=2000)


class PlayerResponse(BaseModel):
    """Response model for a player."""
    id: int
    name: str
    country: str
    ranking: int
    wins: int
    losses: int
    win_rate: float

    class Config:
        # Allow creating from ORM objects or dicts
        orm_mode = True


class ErrorResponse(BaseModel):
    """Standard error response."""
    error: str
    detail: Optional[str] = None
    code: str


class PaginatedResponse(BaseModel):
    """Paginated list response."""
    items: List[PlayerResponse]
    total: int
    page: int
    page_size: int
    pages: int

    @classmethod
    def create(cls, items: list, total: int, page: int, page_size: int):
        """Factory method to create paginated response."""
        pages = (total + page_size - 1) // page_size  # Ceiling division
        return cls(
            items=items,
            total=total,
            page=page,
            page_size=page_size,
            pages=pages
        )
