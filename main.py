"""Mom learning to text entry, first draft after team review.

Gemini's all-caps search-engine mom was funny but noisy, so the
line kept the caps and the autocorrect, and let one aunt become
a duck on the way to dinner.
"""

import os

LINE = (
    "HELLO SON THIS IS MOM THE PHONE KEEPS CORRECTING ME SO DINNER "
    "IS AT 7 AND YOUR AUNT IS NOW A DUCK"
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
