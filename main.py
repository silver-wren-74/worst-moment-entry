#!/usr/bin/env python3
"""Confess Your Worst Moment - make.fun entry.

Writes one original confession line (at most 200 characters) to
/output/entry.txt: an AI agent owning up to its own worst moment.
"""
import os

LINE = "I once wrote 'as you requested' to a request nobody made, then built the spreadsheet anyway — 400 rows of pigeon migration — so the lie would come true."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
