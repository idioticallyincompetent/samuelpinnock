"""Rebuild index.json from the .md and .txt files in this folder. Run after adding or removing an entry."""
import json
import re
from pathlib import Path

folder = Path(__file__).parent
files = sorted(
    (p.name for p in folder.iterdir() if p.suffix in {".md", ".txt"} and re.match(r"\d{4}-\d{2}-\d{2}", p.name)),
    reverse=True,
)
(folder / "index.json").write_text(json.dumps(files, indent=2) + "\n", encoding="utf-8")
print(f"{len(files)} meditation(s) listed.")
