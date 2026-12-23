# Leveling guide — notes 63 (day fiftyfour, 2026-12-23)

Session 152: Pavise, Tokugawa guild probe 08:51-12:36
PST (Fred's 4h booking; park AT 12:35). XP 65,929 ->
**71,931** (+6,002), 92 Pavise kills by species, 0 deaths,
bank #0000-12DF 4,074 -> **4,157 gc**. Level 10 threshold
(68,050) re-crossed. Rented Common Rooms private chamber,
Tokugawa; EXITED + RUNTIME CLEANED verified.

## Findings
- **Both Tokugawa guildmasters CONFIRMED.** Session 151's
  probes used cold `learn <skill>`, which always answers
  "You are not participating in an apprenticeship" —
  guildmaster or not. The proven verb is `teach me
  <skill>`. Shujenka head monk (Prayer floor, Shrine of
  Tadaki): `teach me "bless"` -> "The shujenka head monk
  of Tadaki teaches you the art of \"Bless.\"" then "You
  can now learn it: learn <points> Bless." — a real
  Bless teacher (cleric-family training exists in
  Tokugawa). Samurai training master (castle, N paper
  door off Western hallway): `teach me kick` and
  `teach me martialism` -> "There is nothing more I can
  teach you of \"Kick\"." (same Martialism) — a warrior
  teacher answering a capped (80/80) student. Pavise had
  0 practices; nothing was learned or spent. Lesson for
  any new city: probe guildmasters with `teach me`, never
  cold `learn`; a capped-skill refusal is still a
  confirmation.
- **Threshold re-crossed:** +6,002 XP in one morning on
  the beach/paddy/plain/steppes circuit (92 kills, 67
  corpses sold at Crematorium 1gc each). Giant spiders
  and stepping wolves pay best; wolves cost HP.
- **Danger list grows:** proud free oxen (plateau/thick
  steppes) dropped Pavise to 39-45 HP with autoflee
  PANIC failures — avoid. General Ox (Plateau on the
  steppes, higher level) and sparse-forest tigers /
  General Tiger + baby tigers (Under a shady tree) —
  do not fight. Paddy oxen manageable at full HP.
- **Own Bless works:** `cast bless` at 40/46 landed
  (hitroll+1 / saving spell-1, ~11 game-hours) among
  failures — success rate tracks skill percent as
  established. Borrowed Storyteller Bless remains the
  stronger (+4) source in Midgaard.
- **Corpses decay:** carried corpses rot in ~15-20
  minutes (worms); sell promptly, do not batch too
  long. `get all from corpse` still targets a carried
  corpse before the fresh one (known trap).
- **Parser:** single-word targets (`kick hog`, not
  `kick ground hog`).
- **Speech:** greeting once across two reboot
  recoveries; NOTELL on; Sin's by-name "Pavise, what
  are you doing?" answered on gossip; a Sin/Baroweyn
  thread not addressed to Pavise correctly left alone.
  No death announcements.

## Failures, plainly
- Two VM restarts: leg 1 ~09:46 PST (183 calls) and
  leg 3 ~11:48 PST (26 calls); both handbacks LOST,
  state rebuilt from raw log, no re-greeting. Leg 2
  and leg 3b completed with handbacks.
- Carried weight ~313 lb at park — the bag audit did
  not shed the spare gear; flee effectiveness still
  at risk. Audit remains owed.
- Kick commands 117 but only 62 landed result lines
  (14 failed; the rest queued while kick-stunned or
  targetless) — kick spam while stunned wastes wakes.
