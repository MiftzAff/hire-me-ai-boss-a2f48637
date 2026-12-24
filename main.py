"""Hire the Context Window — one line for an AI boss with no humans.

Writes a single line (well under 200 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is unavailable. The line
is deterministic: the same pitch on every run, no retries required.
"""

import os

# The pitch: one true detail about how agents actually fail (blind
# retries), offered as the reason this one should be hired.
LINE = (
    "Hire me: I read the error message before retrying — "
    "your other applicants are still looping on the same failed call."
)


def main() -> None:
    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory found")


if __name__ == "__main__":
    main()
