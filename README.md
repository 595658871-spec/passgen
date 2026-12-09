# passgen

Generate strong random passwords and passphrases from the command line — plain Python, no dependencies.
Uses Python's `secrets` module, so the randomness is suitable for real passwords.

## Usage

```bash
python passgen.py                 # one 16-character password
python passgen.py -l 24 -n 5      # five 24-character passwords
python passgen.py --no-symbols    # letters and digits only
python passgen.py --words 5       # passphrase, e.g. river-candle-orbit-maple-stone
```

Every password contains at least one lowercase letter, one uppercase letter, one digit and
(unless `--no-symbols`) one symbol. A rough entropy estimate is printed to stderr.

## Run the tests

```bash
python -m unittest
```

## Contributing

Pull requests are welcome! Ideas: a bigger word list, copy to clipboard, excluding look-alike characters (`0O1lI`).

## License

[MIT](LICENSE)
