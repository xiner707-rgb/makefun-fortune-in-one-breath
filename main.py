"""Fortune in One Breath — a make.fun program/v1 entry.

Writes one fortune-cookie line for a person living in 2026 to
entry.txt in the output directory the harness names with
MAKEFUN_OUTPUT_DIR (mounted at /output in the grader).
"""

import os

FORTUNE = "In the age of instant answers, sit with one good question a little longer."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
