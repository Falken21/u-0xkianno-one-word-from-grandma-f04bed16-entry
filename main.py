"""One Word From Grandma — entry writer.

The judge brief asks for exactly one word: the single word a grandma
would text about AI, judged on being funny in one word, sounding like
a real grandmother's warm and slightly baffled texting voice, and
feeling tied to AI rather than fitting any subject at all.

The fixed word "ChatGBD" fits that brief because it reads instantly
as a grandma's typo for ChatGPT: she has heard the name from her
grandchildren, means to type it correctly, and lands just one letter
off in a way that feels completely believable. The joke lands with
no caption or context — the misspelling itself is the punchline —
and it stays fresh because it is a specific, affectionate slip
rather than the obvious correct product name. It is one word, seven
characters, plain UTF-8 text, so it passes the 1-30 character gate.
"""

import os

TEXT = "ChatGBD"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
