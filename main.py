# SPDX-License-Identifier: MIT
"""Write the one-line sick-day excuse to the grader output file."""

import os

LINE = (
    "I can't come in — fever's 101.4, I've sneezed 47 times since 6 a.m., "
    "and my tissue box just filed for workers' comp."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
