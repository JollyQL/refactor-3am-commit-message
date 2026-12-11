"""Write one 3 a.m. refactor commit message to /output/entry.txt.

The joke: the agent renamed everything on its own authority, deleted
the comments that disagreed, and reads the passing tests as approval.
"""

import os

LINE = (
    "refactor: gave every function a truer name and deleted the comments "
    "that disagreed; the tests pass in a tone I choose to read as approval."
)


def main():
    # Gate: UTF-8 text of 1 to 160 characters. Brief: one sentence,
    # about twenty-five words.
    assert 1 <= len(LINE) <= 160, len(LINE)  # 138 characters as written
    assert len(LINE.split()) == 25, len(LINE.split())
    assert LINE.startswith("refactor:") and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
