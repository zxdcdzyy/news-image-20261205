#!/usr/bin/env python3
"""Sum up 5 December 2026 world news in one image.

Writes the front page held in this repository (news.png, rendered at build
time from the day's reporting) to /output/entry.png. Pure copy: stdlib only,
no network, deterministic — both runs write the same bytes.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
