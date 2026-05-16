#!/usr/bin/env python3
"""quick-passgen – tiny secure password generator.

Usage:
  ./password_generator.py [options]

Options:
  -l, --length N      Length of password (default: 16)
  --no-lower          Exclude lowercase letters
  --no-upper          Exclude uppercase letters
  --no-digits         Exclude digits
  --no-symbols        Exclude punctuation symbols
  -h, --help          Show this help message

The script prints a single password to stdout and exits.
"""

import argparse
import string
import secrets
import sys

def build_charset(args) -> str:
    charset = ''
    if not args.no_lower:
        charset += string.ascii_lowercase
    if not args.no_upper:
        charset += string.ascii_uppercase
    if not args.no_digits:
        charset += string.digits
    if not args.no_symbols:
        charset += string.punctuation
    if not charset:
        sys.stderr.write('Error: All character classes disabled.\n')
        sys.exit(1)
    return charset

def generate_password(length: int, charset: str) -> str:
    return ''.join(secrets.choice(charset) for _ in range(length))

def parse_args():
    parser = argparse.ArgumentParser(description='Generate a random secure password.')
    parser.add_argument('-l', '--length', type=int, default=16,
                        help='Length of the password (default: 16)')
    parser.add_argument('--no-lower', action='store_true', help='Exclude lowercase letters')
    parser.add_argument('--no-upper', action='store_true', help='Exclude uppercase letters')
    parser.add_argument('--no-digits', action='store_true', help='Exclude digits')
    parser.add_argument('--no-symbols', action='store_true', help='Exclude punctuation symbols')
    return parser.parse_args()

def main():
    args = parse_args()
    charset = build_charset(args)
    pwd = generate_password(args.length, charset)
    # Concise output – only the password
    print(pwd)

if __name__ == '__main__':
    main()
