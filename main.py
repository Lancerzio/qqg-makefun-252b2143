from pathlib import Path

line = "I’ve kept your rice warm through three breakups. Touch my nonstick with that fork again and make it four."
Path("/output/entry.txt").write_bytes(line.encode("utf-8"))
