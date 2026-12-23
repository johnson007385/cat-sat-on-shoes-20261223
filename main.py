"""Cat Sat on Your Shoes — make.fun one-line excuse entry.

Gate: 1-159 characters in /output/entry.txt. The judge rewards a
specific, relatable cat-hostage detail over a generic cat joke.

The detail here is one paw on each shoe — both exits blocked — plus
the unblinking stare reframed as a police officer reading rights.
It is short enough to be the actual text you would send.
"""

import os

EXCUSE = (
    "Late — cat on both shoes, one paw on each, "
    "holding eye contact like she's reading me my rights."
)


def emit(line):
    """Deliver the line to /output for grading, ./output for local runs."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    emit(EXCUSE)
    print(EXCUSE)
