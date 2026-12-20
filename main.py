"""ticaj - plus tag for email addresses and headers, in Python"""
import re
import sys

NAME = "ticaj"
NOUN = "address"


def split_units(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


_ADDR = re.compile(r"([^\s<>,;\"]+)@([^\s<>,;\"]+)")


def _split_addr(unit):
    match = _ADDR.search(unit)
    return (match.group(1), match.group(2)) if match else None


def check_plus_tag(unit, n, units):
    pair = _split_addr(unit)
    if pair and "+" in pair[0]:
        return "local part %r uses a plus tag; not every provider delivers it" % pair[0]
    return None


def fix_plus_tag(unit):
    pair = _split_addr(unit)
    if not pair or "+" not in pair[0]:
        return unit
    return unit.replace(pair[0] + "@", pair[0].split("+", 1)[0] + "@", 1)


_UNQUOTED = re.compile(r"^([^\"<]*,[^\"<]*?)\s*(<[^<>]+>)$")


def check_display_comma(unit, n, units):
    match = _UNQUOTED.match(unit)
    if match:
        return "display name %r contains a comma and must be quoted" % match.group(1)
    return None


def fix_display_comma(unit):
    match = _UNQUOTED.match(unit)
    if not match:
        return unit
    return '"%s" %s' % (match.group(1), match.group(2))


RULES = [
    ("plus_tag", check_plus_tag),
    ("display_comma", check_display_comma),
]


def read_source(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def run(args: list[str]) -> int:
    paths = []
    for arg in args:
        if arg.startswith("-"):
            print("%s: unknown option %s" % (NAME, arg), file=sys.stderr)
            return 2
        paths.append(arg)
    if len(paths) != 1:
        print("usage: ticaj [options] <file>", file=sys.stderr)
        return 2
    try:
        text = read_source(paths[0])
    except OSError as exc:
        print("%s: cannot read %s: %s" % (NAME, paths[0], exc.strerror or exc), file=sys.stderr)
        return 2
    units = split_units(text)
    found = 0
    for n, unit in enumerate(units):
        for rule_id, check in RULES:
            message = check(unit, n, units)
            if message:
                found += 1
                print("%s [note] %s #%d: %s" % (NAME, NOUN, n + 1, message))
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
