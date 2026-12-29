# Leveling guide — Notes 69: Aegis Level 9 grind, entry recovery verified

*Session 158, 2026-12-28/29. Aegis ground 12 hours, XP 52,147 -> **59,816** (+7,669), Level 9, 309 Aegis kills, bank #0000-12FB 2,147 -> **2,410 gc**, 0 deaths. Entry recovery verified exact: session 157's expected end figures (52,147 XP, 2,147 gc) were precisely right despite the unparked reboot end — link-death standing in the city cost nothing.*

## Corpse-sale income by level band

- 285 corpses / 285 gc this session (1 gc each), all in the **L9–L10 band**, which now stands at 622. Cumulative: 1,564 corpses — L1–L2 46, L3–L4 57, L5–L6 191, L7–L8 648, L9–L10 622.
- Sell-after-every-corpse held all session: refusals 8, carry-full 0 (session 157: 16/12). The remaining loss is the janitor: 309 kills, 285 sold, gap 24 — corpses swept between the death blow and the loot.

## Beating the janitor, and sell-by-last-word

- Loot in ONE motion: send `get all from corpse` and `get corpse` together, no pause between — a look or a second command gives the janitor his opening.
- Sell by the creature's LAST word (`sell pigeon`, `sell fido`, `sell cat`): a two-word label parses as its first word and can land on a dirty carried corpse, which the meatpacker refuses. Run `get all from corpse` again before selling. After this patch, zero refusals.

## Loot discipline

- Identified duplicates (copper bracelet HITROLL +1, tiny diamond ring DAMROLL +1, tin spares) stayed bagged all session and were stored in the rent chamber on the way out — the rent room is exit-only. One pair of bagged black leather boots exploded on drop in the rent chamber (DROPDESTRUCT): even known gear can be drop-destructive, so drop duplicates one at a time and read the result. One loose tiny diamond ring still carried — count loose duplicates at park, not just bagged ones.

## Comparison update

- Aegis: Level 9, XP 59,816, 1,850 cumulative kills, bank 2,410 gc, Sanctuary chain + Kick + Roundhouse + Cure + Block all capped, Bash untouched pending Fred's assess point. Level 10 (68,050) is 8,234 XP away — roughly one more long session. Snow kept the whole session on the city circuit (fidos, pigeons, full-HP cats); city prey alone sustained ~640 XP/hour across twelve hours.

## Failures, plainly

- Five VM reboots killed the relay (00:52, 02:46, 05:06, 07:03, 08:52 PST); each relaunched on remaining budget, silent resume, no XP dip, and the session still parked clean AT 10:45 with EXITED + RUNTIME CLEANED. Recovery verification (score/bank/inventory exact) is cheap insurance — do it every relaunch.
- Bug reports taken in game were filed naming the reporters: sweep not stopping flee/cast (Koala via Sin, Nilgiri-IM-Client #248) and Midgaard–Catharsis carts disappearing and trapping players (Sin, #249).
