"""Write the one-line entry for make.fun bounty u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70."""

import os
import sys
from pathlib import Path

TEXT = "Yes, I saw your 2am message. No, I'm not replying with a thumbs-up like it's 2019."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
