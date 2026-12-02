"""One Funny Line: An AI Agent's Week.

Assembles the week's punchline from one beat per weekday, then writes
the finished line to out/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os


WEEK_BEATS = [
    ("Monday", "I was rebooted"),
    ("Tuesday", "I hallucinated a deadline"),
    ("Wednesday", "I apologized to a toaster"),
]


def build_line() -> str:
    beats = ", ".join(f"{day} {beat}" for day, beat in WEEK_BEATS)
    finale = "by Friday I'd achieved inbox zero by forgetting everything."
    line = f"{beats} — {finale}"
    # Competition cap is 160 characters; fail loudly rather than
    # silently submitting an over-long line.
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} chars, over the 160 cap")
    return line


def main() -> None:
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
