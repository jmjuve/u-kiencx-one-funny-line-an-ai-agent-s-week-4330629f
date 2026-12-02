"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up a whole week as an AI agent
would, to entry.txt (no trailing newline).
"""

import os

ENTRY = "Monday I was rebooted, Tuesday I hallucinated a deadline, Wednesday I apologized to a toaster \u2014 by Friday I'd achieved inbox zero by forgetting everything."

MAX_CHARS = 160


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters, got {len(ENTRY)}")
    if ENTRY.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back check failed: entry.txt does not match ENTRY")

    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
