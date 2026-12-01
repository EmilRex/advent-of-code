import math
from collections import defaultdict

import typer


def main(path: str):
    # total = 0
    counter = defaultdict(int)
    leaderboard = []

    with open(path, "r") as fh:
        for idx, line in enumerate(fh):
            line = int(line.strip())
            counter[line] += 1

            # Leaderboard


            # Code goes here
            # print(f"[{idx}] '{line}' - total: {total}")
    top = sorted(counter, key=lambda x: counter[x], reverse=False)[:3]
    print(top, math.prod(top))


if __name__ == "__main__":
    typer.run(main)
