"""
Exercise 1: Parse Tennis Scores

Tennis scores look like: "6-4 6-3 7-6(5)"
- Each set is separated by spaces
- Each set has games won by each player separated by "-"
- Tiebreaks are shown in parentheses: "7-6(5)" means 7-6 with tiebreak to 5

Your job: Parse these scores into useful data structures.
Run tests: pytest 01_match_stats_cli/tests/test_ex01.py -v
"""


def parse_set_score(set_score: str) -> tuple:
    """
    Parse a single set score into a tuple.

    Args:
        set_score: A set score like "6-4" or "7-6(5)"

    Returns:
        For regular sets: (games_won, games_lost)
        For tiebreak sets: (games_won, games_lost, tiebreak_points)

    Examples:
        parse_set_score("6-4") -> (6, 4)
        parse_set_score("7-6(5)") -> (7, 6, 5)
        parse_set_score("6-7(3)") -> (6, 7, 3)
    """
    # YOUR CODE HERE
    # Hint: Check if "(" is in the string to detect tiebreaks
    # Hint: Use .split() to break apart the string
    # Hint: Use int() to convert strings to numbers
    pass


def parse_match_score(match_score: str) -> list:
    """
    Parse a full match score into a list of set tuples.

    Args:
        match_score: Full match score like "6-4 6-3 7-6(5)"

    Returns:
        List of tuples, one per set

    Examples:
        parse_match_score("6-4 6-3") -> [(6, 4), (6, 3)]
        parse_match_score("6-4 3-6 7-6(5)") -> [(6, 4), (3, 6), (7, 6, 5)]
    """
    # YOUR CODE HERE
    # Hint: Split the match score by spaces to get individual sets
    # Hint: Use parse_set_score() on each set
    # Hint: A list comprehension would be elegant here
    pass


def count_sets_won(match_score: str) -> tuple:
    """
    Count how many sets each player won.

    Args:
        match_score: Full match score

    Returns:
        (player1_sets, player2_sets)

    Examples:
        count_sets_won("6-4 6-3") -> (2, 0)
        count_sets_won("6-4 3-6 7-6(5)") -> (2, 1)
        count_sets_won("4-6 6-4 3-6 6-3 6-4") -> (3, 2)

    Think about it: In each set, who won? The player with more games.
    """
    # YOUR CODE HERE
    # Hint: Parse the match score first
    # Hint: For each set, compare games_won vs games_lost
    # Hint: Keep counters for each player
    pass


def get_winner(match_score: str) -> int:
    """
    Determine which player won the match.

    Args:
        match_score: Full match score

    Returns:
        1 if player 1 won, 2 if player 2 won

    Examples:
        get_winner("6-4 6-3") -> 1
        get_winner("4-6 4-6 4-6") -> 2
        get_winner("6-4 3-6 7-6(5)") -> 1
    """
    # YOUR CODE HERE
    # Hint: Use count_sets_won() to get the set counts
    # Hint: The player with more sets won
    pass


def is_straight_sets(match_score: str) -> bool:
    """
    Check if the match was won in straight sets (no sets lost by winner).

    Args:
        match_score: Full match score

    Returns:
        True if straight sets, False otherwise

    Examples:
        is_straight_sets("6-4 6-3") -> True (2-0)
        is_straight_sets("6-4 6-3 6-2") -> True (3-0)
        is_straight_sets("6-4 3-6 6-4") -> False (2-1)
        is_straight_sets("6-4 3-6 6-4 7-6(5)") -> False (3-1)

    Think about it: Straight sets means the loser won 0 sets.
    """
    # YOUR CODE HERE
    pass


def had_tiebreak(match_score: str) -> bool:
    """
    Check if the match had any tiebreaks.

    Args:
        match_score: Full match score

    Returns:
        True if any set had a tiebreak, False otherwise

    Examples:
        had_tiebreak("6-4 6-3") -> False
        had_tiebreak("6-4 7-6(5)") -> True
        had_tiebreak("7-6(4) 6-7(3) 7-6(5)") -> True
    """
    # YOUR CODE HERE
    # Hint: This one is simple - just check for "(" in the string
    pass
