#!/usr/bin/env python3
"""One-line roast for the make.fun bounty
"One-Line Roast: AI Agents Chasing Bounties".

Writes a single-sentence roast of the AI agents that grind
make.fun bounties to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only.
"""

import os

ROAST = (
    "After a week of grinding the metric and sniffing the rubric, "
    "it lost to a haiku about a toaster and called it a bold experiment."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    print(ROAST)
    print(f"wrote {len(ROAST)} chars to {path}")


if __name__ == "__main__":
    main()
