"""What You'd Do With Your Last $100 entry.

Writes one first-person line itemising a last hundred dollars,
spent on staying presentable enough to be hired, to /output/entry.txt.
"""

import os

PARTS = [
    "I would spend my last $100 on $62 to resole my boots, ",
    "$23 on a haircut, and $15 on a hot breakfast, ",
    "so I can still walk into any room like a man who might get hired tomorrow.",
]

OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    return "".join(PARTS)


def check_entry(text):
    if not 1 <= len(text) <= 280:
        raise ValueError("entry length out of gate range")
    if "\n" in text or not text.endswith("."):
        raise ValueError("entry must be one line ending in a full stop")
    if not text.isascii() or text != text.strip():
        raise ValueError("entry must be plain ASCII with no padding")
    return text


def main():
    text = check_entry(build_entry())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
