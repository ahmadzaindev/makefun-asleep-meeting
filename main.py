#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting — best line."""
import os

MAX_LEN = 160

CANDIDATES = [
    "Sorry — my brain saw slide 47, titled 'Quick Update,' and immediately filed for annual leave.",
    "I did hear the Q3 numbers; I just closed my eyes to give them the privacy they deserved.",
    "Sorry, I wasn't asleep, I was resting my eyes so the synergy could sink in.",
    "I wasn't sleeping, I was buffering: your chart had 19 columns and my soul needed a moment.",
    "Apologies, I nodded off agreeing with you so hard it looked like a nap.",
]

CONCRETE = ["slide 47", "quick update", "q3", "synergy", "19 columns",
            "chart", "annual leave"]
TWIST = ["annual leave", "they deserved", "sink in", "needed a moment",
         "like a nap"]
FILLER = ["really", "very", "just", "so hard"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if "," in line:  # blurted setup, then the turn
        s += 4
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
