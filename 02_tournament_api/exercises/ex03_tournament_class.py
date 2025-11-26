"""
Exercise 3: Create a Tournament Class

A Tournament manages players, matches, and results.
This exercise shows how classes can manage collections of other objects.

Run tests: pytest 02_tournament_api/tests/test_ex03.py -v
"""

from typing import List, Optional
from ex01_player_class import Player
from ex02_match_class import Match


class Tournament:
    """
    A tennis tournament that manages players and matches.

    Attributes:
        name (str): Tournament name
        surface (str): Playing surface
        category (str): Tournament category (Grand Slam, Masters, etc.)
        players (List[Player]): Registered players
        matches (List[Match]): All matches in tournament
    """

    # Class variable - shared by all instances
    CATEGORIES = ["Grand Slam", "Masters 1000", "ATP 500", "ATP 250"]

    def __init__(self, name: str, surface: str, category: str = "ATP 250"):
        """
        Initialize a new Tournament.

        Args:
            name: Tournament name
            surface: Playing surface (Hard, Clay, Grass)
            category: Tournament category

        Raises:
            ValueError: If category not in CATEGORIES

        Example:
            wimbledon = Tournament("Wimbledon", "Grass", "Grand Slam")
        """
        # YOUR CODE HERE
        # Validate category is in CATEGORIES
        # Initialize players and matches as empty lists
        pass

    def add_player(self, player: Player) -> bool:
        """
        Register a player for the tournament.

        Args:
            player: Player to add

        Returns:
            bool: True if added, False if already registered

        Example:
            tournament.add_player(djokovic)  # True
            tournament.add_player(djokovic)  # False (already added)
        """
        # YOUR CODE HERE
        pass

    def remove_player(self, player: Player) -> bool:
        """
        Remove a player from the tournament (withdrawal).

        Args:
            player: Player to remove

        Returns:
            bool: True if removed, False if not found
        """
        # YOUR CODE HERE
        pass

    def get_player_by_name(self, name: str) -> Optional[Player]:
        """
        Find a player by name.

        Args:
            name: Player name to search for

        Returns:
            Player if found, None otherwise
        """
        # YOUR CODE HERE
        pass

    def create_match(
        self,
        player1_name: str,
        player2_name: str,
        round_name: str
    ) -> Optional[Match]:
        """
        Create a match between two registered players.

        Args:
            player1_name: First player's name
            player2_name: Second player's name
            round_name: Round name (Final, Semifinal, etc.)

        Returns:
            Match object if both players found, None otherwise
        """
        # YOUR CODE HERE
        # Find both players by name
        # Create and store the match
        # Return the match
        pass

    def record_result(self, match: Match, score: str) -> None:
        """
        Record the result of a match.

        Args:
            match: The match to update
            score: The final score
        """
        # YOUR CODE HERE
        pass

    def get_winner(self) -> Optional[Player]:
        """
        Get the tournament winner.

        Returns:
            Player who won the Final, None if final not played yet
        """
        # YOUR CODE HERE
        # Find the Final match and return its winner
        pass

    def player_count(self) -> int:
        """Return the number of registered players."""
        # YOUR CODE HERE
        pass

    def completed_matches(self) -> List[Match]:
        """Return list of matches that have been played."""
        # YOUR CODE HERE
        pass

    def pending_matches(self) -> List[Match]:
        """Return list of matches not yet played."""
        # YOUR CODE HERE
        pass

    def get_player_matches(self, player: Player) -> List[Match]:
        """
        Get all matches for a specific player.

        Args:
            player: Player to find matches for

        Returns:
            List of matches involving this player
        """
        # YOUR CODE HERE
        pass

    def standings(self) -> List[tuple]:
        """
        Calculate current standings based on matches played.

        Returns:
            List of (player, wins, losses) tuples, sorted by wins descending

        Example:
            [
                (Player("Djokovic"), 3, 0),
                (Player("Nadal"), 2, 1),
                ...
            ]
        """
        # YOUR CODE HERE
        pass

    def summary(self) -> str:
        """
        Generate tournament summary.

        Returns:
            Multi-line string with tournament info

        Example:
            '''
            Wimbledon (Grand Slam) - Grass
            Players: 8
            Matches: 5 completed, 2 pending
            Winner: Djokovic
            '''
        """
        # YOUR CODE HERE
        pass

    def __str__(self) -> str:
        """Return string representation."""
        # YOUR CODE HERE
        pass


# =============================================================================
# BONUS: Tournament Draw
# =============================================================================

def generate_draw(players: List[Player]) -> List[tuple]:
    """
    Generate first-round matchups based on seeding.

    Players should be sorted by ranking, then paired:
    1 vs 8, 2 vs 7, 3 vs 6, 4 vs 5 (for 8 players)

    Args:
        players: List of players (should be power of 2: 4, 8, 16, etc.)

    Returns:
        List of (player1, player2) tuples representing first-round matches

    Example:
        draw = generate_draw([p1, p2, p3, p4])  # Sorted by ranking
        # Returns: [(p1, p4), (p2, p3)]
    """
    # YOUR CODE HERE
    pass
