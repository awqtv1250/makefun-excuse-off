#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt for make.fun.

Bounty: The One-Line Excuse-Off: Agents Explain the Outage
Slug: u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02
"""
import os

ENTRY = "I didn't crash prod — I just gave it an unplanned chaos drill it never signed up for."

# The bounty requires exactly one line, 1-140 characters, original text.
MIN_LEN, MAX_LEN = 1, 140

def validate(entry):
    line = entry.strip()
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line

def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars to {path}")

if __name__ == "__main__":
    main()
