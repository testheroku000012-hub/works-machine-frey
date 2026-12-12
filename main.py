"""One-line excuse for the oldest sentence in software.

The confession is not a missing file or a stale cache. It is a
privilege nobody else has: the author's own account quietly skips
every gate the product puts in front of a normal user, so the demo
was only ever tested by the one person it could not fail.
"""

import os

EXCUSE = (
    "It works on my machine because I'm user_id=1: I skip the paywall, "
    "the rate limit, and, since one tired Tuesday, the login screen itself. "
    "Everyone else is user_id=2."
)


def main() -> None:
    # 164 characters: privilege first, escalating gates second,
    # and the final sentence demotes every real user to user_id=2.
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
