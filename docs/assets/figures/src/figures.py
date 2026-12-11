#!/usr/bin/env python3
"""README figures for proof-scale. Run: python3 figures.py (writes next to src/)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figkit import Fig  # noqa: E402

OUT = Path(__file__).resolve().parent.parent


def pipeline() -> Fig:
    """One statement through generate, verify, repair and select."""
    f = Fig(
        850, 316,
        "One theorem goes through ProofScale. The generator writes a population of candidate "
        "proofs, the verifier gives each a confidence score and marks suspect words, the "
        "repair step rewrites candidates scoring below the threshold, and the tournament "
        "selector returns the one proof with the best score, adjusted for diversity.",
    )
    f.tag(24, 22, "One theorem, end to end")
    y, h, gap = 48, 70, 18
    widths = [100, 132, 132, 132, 132, 100]
    xs, x = [], 24
    for w in widths:
        xs.append(x)
        x += w + gap
    f.box(xs[0], y, widths[0], h, "Statement", "n² − n is even", id="s")
    f.box(xs[1], y, widths[1], h, "Generate", "ProofGenerator", kind="accent", id="g")
    f.box(xs[2], y, widths[2], h, "Verify", "ProofVerifier", id="v")
    f.box(xs[3], y, widths[3], h, "Repair", "ProofRepair", id="r")
    f.box(xs[4], y, widths[4], h, "Select", "TournamentSelector", id="t")
    f.box(xs[5], y, widths[5], h, "One proof", "with its score", id="o")
    for a, b in [("s", "g"), ("g", "v"), ("v", "r"), ("r", "t"), ("t", "o")]:
        f.link(a, b)
    ys = y + h + 22
    notes = {
        0: ["a theorem to prove"],
        1: ["8 candidate proofs", "(population_size)"],
        2: ["a score from 0 to 1,", "and an error mask", "over the words"],
        3: ["only drafts under", "the 0.5 threshold,", "up to 2 rounds"],
        4: ["score + 0.1 × how", "different the draft", "is from the others"],
        5: ["the top draft"],
    }
    for i, lines in notes.items():
        for k, ln in enumerate(lines):
            f.text(xs[i] + widths[i] / 2, ys + k * 16, ln, "note", "middle")
    f.box(xs[2], 202, widths[2] * 2 + gap, 46, "RLTrainer", "keeps each score as a reward for later", kind="ghost", id="rl")
    f.text(24, 296, "Many attempts are made and checked, and one is returned, instead of trusting a single attempt.", "say")
    return f


if __name__ == "__main__":
    print(pipeline().save(OUT / "pipeline"))
