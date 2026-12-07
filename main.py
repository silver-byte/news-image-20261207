#!/usr/bin/env python3
"""Publish the make.fun news image entry.

This program copies the repo's canonical `entry.png` render into an output
directory (from MAKEFUN_OUTPUT_DIR, defaulting to /output), verifying that the
file is a valid PNG and setting its permissions to 0644 before reporting how
many bytes were written.
"""

import os

PNG_HEADER = b"\x89PNG\r\n\x1a\n"


def copy_entry(src: str, dst: str) -> int:
    """Copy the entry PNG from `src` to `dst`, returning the byte count.

    Raises SystemExit if the source is not a valid PNG.
    """
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != PNG_HEADER:
        print(f"error: {src} is not a PNG", file=os.sys.stderr)
        raise SystemExit(1)
    out_dir = os.path.dirname(dst)
    os.makedirs(out_dir, exist_ok=True)
    fd = os.open(dst, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)
    print(f"copied {len(data)} bytes to {dst}")
    return len(data)


def main() -> int:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out, "entry.png")
    copy_entry(src, dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
