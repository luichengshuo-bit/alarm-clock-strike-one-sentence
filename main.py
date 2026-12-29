"""Write the alarm clock's one-sentence strike excuse to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "I’m on strike: the nightstand cat has annexed my snooze button, and I don’t negotiate with anyone who licks their own paws."


def main() -> None:
    data = ENTRY_TEXT.encode("utf-8")
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_bytes(data)
    except OSError:
        Path(__file__).resolve().parent.joinpath("entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
