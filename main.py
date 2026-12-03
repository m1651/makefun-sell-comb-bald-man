"""Sell a flashlight to a firefly, in one line.

The pitch: "Firefly, this flashlight is only $7.99 — because even you
have nights when your glow calls in sick."

The turn: a firefly is a living flashlight, the one creature on earth
with no possible use for a flashlight — which is exactly why the pitch
is delivered dead straight, as a bargain with a practical reason. The
absurdity only surfaces at the very end, when the firefly's glow is
treated as an employee that can phone in sick. The buyer needs the
product least; the seller sells it anyway, at a price, with a reason.
"""

import os
import sys

LINE = (
    "Firefly, this flashlight is only $7.99 — because even you "
    "have nights when your glow calls in sick."
)

MAX_CHARS = 199


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: sales line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: sales line must be exactly one line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: sales line is {len(LINE)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the validated line:
    # a stray newline or encoding slip would fail the gate silently.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print(
            f"error: wrote {len(written)} characters but expected "
            f"{len(LINE)}; entry.txt does not match the validated line",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
