"""
Tests for MATLAB to Python translation exercises.
Run with: pytest 00_quick_start/test_quick_start.py -v
"""

import pytest
from matlab_to_python import (
    exercise_1_variables,
    exercise_2_lists,
    exercise_3_indexing,
    exercise_4_dictionary,
    exercise_5_dict_access,
    exercise_6_conditionals,
    exercise_7_for_loop,
    exercise_8_list_comprehension,
    exercise_9_defaults,
    exercise_10_multiple_returns,
    bonus_match_summary,
)


class TestExercise1Variables:
    """Test basic variable creation."""

    def test_returns_four_values(self):
        result = exercise_1_variables()
        assert len(result) == 4, "Should return 4 values"

    def test_player_name_is_string(self):
        player_name, _, _, _ = exercise_1_variables()
        assert player_name == "Djokovic", "player_name should be 'Djokovic'"

    def test_ranking_is_integer(self):
        _, ranking, _, _ = exercise_1_variables()
        assert ranking == 1, "ranking should be 1"
        assert isinstance(ranking, int), "ranking should be an integer"

    def test_win_rate_is_float(self):
        _, _, win_rate, _ = exercise_1_variables()
        assert win_rate == 0.847, "win_rate should be 0.847"

    def test_is_active_is_boolean(self):
        _, _, _, is_active = exercise_1_variables()
        assert is_active is True, "is_active should be True (not 'true' or 1)"
        assert isinstance(is_active, bool), "is_active should be a boolean"


class TestExercise2Lists:
    """Test list creation."""

    def test_grand_slams_is_list(self):
        grand_slams, _ = exercise_2_lists()
        assert isinstance(grand_slams, list), "grand_slams should be a list"

    def test_grand_slams_contents(self):
        grand_slams, _ = exercise_2_lists()
        expected = ["Australian Open", "French Open", "Wimbledon", "US Open"]
        assert grand_slams == expected, f"Expected {expected}"

    def test_seeds_is_list_of_integers(self):
        _, seeds = exercise_2_lists()
        assert seeds == [1, 2, 3, 4, 5, 6, 7, 8], "seeds should be [1, 2, 3, 4, 5, 6, 7, 8]"


class TestExercise3Indexing:
    """Test list indexing - remember Python is 0-indexed!"""

    def test_first_element(self):
        first, _, _ = exercise_3_indexing(["AO", "FO", "W", "USO"])
        assert first == "AO", "First element should be 'AO' (index 0)"

    def test_last_element(self):
        _, last, _ = exercise_3_indexing(["AO", "FO", "W", "USO"])
        assert last == "USO", "Last element should be 'USO' (use index -1)"

    def test_middle_two(self):
        _, _, middle_two = exercise_3_indexing(["AO", "FO", "W", "USO"])
        assert middle_two == ["FO", "W"], "middle_two should be ['FO', 'W'] (indices 1 and 2)"

    def test_with_different_list(self):
        first, last, middle = exercise_3_indexing(["A", "B", "C", "D"])
        assert first == "A"
        assert last == "D"
        assert middle == ["B", "C"]


class TestExercise4Dictionary:
    """Test dictionary creation."""

    def test_returns_dictionary(self):
        match = exercise_4_dictionary()
        assert isinstance(match, dict), "Should return a dictionary"

    def test_has_all_keys(self):
        match = exercise_4_dictionary()
        required_keys = {"player1", "player2", "score", "winner"}
        assert set(match.keys()) == required_keys, f"Dictionary should have keys: {required_keys}"

    def test_values_are_correct(self):
        match = exercise_4_dictionary()
        assert match["player1"] == "Nadal"
        assert match["player2"] == "Federer"
        assert match["score"] == "6-4 6-3 6-4"
        assert match["winner"] == "Nadal"


class TestExercise5DictAccess:
    """Test accessing dictionary values."""

    def test_extracts_name(self):
        stats = {"name": "Alcaraz", "age": 21, "titles": 15, "ranking": 2}
        name, _ = exercise_5_dict_access(stats)
        assert name == "Alcaraz"

    def test_extracts_titles(self):
        stats = {"name": "Alcaraz", "age": 21, "titles": 15, "ranking": 2}
        _, titles = exercise_5_dict_access(stats)
        assert titles == 15

    def test_with_different_player(self):
        stats = {"name": "Swiatek", "age": 23, "titles": 22, "ranking": 1}
        name, titles = exercise_5_dict_access(stats)
        assert name == "Swiatek"
        assert titles == 22


class TestExercise6Conditionals:
    """Test if/elif/else logic."""

    def test_world_number_one(self):
        assert exercise_6_conditionals(1) == "World #1"

    def test_top_10(self):
        assert exercise_6_conditionals(5) == "Top 10"
        assert exercise_6_conditionals(10) == "Top 10"

    def test_top_100(self):
        assert exercise_6_conditionals(50) == "Top 100"
        assert exercise_6_conditionals(100) == "Top 100"

    def test_challenger(self):
        assert exercise_6_conditionals(150) == "Challenger"
        assert exercise_6_conditionals(500) == "Challenger"


class TestExercise7ForLoop:
    """Test for loop summation."""

    def test_sum_scores(self):
        assert exercise_7_for_loop([6, 4, 6, 3, 7, 5]) == 31

    def test_empty_list(self):
        assert exercise_7_for_loop([]) == 0

    def test_single_element(self):
        assert exercise_7_for_loop([7]) == 7


class TestExercise8ListComprehension:
    """Test list comprehension filtering."""

    def test_filter_big_wins(self):
        result = exercise_8_list_comprehension([6, 4, 6, 3, 7, 5])
        assert result == [6, 6, 7], "Should return games where player won 6+ games"

    def test_no_big_wins(self):
        result = exercise_8_list_comprehension([4, 5, 3, 2])
        assert result == [], "Should return empty list when no games >= 6"

    def test_all_big_wins(self):
        result = exercise_8_list_comprehension([6, 7, 6, 6])
        assert result == [6, 7, 6, 6]


class TestExercise9Defaults:
    """Test function with default parameters."""

    def test_with_defaults(self):
        result = exercise_9_defaults("Nadal")
        assert result == "Nadal plays in Wimbledon Round 1"

    def test_override_tournament(self):
        result = exercise_9_defaults("Nadal", "French Open")
        assert result == "Nadal plays in French Open Round 1"

    def test_override_both(self):
        result = exercise_9_defaults("Nadal", "US Open", 4)
        assert result == "Nadal plays in US Open Round 4"


class TestExercise10MultipleReturns:
    """Test parsing set scores."""

    def test_parse_simple_set(self):
        won, lost = exercise_10_multiple_returns("6-4")
        assert won == 6
        assert lost == 4

    def test_parse_another_set(self):
        won, lost = exercise_10_multiple_returns("7-5")
        assert won == 7
        assert lost == 5

    def test_returns_integers(self):
        won, lost = exercise_10_multiple_returns("6-3")
        assert isinstance(won, int), "games_won should be an integer"
        assert isinstance(lost, int), "games_lost should be an integer"


class TestBonusMatchSummary:
    """Test the bonus comprehensive exercise."""

    def test_three_set_match(self):
        match_data = {
            "player1": "Sinner",
            "player2": "Medvedev",
            "sets": ["6-3", "6-4", "6-2"],
            "tournament": "Australian Open",
        }
        result = bonus_match_summary(match_data)
        assert result == "Sinner defeated Medvedev 6-3 6-4 6-2 at Australian Open"

    def test_player2_wins(self):
        match_data = {
            "player1": "Federer",
            "player2": "Nadal",
            "sets": ["4-6", "4-6", "6-3", "6-4", "3-6"],
            "tournament": "Wimbledon",
        }
        result = bonus_match_summary(match_data)
        # Nadal won 3 sets (6-4, 6-4, 6-3), Federer won 2 sets (6-3, 6-4)
        assert result == "Nadal defeated Federer 4-6 4-6 6-3 6-4 3-6 at Wimbledon"

    def test_straight_sets(self):
        match_data = {
            "player1": "Djokovic",
            "player2": "Alcaraz",
            "sets": ["6-1", "6-2"],
            "tournament": "ATP Finals",
        }
        result = bonus_match_summary(match_data)
        assert result == "Djokovic defeated Alcaraz 6-1 6-2 at ATP Finals"
