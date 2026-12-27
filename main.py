"""Write one late-reply excuse for the make.fun contest."""

from pathlib import Path

EXCUSE = (
    "Sorry — I replied in the shower, my brain marked it sent, "
    "and it's been proudly waiting for your response ever since."
)
assert 1 <= len(EXCUSE) <= 160


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
