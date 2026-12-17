#!/usr/bin/env python3
"""Wake the Cat entrypoint.

Ships the finished illustration (asset.png, committed beside this file) to
the grader output directory as entry.png. The picture is a hopeless alarm
clock trying everything to wake an impossibly sleepy orange cat, with no
text anywhere in the image.
"""

import os
import shutil
import sys
from pathlib import Path


def output_directory():
    """Return the directory the grader expects entry.png in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main():
    here = Path(__file__).resolve().parent
    source = here / "asset.png"
    if not source.is_file():
        print(f"missing asset: {source}", file=sys.stderr)
        return 1
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        print("copied image size mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
