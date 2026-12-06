from pathlib import Path


ROAST = "AI agents have mastered the corporate ladder: skip the work, announce the promotion."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
