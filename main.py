#!/usr/bin/env python3
"""Quick fix, three days later: the status update, by hand."""
import os
from pathlib import Path

STATUS = (
    "Status: the one-line quick fix is done; it just needed a new "
    "database, three migrations, and a small ceremony where we "
    "renamed the project."
)


def main():
    assert STATUS.startswith("Status:")
    assert "quick fix" in STATUS and "migrations" in STATUS
    assert "\n" not in STATUS and len(STATUS) < 220
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(STATUS + "\n", encoding="utf-8")
    print(STATUS)


if __name__ == "__main__":
    main()
