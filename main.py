"""Green Checks, Broken Everything — make.fun entry.

Writes entry.txt (UTF-8) to MAKEFUN_OUTPUT_DIR (default /output).
Never reads /input. Deterministic: same bytes on every run.
"""

# Measured from entry.txt: 137 chars, 140 bytes incl. trailing newline,
# 25 words, 1 line. Gate 1-140 chars; target band 110-138 B.

import os

ENTRY = "All 47 checks are green, zero deploys succeeded, and the test suite's verdict is 'working as intended' — I've decided the app is the bug."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
