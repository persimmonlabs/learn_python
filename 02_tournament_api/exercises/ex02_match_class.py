"""
Exercise 2: Create a Match Class

A Match knows about its players, score, and can determine the winner.
This exercise shows how classes can reference other classes.

Run tests: pytest 02_tournament_api/tests/test_ex02.py -v
"""

from ex01_player_class import Player


class Match:
    """
    A tennis match between two players.

    Attributes:
        player1 (Player): First player
        player2 (Player): Second player
        tournament (str): Tournament name
        surface (str): Playing surface (Hard, Clay, Grass)
        round_name (str): Round name (Final, Semifinal, etc.)
        score (str or None): Match score, None if not yet played
        winner (Player or None): Winner, None if not yet determined
    """

    def __init__(
        self,
        player1: Player,
        player2: Player,
        tournament: str,
        surface: str,
        round_name: str = "Round 1"
    ):
        """
        Initialize a new Match.

        Example:
            djokovic = Player("Djokovic", "SRB", 1)
            nadal = Player("Nadal", "ESP", 5)
            match = Match(djokovic, nadal, "Wimbledon", "Grass", "Final")
        """
        # YOUR CODE HERE
        # Store all parameters as instance attributes
        # Initialize score and winner as None
        pass

    def play(self, score: str) -> None:
        """
        Record the match result.

        This method should:
        1. Store the score
        2. Determine the winner based on sets won
        3. Update both players' win/loss records

        Args:
            score: Match score like "6-4 6-3" or "6-4 3-6 7-6(5)"

        Example:
            match.play("6-4 6-3")
            print(match.winner.name)  # "Djokovic" (assuming player1)
            print(match.player1.wins)  # Increased by 1
        """
        # YOUR CODE HERE
        # 1. Set self.score = score
        # 2. Parse the score to count sets won by each player
        # 3. Set self.winner to the player who won more sets
        # 4. Call winner.record_win() and loser.record_loss()
        pass

    def _count_sets(self) -> tuple:
        """
        Private helper method to count sets won by each player.

        Returns:
            (player1_sets, player2_sets)

        Example:
            If self.score = "6-4 3-6 7-6(5)"
            Returns: (2, 1)
        """
        # YOUR CODE HERE
        pass

    def is_upset(self) -> bool:
        """
        Check if the match result was an upset (lower-ranked player won).

        Returns:
            bool: True if lower-ranked player won

        Note: Lower ranking number = higher ranked player
              So ranking 50 beating ranking 1 is an upset.
        """
        # YOUR CODE HERE
        pass

    def is_straight_sets(self) -> bool:
        """
        Check if the winner won in straight sets.

        Returns:
            bool: True if loser won 0 sets

        Returns False if match hasn't been played yet.
        """
        # YOUR CODE HERE
        pass

    def had_tiebreak(self) -> bool:
        """
        Check if any set went to a tiebreak.

        Returns:
            bool: True if any set had a tiebreak
        """
        # YOUR CODE HERE
        pass

    def summary(self) -> str:
        """
        Generate a summary of the match.

        If not played:
            "Djokovic vs Nadal - Wimbledon Final (Grass)"

        If played:
            "Djokovic def. Nadal 6-4 6-3 - Wimbledon Final (Grass)"

        Returns:
            str: Match summary
        """
        # YOUR CODE HERE
        pass

    def __str__(self) -> str:
        """
        Return string representation.

        Returns:
            str: "Match(Player1 vs Player2)"
        """
        # YOUR CODE HERE
        pass


# =============================================================================
# BONUS: Head-to-Head Record
# =============================================================================

class HeadToHead:
    """
    Track head-to-head record between two players.

    Usage:
        h2h = HeadToHead(djokovic, nadal)
        h2h.add_match(match1)  # Djokovic won
        h2h.add_match(match2)  # Nadal won
        h2h.add_match(match3)  # Djokovic won
        print(h2h.summary())  # "Djokovic vs Nadal: 2-1"
    """

    def __init__(self, player1: Player, player2: Player):
        """Initialize H2H tracking between two players."""
        # YOUR CODE HERE
        pass

    def add_match(self, match: Match) -> None:
        """
        Add a match to the H2H record.

        Args:
            match: A completed match between these two players

        Raises:
            ValueError: If match doesn't involve both players
            ValueError: If match hasn't been played yet
        """
        # YOUR CODE HERE
        pass

    def summary(self) -> str:
        """
        Return H2H summary.

        Returns:
            str: "Player1 vs Player2: X-Y"
        """
        # YOUR CODE HERE
        pass
