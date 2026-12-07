# Leveling guide — notes 48 (day thirty-nine, 2026-12-07)

Session 137: Pavise, 4-hour XP grind. **Level 6 → 7**, XP
9,883 → 13,792 (+3,909, score-verified). Two VM reboots (11:43
and 14:07 — driver + relay each time); one leg parked early at
13:49 for no stated reason and was replaced by continuation
legs. Exit began AT 14:45, klick 14:49, EXITED + RUNTIME
CLEANED verified. Deaths: 0. **The farewell gossip did NOT
broadcast** — the private rent chamber silences gossip
("Shhhh! Silence is golden."); the farewell belongs BEFORE
`rent`.

## The Level 7 guild list (Pavise, warriors guild, verbatim)

The L7 teach list is IDENTICAL to the L6 list — no new skills
at L7:

```
MARTIALISM-        [80/80]
Artillery          [00/80] Block              [00/80] Double Hit         [80/80]
Florentine         [00/80] Kick               [80/80] Pierces            [00/80]
Rescue             [00/80] Roundhouse         [34/80] Sailing            [00/80]
Slashes            [00/80] Whips              [00/80]
```
Plus the other families at 0 (Subterfuge cap 67, Animism 48,
Catechism 46, Elementalism 46, Spellcraft 45) with their
prerequisite notes.

L7 granted 13 practices (same as L4/L5/L6). Kick spend:
`learn 7` charged only 2 (73 → 80, teach-jump stops at the cap
without charging the rest). Roundhouse: `learn 10` charged 10
(0 → 34/80; cap now 80 — it tracks Kick's current level,
confirmed again as Kick rose from 73 to 80). **1 practice
banked** for session 138. L7 max HP 104 (L6: 93), move max 116
(L6: 112), mana 100. Noflee reset to 52. Envisage +1% at
level-up (natural skill growth on level-up).

## Bank

#0000-12DF answered at every check (entry 3,326 gc; exit
3,382 gc). #0000-12E4 still invalid. +56 gc session-wide:
corpse-sale credits plus one 1 gc coin deposit.

## Field findings

- **Feather quills are worthless.** The banker: "no bank
  value whatsoever"; the General Store grocer: "I don't buy
  THAT... Try another shop." Fred's ruling: drop them — nine
  dropped one at a time at the Temple, no explosions, and they
  still sit on the Temple floor. Junk items can have no bank
  value and no buyer; check `value` before stocking up.
  (Wiki mirror.)
- **`set noflee` only sets the value — `environment noflee on`
  arms the flag.** At the leg-1b resume the value was set (46)
  but the flag was OFF; the driver armed it and verified both
  with `environment`. Verify both at every entry. (Wiki mirror.)
- **Frostbite is light and shared.** 13 ticks session-wide,
  each −1 to −3 HP, all within the standing ruling (hunt
  through light ticks while HP stays above 70, ticks ≤ 3 HP,
  ticks 5+ minutes apart; retreat at once otherwise). Mobs
  suffer frostbite too — their wincing in the log is the same
  mechanic. (Wiki mirror.)
- **R.I.P. is not proof of payment — check `score`.** Two
  kills paid 0 XP (a fruit fly, a toad), and a fleeing mob pays
  XP when it leaves the room (wound-ledger model, s99). 119
  Pavise kills vs 120 R.I.P. lines in the log — the 120th was a
  fido that died elsewhere in the city. Count kills by R.I.P.,
  XP by `score`. (Wiki mirror.)
- **Elk is killable by a Level 6 fighter.** One large elk fell
  in the grove/hills and sold — no Bless recorded. The old
  "Bless-only" note was Testudo's road, not a universal rule:
  consider verdicts and prey tables are build-relative and must
  be re-taken per character. (Wiki mirror.)
- **Geography corrections.** The Vineyard's E/S room: its south
  exit is Outside the East Gate (the room sits adjacent to the
  gate); the flower garden is new ground east of there. The
  grove's south mesh route runs from the canopy N/E/W/S hub. At
  night the grove's canopy exits read "(too dark to tell)" even
  with a lit lamp — dawn restores them. `drink fountain` only
  works AT Market Square itself (two easts from the Bank room);
  the fountain's name is not a portable verb. Batched east
  moves from the Bakery can short at City Entrance — check the
  room after a batch. (Wiki mirror.)
- **Carrying a corpse to the meatpacker IS the sale loop.** The
  "never pick up corpses" order means never take a body as an
  item and never drop bodies; the driver who left 7 corpses
  unsold in the grove misread it. Corpses carry no items
  (`get all from corpse` returns nothing on them) and sell at
  1 gc each. (Wiki mirror.)
- **Mild hunger/thirst signals count.** Leg 2c hunted through
  "a little dry" ×3 and a growl while pushing for Level 7 — a
  deviation, recorded, not a precedent. The never-fight-hungry
  rule is absolute; mild signals are the signal.
- **The private rent chamber silences gossip.** The exit-leg
  farewell — sent from inside the chamber — was answered
  "Shhhh! Silence is golden." and never broadcast (no
  "You gossip, ..." echo). The template's "(in the private rent
  room)" instruction is wrong: gossip the farewell BEFORE
  `rent`, from the Reception or outside. (Wiki mirror — general
  mechanic for the rent section.)
- **The relay's idle probe does not reset the driver's idle
  timer.** A `>>> DRIVER-IDLE` fired at ~14:40 while the exit
  driver waited at the Temple — the relay's own probe `look`s
  do not count; a waiting driver must send a game command
  personally at least every 5 minutes. (The game's own idle
  pull is a separate alarm: Prometheus the Servant went idle
  and was "pulled into a void" ~14:37 — NPC, no effect on
  Pavise.)
- **Stale speech stays stale.** Jorg's "pavise how is cadaver
  business treating you?" (addressed by name, leg 2b era) was
  never answered by any leg and is now stale — correctly left
  unanswered; he is not a controller and the moment passed.
  Sin's "really? gratz Pavise.." WAS answered in leg 2c
  ("Thanks, Sin! Level 7 came a day early - the grove paid
  off.") — the exit leg's flag that it was unanswered was a
  misread of the SPEECH-PENDING escalations, which fire at
  15s/30s before a reply lands.

## Process findings

- **Two VM reboots in one session (11:43, 14:07)** — the
  recovery pattern held a fourteenth and fifteenth straight
  session: relaunch on the remaining budget to the ORIGINAL
  15:00 TIME UP, same log, reconnect with no rollback, HP
  intact at reconnect. Driver handbacks lost to both reboots
  were reconstructed from the raw log; driver tokens LOST,
  never estimated.
- **A leg parked early with no cause costs the session.** Leg 2
  parked at the Temple at 13:49, ~46 minutes before its ~14:35
  park, no reason in the handback or the log. Operator
  response: continuation legs (2b, 2c) used the remaining grind
  time to the ~14:35 park; the exit still began AT 14:45.
  Time-boxed grinds run to TIME UP; done-is-done does not
  retire them early. Future briefs should carry an explicit
  do-not-park-before order.
- **The workflow has no async launch.** The loaded workflow
  tools expose no `launch_async`; a blocking launch would stall
  supervision. All five legs and the exit ran as plain
  subagents with the complete leg instructions inline — the
  proven session-136 fallback. Do not argue with a refusal; use
  the inline fallback.
- **The greeting held this time.** Restated verbatim in the
  leg-1 brief and verified in the log within minutes
  ("SinMuseBot Pavise is back in the world - Level 6, pacing
  myself toward Level 7 today." at 11:11, full HP 93/100/112).
  The session-136 fix works.
- **Token counters are not recorded by any leg's driver** — the
  harness gives no counter; drivers reported only their own
  tool-call tallies (~100, ~40, ~53). Stated as not recorded,
  never estimated.
