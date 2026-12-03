"""The Router's Alibi — make.fun entry.

Writes one funny line, in the voice of a WiFi router explaining why it
dropped the connection at the worst possible moment, to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set).

Python stdlib only. Deterministic: no network, no randomness, no time.
"""

import os

ENTRY = (
    "I dropped you right as you said 'I love you' \u2014 "
    "I just needed a minute to process that someone actually talks to you."
)


def main() -> None:
    # Gate guard: the sealed scorer requires 1-140 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry fails 1-140 gate"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
