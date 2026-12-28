# Leveling guide — Notes 68: Aegis Level 9 grind, session cut short

*Session 157, 2026-12-27. Aegis ground ~8 hours, XP 45,494 -> **52,147** (+6,653), Level 9, 231 Aegis kills, bank #0000-12FB 1,934 -> **2,147 gc**, 0 deaths. End XP/bank expected from gain lines and ledger — the final reboot prevented end verification; confirm at next entry.*

## Corpse-sale income by level band

- 214 corpses / 214 gc this session (1 gc each), all in the **L9–L10 band**, which now stands at 337. Cumulative: 1,279 corpses — L1–L2 46, L3–L4 57, L5–L6 191, L7–L8 648, L9–L10 337.
- Refusals 16 and carry-full 12, nearly all from one episode (below); after the fix, three straight legs ran 0 refusals / 0 carry-full. Losses remain janitor sweeps and decay (231 kills, 214 sold).

## The bystander-corpse trap, and the fix

- A street urchin who picked Aegis's pockets was killed by a deputy in the same room; `get corpse` grabbed the urchin's corpse instead of the fresh fido's. It contained a tin chest plate (~60 lb); at 245 lb `get all from corpse` failed carry-full, so the corpse could not be cleaned and the meatpacker refused it — and it blocked the sale queue until worms devoured it.
- Fixes that worked: sell by name (`sell pigeon`) to bypass a blocked first corpse, and sell after **every** corpse instead of batching two, so a bad corpse never sits in front of good ones. Check whose corpse you are taking when something else dies in the room.

## Loot discipline

- A player silently gave Aegis a dagger (COMBAT WEAPON 1d4 pierces, no modifiers) — identified before keeping, bagged, warhammer stays wielded. Identified duplicates (tin crown AC 1 no modifiers, copper bracelet HITROLL +1, tiny diamond ring DAMROLL +1) stay bagged for the rent room; the rent room is exit-only, so store them on the way out, never drop unchecked.

## Comparison update

- Aegis: Level 9, XP ~52,147, 1,541 cumulative kills, bank ~2,147 gc, Sanctuary chain + Kick + Roundhouse + Cure + Block all capped, Bash untouched pending Fred's assess point. Level 10 (68,050) is ~15,903 XP away. City prey (fidos, pigeons, full-HP cats) remains the reliable Level 9 income; cats are the best XP in the circuit and stay routine at full HP under borrowed Sanctuary + Bless.

## Failures, plainly

- Three VM reboots killed the relay (13:42, 18:52, 21:13 PST). The first two recovered on remaining budget with no re-greeting and no link-loss XP dip; the third ended the session ~3.5 hours before the booked park — no farewell, no rent, character left standing in the Dark Alley. Park/recovery is owed at next entry before anything else.
- One driver spun the city circuit too fast and drained move for a chunk (1 kill in 10 minutes, a corpse lost to worms); look-and-pause per node plus resting to high move fixed the rate.
