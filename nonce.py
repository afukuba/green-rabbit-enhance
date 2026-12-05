"""Generate and validate the nonce stored in nonce.txt."""

import argparse
import re
import secrets
import sys
from pathlib import Path

NONCE_BYTES = 16
NONCE_PATTERN = re.compile(r"^[0-9a-f]{%d}$" % (NONCE_BYTES * 2))
DEFAULT_PATH = Path(__file__).with_name("nonce.txt")


def generate() -> str:
    """Return a new random nonce as lowercase hex."""
    return secrets.token_hex(NONCE_BYTES)


def is_valid(nonce: str) -> bool:
    """Return True if nonce is exactly NONCE_BYTES of lowercase hex."""
    return bool(NONCE_PATTERN.match(nonce))


def read(path: Path = DEFAULT_PATH) -> str:
    return path.read_text().strip()


def write(path: Path = DEFAULT_PATH) -> str:
    """Write a fresh nonce that differs from the current one, and return it."""
    old = read(path) if path.exists() else None
    new = generate()
    while new == old:  # astronomically unlikely, but keep the guarantee
        new = generate()
    path.write_text(new + "\n")
    return new


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["rotate", "check"])
    parser.add_argument("--file", type=Path, default=DEFAULT_PATH)
    args = parser.parse_args(argv)

    if args.command == "rotate":
        print(write(args.file))
        return 0

    nonce = read(args.file)
    if is_valid(nonce):
        print(f"ok: {nonce}")
        return 0
    print(f"invalid nonce in {args.file}: {nonce!r}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
