"""
Rock Paper Scissors
-------------------
A terminal-based Rock Paper Scissors game with score tracking.

Usage:
    python rock_paper_scissors.py
"""

import random
from enum import Enum


class Choice(Enum):
    ROCK = "rock"
    PAPER = "paper"
    SCISSORS = "scissors"


# Maps each choice to the choice it beats
BEATS: dict[Choice, Choice] = {
    Choice.ROCK: Choice.SCISSORS,
    Choice.PAPER: Choice.ROCK,
    Choice.SCISSORS: Choice.PAPER,
}


def get_computer_choice() -> Choice:
    """Return a random Choice for the computer."""
    return random.choice(list(Choice))


def get_user_choice() -> Choice | None:
    """
    Prompt the user for a choice.

    Returns:
        A Choice enum value, or None if the user wants to quit.
    """
    valid = {c.value for c in Choice} | {"q", "quit"}
    prompt = "Enter rock / paper / scissors  (or q to quit): "

    while True:
        raw = input(prompt).strip().lower()
        if raw in ("q", "quit"):
            return None
        try:
            return Choice(raw)
        except ValueError:
            print(f"  Invalid choice. Pick from: rock, paper, scissors")


def resolve_round(user: Choice, computer: Choice) -> str:
    """
    Determine the outcome of a single round.

    Args:
        user:     The user's choice.
        computer: The computer's choice.

    Returns:
        'win', 'lose', or 'tie'.
    """
    if user == computer:
        return "tie"
    if BEATS[user] == computer:
        return "win"
    return "lose"


def print_scoreboard(wins: int, losses: int, ties: int) -> None:
    """Print the current score."""
    total = wins + losses + ties
    print(f"\n  Score after {total} round{'s' if total != 1 else ''}:")
    print(f"  You {wins}  |  Computer {losses}  |  Ties {ties}\n")


def main() -> None:
    print("=== ✊✋✌️  Rock Paper Scissors ===\n")
    wins = losses = ties = 0

    while True:
        user_choice = get_user_choice()
        if user_choice is None:
            break

        computer_choice = get_computer_choice()
        outcome = resolve_round(user_choice, computer_choice)

        print(f"  Computer picked: {computer_choice.value}")

        if outcome == "win":
            print("  🎉 You win this round!")
            wins += 1
        elif outcome == "lose":
            print("  💀 You lose this round.")
            losses += 1
        else:
            print("  🤝 It's a tie.")
            ties += 1

        print_scoreboard(wins, losses, ties)

    print("Thanks for playing! Final score:")
    print_scoreboard(wins, losses, ties)
    print("Goodbye!")


if __name__ == "__main__":
    main()

      
