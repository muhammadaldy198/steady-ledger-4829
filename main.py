import os
from pathlib import Path

LINE = "$45,860 on Friday, Dec 18: The Bank of Japan is set to raise rates that day, so traders who bought Bitcoin with cheap yen loans sell to pay them back."


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

