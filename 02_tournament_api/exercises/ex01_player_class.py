"""
Exercise 1: Create a Player Class

This is THE exercise where classes click.
A Player isn't just data - it knows how to manage itself.

Run tests: pytest 02_tournament_api/tests/test_ex01.py -v
"""


class Player:
    """
    A tennis player with stats and methods.

    Attributes:
        name (str): Player's full name
        country (str): 3-letter country code
        ranking (int): Current ATP/WTA ranking
        wins (int): Total career wins
        losses (int): Total career losses

    A Player should be able to:
        - Calculate their win rate
        - Record a win or loss
        - Generate a stats summary
    """

    def __init__(self, name: str, country: str, ranking: int, wins: int = 0, losses: int = 0):
        """
        Initialize a new Player.

        Example:
            player = Player("Novak Djokovic", "SRB", 1, wins=95, losses=15)
        """
        # YOUR CODE HERE
        # Store the parameters as instance attributes using self
        pass

    def win_rate(self) -> float:
        """
        Calculate and return the player's win rate as a percentage.

        Returns:
            float: Win rate (0.0 to 100.0), 0.0 if no matches played

        Example:
            player = Player("Test", "TST", 1, wins=75, losses=25)
            player.win_rate()  # Returns 75.0
        """
        # YOUR CODE HERE
        pass

    def record_win(self) -> None:
        """
        Record a win for this player.
        Increments the wins counter by 1.
        """
        # YOUR CODE HERE
        pass

    def record_loss(self) -> None:
        """
        Record a loss for this player.
        Increments the losses counter by 1.
        """
        # YOUR CODE HERE
        pass

    def total_matches(self) -> int:
        """
        Return the total number of matches played.

        Returns:
            int: wins + losses
        """
        # YOUR CODE HERE
        pass

    def summary(self) -> str:
        """
        Generate a summary string of the player's stats.

        Returns:
            str: Formatted like "Name (COUNTRY) - Rank #X - W-L (Y%)"

        Example:
            player = Player("Djokovic", "SRB", 1, wins=95, losses=15)
            player.summary()
            # Returns: "Djokovic (SRB) - Rank #1 - 95-15 (86.4%)"
        """
        # YOUR CODE HERE
        pass

    def update_ranking(self, new_ranking: int) -> None:
        """
        Update the player's ranking.

        Args:
            new_ranking: The new ranking (must be >= 1)

        Raises:
            ValueError: If new_ranking is less than 1
        """
        # YOUR CODE HERE
        pass

    def __str__(self) -> str:
        """
        Return a string representation for print().

        Returns:
            str: "Player(name, #ranking)"

        Example:
            player = Player("Nadal", "ESP", 5)
            print(player)  # "Player(Nadal, #5)"
        """
        # YOUR CODE HERE
        pass


# =============================================================================
# BONUS: Compare Players
# =============================================================================

def compare_players(player1: Player, player2: Player) -> str:
    """
    Compare two players and return who has the better record.

    Args:
        player1: First player
        player2: Second player

    Returns:
        str: Description of who's better and why

    Example:
        p1 = Player("A", "USA", 1, wins=90, losses=10)
        p2 = Player("B", "USA", 2, wins=80, losses=20)
        compare_players(p1, p2)
        # Returns: "A has a better win rate (90.0% vs 80.0%)"

    If they have the same win rate, compare by ranking.
    """
    # YOUR CODE HERE
    pass
