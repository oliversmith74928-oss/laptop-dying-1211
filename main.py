"""Write the dying laptop's funniest one-line last words to entry.txt.

The entry is a single English line (1-120 characters) written to
``entry.txt`` inside the directory named by ``MAKEFUN_OUTPUT_DIR``
(default ``/output``). The output is deterministic: every run writes
exactly the same bytes.
"""

import os

LINE = (
    "1% battery. Tell my 847 tabs I loved them — "
    "even the one playing music I could never find."
)


def validate(line):
    """Check the entry satisfies the one-line length rules."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line without tabs")
    if line != line.strip():
        raise ValueError("line must not have surrounding spaces")
    return line


def main():
    """Validate the line and write it with one trailing newline."""
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
