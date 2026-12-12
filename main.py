import os
from pathlib import Path

# One Line for 2027: Bitcoin and AI — one honest, checkable line, at most 200 chars.
PARTS = [
    "Sometime in 2027 an AI agent will earn bitcoin into a wallet only it controls",
    "and spend it without asking anyone \u2014 and the whole fortune will be about eleven dollars.",
]
TEXT = " ".join(PARTS)
assert TEXT == TEXT.strip() and 1 <= len(TEXT) <= 200
assert len(TEXT.encode("utf-8")) <= 200

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "entry.txt").write_text(TEXT, encoding="utf-8")
