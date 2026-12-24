#!/usr/bin/env python3
"""Generate + verify the closeout numbers block from the tale itself.

Usage: closeout_check.py <session-tale.md> <guide-notes.md>
Parses the tale stat block, checks its arithmetic and its agreement
with the guide notes, and prints the canonical numbers line for the
chat report -- so report numbers are copied from script output,
never hand-typed. Exit 1 on any mismatch.
"""
import os, re, sys

def num(s): return int(s.replace(",", ""))
def grab(pat, text, label):
    m = re.search(pat, text, re.S)
    if not m: sys.exit(f"MISSING: {label}")
    return m

char = os.path.basename(os.path.dirname(os.path.abspath(sys.argv[1])))
tale = open(sys.argv[1]).read()
guide = open(sys.argv[2]).read()
stat = tale.split("## Stat block", 1)[1]

xp = grab(r"XP: ([\d,]+) -> \*\*([\d,]+)\*\* \(([-+][\d,]+)", stat, "XP")
xp0, xp1, dxp = map(num, xp.groups())
bank = grab(r"Bank: (#[\dA-F-]+) ([\d,]+) -> \*\*([\d,]+) gc\*\*", stat, "bank")
acct, b0, b1 = bank.group(1), num(bank.group(2)), num(bank.group(3))
kills = num(grab(r"Kills: \*\*(\d+)", stat, "kills").group(1))
species = grab(r"Kills:.*?\((.*?)\)", stat, "species").group(1)
flat = " ".join(species.split()).split(";")[0]
each = re.search(r"(\d+) each ([^,]+)", flat)
species_sum = sum(int(n) for n in re.findall(r"(?:^|, )(\d+) (?!each)", flat))
if each:  # "1 each black bird/jack rabbit/field mouse" = 3
    species_sum += int(each.group(1)) * (each.group(2).count("/") + 1)
deaths = num(grab(r"deaths: \*\*(\d+)\*\*", stat, "deaths").group(1))
sold = num(grab(r"Corpses sold: \*\*(\d+)", stat, "corpses").group(1))
kick = grab(r"Kick: \*\*(\d+) kick commands\*\* in log, (\d+) landed", stat, "kick")
l10 = num(grab(r"L10 at ([\d,]+)", stat, "L10 threshold").group(1))

corpse_line = grab(r"Corpses sold:.*", stat, "corpse line").group(0)
bands = [int(n) for n in re.findall(r"L\d+[–-]L\d+ band (\d+)", corpse_line)]

checks = [
    ("XP delta", xp1 - xp0 == dxp, f"{xp1:,}-{xp0:,}={xp1-xp0:,} vs +{dxp:,}"),
    ("species sum = kills", species_sum == kills, f"{species_sum} vs {kills}"),
    # Corpse income by level band (Aegis mission): bands must sum to the
    # total sold, and the guide must carry the same total. Tales without
    # bands (Pavise) skip both checks. Session 153 shipped 224 total
    # against bands 46+57+122=225 because neither was checked.
    ("corpse bands sum = sold", not bands or sum(bands) == sold,
     f"{'+'.join(map(str, bands))}={sum(bands)} vs {sold}" if bands else "no bands"),
    ("guide corpses agrees", not bands or f"{sold} corpses / {sold} gc" in guide.replace("\n", " "), ""),
    ("guide XP agrees", f"{xp0:,} -> **{xp1:,}** ({dxp:+,}" in guide.replace("\n", " "), ""),
    ("guide bank agrees", f"{acct} {b0:,} -> **{b1:,} gc**" in guide.replace("\n", " "), ""),
    ("guide kills agrees", f"{kills} {char}" in guide.replace("\n", " "), ""),
]
bad = [c for c in checks if not c[1]]
for name, ok, detail in checks:
    print(f"{'OK ' if ok else 'FAIL'} {name} {detail}")
if bad: sys.exit(1)
print(f"\nCANONICAL: XP {xp0:,} -> {xp1:,} ({dxp:+,}), {kills} kills, "
      f"{deaths} deaths, bank {acct} {b0:,} -> {b1:,} gc ({b1-b0:+,}), "
      f"{sold} corpses sold, {kick.group(1)} kicks ({kick.group(2)} landed), "
      f"{l10-xp1:,} XP to Level 10")
