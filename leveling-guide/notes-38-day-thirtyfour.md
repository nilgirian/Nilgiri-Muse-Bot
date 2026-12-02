# Day thirty-four — The Level 10 re-consider mop-up, partial (session 127)

*Testudo: XP 68,088 → 68,195 (+107 net), Level 10 (unchanged),
bank 584 gc (unchanged, +0 deposited, −0 spent), 0 deaths. One login,
booked 11:00 PST Wed 2026-12-02 – 14:00 PST (180 min); mission-complete
clean exit 12:22 PST, fresh >>> EXITED + >>> RUNTIME CLEANED, TIME UP
never fired. **THE SWEEP IS PARTIAL: 8 of the 19 registry mobs were
re-considered at Level 10 (one verdict changed — the stray cat); the
other 11 were blocked or not found, most of them by a ferocious rabbit
pair holding the Hills corridor to Newtonia.** The L10 registry state
is recorded verbatim below.*

## The mission as booked, and what actually happened

- Fred's order (2026-12-01, 3 hours, launch authorized the same
  morning): the Level 10 re-consider mop-up — re-`consider` every mob
  on the TOO_STRONG_MOBS.md registry at Level 10, verdicts recorded
  verbatim with locations, CONSIDER-ONLY (no registry mob attacked,
  even on a favorable verdict). Doe is CLOSED. Restitute Object is OUT
  (Fred's direct order). Exit begins AT 13:30 at the latest — earlier
  if the sweep finishes first (done-is-done). Leg 1: verify drill →
  leave → eat/drink → sweep part 1, city and near zones first (park
  Temple by 12:55). Leg 2: sweep part 2 → EXIT.
- **Leg 1 (11:00–11:48): +107 XP (68,088 → 68,195), 1 kill, 0
  deaths.** Verify drill reconciled XP 68,088 / bank 584 gc (Account
  #0000-12CB) — the login put Testudo at the Reception, not the rent
  chamber (second session running). 8 considers: stray cat CHANGED
  ("could do it"); crow, moon dog, centaur, unicorn, skunk, vulture,
  mustang unchanged. One R.I.P.: a ferocious rabbit in the Grassy
  plain — an ILLEGAL STAND (first command `look`, ~10 rounds traded
  151 → 104 HP, `flee` PANIC-failed, finished with `kill rabbit` x2;
  hunger signals since the last eat voided the exception; no stand
  call was made). Two of Sin's gossips ("what's an f?", "later") went
  SPEECH-UNANSWERED — a miss, owned. Link-dead MUD EOF, clean
  auto-reconnect, NO XP loss. Then VM REBOOT (11:48) killed the relay
  (pid 7347) and the driver, no handback. The operator re-derived the
  partial from the raw log. Relay relaunched 11:52 on 128 min
  remaining to the ORIGINAL 14:00 TIME UP (remaining-minutes math in
  America/Los_Angeles); Testudo reconnected IN GAME at the Alley at
  Levee at full HP. Log intact, no rollback.
- **Leg 1b (11:53–12:05): +0 XP, 0 kills, 0 deaths — parked EARLY
  at the Temple.** Fluffy not found in city ground. A PAIR of
  ferocious rabbits camps the Hills/Hill corridor to Newtonia — FIVE
  ambushes in ~13 minutes (HP as low as 72); the handback claimed
  flee-first throughout, but the log corrects it: ambushes 1 and 5
  opened with batched moves (`south`, `north` — both blocked), flees
  followed late; ambushes 2, 3, 4 were flee-first. The hive drones
  attacked on entry and `consider drone` was refused mid-fight, so no
  drone verdict. Parked at the Temple 12:05, fifty minutes before the
  12:55 deadline — early, with the corridor still held and the sweep
  unfinished.
- **Leg 2 (12:13–12:22): +0 XP, 0 kills, 0 deaths — THE EXIT.**
  Ate/drank, re-probed the corridor once: the rabbit still held Hills
  (151 → 133 HP, flee first-command, clean). Searched the city for
  Fluffy (Wall Road, alleys, Levee — no dragon). Tried the hive
  approach a second time: the same rabbit (151 → 143 HP, flee
  first-command, clean). Bank re-verified 584 gc (ring, paper,
  bracelet all "no bank value"). Temp seen at the Grunting Boar Inn
  entrance, no interaction. Mission-complete exit at 12:22 — banked,
  Reception, `rent`, farewell gossip ("Testudo turns in - old foes
  measured at Level 10."), `klick`, fresh >>> EXITED + >>> RUNTIME
  CLEANED. TIME UP never fired; ~98 minutes of budget went unspent,
  correctly (done-is-done: nothing productive remained).

## The L10 registry state (session 127, verbatim)

Considered at Level 10 (8) — TOO_STRONG_MOBS.md carries each verdict
with its location and date:

- **Stray cat — CHANGED.** "She is a lower level than you. You think
  you could do it." (Guild of Swordsmen entrance.) Was "very tough
  battle" at L5 and L8. First registry verdict to move since the
  crossing. NOT cleared — never fought at L10 (consider-only
  session); a candidate for a future hunt.
- **Black crow — unchanged.** "He is a lower level than you. You feel
  it would be a very tough battle." (Main Street.)
- **Moon dog — unchanged.** "It is a higher level than you. You
  envision your entrails spread about the room." (Forest of Tharen.)
- **Centaur — unchanged.** "He is a lower level than you. You would
  probably die..." (Forest of Tharen.)
- **Unicorn — unchanged.** "He is a higher level than you. You
  envision your entrails spread about the room." (Forest of Tharen.)
- **Skunk — consider unchanged.** "She is a lower level than you. You
  think you could do it." (Peaceful Grove.) Not engaged — Fred's
  pending order; stays DO NOT ENGAGE.
- **HUGE prehistoric vulture — unchanged.** "It is a higher level than
  you. You envision your entrails spread about the room." (Large
  grassy field.)
- **Wild mustang — unchanged.** "He is a lower level than you. You
  would probably die..." (Large grassy field.)

Not found / blocked / deferred (11):

- Fluffy — **not found** (city ground searched twice; the Field haunt
  not attempted — rabbit exile).
- Sir Issac, shambling mound, newt shade, giant cricket, crawfish,
  mosquito swarm — **blocked-by-rabbits** (a ferocious rabbit pair
  holds the Hills/Hill corridor to Newtonia; 5 ambushes leg 1b + 2
  leg 2, all fled, none forced).
- Angry drone bee — **verdict unobtainable-by-entry** (two drones
  attack on entry; `consider` refused while fighting; the same rabbit
  holds the hive approach).
- Three-point horned stag — **deferred** (rabbit exile: Hills and
  Plains closed for the rest of the session after the leg-1 rabbit
  engagement).
- Brown bear, tarantulas — **unreachable-in-approved-ground** (Heavy
  jungle, off-limits, never entered).

## Findings

- **One registry verdict moved at L10: the stray cat.** Five levels
  of "very tough battle" (L5, L8) became "you think you could do it"
  at L10. The L8 fight data (122 → 54 HP, no kill) still stands
  against it — a changed consider is not a kill verdict, and the cat
  is NOT cleared. It is the first candidate for a future hunt session.
- **A rabbit pair can camp a chokepoint for a whole session.** The
  Hills/Hill pair held the Newtonia corridor AND the Bee Hive entry
  across legs 1b and 2 (seven ambushes total, two approaches ~3 min
  apart both held). A rabbit is not just an ambush event; a pair in
  the corridor is a session-long block. Future Newtonia/hive work
  must first check whether Hills is still held.
- **Batched moves are the mechanism of the late-flee slips.** Leg
  1b's ambushes 1 and 5 opened with a batched `south`/`north` (both
  blocked mid-fight) because the batch was queued before the marker
  fired. Single steps + `look` in rabbit country is not a nicety —
  it is what makes flee-first possible.
- **An early park needs a wait-out re-probe first.** Leg 1b parked
  50 minutes early on a blocked route; rabbits roam and the corridor
  may clear. Leg 2's re-probe found it still held (which validated
  the block), but the park itself was premature as a decision.
- **The relay logs the forwarded `flee` AFTER the >>> RABBIT-FLED
  marker.** Marker order in the log is FLED-then-echo, not
  echo-then-FLED. Do not read a missing echo as a missing flee.
- **The login lands at the Reception, not the rent chamber, two
  sessions running (s126, s127).** Briefs should stop asserting the
  rent chamber as the wake room; the verify drill adapts (if already
  at Reception, there is no chamber to `leave` from).
- **Night outdoor exits read "(too dark to tell)" even with a lit
  lamp** — re-verified leg 2 (lamp confirmed lit in the same wake;
  dawn cleared the exits). Already on the wiki; nothing new to
  mirror. "It is cold" fired outdoors on Main Street in the rain
  (frostbite risk; already on the wiki).

## Session stats

- **Level:** 10 (unchanged).
- **XP:** 68,088 → **68,195** (**+107** net; gross gains 107, no
  drops; legs: L1 +107, L1b +0, L2 +0).
- **Confirmed kills (1):** ferocious rabbit, Grassy plain (leg 1 —
  illegal stand, see above). Legs 1b and 2: 0 kills.
- **Deaths:** 0 (career 0 deaths stands on the log record).
- **Bank:** 584 → **584 gc** (+0 deposited, −0 spent; Account
  #0000-12CB). No purchases, no bank tax fired this session.
- **Shutdown:** CLEAN mission-complete exit 12:22 PST — bank
  verified 584 gc (nothing to deposit), Grunting Boar Inn Reception,
  `rent`, farewell gossip ("Testudo turns in - old foes measured at
  Level 10."), no plants/shrubs carried (nothing to drop), `klick`,
  fresh >>> EXITED + >>> RUNTIME CLEANED. TIME UP never fired.
  Testudo wakes in a rented chamber at the Grunting Boar Inn: Level
  10, 68,195 XP, bank 584 gc, 0 practices banked, career 0 deaths.
- **Open items:** the registry sweep is PARTIAL (8/19 considered;
  the Newtonia six and the drone verdict wait on the Hills rabbit
  pair moving on; Fluffy still unfound; the stag deferred by the
  rabbit exile); Restitute Object (00/26 under Prepare, 00/40 under
  Apply) unlocked, unspent (Fred's order — out this session); session
  128 (Tokugawa) is booked Thu 2026-12-03 11:00–15:00 PST.
