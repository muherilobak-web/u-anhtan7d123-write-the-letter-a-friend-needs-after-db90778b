# main.py — writes the winning letter for the make.fun bounty
# "Write the Letter a Friend Needs After Their First Crypto Mistake"
# to entry.txt in the output directory. Deterministic, no network,
# reads no other files, and writes nothing outside its output file.

import os
import sys

LETTER = "Hey. I know tonight feels heavier than the number on the screen, and I'm not going to tell you it's fine, because right now it isn't. I've sat exactly where you're sitting, staring at the same kind of loss and feeling stupid for it. Here's the one thing that actually helped me: the money is already gone, so the only way it buys anything is if you write down what you'll do differently before your next click. One honest sentence, kept where you'll see it. You're not the person who lost money. You're the person who learned before it cost more."

MAX_LENGTH = 700


def main():
    if not LETTER or len(LETTER) > MAX_LENGTH:
        print(
            "error: letter must be 1-700 characters, got %d" % len(LETTER),
            file=sys.stderr,
        )
        return 1

    if "\n" in LETTER or "\r" in LETTER:
        print("error: letter must be a single block of text", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
