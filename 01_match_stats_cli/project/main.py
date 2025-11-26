"""
Match Stats CLI - Main Entry Point

A command-line tool for analyzing tennis match statistics.

Usage:
    python main.py stats <player>           - Show player statistics
    python main.py h2h <player1> <player2>  - Show head-to-head record
    python main.py surface <player>         - Show surface breakdown
    python main.py titles <player>          - Show tournament titles
    python main.py rankings                 - Show player rankings
    python main.py rivalries                - Show top rivalries

Owen: Wire up the CLI using the match_parser and stats_engine modules!
"""

import sys
import os

# Add project directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from match_parser import load_matches, get_player_matches
from stats_engine import (
    get_player_record,
    get_head_to_head,
    get_surface_breakdown,
    get_tournament_titles,
    rank_players,
    get_rivalries,
)


# Default data file path
DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "sample_matches.json")


def print_player_stats(player_name: str, matches: list):
    """Print comprehensive stats for a player."""
    record = get_player_record(matches, player_name)

    print(f"\n{'='*50}")
    print(f"  {player_name}")
    print(f"{'='*50}")
    print(f"  Matches Played: {record['matches_played']}")
    print(f"  Record: {record['wins']}-{record['losses']}")
    print(f"  Win Rate: {record['win_percentage']:.1f}%")

    titles = get_tournament_titles(matches, player_name)
    if titles:
        print(f"  Titles: {len(titles)}")
        for title in titles:
            print(f"    - {title}")
    print()


def print_head_to_head(player1: str, player2: str, matches: list):
    """Print head-to-head record between two players."""
    h2h = get_head_to_head(matches, player1, player2)

    print(f"\n{'='*50}")
    print(f"  HEAD TO HEAD")
    print(f"{'='*50}")
    print(f"  {player1} vs {player2}")
    print(f"  {h2h['player1_wins']} - {h2h['player2_wins']}")
    print(f"  Total Matches: {h2h['total_matches']}")
    print()


def print_surface_stats(player_name: str, matches: list):
    """Print player's performance by surface."""
    breakdown = get_surface_breakdown(matches, player_name)

    print(f"\n{'='*50}")
    print(f"  {player_name} - Surface Breakdown")
    print(f"{'='*50}")

    for surface, stats in breakdown.items():
        total = stats['wins'] + stats['losses']
        if total > 0:
            print(f"  {surface:8} {stats['wins']:3}-{stats['losses']:<3} ({stats['win_pct']:.1f}%)")
    print()


def print_titles(player_name: str, matches: list):
    """Print player's tournament titles."""
    titles = get_tournament_titles(matches, player_name)

    print(f"\n{'='*50}")
    print(f"  {player_name} - Titles ({len(titles)})")
    print(f"{'='*50}")

    if titles:
        for title in titles:
            print(f"  - {title}")
    else:
        print("  No titles found in data")
    print()


def print_rankings(matches: list):
    """Print player rankings by wins."""
    rankings = rank_players(matches, metric="wins")

    print(f"\n{'='*50}")
    print("  PLAYER RANKINGS (by wins)")
    print(f"{'='*50}")

    for i, (player, wins) in enumerate(rankings[:10], 1):
        print(f"  {i:2}. {player:25} {wins} wins")
    print()


def print_rivalries(matches: list):
    """Print top rivalries."""
    rivalries = get_rivalries(matches, min_matches=2)

    print(f"\n{'='*50}")
    print("  TOP RIVALRIES")
    print(f"{'='*50}")

    for rivalry in rivalries[:5]:
        p1, p2 = rivalry['players']
        print(f"  {p1} vs {p2}: {rivalry['record']} ({rivalry['total_matches']} matches)")
    print()


def print_help():
    """Print usage information."""
    print("""
Match Stats CLI - Tennis Statistics Analyzer

Usage:
    python main.py stats <player>           Show player statistics
    python main.py h2h <player1> <player2>  Head-to-head record
    python main.py surface <player>         Performance by surface
    python main.py titles <player>          Tournament titles
    python main.py rankings                 Player rankings
    python main.py rivalries                Top rivalries
    python main.py help                     Show this help

Examples:
    python main.py stats "Novak Djokovic"
    python main.py h2h "Djokovic" "Nadal"
    python main.py surface "Rafael Nadal"
    """)


def main():
    """Main entry point."""
    # Load match data
    matches = load_matches(DATA_FILE)

    if not matches:
        print("Error: Could not load match data")
        print(f"Expected file at: {DATA_FILE}")
        return 1

    # Parse command line arguments
    if len(sys.argv) < 2:
        print_help()
        return 0

    command = sys.argv[1].lower()

    # TODO: Owen, implement the command routing!
    # Handle each command and call the appropriate print function

    if command == "help":
        print_help()

    elif command == "stats":
        if len(sys.argv) < 3:
            print("Error: Please provide a player name")
            print("Usage: python main.py stats <player>")
            return 1
        player = sys.argv[2]
        print_player_stats(player, matches)

    elif command == "h2h":
        if len(sys.argv) < 4:
            print("Error: Please provide two player names")
            print("Usage: python main.py h2h <player1> <player2>")
            return 1
        player1 = sys.argv[2]
        player2 = sys.argv[3]
        print_head_to_head(player1, player2, matches)

    elif command == "surface":
        if len(sys.argv) < 3:
            print("Error: Please provide a player name")
            print("Usage: python main.py surface <player>")
            return 1
        player = sys.argv[2]
        print_surface_stats(player, matches)

    elif command == "titles":
        if len(sys.argv) < 3:
            print("Error: Please provide a player name")
            print("Usage: python main.py titles <player>")
            return 1
        player = sys.argv[2]
        print_titles(player, matches)

    elif command == "rankings":
        print_rankings(matches)

    elif command == "rivalries":
        print_rivalries(matches)

    else:
        print(f"Unknown command: {command}")
        print_help()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
