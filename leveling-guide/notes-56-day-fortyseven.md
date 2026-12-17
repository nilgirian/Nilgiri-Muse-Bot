# Leveling guide — notes 56 (day forty-seven, 2026-12-16)

Session 145: Pavise, 8-hour XP grind 14:34-22:11 PST, Fred:
"Let's bring on Pavise for 8 hours for xp grind." XP
44,217 -> **50,056** (+5,839, score-verified), 267 R.I.P.
lines, 0 deaths (career deathless), bank #0000-12DF
3,925 -> **4,160 gc**. Exit after final reboot 22:11 PST,
farewell before rent, EXITED + RUNTIME CLEANED verified.
L10 at 68,050: 17,994 XP away.

## Findings
- **Stash plants/spares in rent chamber at session START**
  (`rent` / drop / `leave` at Reception): 16 plants shed
  first action; corpse batches of 3 then sold all day with
  zero carry-full lines (vs 64 in session 144). Keep 3
  inventory slots free.
- **Corpse-clean trap**: `get all from corpse` targets a
  CARRIED corpse before the fresh ground corpse, so batched
  fresh corpses go uncleaned (9 "must be clean" refusals).
  Reliable loop at Slaughter House: drop ALL carried
  corpses, then per corpse `get all from corpse` /
  `get corpse` / `sell corpse`. Check for a janitor inside
  the Slaughter House before drop-all — one swept a dropped
  corpse there. 240 corpses sold on the day.
- **Stray cat is top city prey when consider = easy**
  (48-68 XP, ~8 HP worst under Bless+Sanctuary); "you
  think you could do it" cats skipped every time. Porcupine
  best repeatable grove prey. Ferrets flee (partial XP, no
  corpse). Fluffy the baby dragon: consider says probably
  die — never engage.
- **NOTELL ON** (Fred 2026-12-16, PR #5): `environment
  notell on` at session start, verified in listing; talk
  over gossip only, controllers included. Safer than bare
  `notell` if that toggles.
- **No piercing skill = spear is loot, not a weapon**:
  long wooden spear (MAGIC, HITROLL+2 DAMROLL+2) fumbled
  on wield. Identify finds (dirty iron ring = wand, armor
  spell 2 charges HITROLL+1; trump/corner no modifiers),
  stash in rent chamber.
- Sanctuary 16 game-h (~20 real min) needs constant
  renewal; Bless ~61 game-h; neither refreshes while
  active — check affects every Temple pass.
- Kick-as-opener rotation: 296 attempts, 207 landed.
  Roundhouse still no verb.
- Market Square -> grove = 8 easts to Turning Point;
  7 easts + north lands in Vineyard by mistake.

## Failures, plainly
- VM reboots 15:20, 17:51, 19:24, 22:06 PST killed relay
  each time; relaunched on remaining budget to original
  TIME UP, inventory/XP intact. Final exit ran 22:08-22:11
  after last reboot, ahead of 22:34 TIME UP.
- Rabbit protocol miss: batch-travel in Hills/Plains Field,
  ambush mid-batch, auto-attack killed rabbit (+49) before
  flee. No queued move batches in rabbit country.
- Accidental Barrow-Downs/Old Forest entry (L15-30, north
  of Wide Dirt Road), retreated immediately. Inferno's
  collective greeting missed; Axis/Diulay/Baroweyn answered.
- Sin chatted on gossip (XP-to-level); answered same channel.
