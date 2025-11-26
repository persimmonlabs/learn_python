"""
Tests for Exercise 3: Load Matches from JSON Files
Run with: pytest 01_match_stats_cli/tests/test_ex03.py -v
"""

import pytest
import json
import os
import tempfile
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'exercises'))

from ex03_load_matches import (
    load_json_file,
    save_json_file,
    load_matches_from_directory,
    validate_match_data,
    clean_match_data,
    get_unique_players,
    get_unique_tournaments,
    get_matches_by_tournament,
    merge_match_files,
)


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def sample_matches():
    """Sample match data for testing."""
    return [
        {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Nadal"},
            "score": "6-4 6-3",
            "tournament": "Wimbledon",
            "surface": "Grass"
        },
        {
            "player1": {"name": "Federer"},
            "player2": {"name": "Nadal"},
            "score": "6-4 3-6 6-4",
            "tournament": "US Open",
            "surface": "Hard"
        },
        {
            "player1": {"name": "Alcaraz"},
            "player2": {"name": "Sinner"},
            "score": "7-6(5) 6-4",
            "tournament": "Wimbledon",
            "surface": "Grass"
        }
    ]


class TestLoadJsonFile:
    """Test loading JSON files."""

    def test_loads_valid_json(self, temp_dir):
        # Create a test file
        filepath = os.path.join(temp_dir, "test.json")
        data = {"name": "Federer", "slams": 20}
        with open(filepath, "w") as f:
            json.dump(data, f)

        result = load_json_file(filepath)
        assert result == data

    def test_loads_list(self, temp_dir):
        filepath = os.path.join(temp_dir, "test.json")
        data = [1, 2, 3]
        with open(filepath, "w") as f:
            json.dump(data, f)

        result = load_json_file(filepath)
        assert result == [1, 2, 3]

    def test_returns_none_for_missing_file(self):
        result = load_json_file("definitely_does_not_exist.json")
        assert result is None


class TestSaveJsonFile:
    """Test saving JSON files."""

    def test_saves_dict(self, temp_dir):
        filepath = os.path.join(temp_dir, "output.json")
        data = {"name": "Nadal"}

        result = save_json_file(data, filepath)
        assert result is True

        # Verify file contents
        with open(filepath, "r") as f:
            saved = json.load(f)
        assert saved == data

    def test_saves_list(self, temp_dir):
        filepath = os.path.join(temp_dir, "output.json")
        data = [1, 2, 3]

        result = save_json_file(data, filepath)
        assert result is True

    def test_pretty_prints(self, temp_dir):
        filepath = os.path.join(temp_dir, "output.json")
        data = {"name": "Nadal", "ranking": 2}

        save_json_file(data, filepath, pretty=True)

        with open(filepath, "r") as f:
            content = f.read()
        # Pretty printed JSON should have newlines
        assert "\n" in content


class TestLoadMatchesFromDirectory:
    """Test loading all matches from a directory."""

    def test_loads_multiple_files(self, temp_dir, sample_matches):
        # Create two JSON files
        with open(os.path.join(temp_dir, "file1.json"), "w") as f:
            json.dump(sample_matches[:2], f)
        with open(os.path.join(temp_dir, "file2.json"), "w") as f:
            json.dump(sample_matches[2:], f)

        result = load_matches_from_directory(temp_dir)
        assert len(result) == 3

    def test_ignores_non_json(self, temp_dir, sample_matches):
        # Create JSON and non-JSON files
        with open(os.path.join(temp_dir, "matches.json"), "w") as f:
            json.dump(sample_matches, f)
        with open(os.path.join(temp_dir, "readme.txt"), "w") as f:
            f.write("not json")

        result = load_matches_from_directory(temp_dir)
        assert len(result) == 3

    def test_empty_directory(self, temp_dir):
        result = load_matches_from_directory(temp_dir)
        assert result == []


class TestValidateMatchData:
    """Test match data validation."""

    def test_valid_match(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Nadal"},
            "score": "6-4 6-3",
            "tournament": "Wimbledon"
        }
        assert validate_match_data(match) is True

    def test_missing_player1(self):
        match = {
            "player2": {"name": "Nadal"},
            "score": "6-4 6-3",
            "tournament": "Wimbledon"
        }
        assert validate_match_data(match) is False

    def test_missing_score(self):
        match = {
            "player1": {"name": "Djokovic"},
            "player2": {"name": "Nadal"},
            "tournament": "Wimbledon"
        }
        assert validate_match_data(match) is False

    def test_empty_dict(self):
        assert validate_match_data({}) is False


class TestCleanMatchData:
    """Test filtering to valid matches only."""

    def test_removes_invalid(self):
        matches = [
            {"player1": {"name": "A"}, "player2": {"name": "B"}, "score": "6-4", "tournament": "T"},
            {"player1": {"name": "C"}},  # Invalid
            {"player1": {"name": "D"}, "player2": {"name": "E"}, "score": "6-4", "tournament": "T"}
        ]
        result = clean_match_data(matches)
        assert len(result) == 2

    def test_all_valid(self):
        matches = [
            {"player1": {"name": "A"}, "player2": {"name": "B"}, "score": "6-4", "tournament": "T"},
            {"player1": {"name": "C"}, "player2": {"name": "D"}, "score": "6-4", "tournament": "T"}
        ]
        result = clean_match_data(matches)
        assert len(result) == 2

    def test_all_invalid(self):
        matches = [
            {"player1": {"name": "A"}},
            {"tournament": "T"}
        ]
        result = clean_match_data(matches)
        assert len(result) == 0


class TestGetUniquePlayers:
    """Test extracting unique player names."""

    def test_extracts_all_players(self, sample_matches):
        result = get_unique_players(sample_matches)
        assert "Djokovic" in result
        assert "Nadal" in result
        assert "Federer" in result
        assert "Alcaraz" in result
        assert "Sinner" in result

    def test_removes_duplicates(self, sample_matches):
        result = get_unique_players(sample_matches)
        # Nadal appears twice but should only be listed once
        assert result.count("Nadal") == 1

    def test_sorted(self, sample_matches):
        result = get_unique_players(sample_matches)
        assert result == sorted(result)

    def test_empty_list(self):
        result = get_unique_players([])
        assert result == []


class TestGetUniqueTournaments:
    """Test extracting unique tournament names."""

    def test_extracts_tournaments(self, sample_matches):
        result = get_unique_tournaments(sample_matches)
        assert "Wimbledon" in result
        assert "US Open" in result

    def test_removes_duplicates(self, sample_matches):
        result = get_unique_tournaments(sample_matches)
        assert result.count("Wimbledon") == 1

    def test_sorted(self, sample_matches):
        result = get_unique_tournaments(sample_matches)
        assert result == sorted(result)


class TestGetMatchesByTournament:
    """Test grouping matches by tournament."""

    def test_groups_correctly(self, sample_matches):
        result = get_matches_by_tournament(sample_matches)

        assert "Wimbledon" in result
        assert "US Open" in result
        assert len(result["Wimbledon"]) == 2
        assert len(result["US Open"]) == 1

    def test_empty_list(self):
        result = get_matches_by_tournament([])
        assert result == {}


class TestMergeMatchFiles:
    """Test merging multiple JSON files."""

    def test_merges_files(self, temp_dir, sample_matches):
        # Create two source files
        file1 = os.path.join(temp_dir, "file1.json")
        file2 = os.path.join(temp_dir, "file2.json")
        output = os.path.join(temp_dir, "merged.json")

        with open(file1, "w") as f:
            json.dump(sample_matches[:2], f)
        with open(file2, "w") as f:
            json.dump(sample_matches[2:], f)

        count = merge_match_files([file1, file2], output)

        assert count == 3
        assert os.path.exists(output)

        with open(output, "r") as f:
            merged = json.load(f)
        assert len(merged) == 3

    def test_skips_missing_files(self, temp_dir, sample_matches):
        file1 = os.path.join(temp_dir, "file1.json")
        output = os.path.join(temp_dir, "merged.json")

        with open(file1, "w") as f:
            json.dump(sample_matches, f)

        count = merge_match_files([file1, "nonexistent.json"], output)
        assert count == 3
