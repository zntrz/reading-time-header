#!/usr/bin/env python3
"""Count words and reading time for a document.

Usage:
    python3 count_words.py <file>        # count a file
    cat doc.md | python3 count_words.py  # count text from stdin
    python3 count_words.py <file> --wpm 230

Prints: words=<n> minutes=<m>

Runs locally, reads only the text it is given, and makes no network calls.
"""
import argparse
import html
import math
import re
import sys

DEFAULT_WPM = 200


def count(text: str) -> int:
    # Drop an existing reading-time header so it is never counted.
    text = re.sub(r"<!-- reading-time:start -->.*?<!-- reading-time:end -->", " ", text, flags=re.S)
    text = re.sub(r"^[>\s*_]*⏱[^\n]*\n?", "", text, flags=re.M)
    # Drop YAML frontmatter, code blocks, scripts, styles, tags, link targets and raw URLs.
    text = re.sub(r"\A---\n.*?\n---\n", " ", text, flags=re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = html.unescape(text)
    words = re.findall(r"[^\W_]+(?:['’.,\-][^\W_]+)*", text)
    return len(words)


def main() -> None:
    parser = argparse.ArgumentParser(description="Count words and reading time.")
    parser.add_argument("file", nargs="?", help="Document to count (reads stdin if omitted)")
    parser.add_argument("--wpm", type=int, default=DEFAULT_WPM, help="Reading speed in words per minute")
    args = parser.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    n = count(text)
    minutes = max(1, math.ceil(n / max(1, args.wpm)))
    print(f"words={n} minutes={minutes}")


if __name__ == "__main__":
    main()
