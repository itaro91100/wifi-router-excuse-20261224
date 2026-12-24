# SPDX-License-Identifier: MIT
"""Write one deadpan router excuse to the entry output file."""

import os
from pathlib import Path

EXCUSE = (
    "Call dropped at 09:41: 47 smart bulbs voted on the "
    "2.4GHz band; your voice lost 46-1."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
