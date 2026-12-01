"""Your Fridge's Worst Advice - make.fun entry.

Writes one line of terrible advice from a fridge to /output/entry.txt.
Python standard library only.
"""

import os
import shutil

ADVICE = (
    "Leave the door open tonight, the leftovers started a book club "
    "and I wasn't invited."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the output directory if it is missing, then clean only its
    # contents one by one. Never delete the output directory itself.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")
    # The grader reads outputs as a different user, so the file must be
    # world-readable regardless of umask.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
