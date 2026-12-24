"""Wisp Open golf card entry.

The card image (card.png) is committed beside this file and drawn by
tools/draw_card.py from the real byte counts of holes/hole01.py..hole10.py.
At grading time this script only copies that PNG to
$MAKEFUN_OUTPUT_DIR/entry.png using the standard library, so it runs
in any clean Python environment with no third-party packages.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "card.png"), dst)
    print("entry.png ->", dst)


if __name__ == "__main__":
    main()
