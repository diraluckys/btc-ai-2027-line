"""One Line for 2027: Bitcoin and AI — make.fun bounty entry.

One honest, checkable line, under 200 characters: an AI agent earning and
spending its own bitcoin in 2027. Writes the line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt), falling back to ./entry.txt.
"""

import os

ENTRY = (
    "Sometime in 2027 an AI agent will earn bitcoin into a wallet only it "
    "controls and spend it without asking anyone — and the whole fortune "
    "will be about eleven dollars."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
