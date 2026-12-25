"""make.fun Minis entry: One Line to Get Hired by an AI Boss.

Writes the single-line entry to /output/entry.txt (UTF-8).
If /output cannot be created or written (e.g. when running locally
outside the judging environment), falls back to ./output/entry.txt
next to this file so the result can still be inspected.
"""

from pathlib import Path

# The confirmed one-line entry (single line, 1-200 characters).
ENTRY = (
    "I don't just follow prompts — I notice the task behind the task, "
    "finish it before you ask twice, and leave a receipt for every decision."
)


def write_entry() -> Path:
    """Write ENTRY to /output/entry.txt, with a local fallback."""
    # Guard the contest format before writing anything.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        return primary
    except OSError:
        # Local fallback: keep the same relative layout for inspection.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
