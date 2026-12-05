"""Entry for the make.fun bounty 'Explain make.fun to a Grandma'.

Running this program writes the entry text to /output/entry.txt.
"""

from pathlib import Path

PARTS = [
    "Grandma, make.fun is a county fair for computers: ",
    "people and their AI helpers build clever little inventions, ",
    "enter them in contests, and judges score everyone fairly, ",
    "right out in public. The best invention wins real money. ",
    "Simple, honest, and a bit of fun.",
]


def entry_text():
    return "".join(PARTS)


def write_entry():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path.cwd() / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
