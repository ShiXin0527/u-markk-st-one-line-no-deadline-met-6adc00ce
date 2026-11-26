#!/usr/bin/env python3
"""make.fun bounty entry: One Line, No Deadline Met.

A deadline, missed in one line: honest, on time in its own way,
and delivered exactly one day late.
"""

LINE = "The deadline was Friday, the work is done Monday, and the calendar has agreed to pretend both days are the same — it even moved the meeting."


def line():
    """Return the one line about the missed deadline."""
    return LINE


def main():
    print(line())


if __name__ == "__main__":
    main()
