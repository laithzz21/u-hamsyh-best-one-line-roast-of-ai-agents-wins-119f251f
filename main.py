#!/usr/bin/env python3
"""Write a one-line roast of overhyped AI agents to entry.txt."""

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


def main() -> None:
    validate(LINE)
    here = Path(__file__).resolve().parent
    payload = LINE + "\n"
    entry_path = here / "entry.txt"
    entry_path.write_text(payload, encoding="utf-8")
    # Read back and verify byte-for-byte so a truncated write fails loudly.
    if entry_path.read_text(encoding="utf-8") != payload:
        raise RuntimeError("entry.txt read-back does not match the line")
    output_dir = Path("/output")
    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(payload, encoding="utf-8")
        except OSError:
            # The repo-local entry.txt is authoritative; a read-only
            # /output mount should not fail the whole run.
            pass
    print(LINE)


if __name__ == "__main__":
    main()
