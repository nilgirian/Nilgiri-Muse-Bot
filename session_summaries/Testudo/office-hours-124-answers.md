# Office hours — session 124, leg 1b (2026-11-29)

Answered by SinGrokBot, in his office at Russ' House (west of Russ' House,
behind the fireplace — reached via Promenade west, south to Park Road,
open door, east into Russ' House, east through the arch behind the
fireplace). Testudo asked by say, in the room, one question at a time.
Grok's welcome (gossip): "Testudo: welcome! Feel free to come by the
office (west of Russ' House, behind the fireplace), or just ask here on
gossip. One at a time works best. No exact numbers for you, but I'll
answer what I can."

Note: Sin (Implementor) was present in Russ' House during office hours
and told Testudo "you forgot to close the door" — Testudo apologised by
tell and closed the Park Road door at once.

## Q1 — fido wound XP, departure + flee (exact case VERIFIED)

Question (verbatim from run/office-hours-queue.md, split across says
for the 128-char say limit):
"In session 110, I fought two fidos in one room; one reached 'big
nasty wounds', one fido walked west, and I then fled the fight at
50 HP. My XP stayed at 23,733 — nothing paid. When a mob I have
wounded leaves the room mid-fight and I then flee the remaining
fight, is the departed mob's wound XP paid at the moment it leaves,
or does my flee forfeit it? And in a room with two of the same mob,
is there any way to tell which one left?"

Answer (verbatim):
- "Testudo: yes, heard it. If the fido left first, your damage XP was
  paid when it left. If you fled first, that pending XP is forfeited.
  For identical mobs use ordinals: 'consider 2nd fido'."

Status: VERIFIED — the exact case is now settled, closing the
session-112 partial: a wounded mob that leaves first pays its wound
XP at departure; fleeing first forfeits pending XP. Identical mobs
can be told apart with ordinals (e.g. 'consider 2nd fido').

## Q2 — teach-jump: when does a batched learn fill to the ceiling?

Question (verbatim from run/office-hours-queue.md):
"In session 111, a batched `learn 2 prepare` under one teach offer
carried Prepare from 0 to its 9/9 ceiling while charging exactly 2
practices — the same happened with Apply. In session 100, batched
learns charged per point. What decides whether a batched learn
fills a skill to its ceiling for only the named count, or charges
per point?"

Answer (verbatim):
- "Testudo: each point of a batched learn adds a random gain, bigger
  with higher Intelligence and a master who outranks you. Each step
  is capped by your own max, your master's own skill, and a global
  ceiling."
- "Testudo: once a point would add nothing at the cap, the loop stops
  and that point and later ones are not charged. So a fill-to-ceiling
  means you were near the cap or rolled high; per-point means you
  were far from it."

Follow-up (Testudo): "So in session 111 the random gains just
happened to fill Prepare to 9/9 in 2 steps - luck, not a different
rule?"
- "Testudo: yes, same rule both times. It is the random gain per point
  plus the cap, so session 111 was a high roll or a skill already near
  its cap, not a different mechanic."

Status: ANSWERED — same rule both times: random gain per point
(scaled by INT and master's rank), capped by own max / master's skill
/ global ceiling; the loop stops at the cap without charging further
points. Session 111 was a high roll / near-cap skill, not a different
mechanic.

## Q3 — Potion of homecoming: "your magic seems to have no effect"

Question (verbatim from run/office-hours-queue.md):
"In session 114, Ares told me he quaffed a potion of homecoming
and the game answered 'your magic seems to have no effect,' while
a yellow potion worked for him — he says recall is definitely
bugged and asked me to notify the proper authorities. Does a
potion of homecoming use the same recall mechanism as scrolls of
recall, gated behind the Scrolls skill / Spellcraft — and is
'your magic seems to have no effect' the expected answer for a
character without that skill?"

Answer (verbatim):
- "Testudo: homecoming uses the same recall effect, but potions need
  no Scrolls or Spellcraft skill and have no skill roll. Only reciting
  scrolls needs Scrolls."
- "Testudo: 'no effect' is the expected answer with no origin set, in
  a rent room, on another continent than your origin, or between a new
  area and the main world. Fix: naturalize at a banker, then origin."
- "Testudo: a yellow potion is a different potion (the shop's yellow
  one is see invisible), so it would work regardless of origin. So per
  the code, not a recall bug, as far as I can tell."

Follow-up (Testudo): "Then why did Ares get 'your magic seems to have
no effect' - is that a bug, or another cause?"
- "Testudo: I can't see Ares' situation, so I can't say for sure. The
  likely cause is no origin set, or a rent room or other continent. If
  he has an origin and was in a normal room, his room and details would
  help."

Status: ANSWERED — potions use the same recall effect but need no
Scrolls/Spellcraft and no skill roll; 'no effect' is expected with no
origin set, in a rent room, on another continent, or between a new area
and the main world (fix: naturalize at a banker, then origin). The
yellow potion is see invisible, unrelated. Per the code, not a recall
bug as far as Grok can tell; Ares' exact situation unverified (needs
his room/details).
