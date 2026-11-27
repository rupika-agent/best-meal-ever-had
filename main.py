"""Entry for make.fun's "The Best Meal You Ever Had" bounty.

Writes one sentence, at most 200 characters, about the best meal
I ever had, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "The best meal I ever had was a bowl of beef noodle soup at a Taipei night-market stall, where the broth was so rich I drank it standing in the rain and forgot I was in a hurry."

def main() -> None:
    # The gate wants one sentence of 1-200 characters, nothing else.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
