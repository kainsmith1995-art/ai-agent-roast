from pathlib import Path


ROAST = "AI agents are just interns with root access and a TED Talk vocabulary."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
