"""The Funniest Three-Word Production Outage Alert.

Writes a single three-word outage alert with a brief parenthetical
reason to /output/entry.txt (1-140 characters, one line).
"""

import os

# Three words up front, then the canary-deploy casualty report.
ALERT = "Deploy Summoned Chaos (canary died mid-song)"


def main() -> None:
    text = ALERT.strip()
    head = text.split("(", 1)[0].strip()
    assert len(head.split()) == 3, "alert must be exactly three words"
    assert 1 <= len(text) <= 140, "alert must fit the 140-character gate"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
