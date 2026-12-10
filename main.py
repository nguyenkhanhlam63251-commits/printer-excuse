"""One-line competition entry: writes the entry line to /output/entry.txt."""

import pathlib

LINE = "The printer smelled my deadline, swallowed the last page, and is now holding it hostage until I apologise for all the paper jams I blamed on it."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
(pathlib.Path("/output") / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"{LINE} ({len(LINE)} chars)")
