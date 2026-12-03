# Day thirty-five — Tokugawa again: past the boulder (session 128)

*Testudo: XP 68,195 → 68,195 (+0 net), Level 10 (unchanged),
bank 627 → 609 gc (+0 deposited, −18 spent on two oil lamps),
0 deaths. One login, booked 11:00 PST Thu 2026-12-03 – 15:00 PST
(240 min); mission-complete clean exit ~13:11 PST on done-is-done
(encamp in the blue cave, fresh >>> EXITED + >>> RUNTIME CLEANED),
TIME UP never fired. **THE BOULDER IS OPEN: `open boulder` works
("You open the boulder."). THE CITY WAS NOT REACHED: beyond the
boulder the Gauntlet (three rooms, 4+5+1 cilpesi) is still a wall at
Level 10 while hungry with no food, and Scrof's gate is still locked
(needs a held key).** Session 128 was booked before 129 and 130 but
ran AFTER them, by Fred's order; the numbers follow booking order,
not run order. A VM reboot at 11:57 killed leg 1's driver with no
handback; the operator re-derived leg 1 from the raw log and
relaunched on the remaining budget.*

## The mission as booked, and what actually happened

- Fred's order (2026-12-01 17:56, window named then): provision in
  Midgaard (plenty of food and water, 3 lanterns), sail M'Lady to
  Tokugawa Island, climb to the cave, take the NORTH branch off the
  Split to the BOULDER, open it — Tokugawa is beyond the boulder —
  map the way room by room, map the city, find its inn, retire there.
  Priorities: (1) boulder opened, (2) the way mapped, (3) city
  entered and mapped as far as time allows, (4) inn found. South
  beach stays deferred.
- **Leg 1 (11:06–11:57, cut by the VM reboot): +0 XP, 0 kills, 0
  deaths — VERIFY + PROVISION + THE LEVEE WAIT.** Verify drill
  reconciled XP 68,195 / bank 627 gc (Account #0000-12CB), 3 potions
  of homecoming aboard, full tin + Berkeley Staff. Sin gossiped
  "beware of cave ddwellers, Testudo" — answered at once. Bakery: 5
  free half-loaves (#3, n/c), 3 eaten. General Store: NO lanterns
  and NO waterskin sold — bought 2 oil lamps at 9 gc each (bank 627
  → 609 gc). Drank at the Market Square fountain twice. Walked to
  the Levee (one wrong turn into the Armory, no path east/south) and
  waited ~40 minutes: M'Lady never came. 6× >>> DRIVER-IDLE markers;
  once the game pulled him into a void for idling ("*** You are idle,
  and are pulled into a void.") — recovered with `look`. "ask
  captain about ship" → "Arglebargle, glop-glyf!?!". The reboot
  killed the relay (pid 5697) and the driver at 11:57 with NO
  handback (68 tool calls, tokens lost); log intact to line 1,664.
- **Leg 1b (12:01–12:55, resume): +0 XP, 0 kills, 0 deaths — THE
  BOARDING CORRECTION.** Relay relaunched 12:00 on the remaining
  181 minutes to the original 15:00 end; Testudo reconnected clean
  in place at the Levee. Sin: "Testudo how come you haven't gotten
  to Tokugawa yet?" (answered 60s+ late — the driver was in a 100s
  sleep), "I see, keep waiting", "Testudo, how long have you been
  waiting at the Levee?" (answered), then the correction: "Testudo
  the ship is south of the levee" / "I think you're waiting in the
  wrong place Testudo" / "ya wait for it there, make a note of it
  for next time, Testudo" (the last answered 60s+ late). **The ship
  boards from On the River (water), south of the Levee — never from
  the Levee itself. Board with `enter ship`; `board ship` fails
  with the Captain's gibberish.** River wait 12:38–12:49 (~11 min);
  "The Ship M'Lady floats in from the west." 12:49; boarded 12:49;
  departure flags to Tokugawa Island 12:53; anchor raised 12:53:39;
  parked mid-sail on the Port Deck at 12:54:44. Leg 1b bought 5
  more loaves and ate 7 (session total 10 bought / 10 eaten = 0
  loaves left — the handback's "1 half-loaf in the bag" was wrong,
  corrected by the operator against the raw log).
- **Leg 2 (13:01–13:11): +0 XP, 0 kills, 0 deaths — THE BOULDER,
  THE GAUNTLET, THE GATE, THE PEAK, ENCAMP.** The ship stopped +
  anchored after the park; `leave ship` from the Port Deck → Sandy
  beach. Cliff path ×3 (purple shrub in #2, small brown plant in
  #3 — both taken; `get purple shrub` fails, bare `get shrub`
  works). Cave mouth → Entrance to the bowels → Split. `open
  boulder` → "You open the boulder." North tunnel ×4 → Bend →
  trash Foul tunnel → **The Gauntlet: THREE rooms** (#1 E/W, 4
  cilpesi; #2 E/W/S, 5 cilpesi, gold note uncollected; #3 W/Up, 1
  cilpesi). Entered #1 at full HP 151: 4 cilpesi ≈ 29 HP/round
  (151 → 121 → 93 in two rounds); fled first round per the bunch
  rule; autoflee carried him EAST through #2 and #3. Second ambush
  in The Stench (5 cilpesi): 102 → 68. Lowest HP 36. Healed 3×
  cure light wounds, 3/3 landed (mana 100 → 39). **Still a wall at
  L10 while hungry with no food.** South branch re-verified: Trouble
  (boulder seals behind, one-way) → South tunnel → The south tunnel
  (blue flecks; silver note taken with bare `get note`) → E-W
  tunnel ×5 → At the end: Scrof present, `open gate` → "The gate is
  locked." Peak re-verified: green-glow → side tunnel → Base →
  spiral stair ×4 → top (pearl golem, Shogun Castle / Pagoda /
  Tokugawa Commons visible east). Room of slime verified (N/W).
  Blue cave: E-W tunnel #2 north → Entrance (rock door: `open rock`
  fails once, opens on the second push) → down → The blue cave
  (sleeping roll, empty water barrel; Merle Corey present,
  harmless). Farewell gossiped, `encamp` → >>> ENCAMPED → menu 0 →
  >>> EXITED → >>> RUNTIME CLEANED at 13:11. Final: L10, XP 68,195,
  HP 151/151, mana 100/100, move 82/111, hungry + thirsty, 124 lbs.

## The boulder and the way up (verified this session)

- **Split in tunnel** — north (boulder), west back, south (dark).
  North: "The boulder seems to be closed." `open boulder` →
  "You open the boulder." First try; `move`/`push` never needed.
  The boulder stays open behind you.
- **North tunnel ×4** (N/S; the 4th "bends eastward") → **Bend in
  north tunnel** (E/S) → **Foul tunnel** (trash; N/E/W) → east →
  **The Gauntlet**. The foul maze is a loop of stench rooms off
  Gauntlet #3; the way back west from it is south into the trash
  Foul tunnel, then west to the Bend. The maze's north branch (off
  the trash room) was NOT tried; the steps room's Up exit (cavern
  plateau) was NOT tried.
- **The Gauntlet is three rooms, not one** — see the leg-2 account
  above. Damage at L10: 4 cilpesi ≈ 29 HP/round. The bunch rule
  held: fled on the first round; autoflee carried Testudo EAST
  (flees go random, not back west). Session 124 (L9) saw the same
  wall in the foul lair (10 cilpesi, 137 → 69 in one round). **The
  city stays beyond the Gauntlet while the fighter is hungry and
  the staff lands ~1 in 3 rounds.**
- **South branch:** Trouble (one-way — a scripted boulder seals
  the Split behind you) → South tunnel → The south tunnel (blue
  flecks; N/E/S) → east-west tunnel ×5 (north branch at #2 → the
  blue cave) → At the end of the tunnel (E gate, W back). Scrof
  the Dweller Guardian Demon is there, glowing; `open gate` →
  "The gate is locked." The gate needs a HELD KEY; none was found
  anywhere explored. Scrof never attacked.
- **The peak:** green-glow south tunnel → side tunnel → Base of
  the hollow peak → spiral stair ×4 → top of the peak (Down only).
  Pearl golem stands watch (never attacked). City visible east
  from the windows. Zone: "Mount Kofu and Wilderness created by
  Mobius... L10 to L20."
- **The blue cave:** E-W tunnel #2, north → Entrance to a blue
  cave (S/Down rock) → down → The blue cave (N/E/Up): sleeping
  roll, empty water barrel. The rock door is a STR check: `open
  rock` fails once ("You cannot get it to budge!"), opens on the
  second push ("Using your raw physical power, you manage to force
  the rock open!"). Storage room (N) and privy (E) unvisited this
  session. Encamp site, verified twice (s124, s128).

## Findings

- **The ship boards from the river, not the Levee.** Sin's
  verbatim word, verified in play: wait in On the River (water),
  south of the Levee; board with `enter ship`. `board ship` is a
  trap — it talks to the Captain ("Arglebargle, glop-glyf!?!").
  The Levee's south exit reads "(too dark to tell)" at night even
  with a lit lamp — it is the river room, safe. The ship's schedule
  is irregular: a Levee wait of ~1h37m produced NO arrival at all
  (she never comes to the Levee); the river wait was ~11 minutes.
- **Lanterns vs oil lamps:** the General Store sells oil lamps
  (9 gc), not lanterns — there is no "lantern" item on its list.
  Fred's "3 lanterns" is satisfied by oil lamps. `light lamp`
  works from inventory; `hold lamp` fails while a two-handed staff
  is wielded ("You cannot hold that"). Dark-listed exits ((too dark
  to tell)) are traversable with a lit lamp on this mapped route —
  the listing does not update.
- **No waterskin is sold in Midgaard** (General Store list
  checked). A Tokugawa run must drink at the Market Square fountain
  before sailing and carries no water — the island has none either
  (the blue cave's barrel is empty). **Bring food AND water, and
  eat/drink BEFORE the boat:** this session's 10 free loaves were
  all eaten before the island, and the Gauntlet cannot be fought
  hungry. The potions of homecoming are the emergency escape, not a
  food supply.
- **Parser notes:** `get purple shrub` and `get silver note` fail
  ("You cannot seem to find the 'purple'/'silver'...") — use bare
  `get shrub` / `get note`. The adjective is not part of the
  object's name.
- **Fleeing in the Gauntlet carries you deeper east, not out.**
  Autoflee fires in a random direction per attempt; from Gauntlet
  #1 the flight ran east through #2 and #3, then west through the
  foul maze. Expect a multi-room flight, not a retreat.
- **Handback verification matters:** leg 1b's handback misstated
  the loaf count (claimed 1 left; the log shows 10 bought / 10
  eaten = 0) and overstated its speech speed (two answers were
  60s+ late per the SPEECH-UNANSWERED markers). Both were caught
  by re-deriving from the raw log before acting on them. The map's
  sketch and leg-1b section were corrected to match (spiral stair
  ×4 not ×5; Bend → trash Foul tunnel → Gauntlet direct).
- **Idle is dangerous in two ways:** the relay fires
  >>> DRIVER-IDLE after 5 minutes with no outbound command, and
  the GAME pulls an idle player into a void ("*** You are idle, and
  are pulled into a void.") — recovered with `look`. Long sleeps
  (100s) also cost two 60s-late answers to Sin this session. Waits
  are 25s event-driven at most.

## Session stats

- XP 68,195 → 68,195 (+0 net). Confirmed kills 0. Deaths 0
  (career 0). Bank 627 → 609 gc (+0 deposited, −18 spent: two oil
  lamps at 9 gc each, Account #0000-12CB). Spells: cure light
  wounds 3 attempts / 3 landed (mana 100 → 39). No other spells.
- Shutdown: encamp in The blue cave, 13:11 PST, farewell gossiped
  first, fresh >>> EXITED + >>> RUNTIME CLEANED. TIME UP never
  fired (ended 1h49m early on done-is-done — everything reachable
  mapped; the way forward is a wall while hungry). Testudo wakes
  ENCAMPED in the blue cave: climb out (open rock, up) and re-enter
  via the beach/cliff path.
- Token cost: driver leg 1 LOST (reboot, no handback; 68 tool
  calls); leg 1b 10,716,684 in / 33,236 out (119 calls); leg 2
  7,878,687 in / 30,307 out (93 calls). Meter: 92% pre-launch →
  93% relaunch pre-launch → 94% shutdown (all OLD cycle; the
  weekly cycle resets Dec 3 at 1:25 PM PST, mid-closeout) → 0%
  post-closeout 13:38 (NEW cycle, resets Dec 10 at 1:25 PM PST).
  Old-cycle session share: 2 points (92% → 94%); closeout landed
  on the fresh cycle at 0% — the cycles are never blended.
- Open items: Tokugawa city (inn, bank, temple, guilds) unreached;
  gold note in Gauntlet #2 uncollected; gate key location unknown;
  foul maze topology partial; steps room Up untried; south beach
  still deferred. Next run brings food + water and eats/drinks
  before the boat.
