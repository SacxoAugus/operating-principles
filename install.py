"""Install only this skill for the current Codex user. Python 3.9+."""
import os
from pathlib import Path
from shutil import copytree

NAME = "operating-principles"
FILES = ("SKILL.md", "agents/openai.yaml", "LICENSE")
SOURCE = Path(__file__).resolve().parent / "skills" / NAME


def install():
    home = Path.home()
    codex = Path(os.environ.get("CODEX_HOME") or home / ".codex")
    target = home / ".agents" / "skills" / NAME
    for path in (target, codex / "skills" / NAME, home / ".codex" / "skills" / NAME):
        if path.exists() or path.is_symlink():
            raise FileExistsError(f"Existing installation or link at {path}. Update it at its source.")
    entries = list(SOURCE.rglob("*"))
    if (SOURCE.is_symlink() or any(p.is_symlink() for p in entries)
            or {p.relative_to(SOURCE).as_posix() for p in entries} != {*FILES, "agents"}
            or not all((SOURCE / f).is_file() for f in FILES)):
        raise ValueError("Unexpected skill contents. Check the source tree.")
    # copytree creates the destination exclusively and refuses an existing path.
    copytree(SOURCE, target)
    return target


if __name__ == "__main__":
    try:
        print(f"Installed {install()}")
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
