"""
Tests for Exercise 1: Parse Tennis Scores
Run with: pytest 01_match_stats_cli/tests/test_ex01.py -v
"""

import pytest
import sys
import os

# Add exercises directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'exercises'))

from ex01_parse_score import (
    parse_set_score,
    parse_match_score,
    count_sets_won,
    get_winner,
    is_straight_sets,
    had_tiebreak,
)


class TestParseSetScore:
    """Test parsing individual set scores."""

    def test_regular_set(self):
        """Parse a regular set like '6-4'."""
        result = parse_set_score("6-4")
        assert result == (6, 4), "Should return (6, 4) for '6-4'"

    def test_another_regular_set(self):
        result = parse_set_score("7-5")
        assert result == (7, 5)

    def test_tiebreak_set(self):
        """Parse a tiebreak set like '7-6(5)'."""
        result = parse_set_score("7-6(5)")
        assert result == (7, 6, 5), "Tiebreak should return 3 values"

    def test_tiebreak_lost(self):
        """Parse a tiebreak set where player 1 lost."""
        result = parse_set_score("6-7(3)")
        assert result == (6, 7, 3)

    def test_tiebreak_high_score(self):
        """Tiebreaks can go higher than 7."""
        result = parse_set_score("7-6(11)")
        assert result == (7, 6, 11)

    def test_bagel(self):
        """A 6-0 set (called a 'bagel')."""
        result = parse_set_score("6-0")
        assert result == (6, 0)


class TestParseMatchScore:
    """Test parsing full match scores."""

    def test_two_set_match(self):
        """Best of 3, won in straight sets."""
        result = parse_match_score("6-4 6-3")
        assert result == [(6, 4), (6, 3)]

    def test_three_set_match(self):
        """Best of 3, went to deciding set."""
        result = parse_match_score("6-4 3-6 7-6(5)")
        assert result == [(6, 4), (3, 6), (7, 6, 5)]

    def test_five_set_match(self):
        """Grand Slam style, 5 sets."""
        result = parse_match_score("6-4 3-6 6-4 4-6 6-3")
        assert len(result) == 5
        assert result[0] == (6, 4)
        assert result[4] == (6, 3)

    def test_all_tiebreaks(self):
        """Match with multiple tiebreaks."""
        result = parse_match_score("7-6(4) 6-7(3) 7-6(5)")
        assert result == [(7, 6, 4), (6, 7, 3), (7, 6, 5)]


class TestCountSetsWon:
    """Test counting sets won by each player."""

    def test_straight_sets_win(self):
        """Player 1 wins in straight sets."""
        p1, p2 = count_sets_won("6-4 6-3")
        assert p1 == 2, "Player 1 should have won 2 sets"
        assert p2 == 0, "Player 2 should have won 0 sets"

    def test_straight_sets_loss(self):
        """Player 1 loses in straight sets."""
        p1, p2 = count_sets_won("3-6 4-6")
        assert p1 == 0
        assert p2 == 2

    def test_three_set_win(self):
        """Player 1 wins in 3 sets."""
        p1, p2 = count_sets_won("6-4 3-6 6-4")
        assert p1 == 2
        assert p2 == 1

    def test_five_set_thriller(self):
        """Player 2 wins in 5 sets."""
        p1, p2 = count_sets_won("6-4 3-6 6-4 4-6 3-6")
        assert p1 == 2
        assert p2 == 3

    def test_tiebreak_counting(self):
        """Tiebreaks don't change set counting."""
        p1, p2 = count_sets_won("7-6(5) 6-7(4) 7-6(8)")
        assert p1 == 2
        assert p2 == 1


class TestGetWinner:
    """Test determining the match winner."""

    def test_player1_wins_straight(self):
        assert get_winner("6-4 6-3") == 1

    def test_player2_wins_straight(self):
        assert get_winner("3-6 4-6 2-6") == 2

    def test_player1_wins_third_set(self):
        assert get_winner("6-4 3-6 7-5") == 1

    def test_player2_wins_fifth_set(self):
        assert get_winner("6-4 6-7(5) 6-4 4-6 3-6") == 2

    def test_tiebreak_decider(self):
        assert get_winner("7-6(5) 6-7(3) 7-6(10)") == 1


class TestIsStraightSets:
    """Test detecting straight sets victories."""

    def test_two_set_straight(self):
        assert is_straight_sets("6-4 6-3") is True

    def test_three_set_straight(self):
        assert is_straight_sets("6-4 6-3 6-2") is True

    def test_not_straight_three(self):
        assert is_straight_sets("6-4 3-6 6-4") is False

    def test_not_straight_five(self):
        assert is_straight_sets("6-4 6-3 3-6 6-4") is False

    def test_lost_in_straights(self):
        """Player 1 lost in straight sets - still counts as straight sets."""
        assert is_straight_sets("4-6 3-6") is True


class TestHadTiebreak:
    """Test detecting tiebreaks."""

    def test_no_tiebreak(self):
        assert had_tiebreak("6-4 6-3") is False

    def test_one_tiebreak(self):
        assert had_tiebreak("6-4 7-6(5)") is True

    def test_multiple_tiebreaks(self):
        assert had_tiebreak("7-6(4) 6-7(3) 7-6(5)") is True

    def test_no_tiebreak_five_sets(self):
        assert had_tiebreak("6-4 3-6 6-4 4-6 6-3") is False
