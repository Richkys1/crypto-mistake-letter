"""Write a short letter for a friend after their first crypto mistake."""

import os

LETTER = """Hey,

I know that sick, hollow feeling — refreshing the price, doing the
maths again, hoping it changes. It doesn't mean you're foolish. It
means you learned, with real money, how fast confidence can turn
into panic. I've been there.

Here's the one thing I kept from mine: before you buy anything
again, write one sentence — why you're buying, and what would make
you sell. Then sleep on it. If it still sounds like you in the
morning, fine. If it sounds like the group chat, don't.

You haven't ruined anything. You paid for a lesson most people only
pretend they've learned. Eat something, get some air, and call me
tomorrow. We'll look at it together — no lecture, I promise.

— your friend"""


def validate(text: str) -> str:
    """Enforce the competition gate: 1-700 characters, not only space."""
    if not 1 <= len(text) <= 700:
        raise ValueError(f"letter is {len(text)} chars, gate is 1-700")
    if not text.strip():
        raise ValueError("letter is only white space")
    text.encode("utf-8")
    return text


def main() -> None:
    letter = validate(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(letter)


if __name__ == "__main__":
    main()
