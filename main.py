#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

A make.fun entry: one English line, at most 200 characters, spoken
by the Christmas tree itself on Christmas morning after a night of
holding up ornaments, lights and a star while everyone else slept.

The line is assembled from its beats: the crooked star held since
December 1st, the tinsel worn like a rash, the water bowl left dry
since Tuesday, and the closing twist - a thirsty tree that knows
exactly who really eats Santa's cookies, and is not above using
that knowledge to get its bowl refilled. No network, no
randomness, no clock: every run writes exactly the same line.
"""

# The beats of the complaint, in order: grievance, grievance,
# grievance, then the blackmail twist in the last words.
STAR = "I've held your crooked star since Dec 1,"
TINSEL = "worn tinsel like a rash,"
THIRST = "and gone thirsty since Tuesday;"
TWIST = "refill the bowl, or I tell the kids who really eats Santa's cookies."

# The contest cap for the line, in characters.
MAX_CHARS = 200


def build_line() -> str:
    """Join the beats into the single entry line and check the cap."""
    line = " ".join([STAR, TINSEL, THIRST, TWIST])
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, cap is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line: str) -> str:
    """Write the entry line to /output/entry.txt for the judge.

    The file is written directly (no tempfile: the grader reads
    /output as user 65534, and a mkstemp file keeps mode 0600) and
    chmodded 0644 so any user can read it, whoever runs this and
    from whatever working directory. Returns the path written.
    """
    import os

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    """Build the complaint and write it where the gate reads it."""
    line = build_line()
    path = write_entry(line)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
