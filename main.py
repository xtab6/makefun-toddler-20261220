#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry for make.fun.

Writes one funny line, spoken by a toddler negotiating with a parent,
to /output/entry.txt. The line turns the parent's own argument around:
peas are supposed to make the toddler big, so refusing them keeps the
toddler little enough to be carried forever. That is the deal.
"""

import os

# Candidates drafted for this entry (all one line, under 120 characters):
#   "I not sleepy, Mama. My eyes just practicing closing for tomorrow."
#   "Mama, broccoli is little trees. I not a giraffe, I too small."
#   "I sleep after the story, but the story sleeps after me. We stuck."
#   "Peas roll away, Mama. They don't want me either."
#   "I already slept yesterday, Mama. I did it good. No more."
# The peas line below won: real toddler logic, the joke lands on the
# first read, and it is an actual negotiation with a deal attached.
LINE = (
    "Mama, if peas make me big, I stay little "
    "and you carry me forever and ever, deal?"
)


def check(line):
    """Hold the line to the gate: UTF-8, 1-120 chars, truly one line."""
    if not 1 <= len(line) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay one line")
    line.encode("utf-8")
    return line


def main():
    line = check(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder
    # itself: the grader mounts it and removing it fails.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) and name != "entry.txt":
            try:
                os.remove(path)
            except OSError:
                pass
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
