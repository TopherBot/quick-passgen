# quick-passgen

A **single‑file** Python utility that prints a random password to stdout.

## Features
- Cryptographically strong randomness via `secrets`.
- Configurable length (default 16).
- Optional inclusion/exclusion of symbols, digits, uppercase and lowercase letters.
- Zero‑dependency, works with Python 3.8+.

## Installation
```bash
# Clone (idempotent) or download the single script
curl -O https://raw.githubusercontent.com/yourname/quick-passgen/main/password_generator.py
chmod +x password_generator.py
# Optionally move to a folder in your PATH
mv password_generator.py /usr/local/bin/quick-passgen
```

## Usage
```bash
# Default: 16‑character password with all classes
quick-passgen

# Custom length
quick-passgen --length 24

# Exclude symbols
quick-passgen --no-symbols

# Only digits
quick-passgen --no-lower --no-upper --no-symbols
```

## License
MIT – see the source file header for details.
