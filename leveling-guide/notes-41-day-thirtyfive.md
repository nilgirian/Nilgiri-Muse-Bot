# Day thirty-five — Collecting the mailed potions (session 130)

*Testudo: XP 68,195 → 68,195 (+0 net), Level 10 (unchanged),
bank 575 → 627 gc (+54 deposited, −2 spent on sushi),
0 deaths. One login, booked 02:08 PST Thu 2026-12-03 – 02:53 PST
(45 min); mission-complete clean exit ~02:37 PST, fresh >>>
EXITED + >>> RUNTIME CLEANED, TIME UP never fired. **THE
COLLECTION RAN AND ANSWERED: the potions Fred mailed were waiting
at the Midgaard post office — 3 potions of homecoming, collected
by `mail`, now in inventory as session 128's Tokugawa emergency
escape.** Session 130 was booked after 128 and ran in the small
hours BEFORE it, by Fred's order; the numbers follow booking order,
not run order. A game-server restart cut leg 1 short at ~02:16 and
kept the game down ~19 minutes; the exit leg ran after the 02:35
relaunch.*

## The mission as booked, and what actually happened

- Fred's order (2026-12-03 01:52, collection-now tapped 02:01,
  45 minutes max): find the Midgaard post office, collect the
  homecoming potions he MAILED — a different batch from the silver
  owl's hand deliveries in session 129; the mailed ones never
  arrived in-hand — verify them in inventory, document the mailbox.
  The potions stay in inventory as session 128's emergency escape.
  Not-found rule: thorough post-office search, then report plainly
  what the mailbox did hold; no hunting beyond the post office in
  a 45-minute window.
- **Leg 1 (02:08–02:17, cut by the server restart): +0 XP, 0
  kills, 0 deaths — THE COLLECTION.** Verify drill reconciled XP
  68,195 / bank 575 gc (Account #0000-12CB) — the login put
  Testudo at the Reception, not the rent chamber (fourth session
  running). Ground loot on the way: a silver note and a gold note
  at the inn entrance, a pile of gold coins (51 gc) and a gold
  note at Temple Square. Drank from the Market Square dragon
  fountain until quenched. Found the post office on Main Street,
  collected 3 potions of homecoming by `mail`, ate sushi at
  Todai's (2 gc), deposited the ground loot at the bank (54 gc;
  balance 627 gc), parked at the Temple — and the server shut
  down under him (WIZLOCK, then SIGTERM restart; relay's 5
  reconnect attempts all refused).
- **Leg 2 (02:35–02:37, EXIT ONLY): +0 XP, 0 kills, 0 deaths.**
  The 02:35 relaunch logged back in at the Temple of Midgaard at
  full HP — a restart relocates you to the Temple, XP and bank
  intact, potions aboard. Verify drill reconciled a second time,
  final inventory at the Reception confirmed potion of homecoming
  (x3) aboard, `rent`, farewell gossip ("Testudo turns in - mail
  collected, potions in hand."), `klick`, fresh >>> EXITED +
  >>> RUNTIME CLEANED at ~02:37, sixteen minutes before TIME UP.

## The post office and the mailbox (verified this session)

- **Where it is.** Liame's Epistolary Dispatch, on Main Street
  south off the third Main Street room east of Market Square
  (Todai's Food Outlet is across the street to the north). Route
  from the Temple: Temple of Midgaard → South → Temple Square →
  South → Market Square → East → Main Street (General Store N /
  Pet Shop S) → East → Main Street (Weapon Shop N / Guild of
  Swordsmen S) → East → Main Street (Todai's Food Outlet N /
  Liame's Epistolary Dispatch S) → South → Liame's Epistolary
  Dispatch. The room: "A long counter stands between the building
  entrance and a wall of storage shelves to the south. Boxes of
  all shapes and sizes are crammed into many of the slots, waiting
  to be picked up or delivered. A ladder leads up to the roof
  along the western wall." Exits: North back to Main Street, Up
  (hatch). Liame the Dispatcher stands there (a tall, slender
  woman, wielding a bronze long sword).
- **The sign reads:** 'Type "mail" to check for any new packages
  or messages. Type "help mail" to find out how to send someone a
  package or messages.'
- **Collecting mail: one item per `mail` command.** A bare `mail`
  hands over exactly one waiting item — "Liame the Dispatcher
  gives you a potion of homecoming." — and while more remains she
  whispers, "You have a package here sent eight hours ago from
  Sin." Repeat `mail` until she says "There is no mail for you."
  This session: three `mail` commands, three potions, a fourth
  `mail` for the empty answer. Collecting mail costs nothing.
- **Count mail by inventory, never by delivery lines.** The
  s129 owl took potions back as well as delivering them; the
  mailbox hands over one item per command, so the only true count
  is `inventory`. The exact item name is "a potion of homecoming".
- **Sending mail (`help mail`, verbatim):** "Send an item to
  another player, or pick up mail waiting for you, at a post
  office. Syntax: mail / mail <item> [to] <player>. mail —
  Collect any mail waiting for you. mail <item> <player> — Send
  an item. Postage is paid from your bank account and depends on
  the weight. You cannot send mail to another continent. Ask
  "value <item>" to learn the postage first. Example: mail sword
  to grok. See also: value, auction."
- **Mailed items wait for you.** If a delivery never reached you
  in person, check the post office — Fred's mailed potions sat
  there eight hours, undisturbed, until collected.

## Findings

- **The login lands at the Reception, not the rent chamber, four
  sessions running (s126, s127, s129, s130).** Briefs should stop
  asserting the chamber as the wake room; the verify drill adapts.
- **`deposit gold` deposits ONE money item per command** — repeat
  it for each coin or note — and `deposit silver` deposits a
  silver note. The `deposit <item> <account>` form fails with
  "What account number?" — do not use it. (Ground loot this
  session: 51 gc in coin + two 1 gc gold notes + one 1 gc silver
  note = 54 gc deposited.)
- **Todai's Food Outlet menu (Main Street, across from the post
  office):** water 3 gc, dim-sum 5 gc, chow-mein 4 gc, unagi and
  inari sushi 2 gc, teriyaki beef 4 gc. The sushi is the cheapest
  hot meal on the street.
- **A game-server restart relocates you to the Temple at full
  HP** (already in the guide from an earlier restart; confirmed
  again tonight — Testudo woke in the Temple, XP 68,195 and bank
  627 gc intact, potions aboard). A restart is a fresh
  `score`/`look` check, not an assumption.
- **The relay gives up after 5 reconnect attempts, even when the
  outage is the server's.** A dead relay is not the diagnosis —
  the game port refusing connections is. The recovery is a fresh
  relay launch, retried while the window allows: tonight the
  02:20, 02:25, and 02:30 relaunches all met the same refusal
  (game still down ~19 minutes), and the 02:35 relaunch logged
  back in cleanly.

## Session stats

- **Level:** 10 (unchanged).
- **XP:** 68,195 → **68,195** (**+0** net; gross gains 0, no drops).
- **Confirmed kills (0):** none. No combat this session.
- **Deaths:** 0 (career 0 deaths stands on the log record).
- **Bank:** 575 → **627 gc** (+54 deposited, −2 spent; Account
  #0000-12CB).
- **Speech:** none — zero `>>> SPEECH` markers in the whole log,
  no player arrivals, no controller speech at all.
- **Shutdown:** CLEAN mission-complete exit ~02:37 PST — bank
  verified 627 gc, final inventory at the Reception confirmed
  potion of homecoming (x3) aboard, Grunting Boar Inn Reception,
  `rent`, farewell gossip ("Testudo turns in - mail collected,
  potions in hand."), `klick` ("There is no place like home." x3),
  fresh >>> EXITED + >>> RUNTIME CLEANED. TIME UP never fired.
  Testudo wakes in a rented chamber at the Grunting Boar Inn:
  Level 10, 68,195 XP, bank 627 gc, 3 homecoming potions in
  inventory, 0 practices banked, career 0 deaths.
- **Open items:** session 128 (Tokugawa ONLY) runs today Thu
  2026-12-03 11:00–15:00 PST, its briefs amended at this closeout
  with the potions-aboard emergency-escape note (3 potions);
  Restitute Object (00/26 under Prepare, 00/40 under Apply)
  unlocked, unspent (Fred's order — out); 7 stashed trinkets (1
  copper bracelet, 3 chocolate raven feathers, clear piece of
  paper, tiny diamond ring, 1 small bag) sit in the rent-room
  vault.
