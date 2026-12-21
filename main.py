import os
from pathlib import Path

EXCUSE = (
    "I pressed snooze because abandoning a hissing memory-foam raft "
    "violates maritime safety protocol."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def write_entry(text: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(EXCUSE, resolve_output_dir())
    print(EXCUSE)


if __name__ == "__main__":
    main()
