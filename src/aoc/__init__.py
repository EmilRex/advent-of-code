import shutil
import subprocess
from datetime import datetime
from pathlib import Path

import typer

cli = typer.Typer()


@cli.command()
def bootstrap(
    year: str = datetime.now().strftime("%Y"), day: str = datetime.now().strftime("%d")
):
    """
    Bootstrap a new solution directory with template files.
    """
    path = Path("solutions") / year / day

    if path.exists():
        typer.echo(f"'{path}' already exists...")
        return

    typer.echo(f"Bootstrapping '{path}'...")

    # Create directory and files
    path.mkdir(parents=True, exist_ok=True)

    # Copy template.py to code.py
    template = Path(__file__).parent / "template.py"
    shutil.copy(template, path / "code.py")

    # Create empty files
    (path / "example.txt").touch()
    (path / "input.txt").touch()

    subprocess.run(["code", str(path / "code.py")], check=False)
