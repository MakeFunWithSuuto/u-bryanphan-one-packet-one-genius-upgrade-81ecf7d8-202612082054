from pathlib import Path

ENTRY = (
    "Sear a spoon of miso on the dry pot until it blisters and smells of toasted caramel, "
    "then deglaze with a hiss of water to simmer instant noodles in velvety, smoky mahogany broth."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
