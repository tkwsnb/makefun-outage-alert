from pathlib import Path

ALERT_HEADLINE = "Prod Is Down"
ALERT_REASON = "(we deployed on a Friday and the database chose violence)"
ENTRY_TEXT = f"{ALERT_HEADLINE} {ALERT_REASON}"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
