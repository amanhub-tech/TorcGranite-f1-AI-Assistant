import json
from pathlib import Path

TIMELINE_FILE = (
    Path(__file__).parent.parent
    / "data"
    / "timeline_2026.json"
)

with open(TIMELINE_FILE, "r") as f:
    TIMELINE = json.load(f)


def get_nearest_lap(race_seconds):

    # Average lap ~ 80 sec
    lap = int(race_seconds / 80) + 1

    if lap < 1:
        lap = 1

    if lap > 68:
        lap = 68

    return lap


if __name__ == "__main__":

    test_seconds = 600

    lap = get_nearest_lap(
        test_seconds
    )

    print("Lap:", lap)
