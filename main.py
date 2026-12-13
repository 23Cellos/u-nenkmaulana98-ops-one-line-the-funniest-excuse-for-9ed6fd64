"""Write the fixed one-line excuse for being late.

Writes exactly one line to OUTPUT_PATH (default /output/entry.txt),
creating parent directories as needed. Standard library only.
"""

import os


TEXT = "Sorry I’m late—my cat accidentally accepted a Terms of Service update on my smart lock and wouldn’t let me leave without three forms of ID."


def main():
    output_path = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
