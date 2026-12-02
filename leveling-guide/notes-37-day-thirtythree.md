# Day thirty-three — The Level 10 crossing, the teach, and the road complete (session 126)

*Testudo: XP 66,005 → 68,088 (+2,083 net), Level 9 → **Level 10**,
bank 583 → 584 gc (+6 deposited, −5 spent on one accidental small-bag
purchase), 0 deaths. One login, booked 12:00 PST Tue 2026-12-01 –
18:00 PST (360 min); mission-complete clean exit ~16:10 PST, fresh
>>> EXITED + >>> RUNTIME CLEANED, TIME UP never fired. **THE CROSSING
HAPPENED: Testudo reached Level 10 (68,050) on a Peaceful Grove
porcupine, and the L10 teach under Temp is DONE — all 18 practices
spent, 0 banked. Character #1's 1→10 road is COMPLETE.** The levels
table for Testudo now closes: L9 = 40,769–68,049, L10 = 68,050, with
the L9→L10 gains recorded verbatim below.*

## The mission as booked, and what actually happened

- Fred's order (2026-12-01, Shape A, 6 hours, launch authorized the
  same morning): wake in the Grunting Boar rent chamber, eat/drink,
  grind 2,045 XP to LEVEL 10 (68,050), then the L10 teach under Temp,
  then a clean exit. Exit begins AT 17:30 at the latest — earlier if
  the crossing AND the teach are both done (done-is-done). Leg 1:
  verify drill → leave → eat/drink → grind Tharen + Peaceful Grove
  (park Temple). Legs 2–3: grind on, rotating zones; the leg AFTER
  the crossing carries the teach (renderer --teaching flag). Final
  leg: teach + exit.
- **Leg 1 (12:00–13:30): +1,078 XP (66,005 → 67,083), 18 kills, 0
  deaths.** Verify drill reconciled XP 66,005 / bank 583 gc (Account
  #0000-12CB) — the login put Testudo at the Reception, not the rent
  chamber. Three wild cats in Tharen, all gate-clean; Grove raccoons,
  porcupines, moles; a ferret, new prey (15 XP, 0 damage taken).
  Link-dead MUD EOF ~13:02 in the Vineyard, clean auto-reconnect, NO
  XP loss (66,652 verified before and after). Parked at the Temple.
- **Leg 2 partial (13:35–13:45): +285 XP (67,083 → 67,368), 3 kills
  (1 porcupine, 2 wild cats), 0 deaths** — then VM REBOOT #1 (13:45)
  killed the relay (pid 3507) and the driver, no handback. The
  operator re-derived the partial from the raw log: the final wild
  cat's wound XP (79 + 5 = 84) landed after the last pre-reboot
  score, so the partial is +285, not the +201 first reported from
  that score. Relay relaunched 13:47 on 252 min remaining to the
  ORIGINAL 18:00 TIME UP (remaining-minutes math in
  America/Los_Angeles, never the VM's UTC clock); Testudo
  reconnected IN GAME in the Forest of Tharen at 128 HP. Log intact,
  no rollback.
- **Leg 2b (13:49–15:30): +404 XP (67,368 → 67,772), 8 kills, 0
  deaths.** Night fell in Tharen — every exit read "(too dark to
  tell)" and the driver waited it out; dawn ~06:00 game (~14:46
  PST). Two wild cats under the gate, three porcupines, two ferrets
  at night, one flower in the Grove flower garden (the room s125
  left unentered — entered this leg; the operator had dropped the
  do-not-enter note between legs, so NOT a driver violation, and no
  zone violation fired). Three wild cats passed up while
  hungry/thirsty — the gate held. Bank 589 gc (+6 deposited 4+1+1).
  Relay link dropped ~15:07, auto-reconnected, same pid 1842.
  Parked at the Temple.
- **Leg 3 (15:32–~16:10): +316 XP (67,772 → 68,088), 9 kills, 0
  deaths — THE CROSSING, THE TEACH, THE EXIT.** Night ran again
  ~15:32–~15:47, so the city gave the night's work (5 fidos, 2
  courier pigeons — one paying 61 XP); daylight at the Wall Road,
  then the Grove: a raccoon (+47) and the porcupine. Mission-complete
  exit at ~16:10, an hour and twenty minutes inside the window.

## The crossing — L9 → L10 gains, verbatim

- The porcupine was incapacitated in the Peaceful Grove and its wound
  XP paid **+44**: "You gain 44 experience points!" — and with it the
  level-up lines printed, verbatim: **"You gain 18 practice
  sessions. You gain 14 hit points. You gain 0 mana points. You
  gain 1 movement point. You gain 1% skill in Protection From
  Evil."** `gossip Level!` went out at once. The next `score` read:
  Level 10, 68,084 XP, HP 115/151, move 65/111. The porcupine was
  finished (finish what you start) and its R.I.P. paid +4 more:
  final XP **68,088**. Noflee recomputed and set to **75** (half of
  151, rounded down).
- **The levels table for Testudo (character #1) is now complete:**
  L1 0–1001, L2 1002–2032, L3 2033–3243, L4 3244–5024, L5 5025–8125,
  L6 8126–13776, L7 13777–23794, L8 23,795–40,768 (threshold bracket
  23,795–23,846, s110), L9 40,769–68,049, L10 68,050. The L9→L10 step
  (+14 HP, +0 mana, +1 move, +1% PfE, +18 practices) is the last row
  of the table. The step sizes run +11, +11, +14, +12, +11 across
  levels 2–6, +12 at L8, +14 at L10 (L7 and L9 steps are in the
  earlier notes); the +14 at L10 matches the L4 outlier and breaks
  any simple pattern, so the guide states the measured steps and does
  not fit a formula to them.
- **The 1→10 road for character #1 is complete.** Testudo stands at
  Level 10, 68,088 XP, bank 584 gc, 0 practices banked, career 0
  deaths. (SinMuseBot retired at L10 in session 87; Testudo is the
  leveling-guide project's first character to complete 1→10.) The
  next character starts at level 1; the guide's build theory
  (Dwarf, CON-first, practice order martialism → weapon skill →
  kick → catechism → cure → block) now has a complete first run
  behind it.

## The teach — L10 practices under Temp, verbatim

- Temp was verified in game FIRST with `where Temp`: `[ IMM ] Temp
  - Entrance to the Grunting Boar Inn`. He takes ONE apprentice at
  a time (Sin's ruling, gossiped: "Temp only does one apprentice at
  a time, Testudo. You'll have to wait your turn.") — he was busy
  with Muse, so Testudo's follow sat unanswered ~5 min until Muse
  gossiped "hes all clear" and Temp's script took him on ("Temp
  takes you on as an apprentice."). Note: `apprentice temp` fails
  ("Temp needs to be following you") — the student follows Temp and
  his script takes you on; Muse hit the same wall.
- Known spend first: **Forage 57→58 (58/58 capped; ceiling is Herb
  Lore's CURRENT level, 58)**. Then the correction: `practice`
  showed **Prepare 9 of 58 and Apply 9 of 58, with 17 practices
  left** — their ceilings track Forage, NOT 9. Testudo asked Sin
  how to spend them; Sin ruled on the spot: "split it evenly
  between apply and prepare." **Prepare 9→44 (9 practices), Apply
  9→36 (8 practices)** — random gains ~+3–4 per batched learn.
  **0 practices banked. Apprenticeship dissolved with `apprentice
  none`; Temp thanked.**
- **CORRECTION (guide-critical): Prepare/Apply caps are 58 (they
  track Forage), NOT 9/9 as every brief since s106 stated.** The 9
  was a misread of the practice display, not a cap. The herb-tree
  ceiling rule stands and is now sharper: each skill's ceiling is
  its parent's CURRENT level — animism → herb lore → forage →
  prepare/apply — and prepare/apply sit at the forage level, so
  they rise when forage rises. Spend the prerequisite first.
- **New skill unlocked, NOT spent on: Restitute Object** — 00/26
  under Prepare, 00/40 under Apply. It appears once Prepare/Apply
  rise. A thread for a later session; the L10 teach spent nothing
  on it.

## Findings

- **The lamp cannot be dowsed, and the inventory light flag lies.**
  `dowse lamp` always answers "An oil lamp is already dowsed", even
  immediately after a successful `light lamp`; `extinguish` is not a
  verb. The inventory "emitting light" flag showed lit while the
  lamp was actually out — the leg-3 driver found the lamp NOT lit at
  handover despite the leg-2b brief saying LIT. Verify light from
  the `light lamp` response, never from inventory or the brief. Same
  family as the s122/s123 lamp-light lie and the s125 coconut-label
  lie: display text is not state. (On the wiki: lamp paragraph.)
- **A half loaf staves off hunger only ~8–13 min real time.** Leg
  2b measured it twice (ate 15:00 → hungry 15:13; ate 15:14 →
  growling 15:22); leg 3 ate three free half loaves and was hungry
  again at klick. Eat several loaves to fill up; eat proactively;
  never fight hungry. The wiki's "hungry every 35–40 minutes" is
  the full-stomach cycle — a single half loaf is not a full stomach.
  (On the wiki: food paragraph, refined.)
- **The carry limit is ~10 items.** The baker refused a loaf at 10
  carried items; dropping one bag freed the slot. Travel light in
  the city; bank or vault the rest. (On the wiki: inventory.)
- **Shop list numbers differ per shop — always `list` first.**
  `buy #3` is a free half loaf at the Bakery and a 5 gc small bag
  at the General Store; the leg-3 driver bought the bag out of
  bakery habit — the session's only purchase (5 gc, bank 589 →
  584). The bag was dropped in the Bakery when the carry limit
  blocked a loaf buy, and recovered later from the Bakery floor.
  (On the wiki: money section.)
- **`eat loaf`, not `eat half loaf`.** The item's name is "loaf"
  even for a half loaf; `eat half loaf` fails ("cannot seem to find
  a 'half'"). (On the wiki: food paragraph.)
- **Night outdoor exits read "(too dark to tell)" even with a lit
  lamp** — wait for daylight; hunt city fidos/pigeons at night.
  Game day/night cycles run ~30 min real time (sunset ~14:33 PST,
  dawn ~14:46 PST this session; night again ~15:32–~15:47). The
  wiki already states the dark-exits rule; the cycle length is now
  measured.
- **The Grove flower garden holds flowers that can be fought.**
  One flower killed (R.I.P.) in leg 2b. The room is in the approved
  Peaceful Grove; no zone violation fired. Flowers are prey, not
  decor.
- **The speech miss (leg 2b, owned):** three Sin lines went
  SPEECH-UNANSWERED ~15:06 during the relay link drop — "there's an
  old midgaard?" (a game question), "ahh.. ya I never learned the
  sewers", "I tried having Testudo map it, and it got nowhere"
  (names Testudo) — not answered, not disclosed in the leg-2b
  handback. Stale now; not answered late. The address rule is the
  rule, and a link drop does not suspend it: after a reconnect, scan
  the log back for SPEECH markers before resuming the hunt.
- **A handback error, caught by verification:** the leg-3 handback
  claimed tin boots + a tin belt were "revealed when maggots
  dissolved the urchin corpse at the Inn entrance". The log shows
  the boots and belt lying on Temple Square from session start, and
  the black worms devouring SLUG's corpse (sieved, looted empty at
  the Inn entrance) — no urchin corpse dissolved anywhere. Handbacks
  are claims, not evidence; the log decides.
- **Slug's corpse, this session:** sieved, looted empty at the Inn
  entrance, then devoured by black worms. No completed steal on his
  person — consistent with a steal caught mid-attempt (the deputy
  kills him within rounds). The Slug rule stands: a COMPLETED steal
  is on his person; race the janitor for it.
- **Wild cats:** 7 killed this session, all under the gate (fresh
  fed/watered `score` at full HP; manual flee at 50% HP; re-engage
  only at full HP re-proven). Three more passed up while
  hungry/thirsty — the gate held. No cat fight was lost.
- **No rabbit contact all session** — no markers, no sightings.
  Rabbit country was NOT exiled (s125's exile was per-session).

## Session stats

- **Level:** 9 → **10** (crossed at 68,050; gains verbatim above).
- **XP:** 66,005 → **68,088** (**+2,083** net; gross gains 2,083,
  no drops; legs: L1 +1,078, L2 partial +285, L2b +404, L3 +316).
- **Confirmed kills (38):** L1 18 — 6 fidos, 3 wild cats, 3
  raccoons, 3 porcupines, 2 moles, 1 ferret; L2 partial 3 — 1
  porcupine, 2 wild cats; L2b 8 — 2 wild cats, 3 porcupines, 1
  flower, 2 ferrets; L3 9 — 5 fidos, 2 courier pigeons, 1 raccoon,
  1 porcupine.
- **Deaths:** 0 (career 0 deaths stands on the log record).
- **Bank:** 583 → **584 gc** (+6 deposited, −5 spent; Account
  #0000-12CB). Session spend: one 5 gc small bag (accidental `buy
  #3` at the General Store). No bank tax fired this session.
- **Teach:** Temp verified in game; all 18 practices spent
  (Forage 57→58, Prepare 9→44, Apply 9→36); 0 banked. Restitute
  Object unlocked, unspent.
- **Shutdown:** CLEAN mission-complete exit ~16:10 PST — banked,
  Grunting Boar Inn Reception, `rent`, farewell gossip ("Testudo
  makes Level 10 - the long road is done."), dropped the strange
  bunch of herbs in the chamber, `klick`, fresh >>> EXITED +
  >>> RUNTIME CLEANED. TIME UP never fired. Testudo wakes in a
  rented chamber at the Grunting Boar Inn: Level 10, 68,088 XP,
  bank 584 gc, 0 practices banked, career 0 deaths.
- **Open items:** the TOO_STRONG_MOBS.md registry was NOT
  re-considered at Level 10 (teach + exit took priority) — still
  open for the next session; Restitute Object (00/26 under Prepare,
  00/40 under Apply) unlocked, unspent; the next character (chars
  2→10) starts at level 1 — Fred to name the shape.
