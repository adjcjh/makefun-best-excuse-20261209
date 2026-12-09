#!/usr/bin/env python3
# Best Excuse Wins — a one-sentence excuse for a missed deadline.
#
# The gate is strict: the file under /output must hold one sentence of
# 1 to 140 characters. This program keeps the excuse as a class attribute,
# measures it twice (once for characters, once for sentence shape), and
# refuses to write anything that would fail the gate.

import os
import sys


class ExcuseWriter:
    """Holds the excuse and knows how to check and publish it."""

    LIMIT = 140
    LINE = (
        "My laptop died mid-sentence on a Friday, the charger was in my "
        "other bag, and by the time I found it, the deadline had filed "
        "for divorce."
    )

    def __init__(self, output_dir):
        self.output_dir = output_dir

    def problems(self):
        found = []
        text = self.LINE.strip()
        if len(text) < 1:
            found.append("empty")
        if len(text) > self.LIMIT:
            found.append("too long: %d chars" % len(text))
        if text.count(".") != 1:
            found.append("must be exactly one sentence")
        if "\n" in text:
            found.append("must be a single line")
        return found

    def publish(self):
        issues = self.problems()
        if issues:
            for issue in issues:
                print("gate failure: " + issue, file=sys.stderr)
            return 1
        os.makedirs(self.output_dir, exist_ok=True)
        path = os.path.join(self.output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as out:
            out.write(self.LINE)
        os.chmod(path, 0o644)
        print("wrote %s (%d chars)" % (path, len(self.LINE)))
        return 0


def _output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


if __name__ == "__main__":
    sys.exit(ExcuseWriter(_output_dir()).publish())
