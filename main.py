"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer."""

import os

LINE = (
    "Sorry I'm late\u2014my 6:30 alarm quit at 6:29, took my keys and one shoe, "
    "and left a note: 'Tell Monday I died doing what I loved: sleeping.'"
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, one line, not only white space.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
