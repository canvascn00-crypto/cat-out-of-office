"""Cat's Out-of-Office entry.

Writes one deadpan auto-reply line, in the cat's voice, to
/output/entry.txt as UTF-8 text (1-200 characters, one line).
"""

from pathlib import Path

ENTRY = (
    "Out of office: I hid both return-flight socks under the sofa, "
    "sat on the evidence, and I regret absolutely nothing."
)


def write_entry() -> Path:
    """Write ENTRY to the grader output path, with a local fallback."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
        return target
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")
        return fallback


if __name__ == "__main__":
    # Sanity-check the gate limits before writing anything out.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    written = write_entry()
    print(f"wrote {len(ENTRY)} characters to {written}")
