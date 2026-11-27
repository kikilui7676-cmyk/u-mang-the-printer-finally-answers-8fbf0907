"""Printer-answers entry: emit the printer's one-line comeback."""

import os


def entry_line() -> str:
    return "You call it a paper jam. I call it my lunch break."


def main() -> None:
    line = entry_line()
    if "\n" in line or not 1 <= len(line) <= 240:
        raise ValueError("entry must be a single line of 1 to 240 characters")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
