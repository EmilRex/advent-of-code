from collections import Counter
from pathlib import Path

import typer

PATTERN = {key: idx for idx, key in enumerate(list("roygbv"))}


def get_distance(start, position):
    distance = PATTERN[position] - PATTERN[start]
    if distance <= 0:
        distance += 6
    return distance


def main(path: str = Path(__file__).parent / "example.txt"):

    with open(path, "r") as fh:
        program = list(fh.read().strip())

    start = "r"
    traveled = 0

    for idx, position in enumerate(program):
        distance = get_distance(start, position)
        print(f"[Step {idx + 1}] {start} -> {position} {distance}")

        # Reset
        traveled += distance
        start = position

    print(f"Total distance traveled: {traveled}")


def rearrange(path: str = Path(__file__).parent / "example.txt"):

    with open(path, "r") as fh:
        program = Counter(list(fh.read().strip()))

    start = "r"
    available = set(program.keys())
    traveled = 0

    while available:
        # Find the next target
        distances = {get_distance(start, position): position for position in available}
        target_distance = max(distances.keys())
        target_key = distances[target_distance]

        # Add jump distance plus 6 * remaining
        traveled += target_distance + 6 * (program[target_key] - 1)

        print(
            f"Moving ({target_distance} + 6 * {(program[target_key] - 1)}) from {start} to {target_key}"
        )

        # Reset
        start = target_key
        available.remove(target_key)

    print(f"Total distance traveled: {traveled}")


if __name__ == "__main__":
    # typer.run(main)
    typer.run(rearrange)
