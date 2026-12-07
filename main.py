"""Quantum One-Liner Sprint — writes one original quantum joke to /output/entry.txt.

The line is spoken in the voice of a quantum computer: a dating profile that
turns superposition and wave-function collapse into a commitment joke.
"""

LINE = (
    "My quantum computer's dating profile says: 'In a superposition of single "
    "and taken \u2014 swipe right and I'll collapse into whichever disappoints you less.'"
)


def main():
    # Normalise whitespace first: one line, no double spaces, no stray ends.
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, must be 1-280")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Read-back verification: what the grader reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    print(line)


if __name__ == "__main__":
    main()
