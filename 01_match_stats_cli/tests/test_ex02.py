"""
Tests for Exercise 2: Build Match Dictionaries
Run with: pytest 01_match_stats_cli/tests/test_ex02.py -v
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'exercises'))

from ex02_match_dict import (
    create_player_dict,
    create_match_dict,
    get_match_winner_name,
    get_player_from_match,
    did_player_win,
    get_opponent_name,
    filter_matches_by_surface,
    filter_matches_by_player,
    count_wins_and_losses,
)


class TestCreatePlayerDict:
    """Test creating player dictionaries."""

    def test_creates_dict(self):
        result = create_player_dict("Novak Djokovic", "SRB", 1)
        assert isinstance(result, dict)

    def test_has_correct_keys(self):
        result = create_player_dict("Novak Djokovic", "SRB", 1)
        assert "name" in result
        assert "country" in result
        assert "ranking" in result

    def test_has_correct_values(self):
        result = create_player_dict("Rafael Nadal", "ESP", 2)
        assert result["name"] == "Rafael Nadal"
        assert result["country"] == "ESP"
        assert result["ranking"] == 2


class TestCreateMatchDict:
    """Test creating match dictionaries."""

    def test_creates_dict(self):
        p1 = create_player_dict("Djokovic", "SRB", 1)
        p2 = create_player_dict("Alcaraz", "ESP", 2)
        result = create_match_dict(p1, p2, "6-4 6-3", "ATP Finals", "Hard", "Final")
        assert isinstance(result, dict)

    def test_has_required_keys(self):
        p1 = create_player_dict("Djokovic", "SRB", 1)
        p2 = create_player_dict("Alcaraz", "ESP", 2)
        result = create_match_dict(p1, p2, "6-4 6-3", "ATP Finals", "Hard", "Final")

        assert "player1" in result
        assert "player2" in result
        assert "score" in result
        assert "tournament" in result
        assert "surface" in result
        assert "round" in result
        assert "winner" in result

    def test_player1_wins(self):
        p1 = create_player_dict("Djokovic", "SRB", 1)
        p2 = create_player_dict("Alcaraz", "ESP", 2)
        result = create_match_dict(p1, p2, "6-4 6-3", "ATP Finals", "Hard", "Final")
        assert result["winner"] == "Djokovic"

    def test_player2_wins(self):
        p1 = create_player_dict("Djokovic", "SRB", 1)
        p2 = create_player_dict("Alcaraz", "ESP", 2)
        result = create_match_dict(p1, p2, "4-6 3-6", "ATP Finals", "Hard", "Final")
        assert result["winner"] == "Alcaraz"

    def test_three_set_winner(self):
        p1 = create_player_dict("Sinner", "ITA", 3)
        p2 = create_player_dict("Medvedev", "RUS", 4)
        result = create_match_dict(p1, p2, "6-4 3-6 7-6(5)", "Miami", "Hard", "Final")
        assert result["winner"] == "Sinner"


class TestGetMatchWinnerName:
    """Test extracting winner name from match dict."""

    def test_gets_winner(self):
        match = {
            "winner": "Djokovic",
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Alcaraz"}
        }
        assert get_match_winner_name(match) == "Djokovic"


class TestGetPlayerFromMatch:
    """Test finding player info in match dict."""

    def test_finds_player1(self):
        match = {
            "player1": {"name": "Djokovic", "country": "SRB", "ranking": 1},
            "player2": {"name": "Alcaraz", "country": "ESP", "ranking": 2}
        }
        result = get_player_from_match(match, "Djokovic")
        assert result["name"] == "Djokovic"
        assert result["country"] == "SRB"

    def test_finds_player2(self):
        match = {
            "player1": {"name": "Djokovic", "country": "SRB", "ranking": 1},
            "player2": {"name": "Alcaraz", "country": "ESP", "ranking": 2}
        }
        result = get_player_from_match(match, "Alcaraz")
        assert result["name"] == "Alcaraz"

    def test_returns_none_for_unknown(self):
        match = {
            "player1": {"name": "Djokovic", "country": "SRB", "ranking": 1},
            "player2": {"name": "Alcaraz", "country": "ESP", "ranking": 2}
        }
        result = get_player_from_match(match, "Federer")
        assert result is None


class TestDidPlayerWin:
    """Test checking if specific player won."""

    def test_winner_returns_true(self):
        match = {"winner": "Djokovic"}
        assert did_player_win(match, "Djokovic") is True

    def test_loser_returns_false(self):
        match = {"winner": "Djokovic"}
        assert did_player_win(match, "Alcaraz") is False


class TestGetOpponentName:
    """Test getting opponent's name."""

    def test_player1_opponent(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Alcaraz"}
        }
        assert get_opponent_name(match, "Djokovic") == "Alcaraz"

    def test_player2_opponent(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Alcaraz"}
        }
        assert get_opponent_name(match, "Alcaraz") == "Djokovic"

    def test_unknown_player(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Alcaraz"}
        }
        assert get_opponent_name(match, "Federer") is None


class TestFilterMatchesBySurface:
    """Test filtering matches by surface."""

    def test_filters_hard(self):
        matches = [
            {"surface": "Hard", "tournament": "US Open"},
            {"surface": "Clay", "tournament": "French Open"},
            {"surface": "Hard", "tournament": "Australian Open"}
        ]
        result = filter_matches_by_surface(matches, "Hard")
        assert len(result) == 2
        assert all(m["surface"] == "Hard" for m in result)

    def test_filters_clay(self):
        matches = [
            {"surface": "Hard", "tournament": "US Open"},
            {"surface": "Clay", "tournament": "French Open"},
            {"surface": "Clay", "tournament": "Rome"}
        ]
        result = filter_matches_by_surface(matches, "Clay")
        assert len(result) == 2

    def test_no_matches_on_surface(self):
        matches = [
            {"surface": "Hard", "tournament": "US Open"},
            {"surface": "Hard", "tournament": "Australian Open"}
        ]
        result = filter_matches_by_surface(matches, "Grass")
        assert len(result) == 0


class TestFilterMatchesByPlayer:
    """Test filtering matches by player."""

    def test_finds_player1_matches(self):
        matches = [
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}},
            {"player1": {"name": "Federer"}, "player2": {"name": "Nadal"}},
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Sinner"}}
        ]
        result = filter_matches_by_player(matches, "Djokovic")
        assert len(result) == 2

    def test_finds_player2_matches(self):
        matches = [
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}},
            {"player1": {"name": "Federer"}, "player2": {"name": "Nadal"}},
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Sinner"}}
        ]
        result = filter_matches_by_player(matches, "Nadal")
        assert len(result) == 2

    def test_no_matches(self):
        matches = [
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}}
        ]
        result = filter_matches_by_player(matches, "Alcaraz")
        assert len(result) == 0


class TestCountWinsAndLosses:
    """Test counting wins and losses."""

    def test_all_wins(self):
        matches = [
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}, "winner": "Djokovic"},
            {"player1": {"name": "Federer"}, "player2": {"name": "Djokovic"}, "winner": "Djokovic"},
        ]
        wins, losses = count_wins_and_losses(matches, "Djokovic")
        assert wins == 2
        assert losses == 0

    def test_all_losses(self):
        matches = [
            {"player1": {"name": "Djokovic"}, "player2": {"name": "Nadal"}, "winner": "Nadal"},
            {"player1": {"name": "Federer"}, "player2": {"name": "Nadal"}, "winner": "Federer"},
        ]
        wins, losses = count_wins_and_losses(matches, "Nadal")
        assert wins == 1
        assert losses == 1

    def test_mixed_results(self):
        matches = [
            {"player1": {"name": "A"}, "player2": {"name": "B"}, "winner": "A"},
            {"player1": {"name": "A"}, "player2": {"name": "C"}, "winner": "C"},
            {"player1": {"name": "D"}, "player2": {"name": "A"}, "winner": "A"},
            {"player1": {"name": "E"}, "player2": {"name": "F"}, "winner": "E"},  # A not in this
        ]
        wins, losses = count_wins_and_losses(matches, "A")
        assert wins == 2
        assert losses == 1
