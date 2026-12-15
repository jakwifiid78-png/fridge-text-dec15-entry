"""The Fridge Texts at 3AM — make.fun entry.

Writes one short line: the text a fridge would send its owner at 3am.
Dry, slightly needy, and observant about the midnight kitchen ritual
of opening the fridge again and again hoping something new appeared.
"""

import os

ENTRY = (
    "you've opened me four times since midnight. nothing respawned. "
    "it's still me, sad rice, and one pickle holding on since 2023. "
    "come back anyway."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
