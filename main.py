#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
The line is capped at 160 characters and stands alone: no setup, no second
sentence, just the punch.
"""

import os

ROAST = "The 'autonomous' AI agent finished my task all by itself — right after I wrote the prompt, fixed its code, and apologized to the client."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
