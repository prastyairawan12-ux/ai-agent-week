"""Write the one-line entry for the make.fun bounty
"One Funny Line: An AI Agent's Week" to /output/entry.txt.

The entry line must be reproduced exactly, including the em-dash.
Gate: /output/entry.txt must be UTF-8, 1-160 characters.
"""

import argparse
import pathlib
import sys

# The exact entry line. Do not edit a single character of this string:
# the em-dash is the literal U+2014 character, and the line is 146 chars.
ENTRY_LINE = "Monday I answered emails, Tuesday I booked a flight, Wednesday I explained to a cat why the keyboard is sticky — 10% genius, 90% customer service."

# Kept as an alias so existing imports of LINE keep working.
LINE = ENTRY_LINE

MIN_CHARS = 1
MAX_CHARS = 160
DEFAULT_OUTPUT_PATH = pathlib.Path("/output/entry.txt")


def validate_entry(line: str) -> None:
    """Enforce the bounty gate before anything is written.

    Raises ValueError with a specific, actionable message on failure.
    """
    if not isinstance(line, str):
        raise ValueError(f"entry must be a string, got {type(line).__name__}")
    if not line.strip():
        raise ValueError(
            "entry line is empty or whitespace-only; "
            "a non-empty line is required"
        )
    if line != line.strip():
        raise ValueError(
            "entry line has leading or trailing whitespace; "
            "the line must be written exactly as given"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no line breaks)")
    length = len(line)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(
            f"entry line is {length} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} character gate"
        )
    if "\u2014" not in line:
        raise ValueError(
            "entry line is missing the required em-dash (U+2014); "
            "the line may have been altered"
        )


def write_entry(line: str, output_path: pathlib.Path) -> None:
    """Write `line` as UTF-8 bytes, then verify the file byte for byte."""
    validate_entry(line)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    expected_bytes = line.encode("utf-8")
    output_path.write_bytes(expected_bytes)

    # Verify after write: the bytes on disk must decode as strict UTF-8
    # and equal the entry line exactly -- no extra newline, no re-encoding.
    written_bytes = output_path.read_bytes()
    if written_bytes != expected_bytes:
        raise ValueError(
            f"verification failed: bytes in {output_path} do not match "
            "the entry line exactly"
        )
    written = written_bytes.decode("utf-8")  # strict decoding
    if written != line:
        raise ValueError(
            f"verification failed: text in {output_path} does not match "
            "the entry line exactly"
        )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the bounty entry line to /output/entry.txt."
    )
    parser.add_argument(
        "--output",
        type=pathlib.Path,
        default=DEFAULT_OUTPUT_PATH,
        help="destination file (default: /output/entry.txt)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        write_entry(ENTRY_LINE, args.output)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"error: could not write entry to {args.output}: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(ENTRY_LINE)} characters to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
