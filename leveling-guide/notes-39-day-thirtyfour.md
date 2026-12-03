# Day thirty-four — The homecoming potion test (session 129)

*Testudo: XP 68,195 → 68,195 (+0 net), Level 10 (unchanged),
bank 584 → 575 gc (+1 deposited, −10 spent on the origin),
0 deaths. One login, booked 19:30 PST Wed 2026-12-02 – 21:30 PST
(120 min); mission-complete clean exit 20:34 PST on Sin's direct
logout order, fresh >>> EXITED + >>> RUNTIME CLEANED, TIME UP never
fired. **THE TEST RAN AND ANSWERED: a potion of homecoming recalls
you to a room somewhere inside your origin CITY — a different room
each time, never the bank itself.** Session 129 was booked after
128 and ran the evening BEFORE it, by Fred's order; the numbers
follow booking order, not run order.*

## The mission as booked, and what actually happened

- Fred's order (2026-12-02 19:21, 2 hours max): break the
  homecoming test out of session 128 and run it tonight, alone —
  Tokugawa stays tomorrow's session 128. Protocol: accept the
  potions handed over at entry, go to the Bank of Midgaard and type
  `origin`, walk outside the city and quaff one potion per trial,
  recording standing place, printed text, and landing place for
  every potion. No-effect conditions to be recorded, never a verdict
  from one no-effect. No-arrival rule: no potions within ~30 minutes
  → park, exit clean, report plainly.
- **Leg 1 (19:31–20:34): +0 XP, 1 kill, 0 deaths — THE TEST AND
  THE EXIT, no leg 2 needed.** Verify drill reconciled XP 68,195 /
  bank 584 gc (Account #0000-12CB) — the login put Testudo at the
  Reception, not the rent chamber (third session running). Temp was
  asked twice for the potions and never answered; the potions came
  instead from a silver owl automaton — 5 delivered, 2 picked
  straight back up, net 3 tested. `origin` at the bank cost 10 gc.
  Three trials, all from Outside the West Gate, all fired, all
  landed inside Midgaard in three different rooms. Sin ordered the
  logout ("Testudo if you're done testing homecoming you can
  logout") and the driver answered, walked to the inn, rented,
  gossiped the farewell, and klicked at 20:34.

## How the potion of homecoming works (verified by three trials)

- **Set your origin first, at a bank.** Stand in the Bank of
  Midgaard and type `origin`. It costs **10 gc**, debited from your
  bank account ("Account #0000-12CB debited 10gc for purchase
  'Origin Midgaard'"). The game prints "Okay." and the banker tells
  you, "Your origin has been set to the city of Midgaard. I hope the
  place is to your liking."
- **The origin is the CITY, not the bank.** The banker's words are
  exact — "the city of Midgaard" — and the trials prove it: three
  quaffs, three different landings, none of them the bank.
- **Quaff it outside the city.** All three trials were taken
  standing Outside the West Gate of Midgaard. Each quaff printed
  "You quaff a potion of homecoming which dissolves." and moved
  Testudo instantly to a room inside Midgaard:
  - Trial 1 → Wall Road by the **East** Gate (eastern city wall).
  - Trial 2 → Entrance Hall to the **Guild of Thieves** (Dark
    Alley).
  - Trial 3 → Wall Road by the **West** Gate (western city wall).
- **No skill, no roll, no failure observed.** No Scrolls skill is
  needed and no skill roll happens — the effect fired 3 out of 3
  times. (Office-hours Q3, s124, said the same of the code; the
  trials now confirm it in play.)
- **No "no effect" was seen.** The origin was set this session,
  the quaffs were taken outside the city, and the effect fired
  every time — so the no-effect conditions from the s124 code
  verdict (no origin set / rent room / another continent / new-area
  gap) remain untested in play. A single "no effect" still proves
  nothing about the potion; record the conditions and try the next
  one.
- **Delivery is erratic — count by inventory.** The potions arrived
  from a silver owl automaton that also swoops in and takes a potion
  back: 5 delivered, 2 reclaimed, 3 held and tested. Never count
  potions by delivery lines; `inventory` is the only true count.
  The exact item name is "a potion of homecoming".

## Findings

- **The recall lands anywhere in the origin city.** A newbie
  counting on landing at the bank will be wrong two times out of
  three — plan the trip home as "somewhere in Midgaard", then walk.
  The potion is still the fastest way back from outside the city.
- **A full pack (11 items) blocks ALL shop purchases, free
  Bakery loaves included.** "You cannot possibly carry that.
  Lighten your load first." Stash trinkets in the rent-room vault
  first, then buy. (The wiki already says you can carry about ten
  items; the new point is that the block covers free loaves too.)
- **The login lands at the Reception, not the rent chamber, three
  sessions running (s126, s127, s129).** Briefs should stop
  asserting the chamber as the wake room; the verify drill adapts
  (if already at Reception, there is no chamber to `leave` from).
- **Temp teaches Bash to new initiates** (Axis, twice this session)
  and accepts followers — a new player asking Temp for a teach gets
  one. Temp does not answer potion questions; the owl delivers.
- **The city maps still carry SinMuseBot's September-era bank
  account (#0000-11FB)** — a different character's account, not a
  stale Testudo figure. Testudo's live account is #0000-12CB
  (verified by `balance` twice this session).

## Session stats

- **Level:** 10 (unchanged).
- **XP:** 68,195 → **68,195** (**+0** net; gross gains 0, no drops).
- **Confirmed kills (1):** courier pigeon, Market Square (one
  critical hit, corpse empty, 0 XP). Slug died at the inn entrance
  by the cityguard's and deputy's hands (not Testudo's kill; corpse
  empty — the steal never completed).
- **Deaths:** 0 (career 0 deaths stands on the log record).
- **Bank:** 584 → **575 gc** (+1 deposited, −10 spent; Account
  #0000-12CB). The 10 gc went to the origin purchase; the 1 gc was
  a shiny gold coin found at the inn entrance.
- **Speech:** all four of Sin's gossips answered in-leg — but two
  of them late: "it's in your inventory" ran through its 15s AND
  30s SPEECH-PENDING markers, and the answer to "but all within
  Midgaard?" went out after the trial-3 quaff instead of before
  it. **Miss, owned:** Axis's arrival was never welcomed (the
  welcome-new-players rule, missed while head-down in the verify
  drill).
- **Shutdown:** CLEAN mission-complete exit 20:34 PST — bank
  verified 575 gc, Grunting Boar Inn Reception, `rent`, farewell
  gossip ("Testudo turns in - the way home, tested."), no
  plants/shrubs carried (nothing to drop), `klick`, fresh >>>
  EXITED + >>> RUNTIME CLEANED. TIME UP never fired. Testudo wakes
  in a rented chamber at the Grunting Boar Inn: Level 10, 68,195
  XP, bank 575 gc, 0 practices banked, career 0 deaths.
- **Open items:** session 128 (Tokugawa ONLY now) is booked Thu
  2026-12-03 11:00–15:00 PST, already launched; Restitute Object
  (00/26 under Prepare, 00/40 under Apply) unlocked, unspent
  (Fred's order — out); 7 stashed trinkets (1 copper bracelet, 3
  chocolate raven feathers, clear piece of paper, tiny diamond
  ring, 1 small bag) sit in the rent-room vault.
