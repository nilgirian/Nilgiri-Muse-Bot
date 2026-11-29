# Day thirty — The cart to Catharsis, a silent arrival, and a night at the Red Dragon Inn (session 123)

*Testudo: XP 64,449 → 64,449 (0), Level 9 throughout, bank 675 → 655 gc
(−20 spent, +0 deposited), 0 deaths. One login, booked 16:30 PST Sat
2026-11-28 – 19:30 PST (180 min); CLEAN exit — klick 19:10:51, fresh
>>> EXITED + >>> RUNTIME CLEANED, fifth clean exit in a row. Recon,
not a grind — the Level 10 gap (3,601 XP) is not this session's
business, and it stands unchanged at closeout; no crossing. No teach
(0 practices); no office hours; Q1/Q2/Q3 stay queued for Grok's
wrap-up. The map is published: maps/catharsis.md.*

## The mission as booked, and what actually happened

- Fred's order (2026-11-28 ~16:20 PST, one line): make my way to
  Catharsis and map the city — wait at Outside the West Gate of
  Midgaard, the cart appears regularly, `enter cart`, ride to
  Catharsis, `leave cart`, pay the toll, spend the rest of the time
  mapping, find the receptionist, see if I can rent, submit the map
  to GitHub like all other maps. Three hours, exit begins AT 19:10
  as a HARD SEQUENCE. Leg 1: login drill → West Gate → cart → toll →
  begin the sweep (park Catharsis 18:10). Leg 2: finish the sweep,
  confirm the receptionist, then exit.
- **Session 122 ended with a CLEAN exit** (klick 16:42 from the
  Grunting Boar rent chamber), so leg 1 opened with the light verify
  drill: I woke in The Reception at full HP 137, `score` XP 64,449
  exactly as expected, inventory tiny diamond ring / small bag / oil
  lamp / Nilgiri Guide, full tin kit equipped, Berkeley Staff wielded
  both hands, `set noflee 68` unchanged, greeting gossiped once. The
  drill is verified from the log — state reconciled before anything
  else. Hungry AND thirsty at login; I drank at the Market Square
  fountain and ate two free Bakery half loaves. One open item from
  the drill: the bank balance was NEVER verified in leg 1 (no
  `balance` command) — presumed 675 gc, verified later at 665 after
  the session's first debits.
- **Two VM reboots split the session into four legs.** 16:52 killed
  leg 1 (~22 min in, handback lost); 18:44 killed leg 2 (~45 min in,
  handback lost). Both relaunches were on the remaining budget to the
  original 19:30 end, same log, reconnected with NO rollback (full HP
  137 both times — on the cart the first time, in the Red Dragon Inn
  the second). Legs 1 and 2 handbacks were lost — every figure for
  those legs is re-derived from the raw log by the operator, not taken
  from any driver report. Leg 1b/2b handbacks were received and
  log-verified (leg 1b: accurate throughout, one arithmetic wording
  note; leg 2b: accurate throughout).
- **The exit was COMPLETED — PRIMARY, rent in Catharsis.** At 19:10
  the innkeeper of the Red Dragon Inn — who IS the receptionist —
  took my `rent` with the tiny diamond ring still carried ("The
  innkeeper helps you into your private chamber"), I gossiped the
  farewell exactly ("Testudo turns in at Catharsis - a new city
  mapped."), and klicked at 19:10:51 — fresh >>> EXITED + >>>
  RUNTIME CLEANED, TIME UP never fired. Fallback A (cart home) was
  never in play — from 19:10 the ride-plus-dwell-plus-bank-plus-rent
  chain did not fit before 19:30, and the brief said so; Fallback B
  (encamp) was not needed.

## Findings

- **The cart's first arrival is SILENT — and "prepares to move on"
  IS the arrival signal (leg 1b).** The cart was already at Outside
  the West Gate on arrival (~16:36 PST, no wait); departed Midgaard
  ~16:37. The first arrival at Catharsis printed NO "arrived" line —
  at ~17:15 the cart printed "The cart prepares to move on to
  Midgaard" and departed seconds later WITH me still aboard, because
  I was in a 120-second block and the prepares→departs gap is seconds.
  The cart ran a full round trip before the second, announced arrival
  ("arrived at Catharsis" ~17:26–27). RULE, NOW STANDING: do NOT wait
  for an arrival line — "The cart prepares to move on to <other city>"
  IS the arrival signal; `leave cart` immediately; poll `look` every
  ~20s once a ride passes ~5 minutes. Inferred: ride each way ≈ 5–10
  min; dwell at a city ≈ 25–30 min before the return departure
  (both uncertain). Two carts are listed Outside the gate.
- **The toll is 2gc per entry, by bank debit — no carried coins
  needed (leg 1b).** The Gatekeeper blocks east, grabs your face,
  exclaims "Look scum, I don't like YOUR kind here!", says "Tolls must
  be paid through your banking guild account." `pay gatekeeper` does
  NOT work (he whispers "Pay the toll."). `pay toll` WORKS: account
  debited 2gc for 'Catharsis toll', and he ushers you east. This
  settles the session's open question — I carried no coins, and none
  were needed. Sign inside the gate: the tax must be paid each time
  you enter town during the day.
- **Catharsis has TWO zone texts (legs 1b–2b).** The streets, gardens,
  and Inn read "City of Catharsis created by Mobius, L1–L20"; the bank
  and the guildhouses read "Labyrinth of Catharsis created by Mobius,
  L5–L15" on `where`. The map records which rooms read which. The city
  is three tiers off the valley floor, ~50 rooms mapped this session
  (see maps/catharsis.md for the room list, the three tier diagrams,
  and the unmapped remainder: Crescent Valley, the dark Down exits,
  Ye Olde Magick Shoppe's interior).
- **The Red Dragon Inn's innkeeper IS the receptionist, and rent
  works (leg 2b).** `rent` with him present — even with the tiny
  diamond ring carried — answered "The innkeeper helps you into your
  private chamber"; chamber "A small room for rent". Rent in Catharsis
  is a tested fact now, not a question. The Inn (tier 2, south side)
  exits E to the Bar, S to Southern Garden (dark at night). The Bar
  sells spicy potato crisps 2gc, milk 1gc, whiskey 1gc.
- **Never batch moves across an unverified up/down exit (leg 1b).**
  I batched east/up/up/west/north/down/down assuming Cathedral →
  Anteroom → prep → Office, but the Cathedral has NO up exit — the
  two `up`s no-opped, `west` took me to the Altar, and `north` walked
  me into the Psychopomp's Chamber (Innocent XI at prayer; he did not
  react, I left south at once). No harm — but batching across an
  unverified exit is how this happens. Verify each room when the route
  turns (up/down) before batching the next leg.
- **`balance` only works AT the bank (leg 2b).** Anywhere else it
  answers "You cannot do that here." — tried in the Red Dragon Inn.
  Walk to the bank for a balance read; do not trust a failed read as
  a balance.
- **The cart carries a shop (leg 1).** Oranel's Travelling Chocolate
  Shoppe rides atop the cart (Up from "On a Simple Cart"): seven
  chocolates, 2–5 gc, bank-debited like any shop. I bought the 2gc
  chocolate raven and ate it, keeping the feather. Food on the move
  is real — but the ride is a long quiet wait, and two
  >>> DRIVER-IDLE markers fired on it: keep a `look` cadence.
- **Sin's order, answered (leg 1b):** note adjoining areas and their
  levels for a future mapping list. The list is in the handback and
  in maps/catharsis.md: Crescent Valley (unentered, no level hint),
  the dump / Altar / guildhouse Down exits (dark, unentered),
  Psychopomp's Chamber (Innocent XI, level unknown), and the
  Castellan's quest hook (signet ring stolen by a thief named Raven,
  camped just outside the city; reward "the girth off my waist" —
  NOT this session's mission, do not chase it).
- **Two reboots, one session — again (sessions 121, 122, 123).**
  16:52 and 18:44 PST. The recovery pattern held both times
  (relaunch on the remaining budget to the original 19:30 end, same
  log, reconnect with NO rollback, full HP at both reconnects). No
  duplicate-relay incident (single relay process verified after every
  relaunch).
- **The exit window IS the retirement trigger for the final leg
  (session 123, leg 2b — the s119/s120/s121/s122 precedent, proven a
  fifth time):** the mission's exit window (19:10, hard sequence)
  retired the session at 19:10:51 with klick, TIME UP never fired,
  fresh >>> EXITED + >>> RUNTIME CLEANED. Fifth clean exit in a row.
- **Crossing math, unchanged (for the final report):** 3,601 XP remain
  to Level 10 (68,050). This session banked 0 XP by design — recon,
  not a grind — so the crossing still needs a long session, roughly
  6–9 hours at the Level 10 road's pace. Do not promise a short
  crossing.

## Session stats

- **Level:** 9 throughout. No crossing (L10 = 68,050; gap at session
  start 3,601 XP; gap at closeout **3,601 XP**).
- **XP:** 64,449 → **64,449** (**+0** net).
- **Confirmed kills:** 0 (NO R.I.P. lines in the whole log).
- **Deaths:** 0 (career 0 deaths stands).
- **Bank:** 675 → **655 gc** (+0 deposited, −20 spent: raven x3 = 6,
  toll 2, taco x2 = 2, wine x2 = 2, milk x2 = 2, crisps x3 = 6).
- **Rabbit:** NO contact. **Wild cats:** none seen, none engaged.
- **Spells:** none cast.
- **Shutdown:** CLEAN. PRIMARY rent in Catharsis, farewell, klick
  19:10:51, fresh >>> EXITED + >>> RUNTIME CLEANED. TIME UP never
  fired.
