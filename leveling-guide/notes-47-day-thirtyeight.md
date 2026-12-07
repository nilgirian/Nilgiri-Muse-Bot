# Leveling guide — notes 47 (day thirty-eight, 2026-12-06)

Session 136: Pavise, 4-hour XP grind. **Level 5 → 6**, XP
7,363 → 9,883 (+2,520, score-verified). One daemon restart
(driver + relay, 16:24); one driver blocked at the brief read
and replaced by an inline-briefed driver. Exit AT 18:41, klick
~18:43, EXITED + RUNTIME CLEANED verified. Deaths: 0.

## The Level 6 guild list (Pavise, warriors guild, verbatim)

```
MARTIALISM-        [80/80]
Artillery          [00/80] Block              [00/80] Double Hit         [80/80]
Florentine         [00/80] Kick               [73/80] Pierces            [00/80]
Rescue             [00/80] Roundhouse         [00/73] Sailing            [00/80]
Slashes            [00/80] Whips              [00/80]
```
Plus the other families at 0 (Subterfuge cap 67, Animism 48,
Catechism 46, Elementalism 46, Spellcraft 45) with their
prerequisite notes. New Martialism offers at L6 vs L5:
Florentine and Pierces appear; **Roundhouse's cap is 73 —
exactly Kick's current level**: a child skill's ceiling tracks
its parent's CURRENT level, the herb-tree rule confirmed inside
the warrior family. Kick's own detail line: prerequisite 100%
Martialism, "(80x100%) = 80 maximum Kick".

L6 granted 13 practices (same as L4/L5). Kick spend: batch 1
+36% (28 → 64), batch 2 +9% (→ 73), practices exhausted before
the cap. L6 max HP 93 (L5: 80), move max 112. Noflee reset to
46.

## Bank

#0000-12DF answered at every check (entry 3,297 gc; leg-2 entry
3,323; final verified 3,326 gc). #0000-12E4 still invalid. The
3 gc gap vs the expected 3,329 is three more 1 gc feather-quill
debits in the itemized ledger — the shop-index trap is now a
recurring tax; read the shop list before any `buy #N`.

## Field findings

- **Corpse timing is a system, not a detail.** Fresh corpses on
  city ground are cleaned by janitors within moments (two kills
  lost before `get corpse` landed); carried corpses rot to
  worms in ~35–45 minutes; and at the inventory item-count cap
  (~23 items, herb stock), even `get all from corpse` fails —
  the cap blocks looting itself, and shop purchases too (the
  baker refused a sale outright). Short loops, sell promptly,
  keep a slot free.
- **The silent bleed-out.** A porcupine fought to incapacitated
  and left unaided died of its wounds: no R.I.P. line, no
  printed gain — but the wound-ledger payment (+43) landed in
  the score total, and the crushed corpse was on the ground.
  Absence of a gain line is not proof of no payment; the corpse
  is the evidence. (Consistent with the s99 wound-ledger model:
  the ledger pays at death, whoever's room it happens in.)
- **Consider verdicts are build-relative.** For L6 Pavise the
  Peaceful Grove **mole** reads "lower level / very tough
  battle" and the **bat** reads a probable-death class — both
  do-not-engage, unlike Testudo's readings of the same rooms.
  Porcupine/ferret/raccoon read easy. Verdicts must be re-taken
  per character; yesterday's prey table does not transfer.
- **The grove out-yields the city, and re-sweeps pay.** Leg 2b:
  +348 XP in ~40 minutes of grove hunting; mobs wander/respawn
  into swept rooms, so a second circuit of the same ground paid
  again. City streets, by contrast, hit near-zero yield in the
  final hour of leg 2. Grove geography: all rooms named "A
  grove" on an offset grid — east/west do not mirror between
  rows; navigate by exit sets and landmarks. The hills fork's
  EAST branch leads to the grove; the north branch passes
  Fluffy toward the Tharen edge.
- **A considered mob can wander off before `kill` lands** —
  verdict read, prey gone south in the gap. Re-look before
  assuming a target persists.
- **Grapes are real rations.** Two bunches of ripe red grapes
  took Pavise from a growling stomach to "You are full!" — the
  carried-food fallback that saved the feast when the cap
  blocked the Bakery.
- **Connection drop + relay auto-reconnect restores the same
  room** with state (including hunger) intact; commands sent
  into the dead connection are silently lost — re-`look` after
  any suspicious silence.
- **New geography, unentered:** the Peaceful Grove's NW cliff
  room has "The Entrance Archway" north into the mountain
  (Mount Kofu direction). Flagged for Fred's ruling.
- Ordinal targeting: `consider 2.porcupine` failed (name
  truncated); plain `consider porcupine` after the first dies
  targets the next. Snapdragon on Main Street reads as a
  dangerous MOB, not a ground plant — not touched.

## Process findings

- **The session greeting must be restated in every brief.**
  Template rule since 2026-10-02, spelled out verbatim in
  brief-132 — but the delta briefs for 134–136 only pointed at
  the template, and leg 1's driver said nothing for ~18 minutes
  until Fred asked in chat. Operator fix: restate the greeting
  explicitly in every brief and check the log for it in the
  leg's first minutes.
- **A driver can refuse a brief FILE.** Leg 2's first driver
  blocked at the read ("did not pass a safety check") and sent
  no commands. Recovery: hand the complete instructions inline
  in the task assignment instead — legs 2/2b/2c and the exit
  all ran clean on inline briefs.
- Daemon restart #4 of the Pavise era killed leg 1's driver AND
  the relay at 16:24; heartbeat alone read fresh while the
  relay was already dead — liveness is heartbeat age AND
  pidfile existence, together, as re-learned in session 135.
