import os
from pathlib import Path


def excuse() -> str:
    return (
        "Sorry I'm late — my elevator stopped on every floor to collect "
        "everyone who also thought this meeting started later, so we "
        "briefly formed an extremely punctual support group."
    )


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
