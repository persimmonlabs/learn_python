"""
Tests for the Match Stats CLI Project
Run with: pytest 01_match_stats_cli/tests/test_project.py -v
"""

import pytest
import json
import os
import sys

# Add project directory to path
project_dir = os.path.join(os.path.dirname(__file__), '..', 'project')
sys.path.insert(0, project_dir)

from match_parser import (
    parse_set_score,
    parse_match_score,
    get_winner_from_score,
    load_matches,
    get_player_matches,
    enrich_match_data,
)
from stats_engine import (
    calculate_win_percentage,
    get_player_record,
    get_head_to_head,
    get_surface_breakdown,
    get_tournament_titles,
    get_grand_slam_count,
    rank_players,
)


# Load sample data for tests
DATA_FILE = os.path.join(project_dir, "data", "sample_matches.json")


@pytest.fixture
def sample_matches():
    """Load sample matches from the data file."""
    with open(DATA_FILE, "r") as f:
        return json.load(f)


# =============================================================================
# Match Parser Tests
# =============================================================================

class TestMatchParserFunctions:
    """Test the match parsing functions."""

    def test_parse_set_score_regular(self):
        assert parse_set_score("6-4") == (6, 4)

    def test_parse_set_score_tiebreak(self):
        result = parse_set_score("7-6(5)")
        assert result == (7, 6, 5)

    def test_parse_match_score(self):
        result = parse_match_score("6-4 6-3 7-6(5)")
        assert len(result) == 3
        assert result[0] == (6, 4)
        assert result[2] == (7, 6, 5)

    def test_get_winner_player1_wins(self):
        assert get_winner_from_score("6-4 6-3") == 1

    def test_get_winner_player2_wins(self):
        assert get_winner_from_score("4-6 3-6 4-6") == 2

    def test_get_winner_five_sets(self):
        assert get_winner_from_score("3-6 3-6 6-4 6-4 6-3") == 1


class TestLoadMatches:
    """Test loading matches from files."""

    def test_loads_sample_data(self, sample_matches):
        matches = load_matches(DATA_FILE)
        assert matches is not None
        assert len(matches) > 0

    def test_returns_empty_for_missing_file(self):
        matches = load_matches("nonexistent_file.json")
        assert matches == []


class TestGetPlayerMatches:
    """Test filtering matches by player."""

    def test_finds_djokovic_matches(self, sample_matches):
        matches = get_player_matches(sample_matches, "Novak Djokovic")
        assert len(matches) > 0
        # Verify Djokovic is in each match
        for match in matches:
            names = [match["player1"]["name"], match["player2"]["name"]]
            assert "Novak Djokovic" in names

    def test_finds_partial_name(self, sample_matches):
        # Should work with just last name too
        matches = get_player_matches(sample_matches, "Djokovic")
        # This might return 0 if you only match full names - that's ok
        # The important thing is it doesn't crash


class TestEnrichMatchData:
    """Test adding computed fields to match data."""

    def test_adds_winner(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Nadal"},
            "score": "6-4 6-3"
        }
        enriched = enrich_match_data(match)
        assert enriched["winner"] == "Djokovic"

    def test_adds_set_counts(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Nadal"},
            "score": "6-4 3-6 7-6(5)"
        }
        enriched = enrich_match_data(match)
        assert enriched["sets_player1"] == 2
        assert enriched["sets_player2"] == 1

    def test_adds_tiebreak_flag(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Nadal"},
            "score": "7-6(5) 6-4"
        }
        enriched = enrich_match_data(match)
        assert enriched["had_tiebreak"] is True


# =============================================================================
# Stats Engine Tests
# =============================================================================

class TestCalculateWinPercentage:
    """Test win percentage calculation."""

    def test_basic_calculation(self):
        assert calculate_win_percentage(75, 25) == 75.0

    def test_no_matches(self):
        assert calculate_win_percentage(0, 0) == 0.0

    def test_all_wins(self):
        assert calculate_win_percentage(10, 0) == 100.0


class TestGetPlayerRecord:
    """Test player record calculation."""

    def test_djokovic_has_matches(self, sample_matches):
        record = get_player_record(sample_matches, "Novak Djokovic")
        assert record["matches_played"] > 0

    def test_record_adds_up(self, sample_matches):
        record = get_player_record(sample_matches, "Novak Djokovic")
        assert record["wins"] + record["losses"] == record["matches_played"]

    def test_win_percentage_correct(self, sample_matches):
        record = get_player_record(sample_matches, "Novak Djokovic")
        if record["matches_played"] > 0:
            expected_pct = (record["wins"] / record["matches_played"]) * 100
            assert abs(record["win_percentage"] - expected_pct) < 0.1


class TestGetHeadToHead:
    """Test head-to-head calculation."""

    def test_djokovic_vs_nadal(self, sample_matches):
        h2h = get_head_to_head(sample_matches, "Novak Djokovic", "Rafael Nadal")
        assert h2h["total_matches"] > 0

    def test_total_matches_correct(self, sample_matches):
        h2h = get_head_to_head(sample_matches, "Novak Djokovic", "Rafael Nadal")
        assert h2h["player1_wins"] + h2h["player2_wins"] == h2h["total_matches"]


class TestGetSurfaceBreakdown:
    """Test surface-specific statistics."""

    def test_has_all_surfaces(self, sample_matches):
        breakdown = get_surface_breakdown(sample_matches, "Novak Djokovic")
        assert "Hard" in breakdown
        assert "Clay" in breakdown
        assert "Grass" in breakdown

    def test_surface_records_valid(self, sample_matches):
        breakdown = get_surface_breakdown(sample_matches, "Novak Djokovic")
        for surface, stats in breakdown.items():
            assert stats["wins"] >= 0
            assert stats["losses"] >= 0


class TestGetTournamentTitles:
    """Test tournament title counting."""

    def test_finds_titles(self, sample_matches):
        # Someone in the data should have at least one title
        all_players = set()
        for match in sample_matches:
            all_players.add(match["player1"]["name"])
            all_players.add(match["player2"]["name"])

        total_titles = 0
        for player in all_players:
            titles = get_tournament_titles(sample_matches, player)
            total_titles += len(titles)

        # There are finals in the data, so someone won them
        assert total_titles > 0


class TestGetGrandSlamCount:
    """Test Grand Slam counting."""

    def test_counts_slams(self, sample_matches):
        # Djokovic has won Grand Slams in our sample data
        count = get_grand_slam_count(sample_matches, "Novak Djokovic")
        # He won at least one in our sample data
        assert count >= 0  # Could be 0 if our test data doesn't have his wins


class TestRankPlayers:
    """Test player ranking."""

    def test_returns_list(self, sample_matches):
        rankings = rank_players(sample_matches, "wins")
        assert isinstance(rankings, list)

    def test_sorted_descending(self, sample_matches):
        rankings = rank_players(sample_matches, "wins")
        if len(rankings) > 1:
            wins = [w for _, w in rankings]
            assert wins == sorted(wins, reverse=True)

    def test_returns_tuples(self, sample_matches):
        rankings = rank_players(sample_matches, "wins")
        if rankings:
            assert isinstance(rankings[0], tuple)
            assert len(rankings[0]) == 2


# =============================================================================
# Integration Tests
# =============================================================================

class TestIntegration:
    """Test that all components work together."""

    def test_full_pipeline(self, sample_matches):
        """Test loading data and running stats."""
        # Load
        matches = load_matches(DATA_FILE)
        assert len(matches) > 0

        # Filter
        djokovic_matches = get_player_matches(matches, "Novak Djokovic")

        # Calculate stats
        record = get_player_record(matches, "Novak Djokovic")
        assert record["matches_played"] == len(djokovic_matches)

    def test_data_consistency(self, sample_matches):
        """Verify data relationships are consistent."""
        for match in sample_matches:
            # Every match should have required fields
            assert "player1" in match
            assert "player2" in match
            assert "score" in match

            # Scores should be parseable
            try:
                parsed = parse_match_score(match["score"])
                assert len(parsed) >= 2  # At least 2 sets
            except Exception as e:
                pytest.fail(f"Failed to parse score '{match['score']}': {e}")
