"""Print record IDs whose surname sorts after a supplied word."""

from __future__ import annotations

import argparse
from pathlib import Path


def get_matching_record_ids(filename: str | Path, word: str) -> list[str]:
    """Return matching record IDs sorted numerically."""
    matching_ids: list[tuple[int, str]] = []
    search_word = word.casefold()

    with Path(filename).open("r", encoding="utf-8") as input_file:
        for line_number, line in enumerate(input_file, start=1):
            line = line.strip()
            if not line:
                continue

            try:
                record_id, names = line.split(",", 1)
            except ValueError as exc:
                raise ValueError(
                    f"Line {line_number} must contain an ID and a name separated by a comma"
                ) from exc

            record_id = record_id.strip()
            name_parts = names.split()
            if not record_id.isdigit() or not name_parts:
                raise ValueError(f"Line {line_number} contains an invalid record")

            surname = name_parts[-1]
            if surname.casefold() > search_word:
                matching_ids.append((int(record_id), record_id))

    matching_ids.sort()
    return [record_id for _, record_id in matching_ids]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Print IDs for records whose surname sorts after a word."
    )
    parser.add_argument("filename", help="CSV-like input file")
    parser.add_argument("word", help="case-insensitive surname comparison word")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    matches = get_matching_record_ids(args.filename, args.word)
    print("\n".join(matches) if matches else "None found")


if __name__ == "__main__":
    main()
