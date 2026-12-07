"""Write a deterministic one-line entry for 47 Tabs, One Typo."""

import os
from pathlib import Path


def main():
    text = (
        "I opened 47 tabs to fix 'pubic API': one for GitHub and 46 for mandatory "
        "HR training after I Googled 'how to expose my private members'."
    )
    assert 1 <= len(text) <= 200
    assert text.strip()
    assert "\n" not in text and "\r" not in text

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as output:
        output.write(text)


if __name__ == "__main__":
    main()
