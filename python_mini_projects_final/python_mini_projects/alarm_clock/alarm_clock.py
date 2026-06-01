"""
Alarm Clock
-----------
A simple terminal-based countdown alarm that plays a sound when time is up.

Usage:
    python alarm_clock.py

Requirements:
    pip install playsound
"""

import time
from pathlib import Path
from playsound import playsound

CLEAR = "\033[2J"
CLEAR_AND_RETURN = "\033[H"
SOUND_FILE = Path(__file__).parent / "Alarm-sound.mp3"


def countdown(total_seconds: int) -> None:
    """
    Count down from total_seconds to zero, printing a live timer.

    Args:
        total_seconds: Number of seconds to count down from.
    """
    print(CLEAR)
    for elapsed in range(total_seconds + 1):
        remaining = total_seconds - elapsed
        minutes, seconds = divmod(remaining, 60)
        print(f"{CLEAR_AND_RETURN}⏰  Alarm rings in: {minutes:02d}:{seconds:02d}")
        if remaining > 0:
            time.sleep(1)


def ring_alarm() -> None:
    """Play the alarm sound."""
    if not SOUND_FILE.exists():
        print("🔔 ALARM! (sound file not found — add Alarm-sound.mp3 next to this script)")
        return
    playsound(str(SOUND_FILE))


def get_positive_int(prompt: str) -> int:
    """
    Prompt the user until a non-negative integer is entered.

    Args:
        prompt: Text to display to the user.

    Returns:
        A non-negative integer.
    """
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter a value of 0 or more.")
                continue
            return value
        except ValueError:
            print("Invalid input — please enter a whole number.")


def main() -> None:
    print("=== Alarm Clock ===")
    minutes = get_positive_int("Minutes to wait: ")
    seconds = get_positive_int("Seconds to wait: ")
    total = minutes * 60 + seconds

    if total == 0:
        print("Time is already up!")
        ring_alarm()
        return

    countdown(total)
    print(f"{CLEAR_AND_RETURN}🔔 ALARM! Time's up!")
    ring_alarm()


if __name__ == "__main__":
    main()
