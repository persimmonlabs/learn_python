"""
Exercise 2: Build Match Dictionaries

Tennis matches have lots of data. Dictionaries are perfect for organizing it.
This exercise builds your skills working with nested dictionaries.

Run tests: pytest 01_match_stats_cli/tests/test_ex02.py -v
"""


def create_player_dict(name: str, country: str, ranking: int) -> dict:
    """
    Create a dictionary representing a tennis player.

    Args:
        name: Player's full name
        country: 3-letter country code (e.g., "SRB", "ESP")
        ranking: Current ATP/WTA ranking

    Returns:
        Dictionary with keys: name, country, ranking

    Example:
        create_player_dict("Novak Djokovic", "SRB", 1)
        -> {"name": "Novak Djokovic", "country": "SRB", "ranking": 1}
    """
    # YOUR CODE HERE
    pass


def create_match_dict(
    player1: dict,
    player2: dict,
    score: str,
    tournament: str,
    surface: str,
    round_name: str
) -> dict:
    """
    Create a dictionary representing a tennis match.

    Args:
        player1: Player dictionary for player 1 (from create_player_dict)
        player2: Player dictionary for player 2
        score: Match score from player 1's perspective (e.g., "6-4 6-3")
        tournament: Tournament name
        surface: Playing surface ("Hard", "Clay", "Grass")
        round_name: Round name ("Final", "Semifinal", "Quarterfinal", etc.)

    Returns:
        Dictionary with keys: player1, player2, score, tournament, surface, round, winner
        The winner should be the name of the player who won based on the score.

    Example:
        p1 = {"name": "Djokovic", "country": "SRB", "ranking": 1}
        p2 = {"name": "Alcaraz", "country": "ESP", "ranking": 2}
        create_match_dict(p1, p2, "6-4 6-3", "ATP Finals", "Hard", "Final")
        -> {
            "player1": {"name": "Djokovic", ...},
            "player2": {"name": "Alcaraz", ...},
            "score": "6-4 6-3",
            "tournament": "ATP Finals",
            "surface": "Hard",
            "round": "Final",
            "winner": "Djokovic"
        }

    Hint: You'll need to figure out who won based on the score.
          Use your logic from ex01 or count sets manually.
    """
    # YOUR CODE HERE
    # Hint: Count sets won by each player from the score
    # Hint: The player with more sets won
    pass


def get_match_winner_name(match: dict) -> str:
    """
    Extract the winner's full name from a match dictionary.

    Args:
        match: Match dictionary (from create_match_dict)

    Returns:
        The winner's name

    Example:
        match = {"winner": "Djokovic", "player1": {"name": "Djokovic"}, ...}
        get_match_winner_name(match) -> "Djokovic"

    This seems trivial, but it's practice for navigating dictionaries!
    """
    # YOUR CODE HERE
    pass


def get_player_from_match(match: dict, player_name: str) -> dict | None:
    """
    Find a player's info from a match dictionary by their name.

    Args:
        match: Match dictionary
        player_name: Name to search for

    Returns:
        The player dictionary if found, None otherwise

    Example:
        match = {
            "player1": {"name": "Djokovic", "country": "SRB", "ranking": 1},
            "player2": {"name": "Alcaraz", "country": "ESP", "ranking": 2},
            ...
        }
        get_player_from_match(match, "Alcaraz")
        -> {"name": "Alcaraz", "country": "ESP", "ranking": 2}

        get_player_from_match(match, "Federer")
        -> None
    """
    # YOUR CODE HERE
    # Hint: Check player1's name, then player2's name
    pass


def did_player_win(match: dict, player_name: str) -> bool:
    """
    Check if a specific player won the match.

    Args:
        match: Match dictionary
        player_name: Name of player to check

    Returns:
        True if that player won, False otherwise

    Example:
        match = {"winner": "Djokovic", ...}
        did_player_win(match, "Djokovic") -> True
        did_player_win(match, "Alcaraz") -> False
    """
    # YOUR CODE HERE
    pass


def get_opponent_name(match: dict, player_name: str) -> str | None:
    """
    Get the name of a player's opponent in a match.

    Args:
        match: Match dictionary
        player_name: Name of the player

    Returns:
        Name of their opponent, or None if player not in match

    Example:
        match = {
            "player1": {"name": "Djokovic", ...},
            "player2": {"name": "Alcaraz", ...},
            ...
        }
        get_opponent_name(match, "Djokovic") -> "Alcaraz"
        get_opponent_name(match, "Alcaraz") -> "Djokovic"
        get_opponent_name(match, "Federer") -> None
    """
    # YOUR CODE HERE
    pass


def filter_matches_by_surface(matches: list, surface: str) -> list:
    """
    Filter a list of matches to only include those on a specific surface.

    Args:
        matches: List of match dictionaries
        surface: Surface to filter by ("Hard", "Clay", "Grass")

    Returns:
        List of matches played on that surface

    Example:
        matches = [
            {"surface": "Hard", ...},
            {"surface": "Clay", ...},
            {"surface": "Hard", ...}
        ]
        filter_matches_by_surface(matches, "Hard")
        -> [{"surface": "Hard", ...}, {"surface": "Hard", ...}]

    Hint: List comprehension is perfect here!
    """
    # YOUR CODE HERE
    pass


def filter_matches_by_player(matches: list, player_name: str) -> list:
    """
    Filter a list of matches to only include those featuring a specific player.

    Args:
        matches: List of match dictionaries
        player_name: Name of player to find

    Returns:
        List of matches where that player participated (as player1 or player2)

    Example:
        matches = [
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}, ...},
            {"player1": {"name": "Federer"}, "player2": {"name": "Nadal"}, ...},
            {"player1": {"name": "Alcaraz"}, "player2": {"name": "Sinner"}, ...}
        ]
        filter_matches_by_player(matches, "Nadal")
        -> [first two matches]
    """
    # YOUR CODE HERE
    pass


def count_wins_and_losses(matches: list, player_name: str) -> tuple:
    """
    Count a player's wins and losses from a list of matches.

    Args:
        matches: List of match dictionaries
        player_name: Name of player

    Returns:
        (wins, losses) tuple

    Example:
        # If Djokovic won 3 matches and lost 1:
        count_wins_and_losses(matches, "Djokovic") -> (3, 1)

    Hint: First filter to matches this player was in,
          then count how many they won vs lost.
    """
    # YOUR CODE HERE
    pass
