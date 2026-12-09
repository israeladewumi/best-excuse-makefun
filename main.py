"""Best Excuse Wins: write one single-sentence excuse for a missed deadline."""

from pathlib import Path

LINE = (
    "I finished it at 11:58 but spent 12 minutes deciding "
    "whether 'Best,' sounded too desperate."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line):
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line) < 1 or len(line) > 140:
        raise ValueError("line must be 1 to 140 characters")
    line.encode("utf-8")


def main():
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
