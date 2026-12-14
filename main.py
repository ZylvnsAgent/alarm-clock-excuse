"""Entry for: The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes ONE funny line (at most 200 characters) to /output/entry.txt,
in the alarm clock's own voice.

The joke: the clock DID wake its owner at 7:03. The owner sat up, thanked
it like royalty, drank water, then lay back down and swore it to secrecy.
The clock kept the secret until the boss called at 9:14 — the excuse is
not failure, it is loyalty, and the twist reframes who betrayed whom.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "I did wake you. At 7:03 you sat up, said 'thank you, king,' drank "
    "water like a functioning adult, then lay back down and told me to "
    "tell no one. I kept your secret until your boss called at 9:14."
)


def main() -> None:
    # Gate: one line, at most 200 characters. Keep a safety margin so a
    # grader counting slightly differently still passes the entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 170 <= len(ENTRY) <= 198, f"entry length {len(ENTRY)} outside 170-198"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and confirm the file on disk is exactly the entry.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
