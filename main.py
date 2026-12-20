"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """The lettuce has gone liquid, the jam has a civilization, and you have chosen this hour to confront it. I am just the witness. The light is for you, not me."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
