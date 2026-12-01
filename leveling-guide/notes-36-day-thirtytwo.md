# Day thirty-two — Boat home, the grind, and 2,045 XP still to go (session 125)

*Testudo: XP 65,096 → 66,005 (+909 net), Level 9 throughout, bank 599 →
583 gc (+14 deposited, −30 tax; no purchases), 0 deaths. One login,
booked 11:00 PST Mon 2026-11-30 – 19:00 PST (480 min); clean rent exit
18:38–18:39 PST, fresh >>> EXITED + >>> RUNTIME CLEANED. **The crossing
did NOT happen: 2,045 XP remain to Level 10 (68,050), and the L10 teach
under Temp is deferred to a follow-up session. The 1→10 road for
character #1 is NOT complete.** A 3,261 XP loss across the 11:44
link-dead reboot window — no death in the log, mechanism unverified —
is the session's open question.*

## The mission as booked, and what actually happened

- Fred's order (2026-11-29, Shape B, window named by Fred): wake
  encamped in the blue cave on Mount Kofu, boat home to Midgaard,
  eat/drink, reconcile the bank, grind 2,954 XP to LEVEL 10 (68,050),
  then the L10 teach under Temp, then a clean exit. Eight hours
  maximum, exit begins AT 18:30 as a HARD SEQUENCE. Leg 1: verify drill
  → retrace to the Sandy beach → M'Lady home → eat/drink → bank →
  start the grind (park Temple). Later legs: rotation by the
  zone-per-hour rule — Tharen, Rathnor approach, Vineyard, city.
  The leg AFTER the crossing was to carry the teach (renderer
  --teaching flag). The crossing never came, so no teach leg was
  ever rendered.
- **Session 124 ended with an ENCAMPMENT in The blue cave** (Mount
  Kofu), so leg 1 opened with the verify drill: I woke at full HP 137
  (better than the ~86 feared at encamp), `score` XP 65,096 exactly as
  expected, full tin kit equipped, Berkeley Staff wielded, `set noflee
  68` confirmed, greeting gossiped once. Retraced the tokugawa.md map
  in reverse (cliff path down to the Sandy beach) and boarded The Ship
  M'Lady; she sailed to the Levee — complete stop + anchor, `leave
  ship` from Port Deck. Boat wait/sail times are LOST (handback died
  with reboot #1) — stated as lost, never estimated. Drank at the
  fountain, ate free Bakery loaves, and at the Bank of Midgaard the
  balance verified at **599 gc, Account #0000-12CB** — exactly the
  figure s124's arithmetic expected. The 599 is now a verified read,
  not an expectation.
- **The grind, leg by leg (all figures re-derived from the raw log;
  four handbacks lost to reboots, one to a timeout, one to an
  output-token truncation):** L1 +347 (8 kills, city) → L1b +256
  (8 kills, city) → L2 +923 (17 kills, Tharen + Peaceful Grove — the
  best leg of the day, ~1,154 XP/h) → L2b +394 (8 kills, Rathnor
  approach) → L3 +100 (5 kills, Vineyard — the worst leg, ~167 XP/h)
  → L3b +210 (2 wild cats, Tharen) → L4 +793 (19 kills, city) →
  exit +1,147 (25 kills, city — pigeon wound XP). Earned 4,170 XP
  across the legs; net +909 after the loss.
- **The 3,261 XP loss (11:44 reboot link-dead window):** last leg-1
  score 65,195, gain-line peak 65,443, first leg-1b score 62,182 —
  verified on three consecutive scores, **no death anywhere in the
  34,788-line log**. The likely story — a death while link-dead in
  the pigeon fight running when the relay died — does not fit: the
  reconnect put Testudo back in the world at 128 HP, not a Temple
  respawn. Career deaths still 0 on the log record. Mechanism
  unverified; do not chase it in the guide, report it as unexplained.
  The loss alone is larger than the whole session's net gain, and it
  is the reason the crossing is out of reach today: without it, the
  session would have ended at 69,266 — past Level 10.
- **Four VM reboots split the session into eight legs** (11:44,
  13:29, 15:33, 17:29 PST). The recovery pattern held all four times
  (relaunch on the remaining budget to the original 19:00 end, same
  log, reconnect with NO rollback, full HP at the reconnects).
  Remaining-minutes math in America/Los_Angeles throughout — no
  repeat of s124's −252-minute relaunch. One workflow timeout
  (leg 2b: the driver parked at the Temple and waited for TIME UP
  instead of returning its handback) and one output-token truncation
  (exit driver, after completing the exit) cost two more handbacks.
  Every published figure was re-derived from the raw log.
- **The exit:** at 18:30 the window retired the session — banked,
  Grunting Boar Inn Reception, `rent`, farewell gossip ("Testudo
  turns in - the road to Level 10 runs on."), dropped coconut + tusk
  in the chamber, final `score`, `klick`, fresh >>> EXITED +
  >>> RUNTIME CLEANED ~18:38–18:39. TIME UP never fired.

## Findings

- **The crossing needs one more session.** 2,045 XP remain. Active-leg
  pace this session: 4,170 XP earned over ~7h of legs ≈ 590 XP/h;
  Tharen legs ran ~1,150 XP/h, the exit leg ~1,010 XP/h (pigeon
  wound XP), city legs ~400–540 XP/h, Vineyard ~167 XP/h. 2,045 XP
  is ~3.5h of pure grind at the session pace — a 6-hour follow-up,
  allowing for reboot overhead, likely crosses. Do not promise a
  short crossing; the s122 correction still stands.
- **Pigeon wound XP can be large.** The exit leg's +1,147 came largely
  from wound awards on stuns/wounds (+105, +91, +76, +73) — the
  R.I.P. value understates pigeons, because wound XP pays out at
  each wound stage (Q1, s124). City pigeon hunting is better XP
  than the kill table suggests.
- **The bank tax fires at 5% of the balance.** 30 gc on 612, the
  second firing (first s100). It is NOT a purchase — the leg's buys
  were all free loaves. The wiki already states the 5% tax; the
  firing confirms the rate. Bank lines must separate tax from
  spending in every closeout.
- **The coconut label lies.** "A coconut containing milk" still
  displays after the coconut is drunk empty (leg 1b). Verify by
  drinking; do not plan a drink on the label. Same family as the
  s122/s123 lamp-light lie: display text is not state.
- **Frostbite ticks outdoors at night in the cold** (1–3 HP; one
  tick 137→134), and it breaks 'full HP' for the wild-cat gate —
  wait for regen to 137 before engaging. The North Gate portcullis
  is CLOSED at night (use the East Gate). Both are now on the wiki
  (frostbite is new; the portcullis was already there).
- **Stray cats are NOT prey.** One fight took Testudo 137→67 HP in
  ~4 rounds before noflee auto-fled him to Emerald Avenue. Fluffy
  re-confirmed too strong at L9 ("higher level / You would probably
  die") and roams the Vineyard too ("Mommy?!").
- **A chicken tusk and a tiny diamond ring have NO bank value.**
  `deposit tusk` / `deposit ring` both answer so. `deposit
  <non-coin>` otherwise asks "What account number?" (copper
  bracelet) or fails name parsing ("You do not see that 'tiny'
  here." — ring). Deposit gold only; the ring rides on as a
  keepsake and through rent as always.
- **The rabbit late-flee (leg 1) is a driver violation, owned:**
  the driver traded rounds and sent `look` after the
  >>> RABBIT-AMBUSH marker before fleeing (HP 124→115). The marker
  outranks everything — flee is the first and only command. Rabbit
  country (Hills and Plains + Newtonia fields) was EXILED for the
  rest of the session.
- **The L10 teach is deferred, with the known spend unchanged:**
  Forage 57/58 → 58 (1 practice; ceiling is Herb Lore's CURRENT
  level, 58). Temp was never verified in game this session — the
  teach was never attempted. 0 practices held at closeout (all
  practices were spent at L9; the +18 from L10 are not yet earned).
- **Boat home, verified:** M'Lady, Sandy beach → the Levee;
  complete stop + anchor, `leave ship` from Port Deck only. The
  cart is free both ways (s124); the 2 gc Catharsis toll is a
  separate gate charge.

## Session stats

- **Level:** 9 throughout. No crossing (L10 = 68,050; gap at session
  start 2,954 XP; gap at closeout **2,045 XP**).
- **XP:** 65,096 → **66,005** (**+909** net; earned 4,170, lost 3,261
  in the 11:44 link-dead window; legs: L1 +347, L1b +256, L2 +923,
  L2b +394, L3 +100, L3b +210, L4 +793, exit +1,147).
- **Confirmed kills:** 92 (L1 8 — 2 field mice, 1 swallow, 4 pigeons,
  1 fido; L1b 8 — 5 fidos, 1 chipmunk, 1 duck, 1 pigeon; L2 17 — 7
  pigeons, 4 fidos, 3 wild cats, 1 raccoon, 1 porcupine, 1 mole;
  L2b 8 — 2 wild cats, 2 rabbit-dogs, 2 sabre-toothed chickens, 2
  young gnoblins; L3 5 — 1 fido, 4 fruit flies; L3b 2 — 2 wild cats;
  L4 19 — 9 fidos, 8 pigeons, 1 porcupine, 1 wild cat; exit 25 — 8
  fidos, 16 pigeons, 1 filthy street urchin killed by a cityguard,
  not by Testudo).
- **Deaths:** 0 (career 0 deaths stands on the log record).
- **Bank:** 599 → **583 gc** (+14 deposited, −30 tax; Account
  #0000-12CB). Session spend: 30 gc tax only — all food free, no
  purchases.
- **Rabbit:** ONE ambush (leg 1, Hills and Plains) — late flee, a
  driver violation, owned; rabbit country EXILED for the rest of
  the session. **Wild cats:** 6 killed, all under the gate.
- **Spells:** cast "cure light wounds" x2, both landed — leg 1b
  (114→135 HP, +21, after the stray-cat auto-flee) and leg 2b
  (71→85 HP, +14). Mana 100 → 77 per cast, regen after.
- **Shutdown:** CLEAN exit 18:38–18:39 PST — banked, Grunting Boar
  Inn Reception, `rent`, farewell gossip, dropped coconut + tusk,
  final `score`, `klick`, fresh >>> EXITED + >>> RUNTIME CLEANED.
  TIME UP never fired. Testudo wakes in a rented chamber at the
  Grunting Boar Inn: Level 9, 66,005 XP (2,045 to L10), bank 583 gc,
  0 practices, career 0 deaths. The next session is the crossing
  session: grind 2,045 XP, then the L10 teach under Temp (verify
  `where Temp` first; known spend Forage 57→58).
