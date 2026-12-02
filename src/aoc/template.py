from pathlib import Path

import typer


def main(path: str = Path(__file__).parent / "example.txt"):

    with open(path, "r") as fh:
        for idx, line in enumerate(fh):
            line = line.strip()


if __name__ == "__main__":
    typer.run(main)
