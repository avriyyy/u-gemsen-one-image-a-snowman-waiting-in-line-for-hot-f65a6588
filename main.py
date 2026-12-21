#!/usr/bin/env python3
"""Write the snowman coffee-queue picture to /output/entry.png.

The artwork ships in assets/entry.png (1024x1024 PNG). This program copies
it byte-for-byte to the output path the bounty harness expects, creating
the output directory first. Set OUTPUT_PATH to write somewhere else when
testing locally.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "assets" / "entry.png"
    if not source.is_file():
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1
    if source.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        print(f"artwork is not a PNG: {source}", file=sys.stderr)
        return 1

    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
