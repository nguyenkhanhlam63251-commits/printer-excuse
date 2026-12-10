import pathlib

line = "The printer heard my deadline, swallowed the final page, and retired on the spot without giving notice."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
import os
os.chmod("/output", 0o755)
os.chmod("/output/entry.txt", 0o644)
