#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

The program writes exactly one line of at most 199 characters to
``<output-dir>/entry.txt`` and self-verifies the competition gate on every
run: 1-199 characters, a single line, not only whitespace, no trailing
newline. It is fully deterministic: no input, no network, no randomness,
no clock. The output directory is ``$MAKEFUN_OUTPUT_DIR`` when set (the
grader mounts it as ``/output``), otherwise ``/output`` when it exists,
otherwise a local ``output/`` directory next to this file.
"""

import os
import sys

# The review. The judge weighs, in order: the cat's voice first, then
# comic timing, originality, and economy of words. The joke rides on the
# traded-away list -- naps, sunbeams, lap time -- each a feline treasure
# swapped for a human one (career, mortgage, a girlfriend who closes
# doors), so the verdict lands as a one-star review from a cat that still
# withholds its purr until the last clause, where the sentence stops.
LINE = (
    "One star. He traded naps for a career, sunbeams for a mortgage, "
    "and my lap for a girlfriend who closes doors \u2014 and still "
    "expects a purr."
)

MAX_CHARS = 199


def output_path() -> str:
    """Resolve where entry.txt goes without ever removing a directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def validate() -> int:
    """Self-verify the competition gate on every run.

    1-199 characters, a single line, not only whitespace, no trailing
    newline -- and the line must carry the cat's voice: it contains
    "purr", the concrete feline tell the review ends on.
    """
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"gate failed: {len(LINE)} characters exceeds {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1
    if "purr" not in LINE:
        print("gate failed: line lacks the cat's voice ('purr')", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    # Self-verify the gate before writing anything.
    status = validate()
    if status:
        return status

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the line: no trailing newline, UTF-8.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and verify what landed, byte for byte.
    with open(path, "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    if text != LINE:
        print("gate failed: written text differs from the line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
