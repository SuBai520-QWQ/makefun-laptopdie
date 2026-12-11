from pathlib import Path

PARTS = [
    "Tell my tabs I loved them. ",
    "All 47. Even the one playing music I couldn't find.",
]


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(PARTS), encoding="utf-8")


if __name__ == "__main__":
    main()
