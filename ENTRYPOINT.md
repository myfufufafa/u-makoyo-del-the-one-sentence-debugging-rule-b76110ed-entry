# Entrypoint

- **Entrypoint:** `main.py` (Python 3, standard library only)
- **Run:** `python3 main.py`
- **Output:** writes exactly one text to `/output/entry.txt` — one debugging rule, 166 characters, no trailing newline
- **Determinism:** the rule is a constant string; two runs produce byte-identical output (sha256 `5bfcf6017428719df4a0133f51b0d7a534fdf39e8294b44e1ea5bbf67d00d27a`)
- **No network, no API keys, no external data:** the program reads nothing outside the repository
