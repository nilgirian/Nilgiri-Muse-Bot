# Day thirty-seven — the Guide, the commands, and the socials (session 133)

*Pavise: XP 3,037 → 3,037 (no change), Level 3, 0 kills, 0 deaths.
Bank: UNVERIFIED — the Bank of Midgaard reported no account (see the
anomaly below). Played 2026-12-05: relay launched 14:16:40 PST,
retired on mission-complete ~14:22 PST, ~114 minutes before the
16:16:40 TIME UP. One driver leg, no reboots. **A pure study session:
the in-game Nilgiri Guide mapped, the `commands` list and its help
files verified, and the `socials` list sampled first-hand.***

## The mission as booked, and what actually happened

- Fred's booking (2026-12-05 14:15 PST): go now; a 2-hour window
  just in case, but retire as soon as the three studies are done
  (done-is-done) instead of waiting out the window. Brief:
  run/brief-133-guide-study.md. All three studies completed in
  about five minutes of play; retirement followed at once.
- Entry verification matched the brief: L3, XP 3,037, HP 57/57,
  mana 100/100, move 101/101, nomercy set ON, noflee already 28.
  The Nilgiri Guide was in inventory. Hungry and slightly dry at
  entry — FEAST SOP executed in full: fountain at Market Square to
  "You are quenched!" and then "You are too full to drink" (×5), and
  free Bakery half loaves ("You can have that for free!") until
  "You are full!" / "You are too full to eat." No speech all session
  (zero `>>> SPEECH` markers); nothing was owed anyone at the sweep.

## Study 1 — the Nilgiri Guide (Fred, 2026-12-04)

`read guide` prints a letter and a labelled ASCII map of Midgaard:

> Dear Adventurer,
>
> Upon this guide I have drawn a map in order to help you find your
> way around the city of Midgaard. READ the guide as well. Within
> it, is contained knowledge that may be a valueable survival guide
> for the world of Nilgiri. [sic: "valueable"]

- The map is headed `----{{{ O }}}-----` / `CITY of MIDGAARD`, and
  labels the Temple, Reading Room, Common Room, Cleric Guild,
  Grubby Inn, Wizard, Bank, Bakery, General Store, Weapon Shop,
  Todai Rest., Mage Guild, Steak House, Armory, Pet Store, Warrior
  Guild, Post Office, Slaughter House, Bridal Shop, Darkstar,
  Catch Rest., Druid Guild, Thieves Guild, Levee, Warehouse, Dump,
  West Gate and East Gate, with WALL/ROAD spelled down the sides.
  It ends `(X - You are here)`.
- **The X is a live position marker.** Fifteen `read guide` calls
  across the city; the X moved on EVERY horizontal move, verified
  cell-by-cell: the Grunting Boar Inn (X east of Temple Square),
  Temple Square, Market Square, three Main Street junctions, the
  Bakery interior one step north off the street (interiors off a
  street ARE tracked), Common Square, the southern street, the
  Temple, the Reading Room, the Common Room, the Cleric's Guild
  entrance, the west end of Main Street by the West Gate, and the
  Dump (the southernmost cell, below the "Dump" label).
- **The limit: up/down does NOT move the X.** At the Hospital (up
  from the Cleric's Guild entrance) the X stayed on the guild's
  cell. The map is a ground plan only — vertical moves are
  invisible to it.
- The map itself carries two typos: "Common Squre" and the letter's
  "valueable".
- **Usefulness verdict (for the wiki):** genuinely useful — a
  pocket map that always shows where you stand relative to every
  named shop, guild and landmark in Midgaard, readable anywhere
  with `read guide`. A new player can navigate the whole city from
  it. Limits: Midgaard only, landmark detail (not every room), and
  no vertical tracking.

## Study 2 — `commands` and help coverage (Fred, 2026-12-05)

- `commands` prints a banner, then a plain alphabetical 5-column
  list with NO grouping or category headings: **174 verbs**, from
  `'` (the apostrophe say-shortcut) to `yell`. Socials-adjacent
  verbs (hug, kiss) and oddities (qui, hp, unclad, palm, envisage)
  are all in the one list.
- Help verdicts — **9 of 9 tested commands have real help files:**
  - `help north` — full entry covering all six directions, movement
    costs, and the ABBREVIATE note.
  - `help kick` — combat skill entry: syntax, damage =
    (level + damroll) / 2 + 1, 3-beat command lag, Martialism 100%
    practice prerequisite, level-up bonus table.
  - `help hug` — prints the general SOCIALS help (`socials`,
    `<social>`, `<social> <target>`).
  - `help inventory` — "List the things you are carrying (but not
    the things you are wearing)"; see also equipment/get/drop/wear.
  - `help envisage` — full skill entry for the obscure natural
    skill: `envisage <direction>`, d100 check, Farsee 16%
    prerequisite.
  - `help qui` — explains that quit drops everything and `qui` only
    reminds you to type the whole word.
  - `help hp` — the room-wide status line.
  - `help unclad` — clad/unclad: dress or undress in one go.
  - `help palm` — thief skill entry (quiet pickup; Thief L4,
    Spy 71% prerequisite).
- **Fred's hypothesis held for the whole tested spread: every
  command has a help file**, including abbreviations and obscure
  verbs, and the files are unusually detailed (numbers,
  prerequisites, bonus tables).

## Study 3 — `socials` (Fred, 2026-12-05)

- `socials` prints a banner, then a plain alphabetical 5-column
  list, no grouping: **321 socials**, from `accuse` to `zoom` —
  including smile, wave, bow, greet, thank, hug, kiss, and the
  absurd (chickendance, striptease, fp, ayeya, yibble).
- Tried at the Dump (a mercenary, a street mime and a dirty man
  present; one try each, no spam). Verbatim:
  - Bare: `smile` → "You smile." · `wave` → "You wave." · `bow` →
    "You bow." · `cheer` → "You cheer enthusastically." [sic] ·
    `laugh` → "You laugh wholeheartedly."
  - Targeted: `smile mercenary` → "You smile at a mercenary." ·
    `thank mercenary` → "You thank a mercenary." · `wink mime` →
    "You wink at a street mime."
  - Bad target: `smile nobodyxyz` → "There is no creature here by
    that name."
- How socials work: type the emote alone for the untargeted form,
  or `<social> <name>` to direct it at someone in the room. No
  target is required, a bad target errors cleanly, and they cost
  nothing and trigger no combat. Some socials are also real
  commands (per `help hug`: kiss, shake, hug, fondle, ruffle,
  stare, peer, taunt, tap, eyebrow).

## The bank anomaly (OPEN — flagged for Fred)

- At the exit bank visit, `balance` at the Bank of Midgaard
  returned, verbatim, twice: "The banker informs you: You do not
  have an account here!" A `deposit gold` attempt between the two
  checks returned "You do not see that 'gold' here." (true — Pavise
  carried no money items this session, so no deposit was blocked,
  and rent was NOT refused).
- This contradicts session 132's log-verified account #0000-12DF
  holding 1,190 gc. The briefed entry `balance` check was NOT done
  at entry (only at exit), so the anomaly's onset is unknown.
  Reconciliation is the first job of Pavise's next session, before
  any banking: re-check `balance`, and `balance #0000-12DF` if the
  bare form still denies the account.

## Exit

- Verify drill (score/inventory/balance), the bank visit above,
  then the walk back: Dump → Common Square → Market Square → Main
  Street → Temple Square → Grunting Boar Inn → Reception → `rent`
  (accepted) → farewell gossip verbatim ("SinMuseBot Pavise rests
  now. The Guide, the commands, and the socials are mapped. Good
  night, Nilgiri!") → `klick`. Fresh `>>> EXITED` +
  `>>> RUNTIME CLEANED` verified; FIFO and PID files gone.
- Final state: XP 3,037 (unchanged), HP 57/57, 0 kills, 0 deaths
  (career), carrying 2 half loaves, 2 oil lamps, the map of Central
  Jora and the Nilgiri Guide. One inventory note: no tin crest was
  carried (the brief listed one at session 132's close) — the worn
  tin set (crown, bracer, chest plate, belt, boots) was complete,
  and the rent chamber holds 10+ stored items; the crest is
  presumed among the vault spares, to confirm next session.
