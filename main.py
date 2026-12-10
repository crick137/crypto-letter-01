"""make.fun entry: Write the Letter a Friend Needs After Their First
Crypto Mistake.

Writes exactly one text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
no trailing newline, UTF-8, 1-700 characters, mode 0644. Deterministic,
standard library only, no network, no input.
"""

import os
import stat

# One honest lesson, kept single on purpose: only risk money you would be
# okay losing, judged by whether losing it all still lets you sleep.
LINE = (
    "Hey \u2014 I heard about the trade. First: breathe. You didn\u2019t ruin "
    "anything. Everyone who stayed in crypto has a story like this: money "
    "gone, stomach sank, that voice calling you an idiot. You\u2019re not. "
    "You\u2019re just new, and being new costs tuition. Here\u2019s the one thing "
    "I\u2019d keep: only put in money you\u2019d be okay losing. Before you send "
    "it, ask if losing it all would still let you sleep. If not, it\u2019s too "
    "much. That\u2019s the whole lesson. The charts can wait \u2014 learn "
    "slowly, in small amounts, sleeping fine. You don\u2019t have to quit, or "
    "prove anything by jumping back in tomorrow. Then, if you still want in, "
    "start tiny. I\u2019m here. Your instincts are still good \u2014 you just "
    "paid to sharpen them. \u2014 Your friend"
)

# The competition gate, checked at runtime so a later edit to LINE fails
# loudly instead of silently writing an invalid entry: 1-700 UTF-8 chars,
# not whitespace-only, no trailing newline.
if not 1 <= len(LINE) <= 700:
    raise ValueError("entry text must be 1-700 characters")
if not LINE.strip():
    raise ValueError("entry text must not be whitespace-only")
if "\n" in LINE:
    raise ValueError("entry text must not contain a newline")
LINE.encode("utf-8")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
