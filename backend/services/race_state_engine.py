import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "race_snapshots_2026.json"

with open(DATA_FILE, "r") as f:
    SNAPSHOTS = json.load(f)

def get_lap_state(lap_number: int):

    for snap in SNAPSHOTS:

        if snap["lap"] == lap_number:
            return snap

    return None


if __name__ == "__main__":

    state = get_lap_state(20)

    print(state)

