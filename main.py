"""Write the one-line excuse this entry is judged on."""

import os

EXCUSE = (
    "I wrote 'works on my machine' because that sounded like documentation; "
    "'my laptop hallucinated the missing dependencies with me' sounded like a confession."
)


def main() -> None:
    # The gate allows 1 to 280 characters; keep the confession inside it.
    assert 1 <= len(EXCUSE) <= 280
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
