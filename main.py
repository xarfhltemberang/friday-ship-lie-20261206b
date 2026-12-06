import os
from pathlib import Path

LINE = "Staging's green, diff's tiny, and I'll be around anyway — pushing now; if prod disagrees, hotfix in five."

assert 1 <= len(LINE) <= 140

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
