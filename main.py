"""Write one excuse for being late to work to entry.txt.

The excuse is guarded before anything is written: it must stay a single
line inside the 1-140 character gate and keep every beat that makes the
joke work -- the apology that grounds it as an excuse, the mistaken
identity, the twenty minutes that explain the lateness, the forty
mourners who witness it, and the hymn learned by ear as the punchline.
After writing, the file is read back and compared byte for byte, so a
truncated or altered write fails loudly instead of reaching the judge.
"""

import os
import sys

EXCUSE = (
    "Sorry, a funeral director mistook me for the organist; "
    "for twenty minutes, forty mourners watched me learn "
    "'Amazing Grace' by ear."
)

REQUIRED_BEATS = (
    "Sorry,",            # delivered as an excuse, not a story fragment
    "funeral director",  # the person who makes the mistake
    "organist",          # the mistaken identity
    "twenty minutes",    # how long it kept me from work
    "forty mourners",    # the witnesses
    "'Amazing Grace'",   # the specific hymn
    "by ear.",           # punchline lands last
)


def check(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("excuse must be 1-140 characters")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    for beat in REQUIRED_BEATS:
        if beat not in text:
            raise ValueError("excuse lost a required beat: " + beat)
    if not text.endswith(REQUIRED_BEATS[-1]):
        raise ValueError("punchline must stay at the end")


def main(argv):
    check(EXCUSE)
    if len(argv) > 2:
        raise SystemExit("usage: main.py [output-dir]")
    if len(argv) == 2:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (EXCUSE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt read-back does not match the excuse")


if __name__ == "__main__":
    main(sys.argv)
