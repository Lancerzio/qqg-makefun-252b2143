"""Write the rice cooker's one-line entry for the judge."""

from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
LINE = (
    "I’ve kept your rice warm through three breakups. "
    "Touch my nonstick with that fork again and make it four."
)

ENTRY_PATH.write_bytes(LINE.encode("utf-8"))
