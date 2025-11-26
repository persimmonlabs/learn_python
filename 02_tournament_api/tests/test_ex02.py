"""
Tests for Exercise 2: Match Class
Run with: pytest 02_tournament_api/tests/test_ex02.py -v
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'exercises'))

from ex01_player_class import Player
from ex02_match_class import Match, HeadToHead


@pytest.fixture
def djokovic():
    return Player("Djokovic", "SRB", 1)


@pytest.fixture
def nadal():
    return Player("Nadal", "ESP", 5)


@pytest.fixture
def sinner():
    return Player("Sinner", "ITA", 3)


class TestMatchCreation:
    """Test creating Match instances."""

    def test_create_match(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass", "Final")
        assert match.player1 == djokovic
        assert match.player2 == nadal
        assert match.tournament == "Wimbledon"
        assert match.surface == "Grass"
        assert match.round_name == "Final"

    def test_match_initially_no_result(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass")
        assert match.score is None
        assert match.winner is None


class TestMatchPlay:
    """Test recording match results."""

    def test_play_straight_sets(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass")
        match.play("6-4 6-3")
        assert match.score == "6-4 6-3"
        assert match.winner == djokovic

    def test_play_three_sets(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass")
        match.play("6-4 3-6 6-4")
        assert match.winner == djokovic

    def test_player2_wins(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass")
        match.play("4-6 3-6")
        assert match.winner == nadal

    def test_play_updates_player_records(self, djokovic, nadal):
        initial_wins = djokovic.wins
        initial_losses = nadal.losses

        match = Match(djokovic, nadal, "Wimbledon", "Grass")
        match.play("6-4 6-3")

        assert djokovic.wins == initial_wins + 1
        assert nadal.losses == initial_losses + 1


class TestMatchCountSets:
    """Test set counting."""

    def test_count_two_sets(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        match.score = "6-4 6-3"
        p1_sets, p2_sets = match._count_sets()
        assert p1_sets == 2
        assert p2_sets == 0

    def test_count_three_sets(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        match.score = "6-4 3-6 7-6(5)"
        p1_sets, p2_sets = match._count_sets()
        assert p1_sets == 2
        assert p2_sets == 1

    def test_count_five_sets(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        match.score = "6-4 3-6 6-4 4-6 6-3"
        p1_sets, p2_sets = match._count_sets()
        assert p1_sets == 3
        assert p2_sets == 2


class TestMatchUpset:
    """Test upset detection."""

    def test_no_upset_favorite_wins(self, djokovic, nadal):
        # Djokovic (rank 1) beats Nadal (rank 5) - not an upset
        match = Match(djokovic, nadal, "Test", "Hard")
        match.play("6-4 6-3")
        assert match.is_upset() is False

    def test_upset_underdog_wins(self, djokovic, nadal):
        # Nadal (rank 5) beats Djokovic (rank 1) - upset!
        match = Match(djokovic, nadal, "Test", "Hard")
        match.play("4-6 3-6")
        assert match.is_upset() is True


class TestMatchStraightSets:
    """Test straight sets detection."""

    def test_is_straight_sets(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        match.play("6-4 6-3")
        assert match.is_straight_sets() is True

    def test_not_straight_sets(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        match.play("6-4 3-6 6-4")
        assert match.is_straight_sets() is False

    def test_straight_sets_not_played(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        assert match.is_straight_sets() is False


class TestMatchTiebreak:
    """Test tiebreak detection."""

    def test_no_tiebreak(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        match.play("6-4 6-3")
        assert match.had_tiebreak() is False

    def test_has_tiebreak(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Test", "Hard")
        match.play("6-4 7-6(5)")
        assert match.had_tiebreak() is True


class TestMatchSummary:
    """Test summary generation."""

    def test_summary_not_played(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass", "Final")
        summary = match.summary()
        assert "Djokovic" in summary
        assert "Nadal" in summary
        assert "vs" in summary

    def test_summary_played(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass", "Final")
        match.play("6-4 6-3")
        summary = match.summary()
        assert "Djokovic" in summary
        assert "def" in summary.lower() or "beat" in summary.lower()
        assert "6-4" in summary


class TestMatchStr:
    """Test string representation."""

    def test_str(self, djokovic, nadal):
        match = Match(djokovic, nadal, "Wimbledon", "Grass")
        result = str(match)
        assert "Djokovic" in result
        assert "Nadal" in result


class TestHeadToHead:
    """Test head-to-head tracking."""

    def test_create_h2h(self, djokovic, nadal):
        h2h = HeadToHead(djokovic, nadal)
        assert h2h.summary() == "Djokovic vs Nadal: 0-0" or "0-0" in h2h.summary()

    def test_add_match(self, djokovic, nadal):
        h2h = HeadToHead(djokovic, nadal)

        match = Match(djokovic, nadal, "Test", "Hard")
        match.play("6-4 6-3")
        h2h.add_match(match)

        summary = h2h.summary()
        assert "1-0" in summary or "1" in summary

    def test_multiple_matches(self, djokovic, nadal):
        h2h = HeadToHead(djokovic, nadal)

        # Djokovic wins
        m1 = Match(djokovic, nadal, "Test", "Hard")
        m1.play("6-4 6-3")
        h2h.add_match(m1)

        # Nadal wins
        m2 = Match(Player("Djokovic", "SRB", 1), Player("Nadal", "ESP", 5), "Test", "Clay")
        m2.play("4-6 3-6")
        h2h.add_match(m2)

        summary = h2h.summary()
        # Should show 1-1 record
        assert "1-1" in summary or ("1" in summary and summary.count("1") >= 2)
