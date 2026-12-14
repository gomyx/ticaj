"""ticaj - plus tag for email addresses and headers, in Python"""
import sys

def run(args: list[str]) -> int:
    print("ticaj: plus-tag ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
