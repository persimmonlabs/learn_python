"""
Exercise 4: Statistics Calculator

Now put it all together! Calculate meaningful tennis statistics from match data.
This exercise combines everything: dictionaries, lists, string parsing, and error handling.

Run tests: pytest 01_match_stats_cli/tests/test_ex04.py -v
"""


def calculate_win_percentage(wins: int, losses: int) -> float:
    """
    Calculate win percentage.

    Args:
        wins: Number of wins
        losses: Number of losses

    Returns:
        Win percentage as a float (0.0 to 100.0)
        Returns 0.0 if no matches played.

    Examples:
        calculate_win_percentage(80, 20) -> 80.0
        calculate_win_percentage(0, 0) -> 0.0
        calculate_win_percentage(3, 1) -> 75.0

    Hint: Watch out for division by zero!
    """
    # YOUR CODE HERE
    pass


def get_player_stats(matches: list, player_name: str) -> dict:
    """
    Calculate comprehensive statistics for a player.

    Args:
        matches: List of match dictionaries
        player_name: Name of the player

    Returns:
        Dictionary with stats:
        {
            "name": player_name,
            "matches_played": int,
            "wins": int,
            "losses": int,
            "win_percentage": float,
            "titles": int  (finals won)
        }

    Example:
        get_player_stats(matches, "Djokovic")
        -> {
            "name": "Djokovic",
            "matches_played": 75,
            "wins": 65,
            "losses": 10,
            "win_percentage": 86.67,
            "titles": 5
        }

    Hint: Filter to player's matches first
    Hint: Check the "round" field for "Final" to count titles
    """
    # YOUR CODE HERE
    pass


def get_head_to_head(matches: list, player1_name: str, player2_name: str) -> dict:
    """
    Calculate head-to-head record between two players.

    Args:
        matches: List of match dictionaries
        player1_name: First player's name
        player2_name: Second player's name

    Returns:
        Dictionary with H2H stats:
        {
            "player1": player1_name,
            "player2": player2_name,
            "player1_wins": int,
            "player2_wins": int,
            "total_matches": int
        }

    Example:
        get_head_to_head(matches, "Djokovic", "Nadal")
        -> {
            "player1": "Djokovic",
            "player2": "Nadal",
            "player1_wins": 30,
            "player2_wins": 29,
            "total_matches": 59
        }

    Hint: Filter to matches where BOTH players participated
    """
    # YOUR CODE HERE
    pass


def get_surface_stats(matches: list, player_name: str) -> dict:
    """
    Calculate a player's performance by surface.

    Args:
        matches: List of match dictionaries
        player_name: Name of the player

    Returns:
        Dictionary with stats per surface:
        {
            "Hard": {"wins": int, "losses": int, "win_pct": float},
            "Clay": {"wins": int, "losses": int, "win_pct": float},
            "Grass": {"wins": int, "losses": int, "win_pct": float}
        }

    Example:
        get_surface_stats(matches, "Nadal")
        -> {
            "Hard": {"wins": 450, "losses": 100, "win_pct": 81.82},
            "Clay": {"wins": 475, "losses": 45, "win_pct": 91.35},
            "Grass": {"wins": 75, "losses": 25, "win_pct": 75.0}
        }

    Hint: Group by surface, then calculate wins/losses for each
    """
    # YOUR CODE HERE
    pass


def get_tournament_performance(matches: list, player_name: str, tournament: str) -> dict:
    """
    Get a player's record at a specific tournament.

    Args:
        matches: List of match dictionaries
        player_name: Name of the player
        tournament: Tournament name

    Returns:
        Dictionary with tournament stats:
        {
            "tournament": tournament,
            "matches_played": int,
            "wins": int,
            "losses": int,
            "titles": int,
            "finals": int,
            "best_result": str  ("Champion", "Finalist", "Semifinalist", etc.)
        }

    Example:
        get_tournament_performance(matches, "Nadal", "French Open")
        -> {
            "tournament": "French Open",
            "matches_played": 115,
            "wins": 112,
            "losses": 3,
            "titles": 14,
            "finals": 14,
            "best_result": "Champion"
        }
    """
    # YOUR CODE HERE
    pass


def get_tiebreak_record(matches: list, player_name: str) -> dict:
    """
    Calculate a player's tiebreak record.

    Args:
        matches: List of match dictionaries
        player_name: Name of the player

    Returns:
        Dictionary:
        {
            "tiebreaks_played": int,
            "tiebreaks_won": int,
            "tiebreaks_lost": int,
            "win_percentage": float
        }

    Hint: Parse the score to find tiebreak sets (contain "(")
    Hint: In "7-6(5)", if games_won=7, player won the tiebreak
    Hint: In "6-7(5)", if games_won=6, player lost the tiebreak
    """
    # YOUR CODE HERE
    pass


def rank_players_by_wins(matches: list, top_n: int = 10) -> list:
    """
    Rank players by total wins.

    Args:
        matches: List of match dictionaries
        top_n: How many players to return

    Returns:
        List of tuples: [(player_name, wins), ...] sorted by wins descending

    Example:
        rank_players_by_wins(matches, 3)
        -> [("Djokovic", 95), ("Nadal", 87), ("Federer", 82)]

    Hint: Get unique players, calculate wins for each, sort
    """
    # YOUR CODE HERE
    pass


def format_player_report(stats: dict) -> str:
    """
    Format player statistics into a readable string report.

    Args:
        stats: Stats dictionary from get_player_stats()

    Returns:
        Formatted string report

    Example:
        format_player_report(stats)
        ->
        '''
        Player: Novak Djokovic
        ========================
        Matches Played: 75
        Record: 65-10 (86.67%)
        Titles: 5
        '''

    Hint: Use f-strings with formatting
    Hint: Use multi-line strings or \\n
    """
    # YOUR CODE HERE
    pass


def format_h2h_report(h2h: dict) -> str:
    """
    Format head-to-head stats into a readable string.

    Args:
        h2h: H2H dictionary from get_head_to_head()

    Returns:
        Formatted string like:
        "Djokovic vs Nadal: 30-29 (59 matches)"
    """
    # YOUR CODE HERE
    pass
