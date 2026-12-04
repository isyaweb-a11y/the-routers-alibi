"""The Router's Alibi — one line, spoken by the router itself."""

import os

ALIBI = (
    "Sorry I cut out mid-sentence — you said 'one more episode' "
    "three hours ago, and someone had to stage an intervention."
)


def main() -> None:
    # The gate allows at most 140 characters; fail loudly rather than
    # hand the judge an invalid line.
    assert 1 <= len(ALIBI) <= 140, len(ALIBI)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ALIBI)


if __name__ == "__main__":
    main()
