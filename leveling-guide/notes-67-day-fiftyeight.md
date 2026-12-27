# Leveling guide — Notes 67: Aegis Level 9, Cure and Block capped

*Session 156, 2026-12-26. Aegis ground 12 hours, XP 34,503 -> **45,494** (+10,991), Level 8 → 9, 326 Aegis kills, bank #0000-12FB 1,650 -> **1,934 gc**, 0 deaths.*

## Cure first, then Block — completed (Fred's order)

- Level 9 granted 19 practices (HP max 119 → 133, move 101 → 104, Palm +9%). Two practices finished Cure Light Wounds **68/72 → 72/72 capped** at the clerics' guild; the remaining 17 went into Block at the warriors' guild, **00/59 → 59/59 capped** (+24% then +35% in batches). Nothing beyond Block was touched — Bash appeared in the skill table after Block capped and was left alone pending Fred's word.
- Block is passive and immediate: once learned, attacks get turned aside in the combat log ("You block an attack…") with no verb and no mana. Paired with capped Cure (49 casts, 27 landed this session) and borrowed Sanctuary, stray cats stay routine Level 9 prey: 46 killed, full HP, no flee except one double-cat ambush during looting.

## Corpse-sale income by level band

- 297 corpses / 297 gc this session (1 gc each), split at the Level 9 crossing: L7–L8 band 174 gc, **L9–L10 band opens at 123 gc**. Cumulative: 1,065 corpses — L1–L2 46, L3–L4 57, L5–L6 191, L7–L8 648, L9–L10 123.
- Refusals 8, carry-full 2 all session; losses remain janitor sweeps/expiry (326 kills, 297 sold). The clean-loop (`get all from corpse` on the fresh ground corpse before taking it) keeps refusals recoverable: clean, then sell.

## Loot discipline, closed loop

- Session 155's fault was put right first thing: the duplicate tin crown (ARMOR, AC 1, no modifiers) and tin chest plate (ARMOR, AC 2, no modifiers; keyword `plate`, not `chest`) were identified by the Storyteller and stored in the rent room, weight 244 → 177 lb. Identify before keeping, compare against the worn slot, store replaced gear — never carry duplicates.

## Comparison update

- Aegis after four 12-hour sessions: Level 9, XP 45,494, 1,310 cumulative kills, bank 1,934 gc, Sanctuary chain + Kick + Roundhouse + Cure + Block all capped. The WIS/INT build's payoff is complete on paper: capped self-healing and passive blocking under borrowed Sanctuary. Level 10 (68,050) is 22,556 XP away — roughly two more 12-hour sessions at this pace.

## Failures, plainly

- Five VM reboots/relay deaths, each recovered on remaining budget with no re-greeting and no link-loss XP dip; leg 3's driver waited out a dead relay instead of handbacking at once, losing ~1.5 hours — briefs now say handback immediately on relay death.
- One driver bug cast Cure at full HP for a leg (stale max-HP constant after the level-up); casts at full HP print the same no-effect line as failures, so check real HP before counting cure failures.
