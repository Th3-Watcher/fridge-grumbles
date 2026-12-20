"""Entry: one comedy line, make.fun competition entry.

"What the Fridge Grumbles at 2 AM" — one line, at most 139 characters,
written as the refrigerator's own complaint at 2 AM.
v2: trimmed to fit the 139-character gate while keeping the punchline turn.
"""
import os
from pathlib import Path

LINE = """The lettuce has gone liquid, the jam has a civilization, and you chose this hour. I am just the witness. The light is for you, not me."""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE.strip() + "\n", encoding="utf-8")
