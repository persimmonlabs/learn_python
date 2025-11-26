"""
MATLAB to Python Translation Exercises

Complete each function. The MATLAB equivalent is shown in comments.
Run tests with: pytest 00_quick_start/test_quick_start.py -v
"""


# =============================================================================
# EXERCISE 1: Basic Variables and Types
# =============================================================================

def exercise_1_variables():
    """
    MATLAB equivalent:
        player_name = 'Djokovic'
        ranking = 1
        win_rate = 0.847
        is_active = true

    Create the same variables in Python and return them as a tuple.
    HINT: Python booleans are True/False (capitalized)
    """
    # YOUR CODE HERE
    player_name = None  # Replace None with the correct value
    ranking = None
    win_rate = None
    is_active = None

    return player_name, ranking, win_rate, is_active


# =============================================================================
# EXERCISE 2: Lists (Python's version of arrays/cells)
# =============================================================================

def exercise_2_lists():
    """
    MATLAB equivalent:
        grand_slams = {'Australian Open', 'French Open', 'Wimbledon', 'US Open'}
        seeds = [1, 2, 3, 4, 5, 6, 7, 8]

    Create these as Python lists and return them.
    HINT: Python uses [] for lists, not {}
    """
    # YOUR CODE HERE
    grand_slams = None  # Should be a list of strings
    seeds = None  # Should be a list of integers

    return grand_slams, seeds


# =============================================================================
# EXERCISE 3: List Indexing (Remember: Python starts at 0!)
# =============================================================================

def exercise_3_indexing(tournaments):
    """
    MATLAB equivalent (if tournaments = {'AO', 'FO', 'W', 'USO'}):
        first = tournaments{1}      % 'AO'
        last = tournaments{end}     % 'USO'
        middle_two = tournaments(2:3)  % {'FO', 'W'}

    Given a list of tournaments, return:
    - first: the first tournament
    - last: the last tournament
    - middle_two: tournaments at index 1 and 2 (the 2nd and 3rd items)

    HINT: Python uses negative indices for "from the end"
    HINT: Slicing is [start:end] where end is EXCLUSIVE
    """
    # YOUR CODE HERE
    first = None
    last = None
    middle_two = None

    return first, last, middle_two


# =============================================================================
# EXERCISE 4: Dictionaries (Python's superpower - like struct but better)
# =============================================================================

def exercise_4_dictionary():
    """
    MATLAB equivalent (using struct):
        match.player1 = 'Nadal'
        match.player2 = 'Federer'
        match.score = '6-4 6-3 6-4'
        match.winner = 'Nadal'

    Create a dictionary with the same data and return it.
    HINT: Python dicts use {"key": value} syntax
    """
    # YOUR CODE HERE
    match = None  # Should be a dictionary

    return match


# =============================================================================
# EXERCISE 5: Accessing Dictionary Values
# =============================================================================

def exercise_5_dict_access(player_stats):
    """
    Given a player_stats dictionary like:
        {
            "name": "Alcaraz",
            "age": 21,
            "titles": 15,
            "ranking": 2
        }

    Return the player's name and titles.

    HINT: Access with player_stats["key"]
    """
    # YOUR CODE HERE
    name = None
    titles = None

    return name, titles


# =============================================================================
# EXERCISE 6: If/Elif/Else (Watch the colons and indentation!)
# =============================================================================

def exercise_6_conditionals(ranking):
    """
    MATLAB equivalent:
        if ranking == 1
            category = 'World #1'
        elseif ranking <= 10
            category = 'Top 10'
        elseif ranking <= 100
            category = 'Top 100'
        else
            category = 'Challenger'
        end

    Implement the same logic in Python.
    HINT: Python uses 'elif' not 'elseif'
    HINT: Every condition line ends with a colon (:)
    """
    # YOUR CODE HERE
    category = None

    return category


# =============================================================================
# EXERCISE 7: For Loops
# =============================================================================

def exercise_7_for_loop(scores):
    """
    MATLAB equivalent:
        total = 0
        for i = 1:length(scores)
            total = total + scores(i)
        end

    Given a list of scores like [6, 4, 6, 3, 7, 5], return their sum.

    HINT: Python for loops iterate directly over items:
          for score in scores:
    HINT: Or use range(): for i in range(len(scores)):
    """
    # YOUR CODE HERE
    total = 0

    return total


# =============================================================================
# EXERCISE 8: List Comprehension (Python's secret weapon)
# =============================================================================

def exercise_8_list_comprehension(games_won):
    """
    MATLAB equivalent:
        % Get all games where player won 6+ games
        big_wins = games_won(games_won >= 6)

    Given a list like [6, 4, 6, 3, 7, 5], return only values >= 6.

    HINT: List comprehension syntax: [x for x in list if condition]
    """
    # YOUR CODE HERE
    big_wins = None

    return big_wins


# =============================================================================
# EXERCISE 9: Functions with Default Parameters
# =============================================================================

def exercise_9_defaults(player_name, tournament="Wimbledon", round_num=1):
    """
    MATLAB doesn't have default parameters easily. Python does!

    This function already has defaults. Your job:
    Return a formatted string like: "Nadal plays in Wimbledon Round 1"

    HINT: Use an f-string: f"text {variable} more text"
    """
    # YOUR CODE HERE
    result = None

    return result


# =============================================================================
# EXERCISE 10: Multiple Return Values
# =============================================================================

def exercise_10_multiple_returns(set_score):
    """
    MATLAB equivalent:
        function [games_won, games_lost] = parse_set(set_score)
            parts = strsplit(set_score, '-')
            games_won = str2num(parts{1})
            games_lost = str2num(parts{2})
        end

    Given a set score like "6-4", return (games_won, games_lost) as integers.

    HINT: Use .split('-') to split the string
    HINT: Use int() to convert string to integer
    """
    # YOUR CODE HERE
    games_won = None
    games_lost = None

    return games_won, games_lost


# =============================================================================
# BONUS: Putting It Together
# =============================================================================

def bonus_match_summary(match_data):
    """
    Given a dictionary like:
        {
            "player1": "Sinner",
            "player2": "Medvedev",
            "sets": ["6-3", "6-4", "6-2"],
            "tournament": "Australian Open"
        }

    Return a summary string:
        "Sinner defeated Medvedev 6-3 6-4 6-2 at Australian Open"

    HINT: Join a list of strings with " ".join(list)
    HINT: The player who won more sets is the winner
    """
    # YOUR CODE HERE
    # Figure out who won (count sets won by each player)
    # Build the summary string

    summary = None

    return summary
