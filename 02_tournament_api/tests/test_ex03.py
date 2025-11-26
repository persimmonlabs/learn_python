"""
Tests for Exercise 3: Tournament Class
Run with: pytest 02_tournament_api/tests/test_ex03.py -v
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'exercises'))

from ex01_player_class import Player
from ex02_match_class import Match
from ex03_tournament_class import Tournament, generate_draw


@pytest.fixture
def players():
    return [
        Player("Djokovic", "SRB", 1),
        Player("Alcaraz", "ESP", 2),
        Player("Sinner", "ITA", 3),
        Player("Medvedev", "RUS", 4),
    ]


@pytest.fixture
def wimbledon():
    return Tournament("Wimbledon", "Grass", "Grand Slam")


class TestTournamentCreation:
    """Test creating tournaments."""

    def test_create_tournament(self):
        t = Tournament("Wimbledon", "Grass", "Grand Slam")
        assert t.name == "Wimbledon"
        assert t.surface == "Grass"
        assert t.category == "Grand Slam"

    def test_empty_players_and_matches(self, wimbledon):
        assert wimbledon.players == []
        assert wimbledon.matches == []

    def test_invalid_category(self):
        with pytest.raises(ValueError):
            Tournament("Test", "Hard", "Invalid Category")


class TestTournamentPlayers:
    """Test player management."""

    def test_add_player(self, wimbledon, players):
        result = wimbledon.add_player(players[0])
        assert result is True
        assert wimbledon.player_count() == 1

    def test_add_duplicate_player(self, wimbledon, players):
        wimbledon.add_player(players[0])
        result = wimbledon.add_player(players[0])
        assert result is False
        assert wimbledon.player_count() == 1

    def test_remove_player(self, wimbledon, players):
        wimbledon.add_player(players[0])
        result = wimbledon.remove_player(players[0])
        assert result is True
        assert wimbledon.player_count() == 0

    def test_remove_nonexistent_player(self, wimbledon, players):
        result = wimbledon.remove_player(players[0])
        assert result is False

    def test_get_player_by_name(self, wimbledon, players):
        wimbledon.add_player(players[0])
        found = wimbledon.get_player_by_name("Djokovic")
        assert found == players[0]

    def test_get_player_by_name_not_found(self, wimbledon):
        found = wimbledon.get_player_by_name("Unknown")
        assert found is None


class TestTournamentMatches:
    """Test match management."""

    def test_create_match(self, wimbledon, players):
        for p in players:
            wimbledon.add_player(p)

        match = wimbledon.create_match("Djokovic", "Alcaraz", "Final")
        assert match is not None
        assert match.player1.name == "Djokovic"
        assert match.player2.name == "Alcaraz"

    def test_create_match_unknown_player(self, wimbledon, players):
        wimbledon.add_player(players[0])
        match = wimbledon.create_match("Djokovic", "Unknown", "Final")
        assert match is None

    def test_record_result(self, wimbledon, players):
        for p in players:
            wimbledon.add_player(p)

        match = wimbledon.create_match("Djokovic", "Alcaraz", "Final")
        wimbledon.record_result(match, "6-4 6-3")
        assert match.score == "6-4 6-3"
        assert match.winner is not None


class TestTournamentQueries:
    """Test tournament queries."""

    def test_completed_matches(self, wimbledon, players):
        for p in players:
            wimbledon.add_player(p)

        m1 = wimbledon.create_match("Djokovic", "Alcaraz", "Semifinal")
        m2 = wimbledon.create_match("Sinner", "Medvedev", "Semifinal")
        wimbledon.record_result(m1, "6-4 6-3")

        completed = wimbledon.completed_matches()
        assert len(completed) == 1

    def test_pending_matches(self, wimbledon, players):
        for p in players:
            wimbledon.add_player(p)

        m1 = wimbledon.create_match("Djokovic", "Alcaraz", "Semifinal")
        m2 = wimbledon.create_match("Sinner", "Medvedev", "Semifinal")
        wimbledon.record_result(m1, "6-4 6-3")

        pending = wimbledon.pending_matches()
        assert len(pending) == 1

    def test_get_player_matches(self, wimbledon, players):
        for p in players:
            wimbledon.add_player(p)

        wimbledon.create_match("Djokovic", "Alcaraz", "Semifinal")
        wimbledon.create_match("Djokovic", "Sinner", "Final")
        wimbledon.create_match("Alcaraz", "Medvedev", "Quarterfinal")

        djokovic_matches = wimbledon.get_player_matches(players[0])
        assert len(djokovic_matches) == 2


class TestTournamentWinner:
    """Test tournament winner detection."""

    def test_get_winner(self, wimbledon, players):
        for p in players:
            wimbledon.add_player(p)

        final = wimbledon.create_match("Djokovic", "Alcaraz", "Final")
        wimbledon.record_result(final, "6-4 6-3")

        winner = wimbledon.get_winner()
        assert winner.name == "Djokovic"

    def test_no_winner_yet(self, wimbledon, players):
        for p in players:
            wimbledon.add_player(p)

        # No final played
        winner = wimbledon.get_winner()
        assert winner is None


class TestGenerateDraw:
    """Test draw generation."""

    def test_generate_four_player_draw(self, players):
        draw = generate_draw(players)
        assert len(draw) == 2  # 4 players = 2 first-round matches

    def test_seeding_correct(self, players):
        draw = generate_draw(players)
        # 1 vs 4, 2 vs 3
        names_match1 = {draw[0][0].name, draw[0][1].name}
        names_match2 = {draw[1][0].name, draw[1][1].name}

        assert {"Djokovic", "Medvedev"} == names_match1 or {"Djokovic", "Medvedev"} == names_match2
