# Funniest one-line excuse for being late to work.
import os

LINE = (
    "Sorry I'm late \u2014 my Roomba trapped itself under the couch and "
    "cried for help; abandoning a coworker felt bad for my "
    "performance review."
)


def main():
    # The grader reads entry.txt from the output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


main()
