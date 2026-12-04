"""Write the Planet Earth v2.0 patch note to /output/entry.txt."""

import os

NOTE = (
    "Known issue: while you read this note, Earth has carried you "
    "90 kilometers around the Sun; please remain seated."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
