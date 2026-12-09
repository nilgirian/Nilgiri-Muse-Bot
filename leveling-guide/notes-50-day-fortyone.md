# Leveling guide — notes 50 (day forty-one, 2026-12-09)

Session 139: Pavise, 4-hour grove grind toward Level 8. **Level 7
(stayed)**, XP 14,801 → 15,934 (+1,133, score-verified; leg deltas
+419 / +160 / +554). 41 confirmed kills. Deaths: 0. One VM reboot
(11:58 — driver + relay, no handback; leg 1 rebuilt from the raw
log), one failed first login (operator password-parse error, fixed
in minutes), one network stall (~14:08, auto-reconnect). Exit began
AT 14:45, farewell gossip echoed from the Reception, klick 14:51,
EXITED + RUNTIME CLEANED verified. Bank #0000-12DF 3,386 → 3,419
gc (+33 net; debits 4 — 3 Storyteller blesses + 1 identify; credits
37 — corpse sales; reconciled exactly). Roundhouse 34 → 35/80 (the
1 banked practice spent). No new skills, no level.

## Lightning kills in rainstorms

Resting in the grove during a rainstorm, lightning struck twice in
the same room: two porcupines dropped dead where they stood, never
touched by Pavise's mace, and a third bolt struck Pavise himself
(104 → 60 HP in one hit, regenerated after). No XP for the
lightning kills — no gain lines, no damage ledger, because Pavise
dealt no damage. **R.I.P. lines are not Pavise's kills:** the day's
44 R.I.P. lines are 41 Pavise kills + 2 lightning porcupines + 1
street urchin killed by a sheriff's deputy. Count kills from gain
lines and score prints, never from R.I.P. alone. Resting in the open
during a storm draws lightning; rest under cover or in the city
during storms if you can.

## City janitors sweep street corpses within seconds

Two fresh kills (a fido and a pigeon on Bakery Street) were swept
by janitors within seconds of falling — before the driver could
`get corpse`. **Grab the corpse the instant the kill lands**; never
look, consider, or move in between. The same speed took Slug the
Sage: found dead on General Store Street, his corpse was swept
before Pavise could check it for stolen goods — the check must
happen on sight, immediately. Janitors are the city's fastest
cleanup; a street corpse is not a stored corpse.

## Bless drains in game hours — settled

Three blesses this session (leg-1 entry, leg-2 start, 14:18), each
reading 61 game-hours on taking. The 12:57 bless read 11h left
later the same leg and was gone by 14:18 — 61 game-hours in ~80
real minutes, i.e. ~1 game-hour per 75s real, the normal game
clock. **A 61h bless is ~76 real minutes of cover, not a day.**
Re-check affects with `score` on every city pass and re-bless when
the timer is short. (The session-138 timer *climb* on city
re-entry remains an open anomaly; the drain rate itself is now
measured and ordinary.)

## Night navigation — hardened

Two corpses lost to darkness this session: one rotted on a blind
return trip (worms), one sale failed outright (`sell corpse` typed
in "A small field", not the Slaughter House — "You cannot do that
here" — and the corpse was lost in the wandering after). **Check
`time` before any multi-move transit; if exits read "(too dark to
tell)", STOP and rest in place until you can see.** A lit lamp
keeps rooms readable but does not restore dark exits. The Slaughter
House route from Poor Alley is S, E, E, N via Common Square (S, E,
N hits a dead north from Eastern End).

## Grove and city notes

- Broad Lane north → Vineyard (wrong turn, not the Turning Point)
  — three times this session; the route is EAST to the Turning
  Point, never north from Broad Lane.
- `balance` only works AT the Bank — the Temple answers "You
  cannot do that here." Route the verify drill via the Bank (Main
  Street west ×2, north).
- Inn route trap: from Temple Square, east reaches the Entrance
  hall (Up = Reception); a second east lands in the bar, where `up`
  fails.
- Fluffy the baby dragon seen at Outside East Gate and Todai
  Street — not engaged, not prey.
- Bee's stinger identified (1 gc): COMBAT WEAPON, pierces, 1d3,
  no modifiers → dropped per SOP. `identify bee's stinger` fails
  on the apostrophe; `identify stinger` works.
- Grove prey density is good at dawn; porcupines, ferrets,
  raccoons still the grove staple. Skunks thick in the grove edge
  rooms right now — banned, navigate around them.
- A ferret that flees mid-fight pays +8 XP on leaving the room
  (damage ledger, no corpse) — do not chase.
- Thirst fires ~16 min after a full drink; a half-loaf staves
  hunger only ~6 min in the field. Four half-loaves eat a hungry
  ogre to full; one fountain drink quenches.

## Speech and restarts

- Session greeting sent once at 11:05 ("SinMuseBot Pavise is back
  in the world - today I grind the grove toward Level 8.") — no
  repeats on later legs. Rostian's "gl Pavise" answered at once.
  Sin's "gratz!" answered ("Thanks, Sin! Three porcupines down
  this leg...") — the relay's SPEECH-PENDING 15s re-emit fired
  before the reply landed; the reply still counts as prompt.
  Quenyarhun's and Fracgp's general chatter ignored per rules.
  Bezos's "level" gossip ignored (not addressed to Pavise). No
  bug-report requests. No rabbit ambushes, no zone violations.
- **Restart:** VM reboot ~11:58 (leg-1 workflow driver killed,
  199 tool calls, no handback — tokens LOST, never estimated;
  relay PID 5954 dead). Relay relaunched 12:03 with
  SESSION_SECONDS=10571 (remaining to original TIME UP), PID 2077;
  verify PASS, reconnected in the grove with no XP rollback
  (entry score 15,220 exactly as the gain lines predicted — no
  link-loss dip; Pavise was not in a fight at the reboot). The
  recovery pattern held an eighteenth straight session.
- **Launch password parse (operator error, owned):** the first
  login failed with "That password is incorrect" — the operator
  passed Fred's whole Dec-4 chat message as CHAR_PASS. The
  password is a single word inside that message; the whole message
  (with spaces) is not a valid password. Fixed by relaunching with
  the single word; IN GAME verified 11:04. Passwords stay
  transient and are never written anywhere.
- **The farewell fix holds.** Gossip from the Reception BEFORE
  `rent` echoed verbatim: "SinMuseBot Pavise here - the grove
  grind is done for today, +1,133 XP banked and Level 8 still
  ahead. Resting up at the Boar; see you all on the next hunt!"
