"""Your job in 2027, described in a single sharp line.

The org chart gains two layers of software and loses none
of its meetings: managers now supervise the AI that reports
on the AI doing the work they used to do.
"""

import os

CEILING = 140


def build_line() -> str:
    pieces = {
        "when": "In 2027, ",
        "who": "middle managers supervise the AI ",
        "what": "that writes status reports on the AI doing their old job ",
        "punch": "— same meetings, two layers up.",
    }
    text = pieces["when"] + pieces["who"] + pieces["what"] + pieces["punch"]
    assert len(text) <= CEILING, "line must stay within 140 characters"
    return text


def run() -> None:
    # newline="" plus a bare write keeps entry.txt free of a trailing newline.
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(build_line())


run() if __name__ == "__main__" else None
