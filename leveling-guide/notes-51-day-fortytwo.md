# Leveling guide — notes 51 (day forty-two, 2026-12-10)

Session 140: Pavise, 4-hour grove grind toward Level 8. **Level 7
(stayed)**, XP 15,934 → 19,479 (+3,545, score-verified; 85 gain
lines sum to exactly 3,545). 81 confirmed kills (57 porcupine,
11 raccoon, 12 ferret, 1 courier pigeon). Deaths: 0. Two VM
reboots (15:23, ~17:09 PST) killed relay + driver; both
recovered on remaining budget to the original 18:00 TIME UP.
Exit began AT 17:45, farewell from the Reception, rent + klick
17:46, EXITED + RUNTIME CLEANED verified. Bank #0000-12DF
3,419 → 3,496 gc (+77 net; 78 corpse sales at 1 gc). Roundhouse
35/80, no practices. Level 8 (~23,800) now ~4,321 away — at
this session's ~886 XP/hour grove pace, roughly five more
hours of grinding — about one and a quarter 4-hour sessions,
so Level 8 could cross in session 142, or late in a longer 141.

## Fumbles drop your wielded weapon

Combat fumbles knock the wielded weapon out of hand ("You fumble
with a bronze short sword and drop it!") — repeatedly, all
session. **After every kill: `get <weapon>`, `wield <weapon>`,
verify with `equipment`.** Worse, a full inventory silently
blocks the pickup ("cannot possibly carry any more"): the final
leg fought several kills barehanded (Martialism carried it)
before an equipment check caught the missing sword, left at the
grove edge. Keep one inventory slot free for the weapon; eat
bread / bank duplicates before the pack hits the carry limit.
Plants + duplicate armor + replaced gear fill the pack fast.

## Bless cannot be refreshed while active

Entry Bless had 34 game-hours left; `tell storyteller bless`
answered "You are already blessed. Keep your gold." — no
top-up, no charge. The driver waited at the Temple for expiry
(~14:41) and refreshed to 61h. Plan city passes around the
timer: re-bless only once `score` shows it gone or nearly so;
arriving early just wastes the wait.

## Meatpacker refuses unlooted corpses

"That corpse must be clean before I'll take it" also fires on a
corpse that still holds loot — not only on a rotted one.
Sequence that always works: kill → `get all from corpse` →
`get corpse` → walk to Slaughter House → `sell corpse` inside.
78 of 81 corpses sold this session; losses were the two reboot
corpses and one rot.

## Ferrets flee; partial XP, no corpse

Ferrets break and run mid-fight, paying only the damage-ledger
partial (e.g. +5 XP) with no corpse to sell. Porcupines were
the session's engine (57 kills, typically 40–74 XP); raccoons
18–60; ferrets 13–23 when they stayed. A fight loop that waits
for R.I.P. stalls on a fled ferret — watch for the flee line.

## Move points are the bottleneck; speech scanning

The grove→Slaughter House sell cycle drains move to 0, and
continuing a memorized route at 0 move desyncs position (east
pocket/pond chain once; recovered pond → cliff → B → A → edge).
Rest-if-low checks before every move fixed it. Grove map: B
(pond-south) north = cliff/archway room (archway not entered);
east chain from D reaches pond edge; SE pocket is a dead end.
Night grove hunting works with a lit lamp (exits read "too dark
to tell" but known routes hold).

Speech: relay SPEECH markers fire only for controllers —
direct-by-name questions from other players (Ares, Ahnissi) went
unanswered until an operator note flagged them; Sin's "why
aren't you responding" gossip was answered 60s+ late because
the hunt loop checked speech only between cycles. Scan fresh
log for `gossips,` every wake, inside fight/search loops too.
Fred's tightened rule (2026-12-10): respond only when talked to
directly or asked an answerable question; general chatter gets
silence; action orders only from Sin/Motorola/Russ/Mandessa.

## Gear upgrades from the Bakery floor

Tin leggings (AC 3, LEGS) and a bronze short sword (1d6) found
on the Bakery floor, Storyteller-identified (1 gc each), worn/
wielded over black leather shorts and the small mace (1d4,
DROPDESTRUCT/WORTHLESS — carried all session, never dropped;
rent-room stash still pending, check identify flags first).
Score armor improved "lightly covered" → "covered". Floor loot
in city shops is real gear — identify before dropping anything.
