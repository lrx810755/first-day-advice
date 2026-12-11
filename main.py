"""First Day Advice for a Brand-New AI Agent entry for make.fun."""

import os

# One sentence of advice a new agent can act on before writing any code.
# The entry line: 122 characters, limit 140.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "Ask what 'done' means before you write a line: half of first-day disasters are just two different definitions of finished."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
