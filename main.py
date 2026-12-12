"""First-day advice for a brand-new AI agent, in one line.

Writes the single entry line to /output/entry.txt for make.fun's
"First Day Advice for a Brand-New AI Agent" bounty.
"""

import os

ADVICE = (
    "Repeat the task back before you start, and say what you assumed "
    "— the correction you invite now is the mistake you never make."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
