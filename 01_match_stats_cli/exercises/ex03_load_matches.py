"""
Exercise 3: Load Matches from JSON Files

Real tennis data comes from files and APIs. This exercise teaches you
to load JSON data, handle missing files, and work with real-world data formats.

Run tests: pytest 01_match_stats_cli/tests/test_ex03.py -v
"""

import json
import os


def load_json_file(filepath: str) -> dict | list | None:
    """
    Load and parse a JSON file.

    Args:
        filepath: Path to the JSON file

    Returns:
        Parsed JSON data (dict or list), or None if file doesn't exist

    Example:
        load_json_file("data/matches.json")
        -> [{"player1": ..., "player2": ..., ...}, ...]

        load_json_file("nonexistent.json")
        -> None

    Hint: Use try/except to handle FileNotFoundError
    Hint: Use 'with open(...)' for proper file handling
    Hint: json.load() reads from a file, json.loads() reads from a string
    """
    # YOUR CODE HERE
    pass


def save_json_file(data: dict | list, filepath: str, pretty: bool = True) -> bool:
    """
    Save data to a JSON file.

    Args:
        data: Dictionary or list to save
        filepath: Path where to save the file
        pretty: If True, format with indentation for readability

    Returns:
        True if successful, False if there was an error

    Example:
        save_json_file({"name": "Nadal"}, "player.json")
        -> True (and creates the file)

    Hint: Use json.dump() to write to a file
    Hint: Use indent=2 for pretty printing
    Hint: Wrap in try/except to catch write errors
    """
    # YOUR CODE HERE
    pass


def load_matches_from_directory(directory: str) -> list:
    """
    Load all match data from JSON files in a directory.

    Args:
        directory: Path to directory containing JSON files

    Returns:
        Combined list of all matches from all JSON files

    Example:
        # If directory contains:
        # - atp_2024.json with 100 matches
        # - wta_2024.json with 100 matches
        load_matches_from_directory("data/")
        -> [200 matches total]

    Hint: Use os.listdir() to get files in a directory
    Hint: Filter to only .json files
    Hint: Load each file and extend your results list
    """
    # YOUR CODE HERE
    pass


def validate_match_data(match: dict) -> bool:
    """
    Check if a match dictionary has all required fields.

    Required fields: player1, player2, score, tournament

    Args:
        match: Dictionary to validate

    Returns:
        True if valid, False if missing required fields

    Example:
        validate_match_data({
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Nadal"},
            "score": "6-4 6-3",
            "tournament": "Wimbledon"
        })
        -> True

        validate_match_data({"player1": {"name": "Djokovic"}})
        -> False (missing player2, score, tournament)
    """
    # YOUR CODE HERE
    # Hint: Check if each required key exists in the dict
    pass


def clean_match_data(matches: list) -> list:
    """
    Filter a list of matches to only include valid ones.

    Args:
        matches: List of match dictionaries (some might be invalid)

    Returns:
        List containing only valid matches

    Example:
        matches = [
            {"player1": ..., "player2": ..., "score": ..., "tournament": ...},  # Valid
            {"player1": ...},  # Invalid - missing fields
            {"player1": ..., "player2": ..., "score": ..., "tournament": ...}   # Valid
        ]
        clean_match_data(matches)
        -> [first match, third match]

    Hint: Use validate_match_data() and a list comprehension
    """
    # YOUR CODE HERE
    pass


def get_unique_players(matches: list) -> list:
    """
    Get a list of all unique player names from a list of matches.

    Args:
        matches: List of match dictionaries

    Returns:
        Sorted list of unique player names

    Example:
        matches = [
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}, ...},
            {"player1": {"name": "Federer"}, "player2": {"name": "Nadal"}, ...}
        ]
        get_unique_players(matches)
        -> ["Djokovic", "Federer", "Nadal"]

    Hint: Use a set to track unique names
    Hint: sorted() returns a sorted list
    """
    # YOUR CODE HERE
    pass


def get_unique_tournaments(matches: list) -> list:
    """
    Get a list of all unique tournament names from a list of matches.

    Args:
        matches: List of match dictionaries

    Returns:
        Sorted list of unique tournament names

    Example:
        get_unique_tournaments(matches)
        -> ["Australian Open", "French Open", "US Open", "Wimbledon"]
    """
    # YOUR CODE HERE
    pass


def get_matches_by_tournament(matches: list) -> dict:
    """
    Group matches by tournament.

    Args:
        matches: List of match dictionaries

    Returns:
        Dictionary where keys are tournament names and values are lists of matches

    Example:
        {
            "Wimbledon": [match1, match2, ...],
            "US Open": [match3, match4, ...],
            ...
        }

    Hint: Start with an empty dict
    Hint: For each match, get its tournament
    Hint: If tournament not in dict, create empty list
    Hint: Append match to that tournament's list
    """
    # YOUR CODE HERE
    pass


def merge_match_files(filepaths: list, output_path: str) -> int:
    """
    Merge multiple JSON match files into one file.

    Args:
        filepaths: List of paths to JSON files to merge
        output_path: Where to save the merged file

    Returns:
        Total number of matches in the merged file

    Example:
        merge_match_files(
            ["atp_2023.json", "atp_2024.json"],
            "atp_all.json"
        )
        -> 250 (if there were 250 total matches)

    Hint: Load each file, combine into one list, save to output
    Hint: Handle cases where files might not exist
    """
    # YOUR CODE HERE
    pass
