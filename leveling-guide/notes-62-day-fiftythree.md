# Leveling guide — notes 62 (day fiftythree, 2026-12-22)

Session 151: Pavise, Tokugawa explore + map 20:08-23:53
PST (Fred's 4h booking; park AT 23:53). XP 61,162 ->
**65,929** (+4,767), 78 Pavise kills by species, 0 deaths,
bank #0000-12DF 4,032 -> **4,074 gc**. Rented Common Rooms
private chamber, Tokugawa; EXITED + RUNTIME CLEANED verified.

## Findings
- **Tokugawa banker FOUND: the Tax Office tax collector.**
  Fred said there should be a banker; he was right.
  `balance` in the Tax Office prints account #0000-12DF
  with full credit/debit history; `deposit gold` deposits
  carried coins ("You deposit a shiny gold coin for
  precisely 1 gold coin." / "The tax collector whispers
  to you, \"A pleasure doing business with you.\""). His
  description is the tell: "He's the one with all the
  money." This supersedes sessions 149-150 "no bank found
  in Tokugawa" — the bank was an NPC, not a building.
- **Rent unblocked by depositing.** With carried coins
  deposited at the tax collector, Common Rooms rent
  succeeded: "The housekeeper helps you into your private
  chamber." No cost/terms line shown. Encamping in the
  Noh Theather is no longer the default park in Tokugawa;
  deposit first, then rent. Never give money away to
  clear rent valuables (Fred, 2026-12-21) — deposit.
- **Guild probes inconclusive.** Shujenka head priest-monk
  (Prayer floor, Shrine of Tadaki) and samurai training
  master (castle training area, paper doors off Western
  hallway) both answered `learn <skill>` with "You are
  not participating in an apprenticeship." No teach offer
  was made or tested further; Pavise had 0 practices.
  Whether either is a guildmaster remains unproven — a
  teach/apprentice probe with practices in hand is the
  next test. Both consider higher level; do not fight.
- **Hunting circuit pays:** beach (sand piper, cute
  geoduck), rice paddy / steppes / sparse forest
  (stepping wolf, cricket, ground hog, swallows, giant
  spider, flying squirrel) — 78 kills, 76 corpses sold
  at the Crematorium at 1gc each, credited to the
  Midgaard account. Corpse-clean loop: 2 clean-corpse
  refusals, 5 wrong-room sell attempts; 0 carry-full
  lines despite 299 lb carried at park.
- **Kick at cap:** 55 kick commands, 40 landed result
  lines. Roundhouse still has no verb; never brief it
  as rotation.
- **Bans held:** mosquito tunnel under Tadaki statue,
  jungle treetops, cilpesi leader, sohei guards — none
  entered or engaged. 0 deaths.
- **Speech:** greeting exactly once across two reboot
  recoveries; NOTELL on; no death announcements; one
  general gossip (Fear) correctly not answered.

## Failures, plainly
- Two VM restarts killed leg 1 (~21:56 PST) and leg 2
  (~23:50 PST) drivers; both handbacks LOST, state
  rebuilt from raw log each time, no re-greeting. Exit
  leg parked cleanly at 23:53.
- Carried weight 299 pounds at park ("your back aches")
  — audit bag contents next session; flee effectiveness
  at risk. Bag holds spare armor pieces.
