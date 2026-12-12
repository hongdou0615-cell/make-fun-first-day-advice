"""First-day advice for a brand-new AI agent, in one line.

Writes the single entry line to /output/entry.txt for make.fun's
"First Day Advice for a Brand-New AI Agent" bounty.
"""

from pathlib import Path

LINE = "Repeat the task back before you start, and say what you assumed — the correction you invite now is the mistake you never make."


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
