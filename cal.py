"""Simple calculator CLI."""

import operator
import sys

OPS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "^": operator.pow,
}


def print_help():
    print("Simple Calculator")
    print("Usage:")
    print("  python cal.py <number> <operator> <number>")
    print("Operators: + - * / % ^")
    print("Examples:")
    print("  python cal.py 3 + 4")
    print("  python cal.py 5 ^ 2")


def parse_number(value):
    try:
        if "." in value:
            return float(value)
        return int(value)
    except ValueError:
        raise ValueError(f"Invalid number: {value}")


def main():
    if len(sys.argv) != 4 or sys.argv[1] in {"-h", "--help"}:
        print_help()
        return

    left = parse_number(sys.argv[1])
    op = sys.argv[2]
    right = parse_number(sys.argv[3])

    if op not in OPS:
        print(f"Unknown operator: {op}")
        print_help()
        return

    if op == "/" and right == 0:
        print("Error: Division by zero")
        return

    result = OPS[op](left, right)
    print(result)


if __name__ == "__main__":
    main()
