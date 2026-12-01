"""Standup Alibi Sprint — a one-line excuse for the daily standup.

The whole program does one thing: it holds a single funny sentence about
being at standup without actually being there, proves the sentence is
well formed, and saves it to a file when asked.
"""

import argparse
import os
import sys

SENTENCE = (
    "I was present at standup in spirit, on mute, from the future, "
    "which is why nobody saw me say anything."
)

MAX_LENGTH = 200


def collect_issues(text):
    """Return a list of everything wrong with the sentence, if anything."""
    issues = []
    if not text.strip():
        issues.append("the line is empty")
    if text != text.strip():
        issues.append("the line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        issues.append("the line spans more than one line")
    if len(text) > MAX_LENGTH:
        issues.append("the line is longer than 200 characters")
    if "  " in text:
        issues.append("the line contains a double space")
    if not text.endswith("."):
        issues.append("the line does not end with a full stop")
    return issues


def check_sentence():
    """Validate the sentence and report the result on stdout."""
    issues = collect_issues(SENTENCE)
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}")
        return 1
    print(f"OK: {len(SENTENCE)} characters, single line, ends with a full stop.")
    print(SENTENCE)
    return 0


def save_sentence():
    """Write the sentence to entry.txt with no trailing newline."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    print(f"Wrote {path}")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        description="Check and save the standup alibi one-liner."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the line, do not write entry.txt",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.check:
        return check_sentence()
    problems = collect_issues(SENTENCE)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    return save_sentence()


if __name__ == "__main__":
    raise SystemExit(main())
