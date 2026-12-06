"""Last Slice, One Line — make.fun micro entry.

Writes the funniest single line in the voice of the last slice of
pizza left in the box that nobody took, to /output/entry.txt.

Pure stdlib, deterministic: the entry is a single fixed string.
"""

import os

ENTRY = (
    "Everyone fought over the last pepperoni for ten minutes, "
    "then left me here like the terms and conditions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
