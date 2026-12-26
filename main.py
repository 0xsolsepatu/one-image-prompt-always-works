"""One Image Prompt That Always Works.

Line one is a reusable image-generation prompt (at most 140 characters)
that can be pointed at many different subjects. Line two names the one
concrete visual detail the prompt forces into every picture.
"""

import os

PROMPT = (
    "Subject in plain daylight beside a window, shot on a scratched "
    "phone lens, one thumbprint smudge softening the lower-left corner."
)
DETAIL = "The thumbprint smudge softening the lower-left corner."


def main() -> None:
    text = PROMPT + "\n" + DETAIL + "\n"
    assert len(PROMPT) <= 140, len(PROMPT)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
