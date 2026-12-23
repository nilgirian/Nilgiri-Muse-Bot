#!/usr/bin/env python3
"""Pavise XP ledger chart, regenerated after every closeout (Fred, 2026-12-16).

Parses session stat blocks in session_summaries/Pavise/session-*.md
("XP: A -> B" lines, score-verified) and charts per-session gains
plus cumulative XP against the Level 10 threshold (68,050).
Pace math is computed here, never by hand.

Usage: python3 run/xp_chart.py [output.png]
Default output: run/pavise-xp-ledger.png
Prints the road-to-10 numbers for the closeout report.
"""
import glob
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

L10 = 68050
XP_RE = re.compile(r"XP:?\**\s*([\d,]+)\s*(?:→|->)\s*\**([\d,]+)")


def load(char):
    rows = []
    for path in sorted(glob.glob(f"session_summaries/{char}/session-*.md")):
        m = re.search(r"session-(\d+)\.md$", path)
        if not m:
            continue
        text = open(path).read()
        stat = text.split("## Stat block", 1)[-1]
        xm = XP_RE.search(stat)
        if not xm:
            continue
        start = int(xm.group(1).replace(",", ""))
        end = int(xm.group(2).replace(",", ""))
        rows.append((int(m.group(1)), start, end, end - start))
    return sorted(rows)


def main():
    char = sys.argv[2] if len(sys.argv) > 2 else "Pavise"
    out = sys.argv[1] if len(sys.argv) > 1 else f"run/{char.lower()}-xp-ledger.png"
    rows = load(char)
    if not rows: sys.exit(f"no tales found for {char}")
    sessions = [r[0] for r in rows]
    gains = [r[3] for r in rows]
    ends = [r[2] for r in rows]

    fig, ax1 = plt.subplots(figsize=(10, 5))
    colors = ["#b3543f" if g < 0 else "#7a9e7e" for g in gains]
    ax1.bar([str(s) for s in sessions], gains, color=colors, label="XP change")
    ax1.axhline(0, color="#444444", linewidth=0.8)
    for s, g in zip(sessions, gains):
        y = g + 250 if g >= 0 else g - 250
        va = "bottom" if g >= 0 else "top"
        ax1.text(str(s), y, f"{g:+,}", ha="center", va=va, fontsize=8)
    ax1.set_xlabel("Session")
    ax1.set_ylabel("XP change in session")
    lo = min(0, min(gains))
    hi = max(0, max(gains))
    pad = max(1000, (hi - lo) * 0.12)
    ax1.set_ylim(lo - pad, hi + pad)

    ax2 = ax1.twinx()
    ax2.plot([str(s) for s in sessions], ends, color="#33526b",
             marker="o", linewidth=2, label="Cumulative XP")
    ax2.axhline(L10, color="#b3543f", linestyle="--", linewidth=1.5)
    ax2.text(0, L10 + 1200, f"Level 10 = {L10:,} XP", color="#b3543f", fontsize=9)
    ax2.set_ylabel("Cumulative XP")
    ax2.set_ylim(0, L10 * 1.12)

    ax1.set_title(f"{char} XP ledger — gains by session, road to Level 10")
    fig.tight_layout()
    fig.savefig(out, dpi=150)

    remaining = L10 - ends[-1]
    last3 = gains[-3:]
    avg3 = sum(last3) / len(last3)
    print(f"chart: {out}")
    print(f"sessions charted: {sessions[0]}-{sessions[-1]}; "
          f"cumulative XP {ends[-1]:,}; to Level 10 threshold: "
          f"{remaining:,} XP")
    if avg3 > 0 and remaining > 0:
        print(f"last-3 average gain: {avg3:,.0f}/session -> "
              f"{remaining / avg3:.2f} sessions")
    else:
        print(f"last-3 net average: {avg3:,.0f}/session "
              f"(pace n/a: death sessions in window)")
    positives = [g for g in gains if g > 0][-3:]
    if positives and remaining > 0:
        avg_pos = sum(positives) / len(positives)
        print(f"last-3 positive-session average: {avg_pos:,.0f}/session "
              f"-> {remaining / avg_pos:.2f} sessions at that pace")
    print(f"latest session change: {gains[-1]:+,} XP")


if __name__ == "__main__":
    main()
