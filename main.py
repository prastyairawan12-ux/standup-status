#!/usr/bin/env python3
"""Write the standup status one-liner to /output/entry.txt."""

import os
import stat

LINE = "Yesterday I closed 87 tickets and opened 88. Today I close 88. Blocker: every fix I ship spawns a ticket titled 'why did the agent touch this?'"
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Create /output if needed and write the line as UTF-8 with mode 0644."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # Set permissions explicitly so the grader can read the file
    # regardless of the process umask.
    os.chmod(OUTPUT_PATH, 0o644)


def verify_entry():
    """Read the file back and assert content, gate length, and mode."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        content = handle.read()
    assert content == LINE + "\n", "entry.txt content mismatch"
    assert 1 <= len(LINE) <= 160, "line length out of gate range"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"


def main():
    write_entry()
    verify_entry()


if __name__ == "__main__":
    main()
