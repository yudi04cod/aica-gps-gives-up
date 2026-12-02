"""Write the GPS-gives-up one-liner to /output/entry.txt.

Deterministic: no input, no randomness, no network. The entry is a
single line spoken by the navigation device itself at the moment it
stops trying - flat, faintly passive-aggressive, quietly blaming the
driver who has just passed the same petrol station for the fourth time.
"""

import os

ENTRY = (
    "You have passed the same petrol station four times. "
    "I am no longer your navigator. I am a witness."
)


def main() -> None:
    # Gate mirror: the scorer requires 1-200 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry violates the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
