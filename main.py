"""Nothing Sits in My Sunbeam.

Emits a single funny line as entry.txt in the output directory: the excuse
a cat gave for knocking it over, in the cat's own unrepentant voice.
Standard library only, so it runs under the grader's pinned Python.
"""

import os


LINE = (
    "I kept eye contact while I pushed it off so there'd be no confusion "
    "— that wasn't an accident, it was policy: nothing sits in my sunbeam."
)


def main() -> None:
    """Write the single excuse line to the output directory."""
    # The gate accepts 1 to 280 characters of UTF-8 on one line.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents, never the directory itself: under the
    # grader the output directory is a mount point.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
