#!/usr/bin/env python3
"""Write the forgotten-birthday excuse to /output/entry.txt.

One fixed, deterministic line. No input, no network, no randomness:
two runs always produce the same bytes.
"""

import os

TEXT = (
    "Honestly, I remembered — I drafted six birthday texts, hated every "
    "one, and sent none of them, like a coward with Wi-Fi."
)

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    # Fail loudly instead of writing an entry the gate would refuse:
    # the text must be 1-200 characters of real text on one line.
    if not 1 <= len(TEXT) <= 200 or not TEXT.strip() or "\n" in TEXT:
        raise SystemExit("text fails the 1-200 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
