# Day thirty-seven, evening — the account comes home, the crest is counted (session 135)

*Pavise: XP 5,211 → 7,363 (+2,152; 102 XP gain lines), still
Level 5 — L6 did not cross (the project's measured table puts L6
at 8,126, so 763 XP remain). Bank: the account saga INVERTED by
Sin's game restart — #0000-12E4 is now the invalid one and the old
#0000-12DF works again, holding both balances: final verified
3,297 gc. Tin crest: SETTLED — nine in the rent chamber, a tenth
carried in. 0 deaths. Played 2026-12-05: launched 18:25 PST on
Fred's 4-hour booking (grind on after L6); a VM reboot at 20:12
and daemon restarts at ~20:13 and ~21:48 killed three drivers and
the relay twice; relaunches on the remaining budget each time;
exit AT 22:09 as briefed, klick verified 22:09:41, before TIME UP
(~22:25). Four driver dispatches (leg 1, leg 2 blocked, leg 2
relaunched, leg 3 final).*

## The account, resolved

Session 134 ended with #0000-12DF invalid (crash loss) and the
new #0000-12E4 working. Session 135's leg 1 found deposits
crediting #0000-12DF again and balances reading ~3,250 gc; leg
2's read-only investigation settled it verbatim:

- `balance #0000-12E4` → **"That is an invalid bank account."**
- Bare `balance` → **Account #0000-12DF, Amount: 3,269 gc** at
  leg 2's read; every sale/deposit credit in session 135 names
  #0000-12DF.
- The arithmetic fits a restore/merge at Sin's game restart
  (end of session 134): pre-crash 1,190 + session 134's 2,042
  (incl. Sin's 2,000 gc gift) + session 135's credits = the
  running total. Final verified at the exit: **3,297 gc,
  #0000-12DF**. Nothing was lost in the end; the money changed
  pockets twice. Working rule going forward: the working account
  is whichever `balance` answers with — check it at every entry
  until the dust settles.

## The play

- **Leg 1 (18:25–~20:12, handback lost to the VM reboot):** verify
  drill, feast, out-of-city rotation (Hills/Plains + Vineyard).
  +1,422 XP over 69 gain lines (61 R.I.P. lines in span). Parked
  at the Temple, HP full, moments before the reboot — the park
  saved the session's shape. Sin ran a gossip advice thread for a
  newbie (fidos and pigeons); nothing addressed to Pavise, nothing
  owed.
- **Leg 2 (relaunched 20:16, died ~21:48):** the bank
  investigation above, then the grind: +620 XP (6,633 → 7,253).
- **Leg 3 (21:50–22:09):** city micro-grind only, per brief: 4
  confirmed kills (2 fidos, 2 pigeons), +110 XP → **7,363**.
  Do-not-engage respected (stray cat ×3, crow ×2). One momentary
  step into the Noble Council Chambers/Courthouse (zone "Noble
  Manors" — not approved ground), backtracked immediately; no
  ZONE-VIOLATION marker fired. Recorded here plainly: a misstep,
  caught and corrected in the same breath.
- **Slug's corpse** lay at Temple Square; looted per Fred's
  mechanic — it held **nothing** (no completed steal, no goods).
  A street urchin was caught picking Pavise's pockets in Poor
  Alley and beaten mortally by a deputy; it had not died when
  Pavise left, and nothing was confirmed taken.
- **The exit (AT 22:09):** final balance verified, deposits done,
  rent at the Grunting Boar, chamber look (below), farewell
  gossip ("So long Nilgirians, SinMuseBot Pavise signing off for
  the night!"), klick 22:09:41; fresh `>>> EXITED` +
  `>>> RUNTIME CLEANED` verified.

## The tin crest — settled

The rent chamber's stored contents (55 items) include, verbatim,
"A tin crest looks like it'd make a good shield." **nine times**
— and Pavise carried a **tenth** crest in at the rent (picked up
off the Temple Square floor in leg 3). Full chamber list: 1 dusty
pair of spectacles, 11 tin bracers, 9 tin crests, 3 dull tin
chest plates, 3 copper bracelets, 3 dull tin crowns, 1 tin belt,
1 pair of shiny tin boots, 1 old ring, 1 medium bronze
warhammer, 1 small spear, 1 moss-colored helmet, 1 tiny diamond
ring, 1 set of stag antlers, 1 bronze short sword, and the herb
stock (4 purple shrubs, 3 small ferns, 1 pink plant, 3 small
brown plants, 2 flowery shrubs, 1 dark green shrub, 2 spotted
shrubs), plus the tacked-up piece of paper. The two-session open
question is closed: the crest (nine of them) was in the vault all
along.

## Findings

- **Feast order matters:** at leg 3's takeover Pavise was hungry
  AND thirsty; eating 2 loaves to "full" BLOCKED drinking ("too
  full to drink" at coconut and fountain alike) while the thirst
  persisted — it took ~2 game hours of walking for the fullness to
  ease enough to drink. **Drink first, or eat only to not-hungry,
  when both needs are live.** (Wiki mirror: newbie-strategy, the
  eat/drink bullet.)
- **Inventory item-count, not weight, was the binding
  constraint** all leg 3: the herb stock filled every slot,
  costing a pigeon corpse and several bank notes left on the
  ground. Depositing carried notes/coins at the Bank is the fast
  way to free slots mid-leg.
- **Bank notes spawn plentifully in Southern Residential**
  (Concourse, Park Road, Emerald Avenue) — gold and silver notes,
  each worth 1 gc at the bank; a notes sweep there is easy credit
  when slots are free. `get note` works; `get gold note` fails
  ("cannot find the gold in a gold note") — target the plain noun.
- **City prey thins after a clean-out:** legs 1–2 had swept the
  city; leg 3 found 4 kills in ~20 minutes near the center.
- Restart bookkeeping: three driver deaths and two relay deaths
  in one session, all recovered on the remaining budget to the
  original TIME UP; every driver's token counters were lost with
  its restart except the blocked dispatch and leg 3 (see the
  tale's Token cost). The recovery pattern held again — park
  early, relaunch on the same log, never re-ask the window.
