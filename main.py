from pathlib import Path

LINE = "I ate the last cookie because its reindeer icing had one hoof off the plate, and I wasn't funding its escape."


def main() -> None:
    output = Path("/output") / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
