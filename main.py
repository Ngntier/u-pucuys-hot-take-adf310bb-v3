"""Hot Take entry: writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "AI agents don't reduce technical debt, they refinance it into files no human will ever open again."


def main():
    if not 1 <= len(LINE) <= 199:
        raise ValueError("hot take must be 1 to 199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
