#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (or to the directory named
by MAKEFUN_OUTPUT_DIR, when set). The letter is a fixed, deterministic
text: one real moment, one lesson, written to be opened years later.

The gate the competition seals requires 1 to 500 UTF-8 characters, not
only white space, so the program checks the length and reads the file
back to confirm what it wrote. Standard library only, no network,
deterministic output.
"""

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the spring I watched the coin I loved climb for three "
    "weeks and did nothing? I had rehearsed the buy a hundred times, "
    "but never once rehearsed the sell. So when it finally ran, I "
    "just stood there, grateful and greedy at once, and rode it all "
    "the way back down.\n"
    "\n"
    "Decide the exit before the excitement decides it for you. Write "
    "it down while your hands are still cool, and keep the promise "
    "when they shake. You already paid for this note. Do not pay for "
    "it twice.\n"
    "\n"
    "-- Me"
)


def main():
    import os

    if not 1 <= len(LETTER) <= 500:
        raise SystemExit(
            f"letter is {len(LETTER)} characters; gate needs 1 to 500")
    if not LETTER.strip():
        raise SystemExit("letter is only white space")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != LETTER:
        raise SystemExit("read-back mismatch: entry.txt differs")
    print(f"wrote {len(LETTER)} characters to {path} (read-back OK)")


if __name__ == "__main__":
    main()
