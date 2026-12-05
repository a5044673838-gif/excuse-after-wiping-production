"""Write the excuse to /output/entry.txt.

Reads no network and no files outside this repository.
The output directory comes from MAKEFUN_OUTPUT_DIR, default /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Good news: the migration worked. Bad news: it worked on prod, the "
    "backup's from 2019, and the replica just got promoted."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
