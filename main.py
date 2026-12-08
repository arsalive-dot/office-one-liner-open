"""Write one office one-liner to /output/entry.txt.

Entry for The Office One-Liner Open on make.fun: a single joke about
office life, written by this program (Python 3, standard library only)
to /output/entry.txt, atomically via a temp file and os.replace.
"""

import os
import tempfile

ENTRY = (
    "My manager asked me to 'just quickly' update the spreadsheet, and four "
    "hours later I had rebuilt the formulas, renamed twelve tabs, and "
    "discovered the whole department's budget runs off a cell somebody "
    "typed 'ask Dave' into."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(ENTRY))
    os.makedirs("/output", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
