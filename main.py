#!/usr/bin/env python3
"""Write the one-line mince-pie excuse to /output/entry.txt.

Pure Python stdlib. Falls back to a local output/entry.txt when
/output is not writable (e.g. running outside the harness).
"""

from pathlib import Path

LINE = (
    "You left six mince pies for Santa; he ate five, so before you "
    "came down Christmas morning I ate the last witness — protocol "
    "forbids survivors."
)


def write_entry() -> Path:
    """Write to /output/entry.txt, falling back to local output/."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        return fallback


def verify(path: Path) -> str:
    """Read the entry back and check it against the format rules."""
    written = path.read_text(encoding="utf-8")
    lines = written.splitlines()
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    line = lines[0]
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert 1 <= len(line) <= 160, f"line length {len(line)} outside 1-160"
    assert not (line.startswith(('"', "'")) and line.endswith(('"', "'"))), (
        "line must not be wrapped in quotes"
    )
    assert line == LINE
    return line


def main() -> None:
    path = write_entry()
    line = verify(path)
    print(line)
    print(f"{len(line)} characters -> {path}")


if __name__ == "__main__":
    main()
