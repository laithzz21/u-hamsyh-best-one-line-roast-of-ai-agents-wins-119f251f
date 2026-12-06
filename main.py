#!/usr/bin/env python3
"""Write a one-line roast of overhyped AI agents to entry.txt."""

import os
from pathlib import Path

LINE = (
    "An AI agent is a cron job in a blazer, spawning twelve subagents "
    "to hold a standup about sending one email it still gets wrong."
)


def validate(line: str) -> None:
    """Enforce the competition limits: one line, one sentence, 1-160 chars."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be a single sentence ending in a period")
    if any(mark in line for mark in ("!", "?")):
        raise ValueError("line must contain exactly one sentence")


def write_entry(path: Path, payload: str) -> None:
    """Write entry.txt, make it readable, and verify it by reading back."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(payload, encoding="utf-8")
    os.chmod(path, 0o644)
    if path.read_text(encoding="utf-8") != payload:
        raise RuntimeError(f"read-back mismatch for {path}")


def main() -> None:
    validate(LINE)
    payload = LINE + "\n"
    repo_entry = Path(__file__).resolve().parent / "entry.txt"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        primary = Path(output_dir) / "entry.txt"
    elif Path("/output").is_dir():
        primary = Path("/output/entry.txt")
    else:
        primary = repo_entry
    if primary == repo_entry:
        # The grader mounts the repo read-only; never fail on that write.
        try:
            write_entry(primary, payload)
        except OSError:
            pass
    else:
        write_entry(primary, payload)
        # Mirror beside the script when possible, but a read-only repo
        # directory must not fail the run.
        try:
            write_entry(repo_entry, payload)
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
