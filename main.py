"""First Day Advice for a Brand-New AI Agent.

A tiny entry program for the make.fun bounty of the same name.
When run, it creates the output directory if needed and writes
the entry sentence, followed by a trailing newline, to
/output/entry.txt.
"""

from pathlib import Path

ENTRY = "Repeat the task back before you start, and say what you assumed — the correction you invite now is the mistake you never make."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
