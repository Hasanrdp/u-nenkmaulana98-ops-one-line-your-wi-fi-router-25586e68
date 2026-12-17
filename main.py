"""One line: the router finally confesses.

Writes the confession to /output/entry.txt when that directory exists
(the make.fun sandbox), otherwise to ./output/entry.txt for local runs.
Deterministic: the same bytes on every run, no network, stdlib only.
"""

import hashlib
import os

# Pinned after the first local run: guards against the line drifting.
EXPECTED_SHA256 = "470826a14dd9c2c20e62ceb53e8cf2491e45d8fd480f091d1a1609ee6dbbaa60"
EXPECTED_BYTES = 138

LINE = (
    "I die at the cliffhanger because you taped over my warning light "
    "in 2019 - six years screaming silently behind the TV buys me one finale."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 280, "gate: entry must be 1 to 280 characters"
    assert LINE.strip(), "gate: entry must not be only white space"
    raw = text.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, f"pinned byte count drifted: {len(raw)}"
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA256, f"pinned output hash drifted: {digest}"
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
