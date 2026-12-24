#!/usr/bin/env python3
"""chicksay: like cowsay, but it's a chick."""
import argparse
import sys
import textwrap
import unicodedata

MOODS = {
    "normal": "o",
    "happy": "^",
    "sleepy": "-",
    "shocked": "O",
    "dead": "x",
    "rich": "$",
}

CHICK = r"""
    {t}
     {t}   ,
       >({e})
        (_))
         ^^
"""


def width(text):
    """Columns the text takes up in a terminal (emoji and CJK take two)."""
    return sum(
        0 if unicodedata.combining(c) else 2 if unicodedata.east_asian_width(c) in "WF" else 1
        for c in text
    )


def bubble(message, wrap=40, think=False):
    lines = []
    for paragraph in message.expandtabs(4).splitlines() or [""]:
        lines += textwrap.wrap(paragraph, wrap) or [""]
    size = max(width(line) for line in lines)

    def sides(i):
        if think:
            return "(", ")"
        if len(lines) == 1:
            return "<", ">"
        if i == 0:
            return "/", "\\"
        if i == len(lines) - 1:
            return "\\", "/"
        return "|", "|"

    body = []
    for i, line in enumerate(lines):
        left, right = sides(i)
        body.append(f"{left} {line}{' ' * (size - width(line))} {right}")
    return "\n".join([" " + "_" * (size + 2), *body, " " + "-" * (size + 2)])


def chicksay(message, mood="normal", wrap=40, think=False):
    chick = CHICK.strip("\n").format(t="o" if think else "\\", e=MOODS[mood])
    return bubble(message, wrap, think) + "\n" + chick


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(prog="chicksay", description="Like cowsay, but it's a chick.")
    parser.add_argument("message", nargs="*", help="what the chick says (or pipe text in)")
    parser.add_argument("-m", "--mood", choices=MOODS, default="normal")
    parser.add_argument("-w", "--wrap", type=positive, default=40, help="bubble width (default 40)")
    parser.add_argument("-t", "--think", action="store_true", help="think it instead of saying it")
    args = parser.parse_args(argv)

    if args.message:
        message = " ".join(args.message)
    elif not sys.stdin.isatty():
        message = sys.stdin.read().rstrip("\n")
    else:
        message = "cheep!"
    print(chicksay(message, args.mood, args.wrap, args.think))


if __name__ == "__main__":
    main()
