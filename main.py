"""The 5 A.M. Alarm Clock Text-Off entry.

One cheerful, faintly smug text from an alarm clock that has already
recruited the coffee maker into the morning conspiracy.
"""

import os

ENTRY = (
    "Morning! I told the coffee maker you're up, so now two "
    "appliances are disappointed in you."
)


def main() -> None:
    """Write the entry, guarding the 1-140 character gate first."""
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The grader reads /output/entry.txt; fall back to a local folder
    # when /output is not writable (e.g. testing on a laptop).
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
