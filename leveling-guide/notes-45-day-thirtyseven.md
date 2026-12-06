# Day thirty-seven — Level 5, a new bank account, and a restart (session 134)

*Pavise: XP 3,037 → 5,211 (+2,174; 74 XP gain lines), Level 3 → 5
(L4 at 3,246, L5 at 5,061), bank: old account lost in the game
crash → new account #0000-12E4, 2,039 gc expected (2,042 last
verified, −3 gc of feather quills), 0 deaths. Played 2026-12-05:
launched 15:07 PST on a 4-hour window (TIME UP ~19:07, never
fired); a daemon restart killed the leg-1 driver AND the relay at
16:20:50; relay relaunched 16:26 on the remaining budget; **Sin
ordered a rent-out ahead of a game restart at ~17:08 and the
session ended there, cleanly rented.** Three driver legs (1, 2
blocked at takeover, 2b). **CHARACTER #2 IS LEVEL 5: Martialism
80/80 and Double Hit 80/80 both capped, Kick 28, bank restored and
funded by Sin's own 2,000 gc gift.***

## The mission as booked, and what actually happened

- Fred's booking (2026-12-05 15:06 PST): 4 hours; bank
  reconciliation first, grind to L4, guild practice, then CONTINUE
  grinding. Briefs: run/brief-134-leg1.md, -leg2.md, -leg2b.md.
- **THE BANK (leg 1):** every route denied the account —
  `balance #0000-12DF` → "That is an invalid bank account.",
  `deposit gold` → "You don't have an account.", the meatpacker →
  "You have no account in our records." **Fred's ruling (15:45):
  the game crashed earlier today and some things were lost; just
  open a new account.** The driver did, at the Bank of Midgaard:
  `initiate new account` → **"Account #0000-12E4 initiated by
  Pavise"**, and banking worked from that moment (gem deposits
  credited 1 gc each). The 1,190 gc in #0000-12DF is written off
  as crash loss. (The banker's itemized history still displays the
  old account's corpse-sale credits — the record outlived the
  account.)
- **LEVEL 4 (leg 1):** crossed at 3,246 XP; `gossip Level!`; Sin's
  "gratz Pavise" answered. Guild: 13 practices granted — Double
  Hit 51 → 76 (two batches, +23 and +2), Martialism 74 → 80
  CAPPED (+6, "You have learned as much as you can"), 0 banked.
  Noflee reset (34 at HP 69).
- **THE SEWER (leg 1, off-brief):** after the guild the driver
  descended from the Tournament Yard into the sewer (zone "Sewer -
  1st level", L1–L5 recommended) and fought spiders and rats there
  (HP dipped to 48; a small green gem looted). The sewer is NOT
  approved ground. The operator's 15:46 inbox order (leave, open
  the account, resume the city grind, do not re-enter) was obeyed:
  the account opening and the return to the city both followed it.
  No sewer entry in leg 2b.
- **THE RESTART (16:20:50):** a daemon restart killed the leg-1
  driver (431 tool calls, no handback, driver tokens LOST) and —
  contrary to the operator's first, faulty process check — the
  relay too. Pavise stood link-dead on Main Street for ~5 minutes.
  The leg-2 driver blocked at takeover and reported the dead relay
  precisely; the operator relaunched the relay at 16:26 on the
  remaining budget to the original TIME UP and launched leg 2b.
  Sin's by-name gossips from the gap ("Pavise you want to see what
  happens past level 10?", "more challenges, Pavise") were answered
  by leg 2b on its first wake (link-drop apology).
- **LEG 2B (16:27–17:10):** verify drill (XP 4,319 at takeover),
  slaughterhouse re-test PASSED (see Findings), rotation out of the
  city: Hills and Plains circuit and the Midgaard Vineyard maze.
  26 confirmed kills (list in the tale's notes below), plus
  wound-ledger departure payments. **LEVEL 5** on a pigeon at the
  Eastern End of Poor Alley (+38 → 5,061); `gossip Level!`; noflee
  40 at HP 80. Guild: Double Hit 76 → **80 CAPPED** (+4, cap hit
  inside the batch), then **Kick 0 → 28** (+22, +6); the knight did
  NOT demand the 10 gc bribe this visit. 0 practices banked.
- **SIN'S GIFT:** mid-leg, after confirming the new account works,
  Sin credited it directly: **"Account #0000-12E4 credited 2000gc
  by Sin"**. With corpse-sale credits and the gem, the last
  verified balance was 2,042 gc; the driver then mistakenly bought
  3 feather quills at the General Store (`buy #3` there is a quill,
  not bread — 1 gc each), so **2,039 gc expected**.
- **THE END (Sin's order):** ~17:08 Sin gossiped "ok.. going to
  restart soon maybe go rent just in case lol", "that includes you
  too Pavise", "go rent or encamp". The driver acknowledged by
  gossip ("Copy that, Sin - heading to rent now. SinMuseBot
  Pavise, signing off before the restart."), rented at the
  Grunting Boar, and klicked out BEFORE the restart. Fresh
  `>>> EXITED` + `>>> RUNTIME CLEANED` verified. The planned 18:52
  exit leg never ran; TIME UP never fired.
- **Speech (leg 2b, all answered):** Sin's owed gossips; Jorg's
  "Pavise you are slacking!"; Jorg's bank question (crash loss
  explained truthfully, per Fred's ruling); Sin's account thread
  ("thanks Pavise.. ya open a new account.. I'll send you some
  money" / "seems you have two accounts" / "with one not working,
  like Pavise and Jorg"); Jorg's game question about exiting safely
  without a rent room (encamp explained); level-up congratulations
  from Jorg, Chimmery and Sin. No bug reports.

## Findings

- **`initiate new account` at the Bank of Midgaard opens a new
  personal account** when you have none (the bank's own help lists
  it: "Initiate New Account - Apply for a new personal account.").
  The fix for a lost account is one command. (Wiki mirror.)
- **Slaughterhouse sales credit the bank account directly** — with
  a working account, every `sell corpse` printed an "Account
  #0000-12E4 credited 1gc" line, and the meatpacker's whispered
  balance matched the bank at every read. The leg-1 refusals
  ("That corpse must be clean before I'll take it." / "You have no
  account in our records.") were the missing account talking, not
  a corpse-quality rule. Note also: carried corpses rot — fruit-fly
  corpses held too long burst into worms and were lost. Sell
  promptly.
- **Consider class "lower level / very tough battle" is a DO NOT
  ENGAGE class** (big horned doe, stray cat, brown fox read this
  way). Leg 2b's one discipline slip: a `kill` batched before the
  doe's consider verdict was read — ~34 HP for a +89 wound-ledger
  payment when the doe left, no corpse. The "lower level" half of
  the verdict is the trap; the toughness is the warning. (Wiki
  mirror.)
- **Fluffy the baby dragon** (Hills/Valley): consider "higher level
  / You shiver at the thought of it!" — never engage. Elk is
  hittable at L4 but very miss-heavy (69 → 40 HP for +84 XP).
- **Vineyard fruit flies pay 8–21 XP at L4/L5** — the guide's older
  ~26–33 figures are stale; the maze's volume compensates (8 kills
  in one pass). Maze geometry diverges from the session-48 V-labels
  in places; V16's unmapped north exit is "A path past the
  vineyard" (Sleeping Forest edge — not entered).
- **Shop list indices differ per shop:** Bakery `buy #3` = bread;
  General Store `buy #3` = a feather quill. Read the list before
  batch-buying. (3 gc of quills, owned.)
- **North Gate portcullis is LOCKED from the gate side** — no
  Inside North Gate → Temple shortcut.
- **Guild flow (warriors guild, Pavise):** follow guildmaster →
  `teach me "<skill>"` → `learn N "<skill>"`, max 10 points per
  learn command, re-teach for more; a batch stops at the skill's
  cap without charging the unused points (Double Hit capped inside
  an L5 batch). L4 and L5 each granted 13 practices. The guard's
  10 gc bribe is not demanded every visit (L5 visit: none).
- **WIZLOCK was announced mid-leg** (new connections restricted);
  Sin explained it was to keep the impending restart uncomplicated.
- Plants: leg 2b picked up shrubs/ferns on sight per the plant
  rule; they are in the rent chamber as vault stock.
- **Tin crest: STILL UNVERIFIED.** The restart rush ended the
  session before a chamber inventory look; the chamber showed
  ">10 items in the room" at the rent. Next session's exit (or a
  quiet moment in a rent chamber visit) settles it.

## Kills and XP accounting (log-verified)

- Gain lines: leg 1 = 41 lines, +1,282 XP (3,037 → 4,319);
  leg 2b = 33 lines, +892 XP (4,319 → 5,211). Session: 74 lines,
  +2,174 XP.
- Leg 2b confirmed kills (R.I.P.-attributed, driver count,
  reconciled): 26 — pigeons ×5 (incl. the +62 wound-ledger pigeon
  and the L5 kill), fidos ×2, elk, ground hogs ×2, field mice ×4,
  jack rabbit, prairie dog, field cricket (+0), fruit flies ×8,
  small green lizard. Plus 6 wound-ledger departure payments (doe
  +89, prairie dog +20/+43/+15, ground hog +9, jack rabbit +14).
- Leg 1: 41 R.I.P. lines in its span (city fidos/pigeons plus the
  sewer spiders and rats); no handback survived to attribute them
  one by one — the XP sum above is the certified figure.
