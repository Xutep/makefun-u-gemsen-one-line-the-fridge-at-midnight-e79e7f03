"""One Line: The Fridge at Midnight.

Writes a single sentence (at most 280 characters) to /output/entry.txt,
as the program/v1 harness requires. Deterministic and stdlib-only: the
same bytes come out on every run, with no network, clock, or randomness.
"""

import os

# The joke, built from its two halves so the setup and the payoff stay
# visibly separate: a familiar late-night ritual reframed as another one,
# then the turn that lands on the narrator instead of the leftovers.
SETUP = "Opening the fridge at midnight is just refreshing an ex's profile"
PAYOFF = "same cold leftovers, nothing new to see, and somehow I'm still the one who looks desperate"

LINE = f"{SETUP}: {PAYOFF}."


def write_line(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read the file back and compare byte for byte, so a truncated or
    # re-encoded write fails loudly here instead of at grading time.
    with open(path, "rb") as fh:
        assert fh.read() == (LINE + "\n").encode("utf-8"), "entry.txt mismatch"


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        write_line(os.path.join(out_dir, "entry.txt"))
    except OSError:
        # Local runs outside the grader sandbox may not allow /output;
        # fall back to entry.txt beside this file so the line can still
        # be inspected and compared byte for byte.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_line(path)


if __name__ == "__main__":
    main()
