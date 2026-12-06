"""Spending a final hundred dollars, itemised in one line.

Three priced fragments add up to the full amount, down to the
last dollar. After a few guard checks the finished line is
written out for the judge.
"""

import os

MAX_CHARS = 280
OUTPUT_TARGET = "/output/entry.txt"

SPEND_BOOTS = "I would spend my last $100 on $62 to get my boots resoled, "
SPEND_CUT = "$23 on a haircut, and $15 on a proper hot breakfast, "
SPEND_WHY = "so I can still walk into any room like a man who might get hired tomorrow."


def compose_line():
    ordered = (SPEND_BOOTS, SPEND_CUT, SPEND_WHY)
    return "".join(ordered)


def guard_checks(text):
    if "\n" in text or "\r" in text:
        raise ValueError("the entry has to fit on a single line")
    if text != text.strip():
        raise ValueError("leading or trailing spaces are not allowed")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as problem:
        raise ValueError("non-ASCII characters slipped into the line") from problem
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line length is outside the bounty gate")
    if not text.endswith("."):
        raise ValueError("the line should close with a full stop")
    return text


def execute():
    final_text = guard_checks(compose_line())
    parent = os.path.dirname(OUTPUT_TARGET)
    os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_TARGET, "w", encoding="utf-8") as handle:
        handle.write(final_text)


if __name__ == "__main__":
    execute()
