#!/usr/bin/env python3
"""Writes one funny line: the funniest text a grandpa would send."""

import os

LINE = (
    "HELLO this is Grandpa. Day three: Grandma hid my good candy, so I hid her "
    "reading glasses. Neither of us is backing down. Come Sunday, bring pie, pick a side. -Grandpa"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
