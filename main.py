"""Proud Cat, Obvious Crime Scene — wordless illustration entry.

Copies the bundled illustration (entry.png, 1024x1024) to /output/entry.png.
"""
import shutil
from pathlib import Path


def find_source() -> Path:
    """Locate entry.png next to this script, falling back to the CWD.

    The judge may run main.py from a different working directory than the
    repo root, so check the script's own directory first and only then
    the current directory.
    """
    candidates = [
        Path(__file__).resolve().parent / "entry.png",
        Path.cwd() / "entry.png",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"entry.png not found in {[str(c) for c in candidates]}")


def main() -> None:
    source = find_source()
    # Guard the contest limits before copying: PNG/JPEG, at most 1 MiB.
    if source.stat().st_size > 1024 * 1024:
        raise ValueError("entry.png exceeds the 1 MiB limit")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
