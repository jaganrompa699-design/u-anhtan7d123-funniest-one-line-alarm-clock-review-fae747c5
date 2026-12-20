"""Snooze Since Tuesday — make.fun entry.

Writes a one-line review (at most 140 characters) of the author's own
alarm clock to /output/entry.txt. Deterministic, standard library only,
no network.

The review is specific to one bedside clock: a snooze button placed
exactly where a sleeping thumb lands, and a 6:30 shriek demoted to a
formality. The star rating makes it read as a product review, and the
twist is that the owner has technically been "awake" since Tuesday.
"""

import os

LINE = (
    "★☆☆☆☆: Snooze sits exactly where my sleeping thumb lands, so I've "
    "been 'awake' since Tuesday — the 6:30 shriek is just a formality."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
