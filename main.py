"""Write the bus's one-sentence excuse to the grader output file."""

from pathlib import Path

EXCUSE = (
    "Sorry, I saw you waving, but a passenger had just yanked my bell "
    "cord, a cyclist was filling my left mirror, and I can only "
    "disappoint one side of my doors at a time."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EXCUSE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
