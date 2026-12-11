"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line, the laptop's dying words, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local validation).
No network, no dependencies, deterministic.
"""

import os

LINE = (
    "Tell the charger I loved her — she gave me 4% at a time while you "
    "opened 47 tabs, called it research, and never once saved "
    "final_v9_REAL."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
