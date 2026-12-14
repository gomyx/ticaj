# ticaj

ticaj: point it at your email addresses and headers, get a list of plus tag findings, nothing more.

ticaj - plus tag for email addresses and headers, in Python

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Motivation

It is easy to assume this is solved. It is not: the local part is case-sensitive by spec but almost never in practice, while a valid syntax says nothing about whether the mailbox exists.

## Running it

```sh
python -m ticaj sample.email
```

From code:

```python
from main import run

code = run(["--fail-fast", "sample.email"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## What it catches

- Header lines must be folded under 998 characters.
- Internationalized addresses need SMTPUTF8 support end to end.
- Plus addressing (user+tag) is supported by many providers but not all.
- Display names with commas must be quoted.

## Getting it

```sh
pip install git+https://github.com/gomyx/ticaj
```

Single file, standard library only. Works on Python 3.10 or newer.

## Flags

| Option | Effect |
|---|---|
| `--silent` | suppress output; rely on the exit code |
| `--write` | save a repaired copy as <input>.fixed |
| `--limit N` | inspect at most N addresss |
| `--format ndjson` | one JSON object per finding |

## Known gaps

Malformed addresss are flagged, not repaired.

## Helping out

Patches with a fixture are easy to merge.

## Notes on email addresses and headers

The local part is case-sensitive by spec but almost never in practice. A valid syntax says nothing about whether the mailbox exists. Header lines must be folded under 998 characters. Internationalized addresses need SMTPUTF8 support end to end. Plus addressing (user+tag) is supported by many providers but not all. Display names with commas must be quoted.

## Sample output

```
ticaj [note] address #1: the local part is case-sensitive by spec but almost never in
ticaj [note] address #2: a valid syntax says nothing about whether the mailbox exists
ticaj [note] address #3: header lines must be folded under 998 characters
ticaj [note] address #4: internationalized addresses need SMTPUTF8 support end to end
ticaj [pass] address #5: plus addressing (user+tag) is supported by many providers bu
ticaj [note] address #6: display names with commas must be quoted
ticaj [pass] address #7: the local part is case-sensitive by spec but almost never in
ticaj [note] address #8: a valid syntax says nothing about whether the mailbox exists
ticaj [repair] address #9: header lines must be folded under 998 characters
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Findings go to stdout, diagnostics to stderr. Flags only, no config file. Output is ordered and reproducible.

## History

- v0.1.0: initial tagged release.
