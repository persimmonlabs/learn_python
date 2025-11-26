"""
Match Parser Module

This module handles parsing tennis scores and match data.
Owen: Implement these functions using what you learned in the exercises!

Run tests: pytest 01_match_stats_cli/tests/test_project.py -v
"""

import json


def parse_set_score(set_score: str) -> tuple:
    """
    Parse a single set score.

    Args:
        set_score: e.g., "6-4" or "7-6(5)"

    Returns:
        (games_won, games_lost) or (games_won, games_lost, tiebreak)
    """
    # TODO: Implement this (you did it in ex01!)
    pass


def parse_match_score(match_score: str) -> list:
    """
    Parse a full match score into list of set tuples.

    Args:
        match_score: e.g., "6-4 6-3 7-6(5)"

    Returns:
        List of set tuples
    """
    # TODO: Implement this (you did it in ex01!)
    pass


def get_winner_from_score(score: str) -> int:
    """
    Determine which player won based on score.

    Args:
        score: Full match score

    Returns:
        1 if player1 won, 2 if player2 won
    """
    # TODO: Implement this (you did it in ex01!)
    pass


def load_matches(filepath: str) -> list:
    """
    Load matches from a JSON file.

    Args:
        filepath: Path to JSON file

    Returns:
        List of match dictionaries, empty list if file not found
    """
    # TODO: Implement this (you did it in ex03!)
    pass


def save_matches(matches: list, filepath: str) -> bool:
    """
    Save matches to a JSON file.

    Args:
        matches: List of match dictionaries
        filepath: Where to save

    Returns:
        True if successful, False otherwise
    """
    # TODO: Implement this (you did it in ex03!)
    pass


def get_player_matches(matches: list, player_name: str) -> list:
    """
    Get all matches for a specific player.

    Args:
        matches: List of all matches
        player_name: Name to filter by

    Returns:
        List of matches where player participated
    """
    # TODO: Implement this (you did it in ex02!)
    pass


def enrich_match_data(match: dict) -> dict:
    """
    Add computed fields to a match dictionary.

    Adds:
        - winner: Name of the winner
        - sets_player1: Sets won by player1
        - sets_player2: Sets won by player2
        - is_straight_sets: Boolean
        - had_tiebreak: Boolean

    Args:
        match: Raw match dictionary with score

    Returns:
        Match dictionary with additional computed fields
    """
    # TODO: Implement this
    # Use the parsing functions to compute the additional fields
    pass
