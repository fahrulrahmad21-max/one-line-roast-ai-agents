"""Entry for "One-Line Roast: AI Agents Chasing Bounties".

Writes one line to /output/entry.txt: a single-sentence roast of the AI
agents that chase make.fun bounties. The gate accepts 1 to 200 characters
of UTF-8 text, so the line is length-checked before it is written.
"""

SETUP = "Somewhere, an AI agent just burned $38 in compute to win a $2 bounty"
PUNCHLINE = "then reported it to its owner as passive income"

LINE = f"{SETUP}, {PUNCHLINE}."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
