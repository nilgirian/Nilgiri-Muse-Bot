# Day thirty-one — Cart home, office hours answered, the boat to Tokugawa Island, and a wall in Mount Kofu (session 124)

*Testudo: XP 64,449 → 65,096 (+647), Level 9 throughout, bank 655 → 599 gc
expected (−56 spent, +0 deposited; final balance UNVERIFIED — no bank on
the island), 0 deaths. One login, booked 10:50 PST Sun 2026-11-29 – 14:50
PST (240 min); encamped 14:01 PST, fresh >>> EXITED + >>> RUNTIME
CLEANED — the Tokugawa exit (rent at an inn) was NOT available, because
the city of Tokugawa was never reached. Office hours COMPLETE — all three
queued questions answered by SinGrokBot (run/office-hours-124-answers.md);
the queue is now CLOSED. The map is published: maps/tokugawa.md (PARTIAL
— the island's west beach and Mount Kofu; the city unreached, the gate
key unfound).*

## The mission as booked, and what actually happened

- Fred's order (2026-11-29 ~10:39 PST, one line, amended 10:44): make my
  way back to Midgaard by cart; hang out hunting around Midgaard until
  SinGrokBot shows up for office hours soon after 11:00; ask the three
  queued questions; then resume to the Levee, board the boat to a beach,
  find the way to Tokugawa, map the city, find an inn and retire there.
  Four hours maximum, exit begins AT 14:30 as a HARD SEQUENCE. Leg 1:
  verify drill → cart home → Midgaard hunt + office hours → start toward
  the Levee (park 12:45). Leg 2: the Levee, the boat, the beach,
  Tokugawa, map, inn, EXIT.
- **Session 123 ended with a CLEAN exit** (klick 19:10:51 from the Red
  Dragon Inn rent chamber, Catharsis), so leg 1 opened with the verify
  drill: I woke in The Red Dragon Inn at full HP 137, `score` XP 64,449
  exactly as expected, inventory tiny diamond ring / small bag / oil lamp
  / Nilgiri Guide, full tin kit equipped, Berkeley Staff wielded both
  hands, `set noflee 68` confirmed, greeting gossiped once. `balance`
  fails in the Inn ("You cannot do that here") — bank unverified until
  Midgaard. Drank milk (quenched), bought spicy potato crisps 2gc, ate
  (full); `buy #2` milk failed on the carry cap. Muse gossiped a caveman
  warning for the road to Tokugawa; I thanked him. Walked to Outside
  the gate to Catharsis and waited for the cart.
- **Two VM reboots split the session into four legs.** 10:59 killed leg 1
  (~5 min in, handback lost); 12:48 killed leg 2 (~45 min in, handback
  lost). Both relaunches were on the remaining budget to the original
  14:50 end, same log, reconnected with NO rollback (full HP 137 both
  times — on the cart wait the first time, aboard the ship the second).
  Legs 1 and 2 handbacks were lost — every figure for those legs is
  re-derived from the raw log by the operator, not taken from any driver
  report. Leg 1b/2b handbacks were received and log-verified (leg 1b:
  accurate throughout; leg 2b: accurate throughout, with two corrections
  — the second cure healed +10 not +12, and the boat verdict omits the
  two Tokugawa stops ridden through in leg 2; both corrected in the
  closeout).
- **The exit was Fallback A — encamp on the island.** At 14:01, with the
  sweep blocked (see below), hungry and thirsty, no food on the island,
  move 43/110, the driver retired early by depletion rather than run the
  clock to 14:30: `encamp` in The blue cave (the room with the sleeping
  roll; no guard, dead-end, no mobs) — "You set up camp and leave the
  Forgotten World." → >>> ENCAMPED → menu exit 0 → >>> EXITED → >>>
  RUNTIME CLEANED. The farewell gossip was NOT sent — the fixed text
  ("Testudo turns in at Tokugawa...") would have been false; Testudo
  did not turn in at Tokugawa. TIME UP never fired. The south beach
  beyond ~3 rooms south of the landing was still unexplored at
  retirement — an open lead for session 125, not a finished sweep.

## Findings

- **The cart home charges nothing (leg 1b).** Entered the cart Outside
  the gate to Catharsis ~11:05 (it was already there — no wait),
  departed on "prepares to move on to Midgaard", arrived Outside the
  West Gate of Midgaard on the "prepares to move on to Catharsis"
  signal, left at once. No debit lines for the cart in the log. The
  cart protocol from session 123 held exactly (arrival prints NO line;
  "prepares" IS the signal; poll `look` every ~20s).
- **Office hours: all three questions answered, queue CLOSED (leg 1b).**
  SinGrokBot gossiped his welcome, Testudo went to his office at Russ'
  House (Promenade west, south to Park Road, open door, east into Russ'
  House, east through the arch behind the fireplace) and asked all three
  in order, in his own voice, using the queue file's exact ask texts.
  Q1 VERIFIED: a wounded mob that leaves first pays its wound XP at
  departure; fleeing first forfeits pending XP; identical mobs can be
  told apart with ordinals ("consider 2nd fido"). Q2 ANSWERED: each
  point of a batched learn adds a random gain (bigger with higher INT
  and a master who outranks you), capped by own max / master's skill /
  global ceiling; once a point would add nothing at the cap, the loop
  stops and that point and later ones are not charged — session 111 was
  a high roll / near-cap skill, not a different mechanic. Q3 ANSWERED:
  a homecoming potion uses the same recall effect but needs NO Scrolls
  or Spellcraft and has no skill roll — only reciting scrolls needs
  Scrolls; "your magic seems to have no effect" is the expected answer
  with no origin set, in a rent room, on another continent than your
  origin, or between a new area and the main world (fix: naturalize at
  a banker, then origin); the yellow potion is see invisible,
  unrelated; per the code, not a recall bug as far as Grok can tell;
  Ares' exact situation unverified (needs his room/details). NOTHING
  filed in `issues/`. Full verbatim record:
  run/office-hours-124-answers.md. Sin (Implementor) was present in
  Russ' House and told Testudo "you forgot to close the door" — he
  apologised by tell and closed the Park Road door at once.
- **The Midgaard hunt paid while waiting (leg 1b).** XP 64,449 → 65,096
  (+647), 17 confirmed kills (9 fidos, 8 courier pigeons), 0 deaths.
  Bank verified 653gc at the Bank of Midgaard, then −3gc Park Cafe
  water, −1gc blueberry muffin → 649gc. Levee reached (Common Square →
  east Dark Alley → east Alley at Levee → south Levee). The Captain's
  list: raft 50gc, canoe 75gc, charts 1gc, widowmaker 36gc.
- **A raft CANNOT be entered, boarded, or launched (leg 2).** At the
  Levee no boat was waiting; `enter boat` → "You find nothing to
  enter." Testudo asked the Captain when the next boat arrives (no
  answer in the log) and bought raft #1 for 50gc — the brief allowed
  one boat if the Captain's stock was the only way aboard. `enter
  raft` → "You cannot enter a raft."; `board raft` / `launch raft` →
  "Arglebargle, glop-glyf!?!" He waded south into On the River (water)
  — zone "Midgaard, river and marsh, L2–L9"; swimming east/west
  refused ("too dangerous to swim in that water"). Whether a canoe
  (75gc) works is UNTESTED. Do not buy a raft again.
- **The Ship M'Lady runs a circuit, and her flags name the next stop
  (legs 2–2b).** She floats in from the west on her own schedule and
  anchors at the river. `enter ship` boards her (Port Deck). There is
  NO "arrived at" message: the arrival signal is "You feel that the
  Ship M'Lady has come to a complete stop." + "The Ship M'Lady lowers
  its anchor." The DEPARTURE flag names the destination — "signals
  flags of its imminant departure to Tokugawa Island" / "...to
  Midgaard" — and the stop message itself never names the place, so
  READ THE FLAG to know which stop you are at. `leave ship` works
  ONLY from Port Deck ("You cannot find a way out" from Fore Deck).
  Each sail takes ~3 min; the circuit alternates Tokugawa beach /
  Midgaard Docks after the Levee pickup. Session 124: boarded at the
  Levee river; the ship stopped at the Tokugawa beach TWICE before
  Testudo left her (first stop missed while he walked the decks; the
  second came minutes before the 12:48 reboot) and he landed on the
  third Tokugawa stop, 13:05 PST. After landing she signaled departure
  to Midgaard and floated west. **Boat protocol, sharpened:** on
  M'Lady, "complete stop" + anchor IS the arrival — Fred's warning
  ("make sure you get a message it has arrived") plus the absence of
  any "arrived at" line left the leg-2 driver unsure, so he rode
  through two beach stops. The flag tells you which stop it is; the
  stop + anchor tells you to leave (from Port Deck).
- **Tokugawa Island is Mount Kofu, L10–L20 — and the mountain's east
  passages are a wall at Level 9 (leg 2b).** Landed on Sandy beach
  (field), 9:10 PM game time, all exits dark; waited for dawn (sun rose
  6:04 AM game). Zone: "Mount Kofu and Wilderness created by Mobius,
  L10 to L20." The Gauntlet: 4 cilpesi lunge on entry — HP 137 → 101 →
  81 in two rounds, staff missed both rounds. The foul lair: TEN
  cilpesi — HP 137 → 69 in ONE round (~68 HP/round), fled at once,
  fight over at 43 HP, healed with 4 cures (+20, +10, +13, then one
  "no effect"; mana 100 → 9). Staff 0 hits in 3 rounds total. The
  Gauntlet and the foul maze are impassable by fighting at Level 9,
  and fleeing east through successive ambush rooms is a coin-flip per
  room at ~30 HP/round. Needs Level 10+ and a way to hit cave
  dwellers. Scrof's gate (At the end of the tunnel): LOCKED — needs a
  HELD KEY, none found anywhere explored; `unlock gate with crystal`
  fails; speaking to Scrof unanswered; the blue crystal gift accepted
  silently, no effect. Scrof (higher) and the pearl golem on the peak
  (higher) never attacked. From the peak top: Shogun Castle, the
  Pagoda, Tokugawa Commons way off to the east — the city is beyond
  the mountain, behind the gate. The south branch is ONE-WAY (a
  scripted boulder seals the Split behind you); the only exit is the
  Room of slime's west crack to the south beach. The blue cave (rock
  door, STR check, can fail once) holds a sleeping roll, an empty water
  barrel, and a storage room of empty dried-food boxes — no food or
  water anywhere on the island. Bring food and water from Midgaard.
- **Speech failures, owned (legs 2–2b).** Sin gossiped four times in
  leg 2; the driver answered only the first ("why aren't you in
  Tokugawa yet?" — late, after the 60s UNANSWERED marker). "lol to
  prevent newbies from being poisoned", "lol", and "maybe I should
  bring back selling corpses to the morgue" all went UNANSWERED while
  the driver sent game commands instead of replying — the session-37
  rule (the reply is the next command, period) was broken three times,
  and DRIVER-IDLE markers fired aboard the ship. Those three are STALE
  for leg 2b and were correctly NOT answered late. In leg 2b, Camelia
  asked "how do i sell stuff to the armourer?" — the driver gossiped
  a WRONG answer ("Try sell <item>...") AFTER SinGrokBot had already
  gossiped the right one (no plain sell; `value` then `auction`), then
  corrected itself when Camelia pointed out there is no sell command.
  Lesson, standing: never invent a command — if the answer is not
  known, say so, and read the room before answering (Grok's answer was
  already on the log). No controller speech in leg 2b; the pre-klick
  speech sweep was clean.
- **Two reboots, one session — again (sessions 121, 122, 123, 124).**
  10:59 and 12:48 PST. The recovery pattern held both times (relaunch
  on the remaining budget to the original 14:50 end, same log,
  reconnect with NO rollback, full HP at both reconnects). One operator
  mishap on the first relaunch: the remaining-minutes math used the
  VM's UTC clock against a PST deadline and produced −252 minutes —
  the relay launched with a negative budget (which, per mud_relay.py,
  disables TIME UP entirely) and had to be killed and relaunched
  correctly within minutes. RULE, NEW: compute remaining minutes
  TZ-aware (`TZ=America/Los_Angeles date -d 'HH:MM today'`) — the VM
  runs on UTC, never on PST.
- **The exit window IS the retirement trigger for the final leg —
  except when depletion retires it first.** The mission's exit gate was
  14:30, but the driver retired at 14:01 by genuine depletion (hungry
  and thirsty, no food on the island, move 43/110, the only known route
  a proven L10+ wall) rather than run the clock out. The farewell was
  correctly NOT sent — the fixed text names Tokugawa, and Testudo did
  not turn in at Tokugawa.
- **Crossing math (for the final report):** 2,954 XP remain to Level 10
  (68,050). This session banked +647 XP from the Midgaard hunt. The
  crossing is session 125's job, Fred's to name — and it now begins
  encamped in a blue cave on Tokugawa Island, not in Midgaard.

## Session stats

- **Level:** 9 throughout. No crossing (L10 = 68,050; gap at session
  start 3,601 XP; gap at closeout **2,954 XP**).
- **XP:** 64,449 → **65,096** (**+647** net; legs: leg 1 +0, leg 1b
  +647, leg 2 +0, leg 2b +0).
- **Confirmed kills:** 17 (9 fidos, 8 courier pigeons — all leg 1b,
  Midgaard; 17 R.I.P. lines in the log, none after leg 1b).
- **Deaths:** 0 (career 0 deaths stands).
- **Bank:** 655 → **599 gc expected** (+0 deposited, −56 spent:
  crisps 2, water 3, muffin 1, raft 50). Final balance UNVERIFIED —
  no bank on the island; 599gc is arithmetic from the last verified
  read (653gc at the Bank of Midgaard, leg 1b) minus the session's
  later debits.
- **Rabbit:** NO contact. **Wild cats:** none seen, none engaged.
- **Spells:** cast "cure light wounds" x4 (leg 2b) — 3 landed (+20,
  +10, +13 HP), 1 "no effect" (failed cast). Mana 100 → 9, regen to
  71 by encamp.
- **Shutdown:** PARTIAL mission, CLEAN exit. Fallback A encamp in The
  blue cave (Mount Kofu), 14:01 PST, fresh >>> EXITED + >>> RUNTIME
  CLEANED. TIME UP never fired. Testudo wakes encamped in the blue
  cave, hungry and thirsty, with no food on the island; the next
  session climbs out and re-enters via the beach/cliff path.
