from pathlib import Path

LINE = (
    "I deployed Friday at 4:59 p.m., so the bug gets two days to settle in "
    "and Monday-me gets to meet it like an uninvited roommate."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
