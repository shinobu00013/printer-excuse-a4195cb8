# The Printer Excuse

A tiny program for the moment the printer dies right when the deadline
is breathing down your neck.

## The excuse

The printer read the final draft, decided the deadline was inhumane,
and resigned on the spot — it left a resignation letter in the tray
instead of the report, saying the hours were the last straw, not the paper.

## How it works

`main.py` writes exactly one excuse line (1–160 characters, UTF-8) to
`/output/entry.txt`. Standard library only, no dependencies, no network.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Output

- File: `/output/entry.txt`
- Content: a single excuse line, no trailing newline.
