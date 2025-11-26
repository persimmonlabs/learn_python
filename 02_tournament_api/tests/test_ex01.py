"""
Tests for Exercise 1: Player Class
Run with: pytest 02_tournament_api/tests/test_ex01.py -v
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'exercises'))

from ex01_player_class import Player, compare_players


class TestPlayerCreation:
    """Test creating Player instances."""

    def test_create_basic_player(self):
        player = Player("Novak Djokovic", "SRB", 1)
        assert player.name == "Novak Djokovic"
        assert player.country == "SRB"
        assert player.ranking == 1

    def test_default_wins_losses(self):
        player = Player("Test", "TST", 10)
        assert player.wins == 0
        assert player.losses == 0

    def test_create_with_stats(self):
        player = Player("Nadal", "ESP", 5, wins=90, losses=20)
        assert player.wins == 90
        assert player.losses == 20


class TestPlayerWinRate:
    """Test win rate calculation."""

    def test_win_rate_basic(self):
        player = Player("Test", "TST", 1, wins=75, losses=25)
        assert player.win_rate() == 75.0

    def test_win_rate_no_matches(self):
        player = Player("Test", "TST", 1)
        assert player.win_rate() == 0.0

    def test_win_rate_all_wins(self):
        player = Player("Test", "TST", 1, wins=10, losses=0)
        assert player.win_rate() == 100.0

    def test_win_rate_decimal(self):
        player = Player("Test", "TST", 1, wins=1, losses=2)
        rate = player.win_rate()
        assert abs(rate - 33.33) < 0.1  # Approximately 33.33%


class TestPlayerRecordMethods:
    """Test recording wins and losses."""

    def test_record_win(self):
        player = Player("Test", "TST", 1, wins=5, losses=2)
        player.record_win()
        assert player.wins == 6
        assert player.losses == 2  # Unchanged

    def test_record_loss(self):
        player = Player("Test", "TST", 1, wins=5, losses=2)
        player.record_loss()
        assert player.losses == 3
        assert player.wins == 5  # Unchanged

    def test_multiple_records(self):
        player = Player("Test", "TST", 1)
        player.record_win()
        player.record_win()
        player.record_loss()
        assert player.wins == 2
        assert player.losses == 1


class TestPlayerTotalMatches:
    """Test total matches calculation."""

    def test_total_matches(self):
        player = Player("Test", "TST", 1, wins=80, losses=20)
        assert player.total_matches() == 100

    def test_total_matches_zero(self):
        player = Player("Test", "TST", 1)
        assert player.total_matches() == 0


class TestPlayerSummary:
    """Test summary generation."""

    def test_summary_contains_name(self):
        player = Player("Djokovic", "SRB", 1, wins=95, losses=15)
        summary = player.summary()
        assert "Djokovic" in summary

    def test_summary_contains_country(self):
        player = Player("Djokovic", "SRB", 1, wins=95, losses=15)
        summary = player.summary()
        assert "SRB" in summary

    def test_summary_contains_ranking(self):
        player = Player("Djokovic", "SRB", 1, wins=95, losses=15)
        summary = player.summary()
        assert "1" in summary

    def test_summary_contains_record(self):
        player = Player("Djokovic", "SRB", 1, wins=95, losses=15)
        summary = player.summary()
        assert "95" in summary
        assert "15" in summary


class TestPlayerUpdateRanking:
    """Test ranking updates."""

    def test_update_ranking(self):
        player = Player("Test", "TST", 5)
        player.update_ranking(3)
        assert player.ranking == 3

    def test_update_ranking_invalid(self):
        player = Player("Test", "TST", 5)
        with pytest.raises(ValueError):
            player.update_ranking(0)

    def test_update_ranking_negative(self):
        player = Player("Test", "TST", 5)
        with pytest.raises(ValueError):
            player.update_ranking(-1)


class TestPlayerStr:
    """Test string representation."""

    def test_str_format(self):
        player = Player("Nadal", "ESP", 5)
        result = str(player)
        assert "Nadal" in result
        assert "5" in result


class TestComparePlayers:
    """Test player comparison function."""

    def test_compare_by_win_rate(self):
        p1 = Player("A", "USA", 1, wins=90, losses=10)
        p2 = Player("B", "USA", 2, wins=80, losses=20)
        result = compare_players(p1, p2)
        assert "A" in result
        assert "better" in result.lower() or "higher" in result.lower()

    def test_compare_same_win_rate(self):
        p1 = Player("A", "USA", 1, wins=50, losses=50)
        p2 = Player("B", "USA", 5, wins=50, losses=50)
        result = compare_players(p1, p2)
        # Should compare by ranking when win rates are equal
        assert "A" in result or "ranking" in result.lower()
