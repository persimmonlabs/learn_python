"""
Tests for Exercise 4: Statistics Calculator
Run with: pytest 01_match_stats_cli/tests/test_ex04.py -v
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'exercises'))

from ex04_stats_calculator import (
    calculate_win_percentage,
    get_player_stats,
    get_head_to_head,
    get_surface_stats,
    get_tournament_performance,
    get_tiebreak_record,
    rank_players_by_wins,
    format_player_report,
    format_h2h_report,
)


@pytest.fixture
def sample_matches():
    """Generate sample match data for testing."""
    return [
        # Djokovic vs Nadal matches
        {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}, "winner": "Djokovic",
         "score": "6-4 6-3", "tournament": "Wimbledon", "surface": "Grass", "round": "Final"},
        {"player1": {"name": "Nadal"}, "player2": {"name": "Djokovic"}, "winner": "Nadal",
         "score": "6-4 6-3 6-2", "tournament": "French Open", "surface": "Clay", "round": "Final"},
        {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}, "winner": "Djokovic",
         "score": "7-6(5) 6-3", "tournament": "US Open", "surface": "Hard", "round": "Semifinal"},

        # Djokovic vs Alcaraz
        {"player1": {"name": "Djokovic"}, "player2": {"name": "Alcaraz"}, "winner": "Alcaraz",
         "score": "4-6 7-6(7) 4-6", "tournament": "Wimbledon", "surface": "Grass", "round": "Final"},
        {"player1": {"name": "Alcaraz"}, "player2": {"name": "Djokovic"}, "winner": "Djokovic",
         "score": "3-6 6-4 4-6", "tournament": "ATP Finals", "surface": "Hard", "round": "Semifinal"},

        # Other matches
        {"player1": {"name": "Sinner"}, "player2": {"name": "Medvedev"}, "winner": "Sinner",
         "score": "6-3 6-4 6-2", "tournament": "Australian Open", "surface": "Hard", "round": "Final"},
        {"player1": {"name": "Alcaraz"}, "player2": {"name": "Sinner"}, "winner": "Alcaraz",
         "score": "6-4 6-4", "tournament": "Indian Wells", "surface": "Hard", "round": "Final"},
        {"player1": {"name": "Nadal"}, "player2": {"name": "Sinner"}, "winner": "Nadal",
         "score": "6-7(3) 6-4 6-1", "tournament": "French Open", "surface": "Clay", "round": "Quarterfinal"},
    ]


class TestCalculateWinPercentage:
    """Test win percentage calculation."""

    def test_standard_percentage(self):
        result = calculate_win_percentage(80, 20)
        assert result == 80.0

    def test_no_matches(self):
        result = calculate_win_percentage(0, 0)
        assert result == 0.0

    def test_all_wins(self):
        result = calculate_win_percentage(10, 0)
        assert result == 100.0

    def test_all_losses(self):
        result = calculate_win_percentage(0, 10)
        assert result == 0.0

    def test_decimal_result(self):
        result = calculate_win_percentage(3, 1)
        assert result == 75.0


class TestGetPlayerStats:
    """Test comprehensive player statistics."""

    def test_djokovic_stats(self, sample_matches):
        stats = get_player_stats(sample_matches, "Djokovic")

        assert stats["name"] == "Djokovic"
        assert stats["matches_played"] == 5
        assert stats["wins"] == 3
        assert stats["losses"] == 2

    def test_win_percentage_calculated(self, sample_matches):
        stats = get_player_stats(sample_matches, "Djokovic")
        assert stats["win_percentage"] == 60.0

    def test_titles_counted(self, sample_matches):
        stats = get_player_stats(sample_matches, "Djokovic")
        # Djokovic won 1 final (Wimbledon vs Nadal)
        assert stats["titles"] == 1

    def test_unknown_player(self, sample_matches):
        stats = get_player_stats(sample_matches, "Federer")
        assert stats["matches_played"] == 0
        assert stats["wins"] == 0


class TestGetHeadToHead:
    """Test head-to-head record calculation."""

    def test_djokovic_vs_nadal(self, sample_matches):
        h2h = get_head_to_head(sample_matches, "Djokovic", "Nadal")

        assert h2h["player1"] == "Djokovic"
        assert h2h["player2"] == "Nadal"
        assert h2h["total_matches"] == 3
        assert h2h["player1_wins"] == 2
        assert h2h["player2_wins"] == 1

    def test_reversed_order(self, sample_matches):
        """Should work regardless of player order."""
        h2h = get_head_to_head(sample_matches, "Nadal", "Djokovic")

        assert h2h["player1"] == "Nadal"
        assert h2h["player2"] == "Djokovic"
        assert h2h["total_matches"] == 3
        assert h2h["player1_wins"] == 1
        assert h2h["player2_wins"] == 2

    def test_no_matches(self, sample_matches):
        h2h = get_head_to_head(sample_matches, "Federer", "Murray")
        assert h2h["total_matches"] == 0


class TestGetSurfaceStats:
    """Test surface-specific statistics."""

    def test_djokovic_surfaces(self, sample_matches):
        stats = get_surface_stats(sample_matches, "Djokovic")

        assert "Hard" in stats
        assert "Clay" in stats
        assert "Grass" in stats

    def test_clay_stats(self, sample_matches):
        stats = get_surface_stats(sample_matches, "Nadal")
        # Nadal played on clay: 1 win (French Open final), 0 losses
        # Plus the quarterfinal vs Sinner
        assert stats["Clay"]["wins"] == 2

    def test_win_percentage_per_surface(self, sample_matches):
        stats = get_surface_stats(sample_matches, "Djokovic")
        # Verify win percentages are calculated
        for surface, surface_stats in stats.items():
            if surface_stats["wins"] + surface_stats["losses"] > 0:
                assert "win_pct" in surface_stats


class TestGetTournamentPerformance:
    """Test tournament-specific performance."""

    def test_wimbledon_performance(self, sample_matches):
        perf = get_tournament_performance(sample_matches, "Djokovic", "Wimbledon")

        assert perf["tournament"] == "Wimbledon"
        assert perf["matches_played"] == 2
        assert perf["wins"] == 1
        assert perf["losses"] == 1

    def test_finals_and_titles(self, sample_matches):
        perf = get_tournament_performance(sample_matches, "Sinner", "Australian Open")
        assert perf["titles"] == 1
        assert perf["finals"] == 1


class TestGetTiebreakRecord:
    """Test tiebreak record calculation."""

    def test_finds_tiebreaks(self, sample_matches):
        record = get_tiebreak_record(sample_matches, "Djokovic")
        # Djokovic had tiebreaks in: US Open (7-6(5)), Wimbledon (7-6(7)), ATP Finals
        assert record["tiebreaks_played"] > 0

    def test_counts_wins_and_losses(self, sample_matches):
        record = get_tiebreak_record(sample_matches, "Djokovic")
        assert record["tiebreaks_won"] + record["tiebreaks_lost"] == record["tiebreaks_played"]


class TestRankPlayersByWins:
    """Test player ranking by wins."""

    def test_returns_top_n(self, sample_matches):
        ranking = rank_players_by_wins(sample_matches, top_n=3)
        assert len(ranking) == 3

    def test_sorted_by_wins(self, sample_matches):
        ranking = rank_players_by_wins(sample_matches, top_n=5)
        wins = [w for _, w in ranking]
        assert wins == sorted(wins, reverse=True)

    def test_returns_tuples(self, sample_matches):
        ranking = rank_players_by_wins(sample_matches, top_n=3)
        for item in ranking:
            assert isinstance(item, tuple)
            assert len(item) == 2


class TestFormatPlayerReport:
    """Test report formatting."""

    def test_contains_name(self):
        stats = {
            "name": "Djokovic",
            "matches_played": 75,
            "wins": 65,
            "losses": 10,
            "win_percentage": 86.67,
            "titles": 5
        }
        report = format_player_report(stats)
        assert "Djokovic" in report

    def test_contains_record(self):
        stats = {
            "name": "Djokovic",
            "matches_played": 75,
            "wins": 65,
            "losses": 10,
            "win_percentage": 86.67,
            "titles": 5
        }
        report = format_player_report(stats)
        assert "65" in report
        assert "10" in report

    def test_contains_win_percentage(self):
        stats = {
            "name": "Djokovic",
            "matches_played": 75,
            "wins": 65,
            "losses": 10,
            "win_percentage": 86.67,
            "titles": 5
        }
        report = format_player_report(stats)
        assert "86" in report or "87" in report  # Allow rounding


class TestFormatH2HReport:
    """Test head-to-head report formatting."""

    def test_basic_format(self):
        h2h = {
            "player1": "Djokovic",
            "player2": "Nadal",
            "player1_wins": 30,
            "player2_wins": 29,
            "total_matches": 59
        }
        report = format_h2h_report(h2h)

        assert "Djokovic" in report
        assert "Nadal" in report
        assert "30" in report
        assert "29" in report
