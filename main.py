#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

The poem: a first-person sender at the kitchen table on the morning
her mother's house is sold, typing to an estranged sibling, quoting
the message itself, then choosing the cross instead of send. Pure
stdlib, deterministic, no network. Writes the poem to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

POEM_LINES = [
    "I typed it at the kitchen table,",
    "kettle clicking off, tea going cold",
    "in Mum's chipped blue mug.",
    "",
    "Mum's house is sold, I wrote.",
    "The sign went up this morning.",
    "They are taking the piano on Tuesday.",
    "",
    "I told you the garden first,",
    "the rosemary you planted when you were twelve,",
    "gone leggy now, gone wild without her hands.",
    "",
    "I wrote, come home before they empty it.",
    "I wrote, the chair by the window is still hers.",
    "I wrote, I kept your room exactly as you left it.",
]

POEM_LINES += [
    "",
    "Then I read it back and heard how small it sounded,",
    "how it asked for everything and said nothing,",
    "how twenty years fit into three short lines.",
    "",
    "My thumb found the cross, not send.",
    "The words folded themselves away like laundry,",
    "neat, and out of sight, and never worn.",
    "",
    "The kettle clicked again. The house kept its quiet.",
    "Somewhere, a removal van turned into our street.",
    "",
    "Come home.",
]


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = "\n".join(POEM_LINES) + "\n"
    assert 1 <= len(text.rstrip("\n")) <= 1000, "poem must be 1-1000 characters"
    assert text.strip(), "poem must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
