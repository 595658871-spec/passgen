"""passgen: generate strong random passwords and passphrases from the command line.

Usage:
    python passgen.py                 # one 16-character password
    python passgen.py -l 24 -n 5      # five 24-character passwords
    python passgen.py --no-symbols    # letters and digits only
    python passgen.py --words 5       # passphrase like "river-candle-orbit-maple-stone"
"""

import argparse
import math
import secrets
import string
import sys

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?"
WORDS = (
    "apple", "river", "candle", "orbit", "maple", "stone", "cloud", "tiger", "piano", "lemon",
    "rocket", "forest", "silver", "garden", "planet", "ocean", "pepper", "window", "button", "castle",
    "dragon", "falcon", "harbor", "island", "jungle", "kettle", "ladder", "magnet", "needle", "puzzle",
    "rabbit", "saddle", "tunnel", "violin", "walnut", "yellow", "zipper", "anchor", "bridge", "copper",
    "desert", "engine", "feather", "glacier", "hammer", "jacket", "kitten", "lantern", "meadow", "nectar",
    "oyster", "pillow", "quartz", "ribbon", "shadow", "thunder", "umbrella", "velvet", "whistle", "comet",
    "breeze", "canyon", "dolphin", "ember", "fossil", "galaxy", "honey", "iceberg", "jigsaw", "koala",
)


def password(length: int = 16, symbols: bool = True) -> str:
    """A random password that always contains a lowercase letter, an uppercase letter, a digit
    (and a symbol, if enabled)."""
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits] + ([SYMBOLS] if symbols else [])
    if length < len(groups):
        raise ValueError(f"length must be at least {len(groups)}")
    alphabet = "".join(groups)
    while True:
        pw = "".join(secrets.choice(alphabet) for _ in range(length))
        if all(any(c in g for c in pw) for g in groups):
            return pw


def passphrase(words: int = 4, sep: str = "-") -> str:
    if words < 1:
        raise ValueError("need at least 1 word")
    return sep.join(secrets.choice(WORDS) for _ in range(words))


def entropy_bits(length: int, symbols: bool = True) -> float:
    """Rough strength estimate in bits."""
    size = 26 + 26 + 10 + (len(SYMBOLS) if symbols else 0)
    return length * math.log2(size)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="passgen", description="Generate strong random passwords.")
    p.add_argument("-l", "--length", type=int, default=16, help="password length (default 16)")
    p.add_argument("-n", "--count", type=int, default=1, help="how many to generate")
    p.add_argument("--no-symbols", action="store_true", help="letters and digits only")
    p.add_argument("--words", type=int, metavar="N", help="make a passphrase of N words instead")
    args = p.parse_args(argv)
    try:
        for _ in range(max(1, args.count)):
            if args.words:
                print(passphrase(args.words))
            else:
                print(password(args.length, not args.no_symbols))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    if not args.words:
        print(f"(~{entropy_bits(args.length, not args.no_symbols):.0f} bits of entropy)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
