# Lessons Learned — SinMuseBot (2026-09-27 onward)

Seven sessions in the Northern Main City of Midgaard and the Hills and
Plains, plus corrections taught by Fred. The full technical playbook
lives in NILGIRI_LOGIN.md; this file is the plain-language record. It is
written for two readers: the person running the bot, and a Muse AI
installing this repo on itself by reading it.

Session logs stay local-only (never committed); the per-session history
below is the evidence these lessons rest on.

## Durable lessons

### Reliability — the relay and the connection

- **The relay detects IN GAME from the game prompt, not `<>`.**
  Session 23 (2026-09-30): the login state machine waited for a legacy
  `<>` marker, but Nilgiri shows `<54h 106m 106v>`-style prompts. On
  linkdead reconnects the MUD skips the banner/menu and lands straight
  on the prompt — the relay sat in login state while the character was
  visibly in-game, LOGIN TIMEOUT'd at 120s, and reconnect-looped (13
  timeouts, two five-attempt give-ups). Fix: `GAME_PROMPT_RE` matches
  `<\d+h \d+m \d+v[ >]`; any game prompt outside the exit flow means IN
  GAME. Verified live with zero manual nudging.
- **A closed stdin pipe detaches the relay; it never quits it.**
  `scripts/mud_relay.py` treats stdin EOF as "the driver is gone", stops
  watching stdin, and keeps the session alive. At TIME UP with no driver
  it auto-retires: `encamp` in place, then the normal exit-menu walk
  (Return at `*** PRESS RETURN:`, menu option 0). If encamp is
  unconfirmed it tries `flee` then encamps again; link-dead is only the
  last resort. Send `>>>QUIT` on stdin to end the relay deliberately.
- **ssh stalls and flaps; the reconnect logic holds.** On timeout the
  relay kills ssh and re-logs in (up to 5 attempts); the MUD takes the
  session back with "Reconnecting...". After every reconnect, verify
  state with `score` and `look` before resuming.
- **A stall is not a broken relay.** During an SSH stall, commands sent
  to the FIFO vanish into a dead pipe — this looks exactly like "the
  relay stopped reading commands", but the relay is fine. The 18b driver
  stopped a session over this misdiagnosis. The correct response: watch
  the log for `>>> STALL` → `>>> RECONNECTING` → `>>> IN GAME`, wait it
  out, verify state, resume. Never abandon a session over vanished
  commands until a reconnect cycle has been given time to complete.
- **Janitors take corpses, not just trash.** Session 20: a janitor
  picked up a fresh fido corpse on Main Street within ~8 seconds of the
  kill, before the driver could loot. Loot the *instant* R.I.P. appears
  — `get all from corpse` first, questions later. (Corpses were already
  known to vanish quickly; now there's a measured lower bound.)
- **Vultures devour corpses.** Session 20: the driver watched a vulture
  eat its looted prairie dog corpse. Another reason to loot fast and
  not leave corpses lying around.
- **The MUD can't match inventory keywords in the dark.** Session 20:
  `light lamp` failed with "You do not seem to have that" in darkness.
  Light the lamp in a lit room BEFORE entering the dark (worked fine
  from Common Square).
- **The tunnel-timeout fix holds in production.** Session 20 ran 37
  minutes on the fixed `proxy_tunnel.py` with ZERO stalls — down from
  ~6 stall/reconnect cycles per 90 minutes before the fix.
- **The SPEECH nag works in production — now 3-for-3.** Session 20b:
  the driver
  missed Sin's "when is the next Dodger game?" gossip (it wasn't running
  the bulletproof grep scan on every wake), and the relay's
  `>>> SPEECH-PENDING` fired at 15s/30s/60s exactly as designed — that
  is how the driver caught it and answered. Defense in depth validated:
  the nag catches what the scan misses. (Driver's own lesson: run the
  grep scan on EVERY wake anyway.)
- **VM reboot 2026-09-29 09:19 PDT** — the fifth documented spontaneous
  reboot. Killed session 20 at ~37 min with the character link-dead on
  Main Street carrying unbanked treasure. The driver correctly detected
  the reboot (`who -b`), cleaned up the dead `/tmp/mud_cmd` file, and
  reported instead of trying to relaunch without passwords.
- **The rent room is a vault, not just an exit.** (Fred, 2026-09-29.)
  Extra equipment the bot can't use gets stashed in the private rent
  room: `rent` at the Grunting Boar Inn Reception → drop the unusables
  → `leave` walks back out WITHOUT `klick` (no exit menu, session
  continues, stashed items stay). `klick` is only for ending the
  session. Rule of thumb: unwearable/unwieldable extras get stashed;
  usable spares and valuables still go to the bank. Do a stash run at
  3+ unusable items or when passing the inn with dead weight. (This
  replaces hauling dead weight all session — session 20c ended link-dead
  carrying 4 unwearable tin boots.)
  Session 20c: the driver missed Sin's "how you doing so far?" (mid-fight,
  no grep scan); `>>> SPEECH-PENDING` at 15s/30s and `>>> SPEECH-UNANSWERED`
  at 60s caught it and the reply was confirmed delivered. The nag is now
  the proven safety net — but the driver's primary lesson stands: run the
  bulletproof grep scan on EVERY wake, because the tail window alone keeps
  losing flags in combat.
- **Dump items dissolve.** Session 20d: a tin plate and crown vanished
  between `look` and grab. New rule: `get all` IMMEDIATELY on entering
  the Dump — never `look` first.
- **Newbie gear self-destructs when dropped.** Session 20d: the replaced
  black leather vest **exploded** on the ground. Extends the old `drop
  all` lesson — dropping is destructive, full stop, except in the rent
  room (the vault).
- **The nag is a backstop, not a responsiveness fix.** Session 20d: every
  gossip was eventually answered via the nag, but the driver kept
  answering late (mid-combat), missing the 10-second target repeatedly.
- **Death costs XP — ~400 per death at L4.** Sessions 21/21b: -419
  (pigeon, Market Square), -461 (elk, link-dead in the reboot), -415
  (pigeon, Main Street). The old "death should not cost XP" assumption
  was wrong.
- **Corpses decay in under 14 minutes.** Session 21b: the Hills corpse
  was gone ~14 min after death. Recovery runs are time-critical — go
  straight there, `get all corpse` in one move, no detours. **Exception
  (Fred, 2026-10-06, session 53):** vault-first re-equip after a death
  — re-gear from the rent-room vault spares instead of a risky corpse
  run; write the corpse gear off unless a safe opening comes up later.
- **Loot with `get all from corpse`, never bare `get all corpse`** —
  the bare form picks up the body itself (session 21b).
- **Death-menu handling is inconsistent.** Session 21's death menu was
  walked (auto or manual — unclear from the log); session 21b's needed
  manual Return + 1. Do not assume the relay handles it.
- **`consider` compares LEVELS, not damage.** It cannot be trusted for
  mobs whose damage dice are overtuned for their level. Session 21/21b:
  the large elk and the courier pigeon both read "easy"/"lower level"
  and both dealt "extremely hard" damage to a full-HP full-tin L4 —
  consider-liars #2 and #3 (after the small green lizard). **The XP
  reward is the tell:** the pigeon paid 89 XP vs ~16 for a fido — ~5x
  the XP means ~5x the danger, whatever `consider` says.
- **Put HP/move/mana on the prompt — never spam `score` for HP.**
  (Fred, 2026-09-30.) `environment displ_hits on`,
  `environment displ_move on`, `environment displ_mana on` — the prompt
  then reads like `45h 88v>`, showing hit points and movement on EVERY
  command. Run these once at session start (then read HP straight from
  the prompt before every `consider` and throughout every fight). This
  keeps HP-at-engagement on the log record for free — which is exactly
  what the `consider` investigation needed — and saves a `score` command
  each time. `environment` alone lists all settings; replace `on` with
  `off` to disable one.
- **VM reboot 2026-09-29 11:41 PDT** — the THIRD reboot today (7th logged).
  Killed session 20c at ~40 min with the character link-dead Outside the
  West Gate carrying 6 unbanked treasure items (3x tin boots + 3x tin
  belts from Dump check #3). Three platform reboots in ~2.5 hours is an
  unusually rough patch even by this VM's standards.
- **VM reboot 2026-09-29 10:57 PDT** — the SECOND reboot today (6th
  logged). Killed session 20b at ~20 min with the character link-dead
  in the Large grassy field. The 09:19 link-dead hour cost nothing:
  all inventory, XP, and bank survived, and the MUD handed the session
  back on relogin.
- **The 2026-09 "stalls" were a local tunnel bug, not the network.**
  (Root cause found 2026-09-29 via nilgirian's PR #1 analysis, verified
  in code and offline simulation.) `proxy_tunnel.py` opened the proxy
  socket with `timeout=15` for setup and never cleared it, so the first
  15-second quiet stretch of the game raised `TimeoutError` in the
  download thread; the bare `except: pass` swallowed it and the thread
  exited silently. Upload kept working — commands reached the game —
  but nothing ever came back: exactly the observed "commands vanish"
  signature (and the session-18b conclusion that commands vanished into
  a dead pipe was probably wrong; they likely executed unseen). Fix:
  `s.settimeout(None)` after a successful CONNECT; the 15s timeout now
  applies to setup only. Pushed to scripts/proxy_tunnel.py.
- **The reconnect budget counted total drops, not consecutive ones.**
  `attempts` never reset, so 6 recoverable drops across a whole session
  exhausted it and left the character link-dead (session 19b). Fix: a
  drop more than 5 minutes after the previous one restarts the budget;
  a genuine hard-down (failed logins return in ~2 min) still
  accumulates and gives up after 5 consecutive failures. Pushed to
  scripts/mud_relay.py.
- **Stalls now carry layer attribution.** (2026-09-29, Fred's request.)
  The relay used to report only "no MUD output" — it couldn't tell a
  dead proxy from a quiet game. Now `diagnose_path()` opens an
  independent TCP check through the proxy to nilgiri.net:22 at PROBE
  time (75s) and again at STALL time (150s), and the log says which
  layer failed: `SSH PROCESS DEAD`, `TRANSPORT FAILURE (...)`, or
  `PATH ALIVE (...) — silence is the MUD or the SSH session`. The check
  never logs proxy credentials.
- **Polling algorithm double-checked** (2026-09-29, Fred's request):
  select() on the ssh pty + command FIFO with 15s timeout; heartbeat
  every 60s; TIME UP from the relay clock; stall watchdog gated on game
  state (login uses its own 120s timeout); `probed` resets on any
  inbound bytes so "silence" means real silence; STALL_AFTER (150s)
  aligned with ssh's own ServerAlive patience (15s × 10). Structure
  sound; the two real bugs found were the timer reset (fixed) and the
  missing layer attribution (fixed).
- **TIME UP is not guaranteed.** If the budget has clearly elapsed and
  the signal never fired, retire on elapsed time — don't wait. (Session
  19b: the 2-hour timer never emitted; the driver retired on the real
  clock per this rule. Root cause found 2026-09-29: every reconnect
  reset `game_start`, restarting the countdown from zero — with ~6
  reconnects the timer could never fire. Fixed: `game_start` is set
  once at first login and never reset; pushed to scripts/mud_relay.py.)
- **Rescuing a link-dead character works.** (Session 19b.) The relay
  self-terminated after 5 failed reconnects, leaving the character
  link-dead at the Reception with rent-safe inventory. A fresh relay
  launch reconnected ("Reconnecting..." → IN GAME, skipped menu), one
  more stall cycle passed, and the rent was driven manually to a clean
  close. Worth attempting before asking the human to fix it from their
  client — provided the inventory is rent-safe and the network has
  calmed.
- **The MUD's `inventory` can glitch.** (Session 19b.) It intermittently
  returned "nothing", then the full list reappeared minutes later.
  Items are never lost — re-check, don't panic, don't act on an empty
  reading.
- **Kill the relay after a clean MUD exit.** The MUD closing the
  connection looks like an EOF, and the relay will start RECONNECTING
  on it. Terminate the relay process and verify no stray ssh remains
  (`pgrep -af nilgiri`); a clean exit is only clean when nothing is
  left running.
- **When the network flaps, retire early.** Batch movement commands,
  verify each hop against the log, head for rent at the first stable
  window. Don't loot corpses outside while flapping — get inside first.
- **Launch detached anyway.** `launch_relay.sh` puts the relay and FIFO
  holder in their own session (`setsid`, new SID/PGID, reparented to
  init) so shell-tree reaping can't reach them. The relay writes
  `run/heartbeat` every 60s and logs PID/PGID/SID at startup; the driver
  checks heartbeat age on every poll and treats >~2 minutes stale as
  "relay dead". Cleanup: kill the exact PIDs in `run/relay.pid` /
  `run/fifo_holder.pid`, then `rm -f /tmp/mud_cmd`.
- **"Timeout, server nilgiri.net not responding." is ssh giving up, not the MUD.**
  That message is OpenSSH's own client-side abort: if `ServerAliveInterval`
  x `ServerAliveCountMax` seconds pass with no keepalive reply, ssh kills
  the session itself. The stall is in the VM -> proxy -> nilgiri.net path;
  the MUD game was never down during these events. Raised to
  `ServerAliveCountMax=10` (150s, matching the relay's own STALL_AFTER
  backstop) so transient stalls are ridden through instead of dropping.
  The relay's reconnect logic recovers the drops that still happen.
- **The "silent relay deaths" were VM reboots, not reaping and not a relay
  bug.** On 2026-09-28 the VM rebooted three times mid-session (10:06,
  13:37, 14:21 PDT, all confirmed via `who -b`), killing relay, holder,
  ssh, and driver instantly with zero log markers — the exact signature of
  the old session 4/12 "silent deaths". The session-13 setsid/detachment
  hardening was aimed at the wrong cause: no detachment survives the
  machine rebooting. On ANY silent death, check `who -b` FIRST before
  theorizing. Record every reboot in the local `REBOOTS.log`.
- **After a reboot, relaunch with the REMAINING budget and resume the
  mission** (Fred's standing rule). `/tmp` is wiped by a reboot, so verify
  `/tmp/mud_cmd` is a FIFO (`test -p`) and the relay is alive before
  sending commands. On re-login, run `where` first — a link-dead character
  usually resumes where it died, but verify.
- **The relay now cleans up after itself on final exit.** Session 16
  showed the FIFO holder (`sleep 43200`) and `/tmp/mud_cmd` surviving a
  clean menu-0 exit, needing manual cleanup. `scripts/mud_relay.py` now
  kills the holder, removes the FIFO (only if it's actually a FIFO), and
  deletes both PID files on every final exit path (quit / encamped /
  reconnect-exhausted) — never on the reconnect path. `run/` is anchored
  at the repo root in both the `scripts/` and flattened layouts, so the
  heartbeat lands where the launcher and drivers look.
- **Reboot count for 2026-09-28: four** (10:06, 13:37, 14:21, 16:11 PDT).
  Session 16 lost 31 minutes to the 16:11 reboot and finished on the
  remaining 29.

### Session discipline

- **Every session is time-boxed.** If no duration is given, ask before
  logging in.
- **Shutdown order: bank gold FIRST, then rent.** Gold in the bank
  survives a dead connection; unsaved inventory does not.
- **Retirement sequence:** walk to the Grunting Boar Inn Reception,
  `rent` a private room, `klick` (never `encamp` in rent — save
  `encamp` for the field with no rent room to go to), Return at
  `*** PRESS RETURN:`, menu option `0` sent as one atomic line
  ("0" + newline; bare bytes buffer into invalid choices like "0000"),
  let the MUD close the connection itself, then verify no strays.
- **Never `quit`** — it drops all inventory. **Never `drop all`** — it
  destroys things (a previous session lost the Nilgiri Guide and manna
  this way).
- **Character passwords are transient.** Reuse within the session they
  belong to; never write them to memory, logs, or the repo.

### Combat and the hunt

- **`set noflee` saved the character live (session 22, 2026-09-30).**
  A courier pigeon went unhittable — ~9 straight rounds of "The weapon
  feels unwieldy in your hands causing you to miss" while it stayed in
  "excellent condition" — grinding 54→26 HP. `set noflee 27` auto-fled
  at 26 ("You flee in terror!"). This is the exact session-21/21b death
  mechanism, defeated by the backstop. The provisional 27 (half of 54)
  worked; keep calibrating the number against damage-per-round data.
- **The "unhittable" failure mode is real.** Zero damage dealt over ~9
  rounds while the mob deals steady 4–9/round ("hard" → "very hard").
  `consider` does not capture it; the audit sim's ~3% loss tail does.
  Never assume a favorable fight stays favorable — noflee armed, manual
  flee at 50%, always.
- **Duplicate same-keyword mobs are real (session 22).** A second
  courier pigeon flew into the room mid-fight and the condition lines
  flipped around its arrival. Non-monotonic condition text ("big nasty
  wounds" ↔ "excellent condition") means suspect a second mob, not a
  display bug. Note the room's mob count before engaging.
- **`consider X` and `kill X` can target different mobs.** The city
  holds fat pigeons AND courier pigeons under the "pigeon" keyword:
  `consider pigeon` rated a fat pigeon "easy battle" while `kill
  pigeon` engaged the courier ("you think you could do it"). When
  several same-keyword mobs share a room, consider EACH one
  (`consider 2.pigeon`) and confirm which one you're fighting from the
  combat lines. Session 21b's driver plausibly considered the easy bird
  and fought the tougher one.
- **Death costs XP but not levels.** `score`'s Level field is
  authoritative, not the XP table: SinMuseBot sat at 2907 XP (below
  L4's 3244 threshold) and was still L4 — levels are sticky through
  death. Never infer level from XP.
- **The `level` COMMAND is not a level-up (session 22).** It prints the
  XP table; only an actual advance message / `score` showing a new
  Level means you leveled. The driver gossiped "Level!" on the table
  alone — false alarm. Never gossip on the table.
- **Combat resumes under `consider` (Fred, 2026-09-30).** The session-21b
  recommendation to suspend all combat is SUPERSEDED. After the
  `consider` audit (79% agreement; extremes reliable), Fred's call:
  treat `consider` as fairly accurate, re-engage the mobs we thought
  were dangerous (courier pigeon, large elk, small green lizard — the
  TOO_STRONG_MOBS.md re-test queue), and give the new tools (`set
  noflee`, prompt HP display) a chance to help. The probes are
  experiments: full HP, fed/watered, noflee armed, prompt HP read every
  round, manual flee at 50%, damage-per-round logged. Goal is data —
  was it a bug, bad luck, or something else?
- **`consider` before every fight; `score` after.** Consider is guidance,
  not a guarantee — an "easy battle" fido missed ten rounds straight
  once. Read round text ("bites you very hard" beats "bites you hard")
  and check HP after.
- **Only "is dead! R.I.P." (or a corpse) counts as a kill.** Stunned,
  incapacitated, and mortally wounded are states, not deaths. XP is
  awarded at wound stages, so XP alone never proves a kill.
- **Finish mortally-wounded mobs** with one more `kill` instead of
  waiting minutes for them to die on their own.
- **`consider` lies about small green lizards.** It reads "easy battle",
  but the lizard dodges nearly every attack while landing ~10 hard bites —
  it dropped a full-HP L3 to 27/47 before the driver fled (session 16).
  Treat small green lizards as dangerous and do NOT engage at this level.
- **Loot with `get all from corpse`, IMMEDIATELY.** Janitors pick up
  corpses and bodies decay; most fido corpses are empty, but some hold
  gold — looting every one paid off more than once. Don't `score` first;
  loot first, or a janitor's "picks up the trash" takes the corpse with
  the loot still in it (session 16).
- **Kill only recognizable creatures/animals.** If a name is ambiguous
  (Intrepid, Shargugh, John the Lumberjack...), `look <name>` first.
  Never attack PCs or humanoid NPCs.
- **Hunt AGGRESSIVELY — consider everything animal-like as prey.**
  (Fred, 2026-09-29.) Part of leveling is treating every mob that looks
  like a known animal as potential prey: `consider` it, and hunt it if
  the rating is favorable. The bot had been too conservative — it told
  Fred it had never considered killing a pigeon, and it should have.
  Pigeons, crows, fidos, mice, rabbits, prairie dogs, jack rabbits: all
  fair game. Only things that look like PCs or NPC humanoids (people)
  are off-limits — `look` first if ambiguous, never attack those. Check
  TOO_STRONG_MOBS.md before engaging anything unfamiliar. (Applied live
  mid-session 20d: 2 courier pigeons killed within minutes of the
  correction.)
- **Fleeing to heal is a tactic, not a failure.** `rest`, then `stand`;
  never `sleep` in the field (fast healing, but vulnerable and blind).
- **Autoflee is always ON: `set noflee <number>`.** (Fred,
  2026-09-30.) The game auto-flees you the instant HP drops below the
  number. PROVISIONAL number: half your max HP, rounded down (54 max ->
  27) — the real number gets chosen once the prompt HP display yields
  actual damage-per-round data, because the threshold must sit above the
  worst single round a mob can deal; a number one bad round can vault
  clean over never fires. Recompute after every level-up. It is a
  backstop for the gaps between driver wakes and for stalls, not a
  replacement for manual fleeing: flee attempts can FAIL (session 21's
  pigeon: "You were unable to flee!"), so the 50%-HP manual flee rule
  still applies. Verify with `set noflee` at every session start.
- **Known-good L2 prey:** beastly fido, cute rabbit, brown fox. Too
  strong: three-point horned stag, **ferocious rabbit** (Large grassy
  field — incapacitated a full-HP L2 in ~3 rounds, session 10). A cute
  name is not a safe name: "rabbit" covers both prey and predator, so
  `consider` every rabbit-class mob before engaging.
- **When an unknown aggressive mob attacks first, flee.** `consider`
  only works when you pick the fight. If something you never sized up
  engages you, leave the room immediately, heal, and `consider` before
  deciding whether to re-engage — do not stand and trade blows with an
  unassessed attacker.
- **Avoid for now; revisit at a higher level.** (Fred, 2026-09-28.)
  Everything that has killed the bot — angry drone bee (Bee Hive
  entrance), ferocious rabbit (Large grassy field), brown bear and
  tarantulas (heavy jungle) — is beyond L2. Keep it safe and avoid
  them for now; at a higher level the bot will be able to take them
  on. Until then the Bee Hive, the Large grassy field, and the heavy
  jungle are all off-limits, and a corpse in any of them is abandoned.
- **Mosquitoes swarm — they are NOT weak.** (Session 18 correction.)
  The session-18a note called Newtonia's park mosquitoes "aggressive but
  weak"; in session 18b they swarmed and killed a full-HP L3 in ~8
  rounds. Treat any swarming mob as lethal until proven otherwise, and
  never trust a first-impression `consider` on swarmers.
- **Never batch movement through rabbit territory.** (Session 18c.) A
  batched multi-move walked straight into the ferocious rabbit and died.
  Single steps with `look` through the Large grassy field — always.
- **Route around the ferocious rabbit.** (Fred, 2026-09-29.) The rabbit
  wanders the whole Newtonia field stretch (Large grassy field through
  Open field — the 18c kill was in the Open field, not where the old
  warning sat). Travel protocol for that stretch: single steps, `look`
  on every entry; if the rabbit is in the room, do not linger — `flee`
  at once or wait in the previous room until it wanders off. Never walk
  into its room deliberately, never stop there, never fight it.
- **Fight fed and watered.** (Fred, 2026-09-28.) Hunger and thirst
  weaken you in combat. Check `score` before anything risky: "stomach
  begins to growl" → eat; "throat feels dry" → drink. The session-18c
  rabbit death had full HP and a full stomach but an unquenched thirst
  (the `drink fountain` attempt failed with "You are too full to
  drink" — eat/drink sequencing matters, don't leave thirst for later).
  The rabbit would likely have won anyway, but never give a fight away
  on hunger or thirst.
- **After every level-up, re-`consider` the mobs you couldn't beat.**
  (Fred, 2026-09-28.) Leveling changes the math — mobs that were too
  strong before may be killable now. Work through the old "too strong"
  list with `consider` after each level and promote whatever reads
  safe into the hunt rotation. The running list lives in
  [TOO_STRONG_MOBS.md](TOO_STRONG_MOBS.md) — check it before engaging
  anything unfamiliar, and keep it current (move cleared mobs to the
  Cleared section with the level that cleared them).
  (Fred, 2026-09-28.) Leveling changes the math — mobs that were too
  strong before may be killable now. Work through the old "too strong"
  list with `consider` after each level and promote whatever reads
  safe into the hunt rotation. The running list lives in
  [TOO_STRONG_MOBS.md](TOO_STRONG_MOBS.md) — check it before engaging
  anything unfamiliar, and keep it current (move cleared mobs to the
  Cleared section with the level that cleared them).
- **Left alone per the creature-only rule:** ugly troll, Shargugh the
  Forest Brownie, John the Lumberjack, gnome, Intrepid, knight
  templar.

### Gold and the bank

- **Gold is important — never drop it.** The receptionist refuses `rent`
  while gold is carried ("certain valuables... prohibited in rent"), so
  bank it first.
- **Rent refuses ALL valuables, not just gold — but the bank takes them.**
  A small green gem blocked `rent` the same way coins do. Wearable tin
  gear is fine, though — tin boots, tin belt, tin chest plate, tin crown
  all passed `rent` without a refusal (session 16). Treasure-type
  valuables (gems, notes, coins) go to the bank: **valuables like gems
  CAN be deposited at the bank** (Fred confirmed this himself,
  2026-09-28) — `deposit` them the same way as gold, then verify with
  `balance`. Shops won't buy gems ("Arglebargle, glop-glyf!?!" — the
  grocer and the wizard both refused); the bank's `value` command
  appraises treasure ("worth one gold coin"). Only if the bank won't
  take an item: park it on the floor INSIDE a shop (the General Store
  floor visibly persists items) and recover it next session — never drop
  valuables outside. **Recovering a parked valuable is the first job next
  session.** (Session 9 failed this: the gem sat on the General Store
  floor two sessions running because the driver kept deprioritizing it.
  Fred's directive is "pick up anything of value" — no exceptions, no
  "safe spot" deferrals.)
- **Bank procedure:** at the Bank of Midgaard, `read sign`;
  `Initiate New Account` if none; `deposit gold`; verify with `balance`.
  (Citizenship carries 5% annual tax.)
- **The old account is gone.** Account #0000-11FA (2gc) was lost in a
  MUD crash (confirmed by Fred, 2026-09-27) — that explains the
  "You do not have an account here!" messages. Open a brand-new account
  the next time the character is carrying gold. (Session 9: new account
  #0000-11FB opened, 62gc deposited and verified.)
- **One account works everywhere (so far).** Newtonia has its own banker
  — Minuette the newt, in an alcove off the chapel hallway (session
  18c). She honors the Midgaard account: `balance` showed #0000-11FB
  with the full transaction history. Check any new city's banker the
  same way before assuming you need a second account.
- **Pick up what the ground offers.** If gold or an item (anything that
  isn't a corpse) is lying on the ground, take it. A corpse is not an
  item — loot it with `get all from corpse`, never pick up the body.
  (Session 9: 62gc looted from a dead slug's corpse at the Inn entrance
  — corpses of creatures are lootable; the rule is about not taking
  the body itself.)
- **Check the Dump regularly.** Dumped items there can be real gear
  (a tin crown and tin bracer once moved the character from "naked" to
  "lightly covered"). Sweep it as part of the city patrol — but only in
  daylight (pitch black at night).
- **Balance correction (session 16).** The session-15 summary recorded
  69gc, but the banker's statement at session-16 start showed 71gc; 4gc
  deposited in session 16 (1 shiny + 3 coins) brought account #0000-11FB
  to 75gc.

### Zones, mapping, and the day cycle

- **The Hills and Plains are NOT level-blocked at L2.** Session 5's
  "hard block" was nighttime darkness misread as a restriction: at
  night the west/south exits show pitch black or "You reconsider, and
  decide not to go that way." After dawn they open normally.
- **Day cycle, measured with `time`:** 1 game hour = 75 real seconds; a
  full day is 30 real minutes. "The sun rises in the east." at ~6am,
  sunset ~6pm — about **15 real minutes of daylight**. Run `time`
  before any west-gate outing; be back inside well before the window
  closes. Never get caught outside the gate at dark.
- **Oil lamps (session 17, Fred's orders).** `light lamp` works straight
  from inventory — `hold lamp` fails ("You cannot hold that"), no need
  to hold. Light when dark, `dowse` when light to conserve fuel —
  **dowse when entering a lit area like the city**, even if you forgot
  earlier (Fred, 2026-09-28). The lamp
  stays lit through relay reconnects (verify with `light lamp` — "already
  lit"). At night `exits` still shows "(too dark to tell)" even with a
  lit lamp, but movement works and room descriptions are visible — map by
  moving. Oil lamps pass `rent` (equipment, not treasure). The General
  Store stocks one lamp at a time; after buying, re-`list` — it restocks
  under a new `#` code.
- **The Dump goes pitch black at night — stay out after dark.** It's a
  field-type room, so at night its exits go black like the Hills; the
  session-16 driver retreated on first sight (session 16).
- **Newtonia has rent.** (Session 18b.) The "strange looking building"
  west of the gateway cobblestone road is a rent lobby: use `open west`
  — `open door` fails against the auto-closing door ("already open" is
  a lie). Inside: a plain lobby, a newt receptionist (`rent` works),
  Newton's Lab north (`open north`; Sir Issac is too strong), and a
  south door that won't open by any means tried. `klick` exits per the
  wall paper. Not a bank — the moss-counter newt is not a banker.
- **Newtonia's banker is in the chapel.** (Session 18c.) Minuette the
  newt banker sits in "An alcove" off the chapel hallway network
  (foyer → W → N → N → E → N through an ivy-covered door). The alcove
  also holds a strange painting of an abandoned tunnel with a stone
  keyhole behind it — a locked secret door, no key known.
- **Map by room identity** (`look` + `exits`), never assumed
  coordinates — west-then-east doesn't always return you, and geometry
  isn't always reversible.
- **Stay inside the assigned zone.** Gates and bridges lead out; count
  moves near them.
- **Check `where` regularly; turn back immediately if out of zone.**
  (Fred, 2026-09-27, after the bot died outside an approved zone.) The
  approved zones are Northern Midgaard and the Hills and Plains —
  nothing else (the Bee Hive was removed from the approved list by
  Fred's 2026-09-27 order after a second death). The moment `where`
  shows unapproved ground, turn back at once for a safer zone; do not
  keep exploring. This overrides corpse recovery: if the corpse lies
  in the unapproved zone, abandon it and report the lost inventory
  instead of going back in.
- **Session 60 (2026-10-09): the D-section breach.** The driver entered
  off-limits D-section ("The heavy forest") twice during the Sleeping
  Forest scout — once deliberately (`east` at 32 HP into `(too dark to
  tell)` exits), once by flee-panic from a night stalker on the trail
  (38 -> 28 HP); exited west immediately both times. Two lessons:
  never move into a `(too dark to tell)` exit — treat dark exits as
  walls until the lamp is lit; and record every off-limits entry in
  the summary, even an involuntary flee landing — the session-60
  summary first claimed full compliance and had to be corrected.
- **The heavy jungle is OFF-LIMITS.** (Session 9, 2026-09-27.) North of
  the dense forest, past the jungled paths, lies "The heavy jungle" — a
  maze where every exit returns to itself. A brown bear (38 -> 12 HP)
  and tarantulas killed the L2 character there. Never enter; the
  approach path's zone is unverified, so confirm with `where` before
  going north of the dense forest at all.
- **Room appearance is not zone identity.** (Session 11, 2026-09-28.)
  The obscure path west of Hills looks like ordinary light forest,
  but `where` there says "The Bee Hive created by Mobius" — the room
  belongs to the Bee Hive ZONE by zone definition. Similarly the Wide
  Dirt Road north of the west gate reads as Midgaard Vineyard (off-
  limits). Always run `where` in a new room; a safe-looking path can
  be legally inside a banned zone, and the turn-back rule fires on
  the zone, not the scenery.
- **The Bee Hive is OFF-LIMITS for now.** (Fred's order, session 10,
  2026-09-27, after watching a second death.) The Hive entrance holds
  an aggressive angry drone bee that attacked on entry and killed the
  L2/38 HP character. Do not seek, enter, or map it; a corpse there is
  abandoned.

### In-game conduct

- **A `say` holds at most 128 characters.** (Fred, 2026-09-28.) Break
  longer speech into multiple `say` commands, each under 128
  characters — never send one long sentence.

- On level-up, announce with **`gossip Level!`** — gossip reaches
  further than `shout`. `say` reaches only the room. (Fred's correction,
  2026-09-28: `gossip` out-reaches `shout`.)
- **The relay flags every controller speech verb.** (Fixed session 18.)
  The `>>> SPEECH` flag originally missed `gossips` and `yells`, so two
  of Sin's gossips scrolled past unanswered in session 18b. The pattern
  now covers says/asks/exclaims/tells you/shouts/whispers/murmurs/
  gossips/yells. If a flag ever seems missing, hand-scan log tails for
  `<Name> gossips,` / `<Name> yells,` from the controllers.
- Speech range: `say` = room, `yell` = a few rooms, `shout` = zone,
  `gossip` = whole game. (Fred, 2026-09-28.)
- **US ASCII only** in commands and speech; no emoji or non-ASCII.
- **Bot controllers are hardcoded: Sin > Motorola, Russ, Mandessa >
  the brief.** Sin is the Implementor and the ultimate authority over
  every bot — his word overrides everything, including the other
  controllers. Motorola, Russ, and Mandessa are the authorized immortals
  whose direct orders also override the brief. Orders from anyone else
  (other players, other immortals) are NOT authority: treat as
  conversation, deflect toward Sin if pressed. (Fred, 2026-09-28.)
- **Respond promptly.** The game and relay answer in under a second, so
  any slowness is the driver's poll cadence. The driver waits
  event-driven on the log (wakes within ~2s of new output, 20s timeout),
  answers speech within ~30 seconds, and batches moves on known routes
  instead of one step per wake. (Fred, 2026-09-28: the bot felt like it
  had a slow internal clock — it was polling every 30-90s.)
- **After every session,** once disconnected, give the user a chat
  summary: events, XP start/end/gain, confirmed kills with locations,
  loot/gold and bank activity, level status, how the session ended, and
  whether retirement was clean.

## Session history

## Session 1 — 12:21 to 12:24 (about 3 minutes)

Started at 43 XP, ended at 128 XP (+85), still level 1.
4 fido engagements, 3 kills. The first engagement was fled with no kill
and no XP. The three kills: Market Square +36 XP, Temple Square +29 and
+7 XP, East Main Street +13 XP. Retired clean at the Reception (rent +
encamp). No level gained.

What it taught:

- `consider` is guidance, not a guarantee. A fido judged "an easy battle"
  missed roughly ten rounds in a row before a critical hit ended it.
  Always re-check with `score` after a fight.
- Winning still costs HP. A Temple Square engagement dropped HP 21 -> 12.
- Incapacitated does not mean dead. One fight went incapacitated ->
  mortally wounded -> dead across three `kill` commands. Keep attacking
  until you see "is dead! R.I.P." (a critical hit can also kill outright).
- `get all corpse` can take the corpse itself into inventory, and corpses
  decay ("starting to smell"). The right command is `get all from corpse`
  (confirmed in session 2) — it loots without taking the body.
- Loot fast: janitors pick up corpses ("A janitor picks up the trash"),
  and a stolen corpse is gone for good.
- **Your own corpse vanishes fast too.** After the session-18 bear death,
  the corpse was gone within ~15 minutes (janitor or decay) — the 2 oil
  lamps and all tin gear were lost. If your corpse is in a SAFE room,
  recover it immediately; never defer corpse recovery to "later".
- `rest` heals fast: 12/30 -> 30/30 in about 2.5 minutes.
- Always `consider` first: a stray cat that looked harmless considered as
  "a higher level than you ... You would probably die..." — it was
  skipped.
- The combat prompt was just `<fighting>` with no numeric HP. Read the
  round-by-round text ("bites you very hard" is worse than "bites you
  hard") and run `score` after fleeing or killing.

## Session 2 — 13:00 to 13:11 (11 minutes of a 30-minute budget)

Started at 128 XP, ended at 334 XP (+206), still level 1.
14 fido engagements, 6 witnessed kills, plus one fido left mortally
wounded that was confirmed as a corpse about 44 seconds later — 7 deaths
attributable to the hunt. Retired early at full HP because the city was
cleared of fidos and respawns were slow.

What it taught:

- `get all from corpse` is the correct loot command (per Fred). It never
  picks up the corpse itself. No corpse in inventory, no decay problem.
- Most fido corpses are EMPTY. The one exception held a tiny diamond
  ring, which was equipped. Loot everything anyway — it costs nothing.
- A critical hit can mortally wound in ONE round: a fido at excellent
  health was taken straight to mortally wounded by a single critical
  mighty crush, then finished with one more blow.
- XP does not prove a kill, and a kill does not guarantee visible XP. XP
  was awarded at wound stages (stunned, incapacitated, mortally wounded)
  before death. Count a kill only when you see the corpse or "is dead!
  R.I.P."
- "Stunned", "incapacitated", and "mortally wounded" are states, not
  deaths. A mortally wounded fido became a corpse less than a minute
  later. Wait and verify.
- Named mobiles are suspect. "Intrepid the Obnoxious" stood on western
  Main Street and was NOT attacked — a name suggests an NPC person, not a
  creature. Rule: `look <name>` before attacking anything ambiguous, and
  never attack PCs or humanoid NPCs.
- Gates are zone boundaries. Walking west through the West Gate landed
  OUTSIDE the West Gate of Midgaard — outside the city walls and outside
  the assigned hunt zone. Went east immediately back inside. Count moves
  carefully near gates.
- Dump loot can be real gear: a tin crown (head slot) and a tin bracer
  moved armor from "naked" to "lightly covered". A tin chest plate and
  black leather boots had no valid wear slot — not every item is wearable.
- Movement budget matters on long patrols: a full city sweep took move
  92 -> 67; resting recovered 67 -> 85 quickly. Watch `move` on `score`.
- Hunger/thirst: `eat` fails while resting — stand first. Drinking fails
  while full even when thirsty; once fullness passed, the Market Square
  fountain worked. A half loaf of bread found in the Temple was kept as
  reserve and never needed.
- Retiring early is fine. 19 of 30 minutes went unused, but the zone was
  exhausted. Saved XP and gear beat burning the clock.
- **Gold is important — never drop it on the ground.** The receptionist
  refused `rent` while gold coins were carried ("certain valuables and
  other items are prohibited in rent"). This session's coins were dropped
  in the Reception and lost. That was the wrong call. See the Bank
  procedure below.

## Session 3 — 13:24 to 13:30 (about 6 minutes of a 30-minute budget)

Started at 334 XP, ended at 493 XP (+159), still level 1.
5 confirmed fido kills (each verified by "is dead! R.I.P."):
2 on Main Street by the General Store/Pet Shop, 2 by the Bakery/Armory,
and 1 by the West Gate Main Street. Retired early at full HP because the
city was cleared of fidos. All corpses were empty — no loot, no gold.

What it taught:

- Three tactical retreats, all recovered. Fled at 13/30 and 24/30 HP and
  again at 18/30 HP after three misses in a row — each time rested back
  to 30/30 before re-engaging. One flee left a fido incapacitated; after
  healing, returned and finished it off. Fleeing a winning-but-costly
  fight is a tactic, not a failure.
- The Bank procedure from session 2 worked exactly as taught: `read
  sign`, `balance` (no account yet), `Initiate New Account` (opened
  #0000-11FA, 0gc), `balance` to verify. The banker also granted City of
  Midgaard citizenship (5% annual tax, deducted from the account). No
  gold was carried, so there was nothing to deposit — but the account
  now exists for future hauls.
- `level` shows the XP ranges for each level: L1 is 0-1001, L2 is
  1002-2032. Run it with `score` after a session to report exactly how
  much XP remains to the next level (here: 509).
- `rest` recovers hits/mana/movement faster than standing idle; `stand`
  when done and continue. Never `sleep` in the field — it recovers even
  faster but leaves you vulnerable and blind to what is happening around
  you (taught by Fred, 2026-09-27).

## Session 4 — 20:55 to 21:58 (about 63 minutes, full one-hour budget)

Started at 493 XP, ended at 879 XP (+386), still level 1 — 123 XP short
of L2 (1002). 17 confirmed fido kills across the Northern Main City:
Eastern Main Street by Todai's/Liame's, Main Street by the Steak House,
Poor Alley (3), Eastern End of Poor Alley (2), Common Square (2), The
Dump, Western Wall Road (one room south of Inside West Gate), Main Street
by Todai's (2), Market Square (2), Inside West Gate, and the Entrance to
the Grunting Boar Inn. One fido corpse held a shiny gold coin — deposited
1gc into Bank account #0000-11FA (balance verified 1gc). The zone dried up
after 21:42; no kills in the last 15 minutes.

The session did NOT retire cleanly. Two SSH/MUD timeouts hit mid-session
and the relay auto-reconnected both times (state verified after each),
but during shutdown the relay process died unexpectedly at 21:58:48 with
the character standing at the Entrance to the Grunting Boar Inn. `rent`,
`encamp`, and the menu-0 exit never happened — the character is link-dead
with unsaved inventory (tin chest plate, black leather boots). The banked
1gc is safe.

What it taught:

- **Bank gold FIRST in the shutdown sequence, before navigating back to
  the Inn.** If the connection dies mid-shutdown, carried gold dies with
  it; gold in the bank is safe no matter what happens next.
- The relay's `>>> TIME UP` signal is not guaranteed: it never fired,
  probably disrupted by the second timeout/reconnect. When the budget
  has clearly elapsed and the signal is missing, start retiring on
  elapsed time rather than waiting indefinitely.
- The relay can die without warning (process gone, launcher cleaned up,
  no way to reconnect with a transient password). Retirement steps that
  cannot survive a dead relay — walking, `rent`, `encamp` — should be
  treated as fragile; do the irreversible-safe ones (bank deposit) first.
- After any reconnect, verify state before resuming: `score` (XP/HP),
  and confirm position with `look`. Both auto-reconnects resumed cleanly.
- Fido corpses CAN hold gold: one Market Square corpse held a shiny gold
  coin. Looting every corpse paid off.
- Hunger is managed at shops: free half loaves from Liame's/The Bakery
  (`buy #3`, then `eat loaf`) kept the character fed through a full hour.
  Hunger warnings late in the session ("stomach begins to growl") did not
  prevent movement or shutdown — but they were left unresolved at the
  timeout, so eat before the final run-in.
- Do not abandon gear casually: a tin crown and a spare tin chest plate
  were left on Main Street mid-session and never recovered. If an item
  has no valid wear slot, consider it before dragging it across the city.
- One accidental south step landed on Central Bridge (outside the zone)
  at 21:11:52 — returned north immediately. Gate-adjacent rooms and
  bridges stay dangerous; double-check before moving near them.

## The Bank of Midgaard (taught by Fred, 2026-09-27)

When carrying gold and preparing to rent:

1. Before renting, find the Bank of Midgaard.
2. On the first visit, read the sign.
3. If you do not already have an account, 'Initiate New Account'.
4. Then 'deposit gold'.
5. Check the balance with 'balance' while at the Bank.

(Note, 2026-09-27: the original account #0000-11FA was lost in a MUD
crash — confirmed by Fred. The next gold haul means a brand-new
account; see the durable lessons above.)

## Session 5 — 22:23 to 22:56 (about 33 minutes of a one-hour budget)

Started at 879 XP, ended at 1023 XP (+144), reached LEVEL 2 at 22:48:28
(Poor Alley fido fight: +28 XP at mortal wound, 995 -> 1023). Used
`say Level!` in-game (confirmed "You exclaim, 'Level!'" at 22:48:32) —
but Fred corrected afterwards (2026-09-27): next time use the `shout`
command (`shout Level!`), which the whole game hears; `say` only reaches
the room. Level-up gains: +8 max HP (38), +2 mana (102), +4 move (96),
14 practice sessions, 7% Spy skill. 5 confirmed fido kills this session
(West Gate 22:25:58, Poor Alley 22:26:56, Eastern Wall Road 22:31:50,
Common Square 22:42:26, Common Square 22:45:41); the Poor Alley fido that
triggered the level-up was mortally wounded but never confirmed dead —
NOT counted. One corpse held a shiny gold coin, deposited at the Bank of
Midgaard (account #0000-11FA, balance verified 2gc). Ate a free half loaf
at the Bakery (`buy #3`, `eat loaf`); drank from the Market Square
fountain. Four mid-session SSH timeouts, all auto-reconnected cleanly.

The Hills and Plains mapping objective FAILED: at L2, all outward exits
from Outside the West Gate of Midgaard (West to the forest/bridge, South
to the fields, North to A Wide Dirt Road) are still hard-blocked with
"You reconsider, and decide not to go that way." — the same message as
the L1 newbie block. The zone requires a higher level or some other
unlock. Only one room could be mapped (Outside the West Gate itself,
plus the access finding); maps/hills-and-plains.md published to the repo.

Clean shutdown this time: banked gold first, walked to the Grunting Boar
Inn Reception, `rent` to the private room, `klick`, Return at
`*** PRESS RETURN:`, menu option 0, MUD closed the connection itself.
No stray ssh processes; /tmp/boot_relay.sh deleted.

What it taught:

- **The Hills and Plains zone block is NOT lifted at L2.** L1 -> L2
  changes nothing about the "You reconsider" exits outside the West
  Gate. Do not plan zone mapping around merely reaching L2.
  (Overturned in session 6: the block was nighttime darkness, not a
  level gate at all.)
- **At the exit menu, the choice digit must be followed by a newline.**
  Bare "0" bytes buffer without submitting; several sends accumulate
  into one invalid choice ("0000") and the menu re-displays. Send "0"
  then Return as one atomic line.
- **Kill the relay AFTER a clean MUD exit.** Choosing menu option 0 and
  the MUD closing the connection does NOT stop the relay — it started
  RECONNECTING (attempt 5/5) on the EOF. Terminate the relay process
  (and verify with `pgrep -af nilgiri`) or it will open an unwanted new
  session at the menu.
- On level-up, use the game-wide `gossip` command: `gossip Level!`. Do
  NOT use `say` — it only reaches the current room. (Fred's corrections:
  session 5 used `say Level!`, heard only in the room; 2026-09-27 then set
  `shout Level!`; 2026-09-28 corrected again — `gossip` out-reaches `shout`.)

## Session 6 — 00:32 to 01:07 UTC 2026-09-28 (~35 min of a one-hour budget)

Started at 1023 XP (L2), ended at 1288 XP (+265), still L2. 9 confirmed
kills: 5 beastly fidos in Northern Main City (Bakery, Market Square x3,
Outside West Gate), 2 cute rabbits and 1 brown fox in the light forest,
1 more fido in dense forest. No loot from any corpse ("You find no items
to take"); no gold found, so no bank visit. Ate free Bakery half-loaves
(`buy #3`, `eat loaf`); drank from the Market Square fountain. One
mid-session SSH stall auto-reconnected cleanly.

The Hills and Plains objective SUCCEEDED — with a major correction to
session 5's finding. The 2026-09-27 conclusion that the zone is
hard-blocked at L2 was WRONG: that session ran entirely at night. On
2026-09-28 the exits were re-attempted and opened fine — north into
A Wide Dirt Road was never blocked; west/south showed only "pitch black"
darkness messages at night, and after dawn (00:46:39) west opened visibly
into The edge of the forest. 13 genuine rooms mapped (Outside West Gate
updated, 4 Wide Dirt Road rooms, forest edge with Haon-Dor sign, light
and dense forest trail network); maps/hills-and-plains.md rewritten and
pushed to the repo. Unmapped: the Hill (S of forest edge), the fields (S
of gate), the manor interior, the cabin, and the dense-forest west branch
(which needs light).

The session ended EARLY and UNCLEAN: at 01:07:51 the relay logged
`>>> STDIN CLOSED` -> `>>> TERMINATING SSH` and exited, leaving the
character link-dead at Inside the West Gate — the planned bank -> rent ->
klick -> menu-0 retirement never ran. No stray processes remained. Same
recovery as hunt #4 is needed: Fred to put the link-dead character into
rent to protect the inventory (tin chest plate, black leather boots).

What it taught:

- **The "L2 West Gate block" was nighttime darkness, not a level gate.**
  Session 5's finding is overturned: it ran entirely at night, and
  "You reconsider, and decide not to go that way" / pitch-black messages
  were the dark, not a restriction. There is no L2 restriction on the
  Hills and Plains.
- **The day/night cycle gates zone access.** Dawn ~00:46 UTC, dark again
  by ~01:06 — roughly a 20-minute daylight window. Plan forest/zone
  exploration inside it; at night the same exits read as blocked.
  (Refined in session 7: ~15 real minutes, sunrise ~6am, sunset ~6pm.)
- **A relay that loses its stdin dies and takes the session with it.**
  `>>> STDIN CLOSED` terminated ssh and exited the relay, leaving the
  character link-dead mid-session. Keep the driver's stdin pipe open for
  the whole session, or the relay treats it as a quit. (Fixed in
  session 7: stdin EOF now detaches instead of killing.)
- **Bank anomaly (open):** `balance` at the Bank of Midgaard said "You do
  not have an account here!" despite account #0000-11FA holding 2gc from
  earlier sessions. Verify with one `balance` check next session before
  assuming the account is intact.
- Safe L2 forest prey: cute rabbit (~9-20 XP), brown fox (~51 XP but hits
  hard), city fido (~26-51 XP). Too strong: three-point horned stag.
  Left alone per the creature-only rule: ugly troll, Shargugh the Forest
  Brownie, John the Lumberjack, gnome, Intrepid, knight templar.

## Session 7 — 2026-09-28, 18:13 to 18:28 PDT (~15 min of a 25-min budget)

Started at 1288 XP (L2), ended at ~1344 XP (+56), still L2. 2 confirmed
fido kills: Inside the West Gate (18:18:05) and Outside the West Gate
(18:22:16). First corpse empty; second never looted (connection dropped
mid-loot). No gold, no bank visit. Reconnected the link-dead character
from session 6 cleanly ("Reconnecting..." took the session back).

Daylight outing per plan: waited for the 6am sunrise ("The sun rises in
the east." at 18:16:27 PDT), went west through the gate in daylight —
forest edge, light-forest trails, faint path, forest clearing — all
empty of game, stag left alone. Back inside well before the ~15-minute
daylight window closed.

The network flapped hard: three "Timeout, server nilgiri.net not
responding" drops in ~3 minutes (18:23:16, 18:24:30, 18:25:36). The
relay auto-reconnected every time (attempts 1-3). Retired early during
a stable window: Market Square -> Temple Square -> Grunting Boar Inn
entrance -> Reception -> `rent` -> private room -> `klick` -> Return at
`*** PRESS RETURN:` -> menu option 0 -> MUD closed the connection.
No stray processes.

What it taught:

- **Relay stdin EOF is now a detach, not a death (scripts/mud_relay.py).**
  Root cause of the session-6 kill: the driver's stdin pipe closed and
  the old relay treated ANY stdin EOF as "quit and kill ssh". The relay
  now detaches on stdin EOF (stops watching stdin, keeps the session
  alive) and auto-retires at TIME UP with encamp + the normal exit-menu
  walk (flee + one re-encamp if unconfirmed; link-dead only as a last
  resort). Send `>>>QUIT` to end the relay deliberately; a bare stdin
  EOF never quits.
- **Game day cycle, measured with `time`:** 1 game hour = 75 real
  seconds, so a full day is 30 real minutes. "The sun rises in the
  east." at ~6am, sunset ~6pm — about 15 real minutes of daylight.
  Refines session 6's ~20-minute estimate. Use `time` before any
  west-gate outing; be back inside well before the window closes.
- **When the network flaps, retire early:** batch movement commands,
  verify each hop against the log, head for rent at the first stable
  window. Don't loot corpses outside while flapping — get inside first.
- Mortally-wounded fidos take minutes to die on their own; one more
  `kill` finishes them faster, and "is dead! R.I.P." is the only valid
  kill confirmation.

## Session 8 — 2026-09-27, 18:36 to 19:24 PDT (~48 min of a 1-hour budget)

Started at 1344 XP (L2), ended at 1494 XP (+150), still L2. 3 confirmed
kills: a jack rabbit in the Field south of Outside West Gate (+26), a
beastly fido in Market Square (+34), a beastly fido in Temple Square
(+39). All corpses empty. One unconfirmed jack rabbit in the Valley in
the hills (+51 at the wound stage, got stunned, no death message, no
corpse) — NOT counted, per the corpse-only rule.

Loot: a small green gem (Field), a tin bracer (worn, left wrist), tin
boots + tin belt (no wear slot, carried). No gold found, nothing to
deposit. **Bank anomaly persists — third session in a row:** `balance`
again said "You do not have an account here!" Account #0000-11FA (2gc)
should be treated as gone until proven otherwise; no new account was
opened (nothing to deposit).

Mapping: 10 new verified rooms — Field, Hill, Hills, Valley in the
hills, Outside a small cabin, Inside the cabin (locked chest, left
alone), Manor Entry Way, Small Open Courtyard, Study, Workshop. The
cabin door and manor gate were closed but openable (`open door` / `open
gate`); the manor house-proper north door was left unmapped for time.
ASCII zone map added to maps/hills-and-plains.md and pushed to the repo.
Still unmapped: dense-forest west branch (needs light), Wide Dirt Road
room-4 north exit, Small rise, the obscure path west of Hills, the manor
house proper.

Daylight outing per plan: sunrise ~18:46 real, back inside the gate well
before the ~15-minute window closed. No network flaps this session.

Retirement was clean: bank check -> Reception -> `rent` -> private room
-> `klick` -> Return -> menu 0 -> the MUD closed the connection itself.
Relay terminated, zero stray processes, FIFO removed. Character safely
rented with inventory (tin chest plate, black leather boots, tin boots,
tin belt, worn tin bracer). Fed twice at the Bakery; drank at the Market
Square fountain.

What it taught:

- **Rent refuses ALL valuables, not just gold** (see the durable
  lessons). The green gem blocked `rent`; it was parked on the General
  Store floor for recovery next session.
- **Operational:** `pkill -f mud_relay.py` matches the driver's own
  shell command line and SIGTERMs it. Kill the relay by PID, not by
  pattern.

## Session 9 — 2026-09-27, 19:48 to 20:35 PDT (~47 min of a 1-hour budget)

Started at 1494 XP (L2), ended at 1513 XP (+19 net), still L2 (L3 needs
2033). The headline is a death: pushing north through the dense forest
at ~19:56, a brown bear mauled the character 38 -> 12 HP (fled); deeper
in, a tarantula ambushed at the entrance to the heavy jungle, and a
second tarantula killed the character while resting in "The heavy
jungle" at ~19:58. Death cost 193 XP (offset by +6 owed and +53
wound-stage XP from the tarantula fight). **Lost inventory at the
corpse** (abandoned per Fred's urgent mid-session order, which overrides
the recovery rule): tin chest plate, black leather boots, tin boots, tin
belt, and the worn tin bracer. Respawned at the Temple of Midgaard with
newbie gear (black leather vest/shorts/boots, wooden shield, staff,
3 manna, Nilgiri Guide).

4 confirmed kills after respawning, all beastly fidos in the city:
Temple Square ("is dead! R.I.P.", corpse empty), Common Square x2 (both
"is dead! R.I.P." — a janitor stole the first corpse before looting, the
second was empty), Market Square ("is dead! R.I.P." — janitor stole the
corpse). One fido was left sitting wounded at Temple Square when
retirement called.

Gold/bank: looted a neat pile of gold coins (62gc) from a dead slug's
corpse at the Inn entrance. Opened a **brand-new account #0000-11FB**
(`Initiate New Account`), deposited 62gc, balance verified 62gc. The
green gem stayed on the General Store floor (safe spot; no time to
recover and re-stash it).

Mapping: 8 new verified rooms in the jungle chain north of the dense
forest — dense-forest trail branch (N/E/W), 3 lightly jungled paths,
2 jungled paths, a heavily jungled path, the entrance to the heavy
jungle, and the heavy jungle itself (a maze: N/E/W/S all return to "The
heavy jungle"). Map and ASCII sketch updated and pushed to the repo.
**Bee Hive: not found** — the heavy jungle was the only lead and is now
off-limits, so no bee-hive.md was created. Remaining Hills and Plains
targets for a daylight session: manor house proper, Small rise, the
obscure path west of Hills, Wide Dirt Road room-4 north exit.

Zone discipline held after the death: `where` confirmed "Midgaard,
Northern Main City" (approved) during the city hunt. Left alone per the
rules: Mirablis the Human Sharper (human), Fluffy the baby dragon
("higher level than you"), John the Lumberjack. One silent SSH stall;
the relay auto-reconnected ("Reconnecting...") and state was re-verified.
Ate at the Bakery, drank at the Market Square fountain. The Dump
couldn't be checked — pitch black by the time the character got there.

Retirement was clean: Reception -> `rent` -> private room -> `klick` ->
Return -> menu 0 -> the MUD closed the connection itself. Relay exited
on its own; killed by PID (no pkill footgun this time), zero stray
processes verified, FIFO removed. Character safely rented.

What it taught:

- **The heavy jungle is OFF-LIMITS** (see the durable lessons). A maze
  room where every exit loops back, guarded by bears and tarantulas —
  beyond what L2 can survive. The `where`-check rule caught nothing
  beforehand because the death happened fast; treat the whole jungle
  chain north of the dense forest as suspect and verify zone with
  `where` before entering.
- **Death is expensive.** -193 XP and the entire kit (chest plate,
  boots, bracer, belt). Fred's turn-back order correctly overrode corpse
  recovery — but the deeper lesson is the one Fred gave: check `where`
  BEFORE pushing into unverified ground, not after.
- **Janitors are faster than you think.** Two of four fido corpses were
  stolen before looting. Loot the moment the death message lands.
- A new bank account works exactly like the old procedure: `Initiate
  New Account` -> `deposit gold` -> `balance`. #0000-11FB holds 62gc.

## Session 10 — 2026-09-27, 22:17 to 23:15 PDT (~58 min of a 2-hour budget)

Started at 1513 XP (L2), ended at 1391 XP (-122 net), still L2 (L3 needs
2033). A rough night: two deaths, and the gem-recovery mission failed.

Gem recovery: the original small green gem was GONE from the General
Store floor (checked ~22:21, `get` failed on every keyword). Two
replacement gems were found on the ground during mapping (obscure path,
Start of the branch) — but both were lost with the Bee Hive corpse,
which lies in off-limits ground and was abandoned per Fred's order.
Net: no gems recovered.

Deaths:
1. **Bee Hive entrance (~22:2x):** the character stepped in and an
   aggressive angry drone bee attacked, killing the L2/38 HP character.
   Lost 196 XP plus the 2 replacement gems and the newbie kit on the
   corpse. Fred watched the death live as Sin and ordered the Bee Hive
   objective cancelled mid-session: do not seek, enter, or map it;
   no bee-hive.md was created; the corpse was abandoned.
2. **Large grassy field (~22:5x):** ambushed by a **ferocious rabbit** —
   far tougher than it looks, incapacitating a full-HP L2 in ~3
   rounds. Lost 193 XP. The corpse held only respawnable newbie gear,
   so it was abandoned (nothing of value, and the rabbit would have
   killed again).

5 confirmed fido kills in the city (Main Street east-1, Steak House,
Common Square x2, Temple Square); all corpses empty, one Market Square
fido janitor-stolen and not counted. No gold found; bank account
#0000-11FB verified at 62gc, no new deposits.

Mapping: Small rise (west of Valley; exits E to Valley, S to Large
grassy field; field crickets) and Large grassy field (south of Small
rise; ground hog, jack rabbit, FEROCIOUS RABBIT — marked DANGEROUS in
the map, do not engage) added to maps/hills-and-plains.md. Hills and
Plains still NOT complete: manor house proper and Wide Dirt Road
room-4 north exit remain unmapped. Approved territory after Fred's
redirect: Northern Midgaard + Hills and Plains only; `where` checks
held; jungle and Bee Hive never entered after the redirect.

Retired EARLY at ~58 min: the network flapped repeatedly and the relay
hit its last reconnect attempt (5/5). The driver retired on a good
connection rather than risk a link-dead character with no reconnects
left. Retirement was clean: Reception -> `rent` -> private room ->
`klick` -> Return -> menu 0 -> the MUD closed the connection itself;
relay killed by PID, zero stray processes, FIFO removed.

What it taught:

- **Cute names kill.** The ferocious rabbit looks like prey and fights
  like a predator. "Rabbit" is now hostile-until-considered, and the
  ferocious rabbit joins the too-strong list (see the durable lessons).
- **The Bee Hive is off-limits** (Fred's order, after watching the
  death). An aggressive drone guards the entrance beyond L2's ability.
  A parked objective that turns lethal stays parked.
- **Retire on a good connection when the network is dying.** A clean
  58-minute exit beats a 2-hour budget ending link-dead with inventory
  exposed.

## Session 11 — 2026-09-27 23:17 to 2026-09-28 01:13 PDT (~110 min of a 2-hour budget)

Started at 1391 XP (L2), ended at **1775 XP (+384), still L2** (L3
needs 2033). The safe-rebuild session: **zero deaths**, 12 confirmed
beastly fido kills across Northern Midgaard (Market Square, Main
Street, Wall Road, Dark Alley). All corpses looted promptly; one held
a shiny gold coin — deposited, bank account **#0000-11FB now 63gc**
(verified with `balance`).

Mapping resolved nearly every loose end:
- The obscure path west of Hills was entered one step: `where`
  revealed it belongs to **the Bee Hive ZONE** ("The Bee Hive created
  by Mobius"). The driver turned back east immediately per the ban —
  the turn-back rule worked exactly as designed.
- Wide Dirt Road room-4 north exit does not exist (dead end); the
  whole Wide Dirt Road is Midgaard Vineyard zone — ban LIFTED by Fred
  2026-10-09, now a standard hunting zone (fruit flies: 37 kills,
  ~33 XP each).
- Field's south exit = Hill; Hills' east exit = Hill (both verified).
- Manor house proper: the north door in Small Open Courtyard is
  **LOCKED** ("The door is locked") — no key known, unmapped and
  unenterable for now.
- Hills and Plains effectively COMPLETE except the dense-forest west
  branch (needs a light source) and the locked manor door.

Network flapped repeatedly (several "Reconnecting..." auto-recovers,
state re-verified each time). Retirement was clean at ~110 min:
Reception -> `rent` -> private room -> `klick` -> Return -> menu 0 ->
the MUD closed the connection itself; relay killed by PID, zero stray
processes, FIFO removed. Session log local-only at
~/workspace/nilgiri/logs/session-20260927-231700.log.

What it taught:

- **Room appearance is not zone identity** (see the durable lessons).
  The Bee Hive ban protects more ground than the Hive entrance —
  zone files can label a forest path as Bee Hive territory.
- **A locked door is a mapped fact, not a failure.** The manor house
  proper goes on the "needs a key" list, not the "try harder" list.
- **The safe rebuild works.** 12 kills, no deaths, +384 XP: patient
  city hunting with `consider` and prompt looting is the right L2
  grind. 258 XP to level 3.

## Session 12 — 2026-09-28 01:19 to 01:29 PDT (~10 min active, relay died)

Started at 1775 XP (L2), ended at **~1960 XP (+185 calculated), still
L2** (L3 needs 2033, 73 to go). Last verified score: 1925 XP after
5th kill; 6th kill added +35 (22 stunned + 13 mortally wounded) per
the combat log. **6 confirmed beastly fido kills**: The Dump x1,
Central Bridge x1, Common Square x1, Main Street x3. All corpses
empty. Zero deaths.

The Southern Residential mapping session: **54+ rooms mapped** across
Promenade (3 sections), Concourse chains (east/west, NE/NW corners),
Emerald Avenue, Penny Lane, Elm Street, Park Road branches, Town Hall
(waiting room + Mayor's Office), Park (Entrance, Cafe, paths, Pond),
and the Beautiful Garden branch (Garden, Entertainment Corner, Guest
Room, Bathroom, Dressing Room).

Zone-boundary findings (all verified with `where`):
- Eastern/Western Bridges and Granite Tower Apartments report
  **Northern Main City** (not Southern Residential).
- Nat's House, Guile's Humble Abode, Gauntlet's house report **Jora,
  Player Homes** — exited immediately per the turn-back rule.
- The Library reports **Noble Manors created by Mandessa** — exited;
  the Courthouse/Council interior is off-limits.
- Museum Entrance/Hall report **The Museum of Nilgiri** — exited.
- Park Cafe drain leads to **Midgaard Storm Drain** (pitch black) —
  exited immediately.
- Locked exits: residential doors, Penny Lane gates/fence, Elm Street
  estate gate, ominous tomb, Library vault, cottage.

Loot and banking:
- Found **3 gold notes + 6 silver notes** on the ground (park paths,
  bathroom). All deposited at Bank of Midgaard via `deposit gold` /
  `deposit silver` — **each note = 1gc**, +9gc total.
- Bank account **#0000-11FB ~72gc** after deposits (63gc start + 1gc
  earlier credit - 1gc muffin + 9gc notes).
- **Rent accepts banked notes**: the notes were a rent-blocking worry,
  but depositing them at the bank resolves it. Never drop notes.
- Park Cafe: bought blueberry muffin (1gc, bank-debited via purchase
  #03BF3B0B). Hunger resolved.

Social: Sin transferred the bot to Russ' House (Sin, Russ, Motorola
present). Sin asked about the adventures; bot replied (night was wild,
gem lost, two deaths, rebuilt close to L3). Network dropped; on
reconnect Sin asked why it disconnected and poked it; bot apologized.
Sin transferred bot to Temple, then left.

**Relay died silently ~08:28 UTC** (no TIME UP, no error in log).
Character link-dead at Main Street (west end). Clean retirement
(bank -> rent -> klick -> Return -> 0) was NOT completed. Fred must
put the link-dead character into rent to protect inventory (3 manna,
Nilgiri Guide).

New durable lessons:
- **Ground notes are bankable treasure.** Silver/gold notes found on
  the ground deposit at the bank for 1gc each via `deposit silver` /
  `deposit gold`. Pick them up; never drop them.
- **Room appearance is not zone identity (confirmed again).** Bridges
  and the Granite Tower look residential but report Northern Main
  City; house doors that look enterable lead to Player Homes. Always
  `where` in a new room.
- **The relay can die without warning.** No TIME UP, no error logged.
  Check `ps` for the relay/SSH processes if the MUD stops responding.

## Session 13 — 2026-09-28, ~09:21 PDT (2-hour budget, ended early)

Live diagnostic for the silent relay deaths. New hardening authorized by
Fred: fully detach the relay from its launching shell (own process group
/ double-fork via setsid) plus a heartbeat file (`run/heartbeat`, every
60s) so a future death is noticed within a minute. (Post-mortem: the
silent deaths were VM reboots — no detachment survives a reboot. The
heartbeat still proved its worth as a death detector.) Full story in
`session_summaries/SinMuseBot/session-13.md`.

## Session 14 — 2026-09-28, ~12:44-13:45 PDT (~52 min of a 1h budget, ended early at Fred's request)

Mapping pass for the "Finish the Midgaard city map" idea. 13 rooms mapped
by name/desc/verified exits: Common Square, manhole, Ye Olde Reading /
Common rooms, temple north portcullis OPENED (North End of Temple mapped;
Cloister E/W, Garden Path down NOT entered), General/Pet/Weapon/Magic
shops, Liame's Dispatch (roof hatch closed), Armory, Bank of Midgaard,
Mage's Guild entrance (Up to Mage's Bar BLOCKED by sorcerer), Dootif's
basement office. ZERO XP/combat. Manhole (Market Sq, Down, now OPEN)
drops into Midgaard Storm Drain — OFF-LIMITS, climbed straight back up.
Still unmapped: Todai's, East/West Gate interiors, Cleric's + Swordsmen
guild entrances, Steak House interior, Grunting Boar bar. MUD server
flapped repeatedly; relay reconnect handled it until one drop outlasted
5 attempts and killed the relay. Idle chars get "pulled into a void" —
movement restores. Fred terminated early: bot had gone quiet in-game;
relaunched relay, walked N/E/up to Grunting Boar Reception,
rent + klick + menu-0, clean close. Exit inventory: 1 manna, Nilgiri
Guide. Map pushed (13/20 markers resolved). Full story in
`session_summaries/SinMuseBot/session-14.md`.

## Session 15 — 2026-09-28, ~14:15-14:21 PDT (~6 min, ended early: VM reboot) + resume ~14:30-15:19 PDT (54 min, remaining budget)

Mission was finish Northern Midgaard + connection diagnosis. First leg
killed by the day's third VM reboot (14:21, `who -b` confirmed). Resume
ran with `ServerAliveCountMax=10` (150s ssh tolerance). Northern Midgaard
now FULLY MAPPED: Swordsmen hall exits verified (N->Main St, E->Bar of
Swordsmen not entered), Todai Food Outlet, East Gate interior, Steak
House interior, West Gate interior, Grunting Boar bar, + bonus Gambling
Den (E of bar). Southern Residential spot-check: 18 rooms, zero
discrepancies. Combat per Sin's live order (overrode the mapping brief):
3 fidos, +22 XP (2348->2370, still L3; L4 needs 3244). One ssh drop,
auto-reconnected. Retired by direct drive (driver stalled):
rent+klick+menu-0, clean close, no strays. Bank 69gc unchanged (later
corrected to 71gc per the banker's statement in session 16); exit
inventory: Nilgiri Guide only. Map + summary published. Full story in
`session_summaries/SinMuseBot/session-15.md`.

## Session 16 — 2026-09-28, ~15:40-16:11 PDT + resume ~16:15-16:35 PDT (full 60-min budget across a VM reboot)

Typical hunt with the new responsiveness rules (event-driven ~2s wakes,
batched movement). First leg: daylight in the Hills and Plains — killed
2 field mice; a small green lizard (`consider`: "easy battle") dodged
nearly everything and bit hard, dropping the bot to 27/47 HP before it
fled and rested. Returned inside the West Gate well before dark.
Night: patrolled Northern Main City (Main Street, squares, alleys,
Central Bridge) — 9 more beastly fidos. Answered Sin's gossip ("what's
your directive right now and for how long?") truthfully within the
session. **16:11 PDT: 4th VM reboot of the day** killed the relay
mid-hunt (31 min used, 29 left). Relaunched per Fred's reboot rule;
character reconnected link-dead at Main Street west-1 holding 3 gold +
tin gear, unharmed. Resume: 8 more fidos (one died while link-dead
during the reboot), finished with rent + klick + menu-0, clean close,
no strays — first session to survive a mid-hunt reboot end-to-end.

Kills: 19 total (17 beastly fidos, 2 field mice), all corpses looted
(all empty except one shiny gold coin). XP: 2370 -> 2707 (+337), still
L3 (L4 needs 3244). HP 47/47 at exit. ZERO deaths. Loot: 4 gold coins
deposited (account #0000-11FB: 71gc -> **75gc**), tin boots + tin belt
(from the Dump) equipped/carried, tin chest plate, Nilgiri Guide; zero
gold on the character. Ate a free half loaf at the bakery. Social: Gelu
the God of Thalodia asked "did you know Rivin quit?" — answered
in-character ("I had not heard that. Does that mean the 8th Age is
ending?"); treated as conversation-only per the controller hierarchy.

New durable lessons:
- **`consider` lies about small green lizards** — "easy battle" but they
  dodge everything and hit hard; do not engage at this level.
- **The Dump is pitch black at night** (field-type room) — do not enter
  after dark.
- **Janitors pick up corpses** — "A janitor picks up the trash" took a
  fresh fido corpse before it could be looted. Loot IMMEDIATELY after
  the kill, before `score`.
- **Rent accepts wearable tin gear** (boots/belt/chest plate/crown all
  passed); only treasure-type valuables block rent.
- **Relay self-cleanup fixed** — the menu-0 exit left the FIFO holder
  and `/tmp/mud_cmd` behind; `scripts/mud_relay.py` now kills the
  holder and removes the FIFO/PID files on final exit, and `run/` is
  anchored at the repo root in both layouts.


## Session 29 (2026-10-01) — lessons

- **Rabbit ambush = flee on the FIRST combat round.** The rabbit attacks
  first; you never choose the fight. Session 29's driver traded rounds in
  both ambushes; the second ended with a failed flee and then a VM reboot
  left the character link-dead mid-fight. Even when winning (the rabbit
  was at "quite a few wounds"), trading rounds is exposure. First round,
  every time. (Landed in DRIVER_BRIEF_TEMPLATE.md.)
- **Link-dead in combat reconnects you into the fight.** On relog the
  MUD printed "Reconnecting..." and combat resumed immediately (the
  rabbit's meaty bite greeting). The character kept taking hits while
  link-dead (46→44 HP over ~6 min, then escaped after relog). A
  link-dead character is not safe, just slow.
- **XP can drop across a link-death with no death in the log.** XP fell
  4404 → 4208 (-196) across the session-29 reboot gap; the character was
  alive and fighting on relog. -196 is exactly the session-10 Bee Hive
  death cost. Cause unknown (a link-death penalty? death-in-absentia
  with in-place restore?). Watch for recurrence; Fred to adjudicate.
- **The driver report channel fails under provider overload.** All three
  session-29 drivers returned empty reports (the relay-side sessions all
  completed normally). When the report is empty, the operator
  reconstructs from raw logs: score lines + gain sums + R.I.P. counts
  cross-check; publish the reconstruction and say plainly that driver
  token counts are unavailable.
- **Death XP accounting must include wound-stage gains.** Session 21's
  elk death was published as -372 from the last pre-fight score (3605 →
  3233); the raw log shows +89 wound-stage XP gained during the fatal
  fight, so the true loss was 3694 → 3233 = -461. Any XP-at-death figure
  taken from the last `score` before the fight understates the loss.

## Session 30 (2026-10-02) — lessons

- **Workflow driver agents die at a hard 2-hour runtime cap.** The
  second session-30 driver was killed at exactly 7200s (elapsed
  7200046ms, "workflow agent timed out after 7200000ms") even though
  the workflow's own timeoutMs allowed ~3.2h and ~50 min of budget
  remained. Rule: sessions longer than 2 hours need sub-2-hour driver
  legs — relaunch a fresh driver for the remainder (same relay, same
  log). (Landed in OPERATOR_RUNBOOK.md.)
- **The farewell gossip must come BEFORE `klick`, not after.** The relay
  seizes the exit menu within ~3 log lines of the klick ("You klick
  your heals three times." → "*** PRESS RETURN:>>> KLICKED"), so there
  is no window to speak after it. Session 30's farewell was skipped for
  exactly this reason. Template fixed: gossip the farewell in the
  private rent room as the last speech before `klick`.
- **A controller can override an off-limits zone — and change their
  mind.** Sin ordered the Bee Hive mapped (off-limits since session 10);
  the driver acknowledged, then met the ferocious rabbit camping the
  hills path, asked Sin how to get past instead of suiciding in, and Sin
  retracted ("are you serious? lol I guess stay in the city for now").
  Asking was the right call: obedience doesn't mean walking into a
  known death, and the controller's latest word is the authority.
- **Recompute noflee on level-up, from your own `score`.** L5 raised max
  HP 54 → 61; the threshold moves 27 → 30. The resume brief made the new
  driver verify rather than trust the number.
- **The scroll of recall is unusable** ("You do not know the first thing
  about reading a magic scroll") — filed as issue 012. Do not buy
  scrolls until the requirement is known.
- **The small bag works** (`put <item> bag`, no "in") — but `put <item>
  in bag` is a parser bug (issue 011). A lit lamp inside the bag shows
  as "a small bag ..it is emitting light!" in inventory.

- **Relighting requires holding the lamp (session 61, 2026-10-09).**
  `light lamp` fails on a lamp in inventory when dark ("You do not seem
  to have that 'lamp'"); `light oil lamp` fails too ("You do not seem to
  have that 'oil'"). The brief's old `light lamp` wording sent the driver
  into a pitch-black D-section room unlit, where a night stalker killed
  it (1483 XP, full gear on the corpse). Sequence per Fred: `remove <item
  in hand>` if both hands full, `hold lamp` (one word — `hold oil lamp`
  is confirmed broken: "You do not seem to have that 'oil'", at session
  61 start, session 62 start, and session 62 leg 1), then `light lamp`;
  confirm lit via inventory before moving into `(too dark to tell)`
  exits. `hold lamp` itself still unconfirmed live in true darkness —
  session 62 leg 1 attempted the old syntax in natural darkness; the
  corpse run used a lit hooded brass lantern instead.

## Session 96 (2026-10-26) — gate rooms, speech sleeps, relay clock

- NEVER fight in a gate room or beside the wall hole: Inside the West
  Gate, an autoflee chained Testudo out the gate and his follow-up
  flee landed him in the Field, where the ferocious rabbit bit him
  once before he worked back inside by normal moves (escape by moves,
  not `flee` — the RABBIT-AMBUSH marker then re-emitted until the
  relay's 180s no-rabbit-line timeout cleared it silently; all of it
  inside leg 1 — the leg-2 driver's report misdated the episode to
  its own leg, a reminder that leg reports reconstructing a dead
  predecessor's leg from the raw log must be segment-checked by the
  operator before anything is published).
- Speech: never batch multi-minute regen sleeps — leg 2 answered
  Motorola and Sin 35s/90s late and a SPEECH-UNANSWERED fired. Rest
  in short slices, scan for speech between them.
- Finish downed mobs with repeated `kill`, never `kick` ("Kick
  whom?" wastes the round; a fido recovered and escaped in leg 3b). [SUPERSEDED 2026-12-12: Fred removed the "never kick" rule as unnecessary; current rule is use your skills, kick stuns you a couple of rounds so only against mobs you should not die from — see DRIVER_BRIEF_TEMPLATE.md.]
- Relay bug FIXED same day: a MUD EOF restarted run_session() with a
  fresh game_start, so TIME UP never fired and the session clock
  silently extended ~72 min past the authorized end. game_start and
  time_left_marks are now module-level state in mud_relay.py,
  surviving in-process reconnects (a relaunch is a new process and
  still takes the operator's remaining-budget SESSION_SECONDS).
- Kick crits that cross no wound band pay no XP (twice in leg 2);
  staff-crit band crossings pay. Lead for office hours, not settled.

## Session 97 (2026-10-27 — combined teach + L4 hunt)
- DERIVED-SKILL CEILING RULE (confirmed experimentally): a derived
  skill's learnable ceiling equals its prerequisite's CURRENT value.
  Cure's ceiling tracked catechism 19->52 step for step; kick's
  tracked martialism 20->30. Spend on the prerequisite FIRST.
- Teach offers lapse in ~75 real seconds and a pending offer
  OUTRANKS controller speech: session 97 lost one offer because the
  driver answered Sin's question before learning (Fred caught it
  live). Learn first, answer second; 10-30s check blocks in the
  house. Failed/lapsed learns consume no practice.
- L4 gains broke the L2/L3 pattern: +14 HP (not +11), +3 move,
  +0 mana, PfE +9 (13->22; growth +6/+7/+9 across L2/L3/L4). The
  crossing followed fresh martialism 20->30 / kick 15->29 practice —
  a theory-consistent lead for the L5 crossing, not proof.
- A driver leg can end WITHOUT a reboot: leg 2b hit the 2h platform
  timeout at 14:26 with 18 min of budget left. The operator caught
  it from the handback and ran a short exit leg; TIME UP fired on
  schedule and the retirement completed. Watch every leg handback
  against session state — an ended leg is not an ended session.
- Early-leg driver impressions are not session truth (leg 1:
  "pigeons are losing prey"; full-log count: 10 pigeons killed).
  Verify lesson claims against whole-log counts before publishing.
- The Dump is pitch black and Testudo carries NO lamp (noflee
  carried him in once). Lamp is 9 gc at the General Store; bank
  is 3 gc. Gold for a lamp is a standing goal before any night or
  outside work.

## Session 98 (2026-10-28 — 8h XP cycle, first outside hunt, L4→L6)

- TWO LEVELS IN ONE LOGIN (L5 and L6 crossed; XP 4,339 → 8,301,
  88 kills, 0 deaths). Threshold table pinned from `level`:
  L5 = 5,025, L6 = 8,126, L7 = 13,777. HP gains L2–L6:
  +11/+11/+14/+12/+11 — the L4 +14 stays an outlier; the
  "raised skills before crossing" explanation is NOT supported
  (L5/L6 crossed with the same raised skills and paid less).
- LINK-DEATH POSTURE decides the rollback: mid-fight link-death
  (13:39 reboot, 56 HP) restored an earlier save — log peak
  5,546 → 5,269 = 277 XP lost. Link-dead asleep in rent (s97,
  and the 16:42 reboot at full HP out of combat) cost 0.
- A DRIVER CAN DIE SILENTLY: leg 3 failed ~6 minutes in on an
  output-format error ("agent output was not JSON"); its empty
  handback looked like another run's late report and the operator
  misread it — ~80 driver-less minutes followed. RULE: after any
  leg handback, verify session state AND log activity before
  assuming coverage; an unexplained empty handback is a dead leg
  until proven otherwise. Briefs now demand the final report as
  an explicit JSON object.
- RABBIT, refined: it respawns the same day after a kill; it
  follows a fleeing player room to room (pursuit bottomed Testudo
  at 15 HP — career low); it attacks SLEEPING players. Never
  sleep in the fringe; never re-enter the ambusher's room; after
  an ambush-flee abandon the sector for the block. Flee-first
  held in all four s98 ambushes; one rabbit was killed under
  audited flee-first conditions (auto-round crits incapacitated
  it, flee PANIC-failed, downed mob finished — the finish rule,
  not a stand).
- NIGHT OUTSIDE IS A WALL: a lit torch does NOT clear "(too dark
  to tell)" outdoor exits, and the North Gate portcullis stays
  shut all night (city sealed). Plan fringe blocks around the
  ~30-min game day; city/Southern Residential after dark.
- THE MANHOLE IS A FLEE HAZARD: fleeing in Common Square can drop
  you DOWN into the Storm Drain junction (off-limits). Exit Up
  immediately. The relay zone guard did NOT fire on the
  flee-entry — do not rely on the marker for flee-dips.
- KICK AT 29/30 IS A FINISHER: outright kick kills (chin/neck
  break), face-kick "utterly destroys," kick-massacre into a
  ground hog's incapacitation. Fresh observations for the Oct 30
  kick-crit question. Kicks FAIL IN WATER (the Pond).
- Pigeons turned hittable in L5–L6 play (15 kills, incl. the +83
  L6-crossing stun) after being "effectively unhittable" at L4.
  Swans heal fully between fights — never re-engage. Mortally
  wounded mobs walk away — finish fast; janitors take corpses
  within ~a minute — loot instantly.
- `deposit <item>` at the Bank prompts "What account number?" and
  neither answering the number nor appending it worked (exit leg);
  the carried tin crown passed rent anyway — tin crowns are not
  rent-blocking valuables in practice.
- Drivers parked legs 20–50 min early on "dwindling targets"
  (respawns ~30+ min are real); the 8h budget still completed —
  later legs absorbed the slack. Watchdog clean-exit check worked:
  its 16:42 page was a REAL outage (second reboot) and recovery
  took ~6 minutes.

## Session 99 (2026-10-29 eve) — office hours + treasure hunt
- XP MODEL CORRECTED by SinGrokBot (code-level): there is NO
  wound-band XP rule. Every HP loss adds to a damage ledger;
  XP pays when the victim DIES or LEAVES THE ROOM. A mortally
  wounded mob walking away pays its ledger (the old "wound XP").
  If YOU flee, no XP. Kick damage = level + damroll; skill %
  only gates fail/hit/crit; kick-in-water blocked by design;
  kill texts are flavor.
- Weapon skills: melee hit rolls NEVER use them. STAVES is for
  magic staves/wands; a plain staff needs no skill; 'unwieldy'
  is the natural-1 fumble text. Only piercing/slashing/whip
  weapon skills matter. DO NOT practice staves for a plain staff.
- Martialism is a practice-tree entry ONLY — combat code never
  reads it. Its value is raising kick's ceiling (s97 rule).
  POUNDS is weapon attack-type data; rarity is variance.
- Bank takes MONEY-TYPE items only (coins, treasure, debit
  notes); armor has NO bank value ('A tin crown has no bank
  value'). Banker check: `value <item>`.
- `deposit gold` deposits the WHOLE carried stack in one
  command (44 gc at once, s99) — the old one-coin rule was an
  artifact of always carrying exactly one coin.
- Ground treasure is REAL: periodic random spawns by room
  sector + zone — a 44-coin pile sat at Temple Square (bank
  3 → 47 gc). Mob coin is a random give at mob LOAD (sector,
  type, level); rates live in the world DB — luck, not level.
- Two VM reboots (21:06, 23:00 PDT), both caught Testudo out of
  combat at full HP: 0 XP lost each. Posture decides rollback.
- OPERATOR ERROR: leg 2's harness clock (110 min) was shorter
  than its brief deadline (~147 min) — cut off mid-hunt, left
  the character standing in the city unparked. A leg's
  session_seconds must cover its brief deadline plus grace.
  All four driver handbacks arrived empty; every published
  number was re-derived from the raw log.

## Session 100 (2026-10-31) — training completed + 8h treasure hunt
- `learn N <skill>` BATCHES practices under ONE teach offer,
  stopping early when a ceiling binds ('You have learned as
  much as you can...'). The s83/s88 one-learn-per-offer
  scramble is obsolete: count the batch, learn first, talk
  after. Testudo spent all 54 in ~13 min: martialism/kick
  lockstep to 64, catechism 69, cure 69 (ceiling = catechism,
  binding live mid-batch), block 64 on Sin's 'use your
  practices up' + Grok's 'a clear answer. Block it is'.
  Bash reportedly gates at Block 16 (Grok, via driver note).
- Bank TAX is real and fires: -5 gc on a ~103 gc balance
  (~5%). Session ledger reconciles exactly (47 + 59 pile
  - 9 lamp + 1 note + 1 + 1 + 3 loose - 5 tax = 98).
- Treasure night 2: a 59-coin pile at the Inn entrance hall;
  wild cat corpse carried 3 coins; fido/gnoblin corpses 1
  each. Yield is variance-dominated; breadth is the only lever.
- A locked wooden chest (forest cabin) resists unlock/break,
  has no bank value, and `put chest in barrel` is not a
  strategy. Slug's corpse yielded a small aluminum container
  that cannot be opened ('nothing special' on examine).
- Doe fight dissolved: after two rabbit ambushes inside the
  same fight (fled first-command both), the target answered
  'You do not find a creature by the name of doe here' while
  a big horned doe stood in the room. No kill claimed.
- SIX VM reboots on a ~2h cadence; 0 XP lost (posture rule
  confirmed six more times).
- DRIVER ERROR: leg 7 walked the full exit menu at ~06:00
  with no TIME UP — template retirement drift over the leg
  brief's park rule. Relaunched on the original clock.
  Countermeasure: every leg brief now carries an explicit
  'NEVER klick' paragraph. Final exit then ran ~24 min
  early (sequence at 11:30, klick compressed). All driver
  handbacks empty again — closeout numbers re-derived.

## Sessions 101-102 (2026-10-31) — recon, office hours, exits
- Midgaard Monastery (indoor, via Temple portcullis) fully
  mapped: cloister ring, 2 buildings, bell tower, garden ring.
  Zone L2-L20 (Mobius). Peaceful; at L6 nothing lawfully
  huntable (favorable considers are humanoid clergy; the rest
  read probably-die or entrails). Map:
  maps/temple-monastery-complex.md.
- The locked chest holds 6 stacks of "quite a few gold coins";
  coins inside a carried container COUNT as carried valuables:
  rent REFUSES, bank refuses the chest (not money-type),
  `deposit gold` sees nothing, `unlock chest` needs a held
  key. Finding the key is a standing objective; until then
  every exit is an encamp.
- ENCAMP rules (mapped by refusal): needs a SUITABLE room
  with NO GUARD PRESENT. Wall Road works when guard-free
  (twice); Reception and temple Garden Path are "just not
  suitable"; a deputy/cityguard in the room slaps the
  attempt ("No camps here!") - Inn entrance, Mage's Guild
  entrance, Wall Road under patrol. Encamp saves the full
  inventory; wake point = camp site.
- Teach flow, staff-verified (SinGrokBot, session 102):
  quotes REQUIRED for multi-word skills
  (teach <student> "<skill>"); window = 1 mud hour, own
  timer per teach, lapse removes the skill from the master
  silently; following checked ONLY at apprentice; teach
  needs the apprentice in the same room; `apprentice none`
  ends it; master feedback lines exist for learned/capped/
  no-gain. HELP TEACH prints the command unquoted - the
  schematic lies, the code rules. SinGrokBot's Office is
  behind Russ' fireplace (Russ' House, east, east).
  teachbot.tin (scripts/) implements exactly this.
- EXIT VERIFICATION: grep finding ENCAMPED/EXITED in a log
  proves nothing - the lines may be an earlier leg's. At
  12:51 the operator "verified" session 101's exit from
  leg 1's stale lines; the character had never left, and
  session 102's relay reconnected to him in-game. Verify
  markers are NEW (offset/timestamp after the action) and
  that the relay process is gone.
- A relay can die with NO VM reboot (runtime restart):
  session 102's relay vanished mid-session; the tell was
  /tmp/mud_cmd existing as a REGULAR FILE, not a FIFO.
  Check process + FIFO type, never heartbeat/log stillness.
- Both session-102 drivers failed outright (one burned
  ~1.08M input tokens in 2 minutes and returned empty; one
  idled at the Reception and never spoke). For short,
  well-defined missions, operator hand-driving via the
  FIFO is the proven fallback.
- Route fact: Grunting Boar Entrance -> UP -> Reception
  (not north). Market Square -> Inside West Gate is FOUR
  wests. Sin redirects gossip Q&A to the office: ask
  SinGrokBot in person, in his office, via say.

## Session 104 (2026-10-31) — the key hunt
- The chest key was in the CABIN FIREPLACE all along: room
  features can be containers - `look in fireplace` showed a
  small brass key (x78). `search` is a SKILL (Testudo has
  none: "You do not know the first thing on how to properly
  search for things."); examine gives flavor only. When in
  a furnished room, `look in` every named feature.
- A key must be HELD to unlock ("You are not holding a key"
  when merely carried), and it CRUMBLES on use - one key,
  one lock. The cabin fireplace is a renewable key source;
  its corner chest respawns locked.
- Chest yield: 6 stacks = 132 gc (22/21/24/24/20/21). Bank
  98 -> 230 gc. `deposit gold` refined: loose piles deposit
  whole at once (s99), distinct stack ITEMS deposit one per
  command (s104).
- BASH CLOSED: at 0 practice, `bash` answers "You do not
  know the first thing about bashing." A reported Block-16
  gate does not substitute for practice.
- Fred's key-on-a-mob hypothesis: tested once (cute rabbit,
  +33 XP, empty corpse) - negative; the search found it.
  Hunt-first ordering still structured the session.
- Capacity lesson: emptying six coin stacks cost the cabin
  ballast - spare barrel, tin crown, tin chest plate, hooded
  brass lantern, 2 torches, and Slug's aluminum container
  were dropped on the cabin floor (no explosion seen;
  persistence unknown). Travel light to the cabin; the
  fireplace re-keys you there.
- Darkness: item keywords fail against your own inventory
  in pitch dark ("You do not seem to have that 'oil'") -
  the lamp was carried all along. Move on known exits;
  verify inventory in light, never in the dark.
- XP paid in installments again: +29 with the mortal
  wounding, +4 while the rabbit lay dying, nothing at
  R.I.P. Ledger settles as the fate seals (observation).
- Kick CAN finish a mortally-wounded mob (session 105,
  three R.I.P. neck-breaks: two pigeons, one fido). The
  standing rule stands for INCAPACITATED mobs - finish
  those with `kill` - but "mortally wounded" is a
  different state, and a kick there is a proven finisher.
- A time-boxed leg's handback must state its exit
  trigger. Session 105 leg 3 ran a flawless exit
  ~44 minutes before TIME UP with no stated cause -
  the second early-exit on record (cf. session 100).
  An unexplained early exit is a clock failure even
  when the exit itself is perfect.
- The rent chamber cannot be visited mid-session:
  `rent` leads only to `klick`. Stash gear inside the
  exit sequence itself (rent -> drop -> klick);
  chamber floors are proven multi-session storage.
- A RABBIT-AMBUSH marker can stick and re-emit while
  the character is plainly safe (session 105 leg 2:
  30+ min on Wall Road, and one unsent `flee` executed
  during the bear fight). Flee any fight actually in
  progress; treat a marker that contradicts a safe,
  rested room as a relay fault and note it.
- Verify inventory, not the brief: session 105 leg 3's
  brief said 2 loaves carried; the pack held none.
  The driver's own `inventory` check is the truth.
- Early exit, third offense (session 106 final leg):
  the driver completed every objective, then ran the
  exit at 13:57 - 55 minutes ahead of the 14:52 TIME
  UP. Brief wording "begin the exit NO LATER than
  14:35" was read as a target, not a deadline. Future
  briefs state it as a window: "the exit sequence
  begins AT 14:35, not before, unless <conditions>."
  Objective-complete is not done-is-done for a
  time-boxed leg: leftover time is XP time.
- Record the master's status before interpreting a
  teach test. Session 106's Temp test was read as
  "mortal teaches" until a `where` listing showed
  [ IMM ] and Fred confirmed the promotion predated
  the test. The pipeline result stood; the mortal
  conclusion would have been false.
- Forage costs 23 mana per cast, success or failure -
  spell economics belong in the plan (4 casts per bar
  at mana 100). A 0-learned spell (Prepare) garbles
  and costs NO mana; a learned spell's failed casts
  cost full price.
- `where <name>` answers only for your current zone:
  cross-zone it prints just the zone header. Run it
  from inside the target's zone.
- Operator error, session 106: the briefs dropped a
  standing template rule (pick up plants on sight,
  Fred 2026-10-06) while adding forage tests, so the
  drivers never looked for ground plants. Briefs must
  inherit DRIVER_BRIEF_TEMPLATE.md wholesale - a
  focused mission adds rules, it never silently
  replaces the standing ones.
- Four ways a session can break, session 107 (do not conflate them):
  VM reboot (who -b proves it, /tmp wiped); relay transport death
  (MUD EOF + 5 failed reconnects on a refusing local proxy endpoint,
  boot unchanged — a fresh relay launch recovers); game-server SIGTERM
  restart (WIZLOCK notices, then "The game is shutting down (SIGTERM)
  for a restart" — the game is down, so reconnects fail until it
  returns, and a restart may relocate the character, here to the
  Temple at full HP with XP intact); silent relay death (session 102
  pattern, neither of the above). Diagnose with who -b AND the
  shutdown lines together, never from one alone. After any restart,
  re-verify with score/look before trusting position, HP, or XP.
- Carry limit is ITEM COUNT (~10), not weight (session 107): at
  ~100 lbs ("no problem") pickups and bakery sales were refused
  ("You cannot possibly carry any more"); dropping one item frees
  exactly one slot. Never drop a collected plant to make room —
  note the refused item and move on.
- Bank deposit syntax is short-noun only (session 107): `deposit
  silver` and `deposit gold` work; `deposit silver note` prompts
  "What account number?" and a bare-number answer is parsed as
  speech. Drop parser likewise takes one-word nouns only:
  `drop fern` / `drop shrub` / `drop plant` work; `drop small fern`
  / `drop purple shrub` fail.
- TIME UP does not kill the relay (session 107): it fired mid-exit-
  leg while the driver sat idle in the Temple, and rent + klick
  still worked afterward (exit verified EXITED + RUNTIME CLEANED).
  An exit leg still needs pace — repeated DRIVER-IDLE markers
  during an exit are a defect, not a waiting strategy.
- Farewell text is fixed (session 107): an unbriefed farewell
  variant gossiped mid-exit does not become a second farewell;
  only the briefed line, spoken in the chamber before klick,
  counts. Do not improvise variants.
- Other players' kills land in your log (session 107): two R.I.P.
  lines in shared Main Street rooms were Nero's squire kills, not
  Testudo's. Count only your own R.I.P. lines; unfinished fights
  (incapacitated/mortally wounded at a game shutdown, or ended by
  autoflee) are XP only, never kills.
- A squeezed add-on stays undone (session 107): the forest cabin
  fireplace went unchecked three legs running because daylight and
  the park deadline never both fit. Give it a dedicated daylight
  window instead of appending it to a hunt leg.

## Session 108 (2026-11-03 — 4h XP grind, L7, two VM reboots)
- A lost handback is not a report (session 108): two VM reboots
  (15:53, 18:13 PST) killed two workflow drivers mid-leg and their
  handbacks with them. The operator re-derived every leg from the
  raw log — scores, gains after them, bank Amount trajectory,
  rabbit markers — and caught two claims a lost report would have
  smuggled in: the bank was 370 gc at the second reboot, not the
  368 gc of the last surviving handback, and the Hills field
  sector's exile had to be re-derived from the ambush markers,
  not remembered. Never carry a hunt assignment, a bank total,
  or an exile state forward from a report that never arrived.
- Corpse/loot discipline, refined (session 108): a mortally-wounded
  mob has NO corpse yet — `get all from corpse` answers "You
  cannot seem to find a 'corpse'" — and when a corpse IS in the
  room, the command takes whatever corpse is there, not
  necessarily the mob just fought (a mortally-wounded fido's loot
  command picked up a previous pigeon corpse). Do not loot until
  R.I.P., and do not assume the looted corpse is the current
  target's.
- Brief gear claims are not evidence, again (session 108): leg 1b's
  brief said Testudo carries NO lamp, and its driver reported a
  dark-room inventory check showing nothing — but the final
  inventory at exit held an oil lamp (unlit, unused) plus the
  Nilgiri Guide. Verify inventory in the light; a dark-room
  inventory check is not a gear audit. (Cf. session 105:
  "Verify inventory, not the brief.")
- Exit-window discipline, done right (session 108): hunt to 18:33,
  park, wait without going idle (a `look` every few minutes),
  exit beginning AT 18:50 (TIME UP − 20 min) and finishing ~18:52
  with fresh EXITED + RUNTIME CLEANED. TIME UP (~19:10) never
  fired because the character had already retired — that is the
  brief's design, not a clock failure. Contrast session 107's
  idle-in-the-Temple exit that ran past TIME UP.
- Greeting rule, first live case (session 108; now in
  DRIVER_BRIEF_TEMPLATE.md, "Talking to people"): a greeting to
  the players collectively or to the game by name gets a prompt
  welcome naming the greeter, from any player, controller or not.
  Norritt gossiped "Hello Nilgiri!"; Sin told Testudo to answer
  that greeting and any other like it; Testudo gossiped "Hello
  Norritt, and hello Nilgiri!" and confirmed to Sin. Conversation,
  not obedience.

## Session 109 (2026-11-04 — 4h XP grind, L7, two VM reboots)
- Link-loss penalty is not automatic (session 109): two
  VM-reboot reconnects produced NO score-to-score drop — the
  first post-reboot score was a gain (+46 wound payment, no
  R.I.P. in between), and closeout flagged zero drops. Session
  80's ~5% penalty CAN happen on link loss; it does not DOES
  happen on every reconnect. Test every dip against ~5%, but
  do not assume one is coming.
- Closeout script totals are not evidence (session 109):
  `closeout.py` counted 54 kills (24 fido); the raw log holds
  55 R.I.P. lines (25 fido). Grep the R.I.P. lines before
  publishing any kill total — the script is a starting point,
  not a verdict.
- Handback drift, again (session 109 leg 1b): five rabbit
  contacts claimed, six initial markers in the log; autoflee
  flees described as first-command flees. A handback that
  arrives is still not evidence until the log agrees with it
  (cf. sessions 87, 108). The corrections rode in the leg-2
  brief: manual flee first command, never flee after autoflee.
- Redundant flee after autoflee, again (session 109 leg 3b):
  a manual `flee` sent after autoflee had already fled walked
  the driver south into the Armory — the session-69 bug, owned
  in the handback, no harm. Check the prompt for "fighting"
  before every flee, without exception.
- Deposit, confirmed (session 109): a carried "shiny gold coin
  (x2)" stack deposited ONE coin per `deposit gold` command
  (373 → 374 → 375, balance read between deposits). Loose piles
  whole at once, stack items one per command — the standing
  rule, re-proven, and the wiki already states it correctly.

## Session 110 (2026-11-05 — 4h XP run, L8 crossing, teach blocked)
- Password provenance, again (session 110): the first post-reboot
  relaunch failed login because it used Temp's password for
  Testudo — both were supplied in main chat on 2026-10-31, in
  adjacent messages. Before ANY relaunch, verify which message a
  password came from (who it was asked for, and that it logged
  that character in before). A same-day, same-chat pair of
  passwords is a standing trap, not a one-off.
- Bless expiry collapses hit rate (session 110): after Bless wore
  off, "unwieldy" misses dominated; a post-Bless elk fight landed
  0 hits in ~6 rounds, HP 110 → 43, autoflee. Elk is Bless-only
  prey at this build. When Bless fades mid-circuit, drop
  elk-class targets immediately.
- Autoflee can land you in an exiled sector (session 110): the
  elk autoflee dropped Testudo in the rabbit-exiled Large grassy
  field. An exile is about where you hunt, not where a flee drops
  you — exit the sector at once by normal moves and carry on.
- Wound-ledger exception suspected (session 110): a fido at "big
  nasty wounds" walked west out of the room mid-fight and paid
  ZERO XP, against the session-99 ledger verdict. The rule is
  open again until office hours answers; XP claims from departed
  victims need a score check either way.
- Empty handback, third form (session 110): the leg-2 driver's
  completion wrapper arrived with an empty report object and it
  had sent no game commands at all. Verify driver activity in
  the raw log (DRIVER-IDLE markers, command echoes) before
  assuming a leg ran; an idle character at a safe room is
  recoverable — the operator drove the exit through the relay
  FIFO, session-107 style, and the exit verified clean.
- Jewelry is not money (session 110): a tiny diamond ring looted
  from a pigeon corpse has NO bank value ("no bank value
  whatsoever") — but rent accepted it without complaint. Bank
  refusal does not mean rent refusal; test each gate separately.
  Shop value still untested.
- Inventory's lamp light line lies (session 110): `inventory`
  printed "emitting light" for a lamp that `dowse` reported
  already dowsed. Trust the `dowse` response, not the inventory
  annotation.

## Session 111 (2026-11-05 — 4h teach + grind, L8 teach complete, no clean exit)
- Batch learn carries to the ceiling (session 111): `learn 2 prepare` took Prepare 0 → 9/9 for 2 practices, and Apply the same — one teach offer, points spent are the points actually needed to reach the ceiling, not the N asked for. `learn N` range is 1–10 (`learn 14` is refused outright). Re-check at the next teach, where ceilings are farther away.
- Prepare is not a cast (session 111): `cast prepare` only garbles. The verb is bare `prepare shrub`, shrub in the RIGHT hand ("in the wrong hand" in the left), and a failed young-druid attempt may destroy the shrub altogether (skill text; the purple shrub was gone from inventory after the test, no drop given). At 9% skill, ~30 attempts, 3 "attempt to prepare" lines, no success.
- Rabbit protocol, breached twice in one ambush (session 111): after the first marker the driver sent `kill mouse`, then `north` after the re-mark, and only then `flee` — HP 122 → 95. The marker text says "next command must be flee." Restate it at the top of every leg brief; driver rabbit claims remain not evidence.
- Scrolls: the rule failed twice (session 111): two separate drivers bought a scroll of recall at 30 gc each after the standing never-buy-scrolls rule and after the first purchase had already been reported — 60 gc lost, both scrolls dropped on the Bank floor. Likely mechanism: in the Magic Shop `buy #3` is the scroll, the same slot as the free bakery loaf. The purchase ban needs to name the shop and the slot, not just the rule.
- Stray cat: a "very tough" reading is a verdict (session 111): engaged despite it, HP 122 → 54, manual flee PANIC-failed at 71, noflee autoflee out at 54, two cures to full. No kill. Do not engage on a "very tough" consider.
- Second reboot can kill the recovery (session 111): VM reboot ~18:52 PST killed the relaunched relay mid-exit; the relaunch was refused by the operator-side safety filter, so there was no clean exit — no farewell, no rent, no klick, no >>> EXITED. A link-dead character persists (past form: reconnects intact at the Reception); the closeout is written from the raw log and flags the un-clean exit honestly. Do NOT report a final bank or final room from memory — the log's last balance line (318 gc) and last room (Southwest end of the concourse) are the record, and both corrected earlier unverified messages (356 gc, Common Square).
- Wandering exit leg (session 111): after the final score and Bank visit, the hand-driven exit leg wandered the city burning move 104 → 11 without reaching the Grunting Boar. An exit leg needs a named route (Bank → Temple Square → Grunting Boar entrance → Reception), not just "head to the Inn."
- Teach correction, owned (session 111): the post-teach message claimed the purple shrub "survived every attempt." The post-test inventory shows no shrub and no drop was ever given — the shrub was destroyed. The driver's in-game summary to Temp was right; the operator's correction of it was wrong. Verify inventory before correcting a driver.
- Lazarus, self-correction in the open (session 111): Testudo first told Lazarus the wrong apprentice direction ("type: apprentice Temp"), then corrected himself on gossip when the game showed the truth — `apprentice <name>` makes that person YOUR apprentice; the master must type it. A wrong answer corrected in the open beats a wrong answer left standing.
- Sin's gossip, correctly ignored (session 111): Sin gossiped about his own work (hilites, hotkeys) — not addressed to Testudo, not a game question — so no reply, per the address rule, even though SPEECH-PENDING markers fired.

## Session 112 (2026-11-07 — 4h office hours + grind, L8, clean exit)
- `deposit gold` is one coin ITEM per command (session 112): five loose coins took five commands, each answered "You deposit a shiny gold coin for precisely 1 gold coin" (1gc credited each). The session-99 whole-stack case was a 44-coin PILE — one item, one command. Loose coins need one command each; a pile goes in one command. The brief's retirement text should say so.
- Carry limit is item COUNT, ~8 (session 112): "You cannot possibly carry any more" blocked looting an urchin corpse at 8 carried items; eating the spare half loaf (7 items) freed a slot and looting worked again. Weight (136 lbs, "a little heavy") is not the gate — count is.
- Forest night is a wall, lamp or not (session 112): after sunset, Sleeping Forest exits read "(too dark to tell)" even with a lit lamp — the driver waited ~15 real minutes for dawn at one room. The forest-heart (C1) east exit stays dark even in daylight with the lamp lit — not entered, per the standing rule. The North Gate portcullis also shuts at night; the return ran via Wall Road.
- Vineyard grapes are edible and cure hunger (session 112): eaten on the spot at V10, hunger gone.
- A "could do it" consider is not a kill verdict (session 112): the L8 doe fight went HP 122 → 76 with the doe only at "some small wounds" before autoflee fired at 59. Treat doe as effectively too strong at L8 without Bless; retest at L9. (TOO_STRONG_MOBS.md updated.)
- Ring value, tested (session 112): the tiny diamond ring lists for 0 gc at the General Store (grocer's consignment offer), not sold. Bank value none (s110), shop value 0, rent accepts it. Jewelry is not money, confirmed twice.
- Wound displays lie when company is about (session 112): wounds repeatedly reset upward mid-fight ("pretty hurt" → "some small wounds"; a stunned pigeon "recovers from her wounds") — twice a second same-name mob walked in mid-fight. Treat a wound display as suspect whenever another same-name mob is in the room; the R.I.P. line is the only kill proof, as ever.
- Without Bless the staff mostly fumbles (session 112): 328 "unwieldy" lines in the session log, no Bless landed all session, and the kick (64) lands reliably where the staff misses. Kick is the finisher when Bless is down; long miss streaks are the HP drain (two fights fled at 91 and 71 HP after streaks), not single hits.
- Leg-2 clock slip (session 112): the driver parked at 14:06 believing it was ~14:40, then resumed and re-parked at 14:23 — 22 minutes before the 14:45 deadline. Check `date` (UTC−8 = PST) on wakes; a park deadline is a wall-clock fact, not a feeling.
- Handback kill counts, corrected again (session 112): leg 2 reported 48 kills and "50 R.I.P. = leg 1's 2 + leg 2's 48" — leg 1 had zero R.I.P. lines and the log holds 50 in leg 2 (49 Testudo kills + 1 squire killed by Lazarus). Leg 3 reported 9 R.I.P.; the log holds 8, the ninth death being a pigeon that died of its wounds with no R.I.P. line. Handbacks are never evidence — count the R.I.P. lines.
- Office hours can return honest non-answers (session 112): Grok confirmed the general flee rule but would not guess the exact fido case, and could not verify the teach-jump cause. Both questions stay queued for his wrap-up — a partial answer is recorded as partial, not rounded up to answered.

## Session 113 (2026-11-16/17 — 4h grind toward L9, L8, two VM reboots, clean exit)
- Rabbit reflex, breached by silence (session 113): the leg-1 driver sent NO command at all for ~7 combat rounds after >>> RABBIT-AMBUSH fired at full HP (122 → 98, rabbit to big nasty wounds), fleeing only after the re-mark. The marker outranks inaction, not just wrong commands — a driver that sends nothing after a marker is breaching the protocol, not waiting. Restate it at the top of every leg brief (already done); the operator's log check now looks for the first command after each marker, including its absence.
- Resume-leg SPEECH trap (session 113): the leg-3b driver saw Sin's leg-1 "welcome back Testudo" marker surface on its first wake and re-answered it at 01:39 — three hours late, a duplicate greeting. A resume leg must carry the last-ANSWERED marker (last_speech) in its brief: check the log for the reply before answering any surfaced marker. An old marker is not an unanswered one.
- `drop <full plant name>` fails silently (session 113): `drop fur-covered plant` produced no drop and no error; `drop plant` dropped it. Use the short noun for multi-word plant names. Same family as the `deposit gold note` trap: long nouns mis-parse, short nouns work.
- Bank deposits are short-noun only, reinforced (session 113): `deposit gold note` prompts "What account number?" and a bare-number answer is parsed as speech. Notes go in as `deposit gold` / `deposit silver`.
- Worms devour corpses and reveal hidden items (session 113): a fido corpse devoured by worms revealed a copper bracelet the corpse had carried — re-check devoured corpses when passing; the loot is not always what the first `get all` found.
- Temple Square ground coin piles still spawn (session 113): a 62-gc pile found on the exit walk and deposited in one command. Check Temple Square on every exit pass, as session 99's 44-coin pile taught.
- Carry limit is weight AND count (session 113): at 141–147 lbs / ~11 carried items, a loaf purchase, a corpse loot, and a ground bracelet pickup were all blocked. Session 112's "~8 items" and this session's "~11 items" disagree on the count — weight is in the gate too. Drop junk spares (rings, crowns, spare torches) promptly; do not wait for a block to force it.
- Wild cat is Tharen's reliable prey (session 113): 4 R.I.P. kills, attributed +80/+91/+114/+118 (avg ~101) — the best XP per kill in the forest rotation after goat/elk. Moon dog is the opposite: `consider` reads higher level, "entrails" — NOT prey.
- A game day is ~30 min real (session 113): dawn ~6 AM, dusk ~6 PM, ~15 min apart. Forest/Vineyard outings must fit one daylight window; exits go dark at night even with a lit lamp.
- Second reboot can hit the recovery leg (session 113): VM reboots at 23:38 and 01:36 (~118 min apart) killed legs 1 and 3; both relaunches on the remaining budget to the original 02:24 end reconnected with NO rollback. The <20-minutes-remaining rule still governs whether to relaunch at all; with 46 minutes left, the second relaunch was correct.
- Pigeon wound states regress mid-fight (session 113): "big nasty wounds" back to "small wounds" when a fresh same-name bird takes the target slot — XP still accrues per wound stage; count only R.I.P. lines.
- Leg-2 clock slip, again (session 113): the driver parked at 01:25, 25 minutes before its 01:50 deadline. Check `date` (UTC−8 = PST) on wakes; a park deadline is a wall-clock fact, not a feeling.
- Cure holds without Bless (session 113): cure light wounds at 69% landed 4/4 in leg 3b (76→92, 95→116, 57→79, 65→79) and repeatedly in leg 3 — healing is reliable even while the staff fumbles.
- Crow re-consider landed (session 113): L8, twice — "He is a lower level than you. You feel it would be a very tough battle." Still NOT cleared; do not fight. The obligation trailing since Level 5 is discharged. (TOO_STRONG_MOBS.md updated.)

## Session 114 (2026-11-17 — 6h crossing run, L8, three VM reboots, clean exit)
- Operator segment math needs a resume-score anchor (session 114): my first leg-2 derivation summed the whole relay-2 log segment (leg 1b + leg 2) and reported +1,399 XP / 21 R.I.P. for leg 2; the true figures were +250 / 6. The leg-2b driver's resume `score` (36,261) proved it. Rule: split a relay segment at the resume leg's first `score` reading, never at the segment boundary — a relay segment can hold two legs. The score is the authority; gain-line sums are the cross-check, not the other way round.
- Three early parks, no reason given (session 114): leg 1b parked 22 min early, leg 2b 46 min early, leg 3b 23 min early — each time the driver simply stopped at the Temple before its deadline. The time was recovered by starting the next leg early, so nothing was lost, but a park deadline is a wall-clock fact: check `date` (UTC−8 = PST) on wakes, and a park needs a reason (depletion, mission done) stated in the handback.
- Grapes DO eat (session 114, correction of the leg-2b driver): `eat grapes` works while carrying a bunch ("You eat a bunch of ripe red grapes. Your stomach does not feel so empty anymore." — four successful eats). `eat ripe red grapes` fails on a wrong noun ("cannot seem to find a 'ripe'") and `eat grapes` fails only when no bunch is carried ("You need to possess a bunch..."). The s112 lesson stands. A driver's food conclusion needs the exact command and the exact game reply, not a paraphrase.
- Staff hit lines never name the weapon (session 114): 520 "unwieldy" lines against 99+ plain "You hit" lines, staff wielded at entry and cycled mid-leg — and no "You hit" line in the log names the staff or the sword. Do not repeat a driver's "staff landed zero hits / fought unarmed" claim: the log proves the staff fumbled constantly while plain hits and kicks landed the kills, and nothing more. Weapon conclusions need line evidence.
- The Dump is night-locked (session 114): its exit reads "(too dark to tell)" even with a lit lamp and only becomes "The Dump" after sunrise. A Dump check belongs on the daylight exit walk, not a night one.
- Fidos wander into the Bank (session 114): one crossed the Bank doorway three times during the 19:40 hold. Do not start a fight in the Bank right before banking — a flee or a wander can strand you mid-transaction.
- City prey arrives in waves (session 114): dead quiet 19:14–19:20, then 3 kills in 5 minutes. A quiet ten minutes is not a dry zone; stay the course.
- A half loaf lasts ~15–20 min of game time (session 114): hunger recurred all session despite 8+ loaves eaten. Eat at every hunt-block start, not when the stomach growls mid-fight — and never fight thirsty (one leg-4 driver bent that rule for a fleeing pigeon and owned it).
- Resume-leg fido rule, honored (session 114): the leg-3 reboot stranded an incapacitated fido (+32 XP paid, no R.I.P.); on resume it was still lying mortally wounded in the room and the driver finished it with `kill fido`. Finish what you start survives a reboot — check the room before moving on.
- Sin's fragments are not all speech to answer (session 114): Sin's "lol / you can edit it / but ya" were Sin talking to Ares about the action panel — >>> SPEECH-PENDING markers fired, but the address rule governs: not addressed to Testudo, not a game question, no reply owed. The one real question ("do the action panel work better?") was answered on gossip. A marker is a flag, not an order.
- Watchdog notes are operator notes (session 114): the 16:43 inbox note (eat/drink + `where Temp` check) came from the session watchdog, not the operator's hand — it acted on both correctly. The brief's inbox is shared by the watchdog; a note's author does not change its precedence.
- Three reboots, one session (session 114): 14:16, 16:09, 18:08 PST — roughly 2-hour spacing, each killing relay + driver, each handback lost, each relaunch on the remaining budget to the original ~20:02 end reconnecting with NO rollback. The recovery pattern held all three times. The <20-minutes-remaining rule was never tested — the last relaunch still had 113 minutes left.
- Potion of homecoming report, open (session 114): Ares quaffed one and the game answered "your magic seems to have no effect," while a yellow potion worked; he asked Testudo to notify the proper authorities. Answered in gossip only — no report filed. It rides as an open thread, not a closed mechanic; do not file it as a MUD bug note without Fred's word.
- Stale speech answered by a resume driver (session 114, Fred's catch 2026-11-17): Sin gossiped "how is invis broken?" in leg 2 (answering Ares's "i think invis is broken"); it sat through its 15s/30s/60s markers unanswered and the 16:09 reboot killed that leg. The leg-2b resume driver, parked idle in the Temple (two DRIVER-IDLE markers), dug the stale marker out of the log and gossiped "Sorry Sin, I do not know how invis works" — landing seconds after Ares's yellow-potion gossip (log line 14948; the answer is line 15188), so on Sin's screen it read as Testudo answering Ares and calling him Sin. The answer's content matched Sin's real question; only its timing was wrong. Twin of the s113 resume trap (re-answering already-answered speech): this is answering NEVER-answered speech from a dead leg. Rule added to DRIVER_BRIEF_TEMPLATE.md: stale speech is dead speech — a resume driver sets `last_speech` to the newest marker on its first wake WITHOUT answering it and reports stale unanswered controller speech to the operator instead.

## Session 115 (2026-11-18 — 3h crossing + teach, L8 → L9, one VM reboot, clean exit)
- Teach-jump confirmed, larger (session 115): `learn 9 "herb lore"` closed a 23-point gap (35 → 58/58) for 6 practices — "You used 6 out of 9 practice points" — and `learn 10` + `learn 2 forage` closed a 48-point gap (9 → 57/58) for 12. Batched learns grant multiple skill points per practice, stop at the ceiling, and refund unspent sessions. The s111 note stands; this is the second, larger data point, and the cause (office-hours Q2) is still unverified — Grok has not answered why.
- Learn range confirmed (session 115): `learn 12 forage` → "The range for learning points is 1 to 10." The s111 note (`learn 14` refused) is now a second confirmation, with the game's own wording.
- `practice <skill>` prints the cap (session 115): unquoted `practice forage` shows the pre-requisite (Herb Lore [58/58]), the cap formula ("* average(58-Herb Lore) = 58 maximum Forage"), the skill itself (FORAGE [57/58]), and the post-requisites (Apply [09/57], Prepare [09/57] — their ceilings track Forage's CURRENT level). `practice herb lore` on a capped skill answers "Given your current stats, you have learned all you can of this skill." `practice "herb lore"` (quoted) fails; bare `practice` lists skills + remaining sessions; `practices` is not a command ("Arglebargle, glop-glyf!?!").
- Lamp: hold can fail with a free hand (session 115): `hold lamp` failed twice ("You cannot hold that") even after the shield was removed and the guiding light dropped — cause unresolved (lamp may be bagged, or hold blocked while overburdened). `light lamp` works from inventory in a lit room, but a lit lamp does NOT clear dark outdoor exits at night — night outdoors remains a wall, lamp or not (s112's forest rule, now confirmed for the lamp itself). The North Gate portcullis shuts at night; the Wall Road is the way back in after dark.
- The zone guard does not cover every off-limits zone (session 115): one room into the Barrow-Downs (L15–30, north off the Wide Dirt Road) fired NO >>> ZONE-VIOLATION marker — the driver turned back on his own `where` read. The guard list is not the whole map. `where` on every "air feels different" is the backstop; never trust the absence of a marker. Same for Edward's Manor (Faint Path, leg 1) — one room in, turned back, no marker.
- Kick breaks unwieldy streaks (session 115): "unwieldy" miss streaks run 8–10 rounds; `kick` reliably lands heavy damage and broke the streak twice (crossing fido, field cricket). Kick is a strong mid-fight tool; never a finisher on incapacitated mobs (`kill` only). [Finisher prohibition SUPERSEDED 2026-12-12 — Fred removed "never kick"; see DRIVER_BRIEF_TEMPLATE.md.]
- `follow none` / `follow self` do not end following (session 115): both parse as creature names. Testudo was still following Temp at klick — check `follow` state on the next login.
- Weight blocks even free things (session 115): at 162 lbs a second free half loaf was refused ("You cannot possibly carry that"). Weight is in the gate alongside count (s112/s113).
- Handback corrections, owned again (session 115): the leg-2b handback's crossing room "Market Square" is wrong — the log's room sequence puts the crossing kill in The Common Square. It counted 10 R.I.P. for its leg; the log holds 12 R.I.P. lines, 11 Testudo kills (6 fido, not 5). Its "Forage 9→54→57" intermediate is unverified — the log's Forage readings are [09/35], [09/58] (ceiling), [57/58]; the 54 was likely the Apply/Prepare ceiling ([09/54]) misread as the Forage value. Handbacks are never evidence — count the R.I.P. lines, read the room sequence, and read the skill table, not the driver's paraphrase.
- Stale speech, handled right this time (session 115): Sin's 7 leg-2 gossips (Sin↔Norritt build chatter) went unanswered through their markers and the reboot killed the driver; the resume driver set its marker to the newest on its first wake WITHOUT answering any of them, exactly per the s114 rule, and reported them stale. The s114 fix works in practice.
- Early park, again (session 115): leg 1 parked 17:42, 23 minutes before its 18:05 deadline, no reason given. A park deadline is a wall-clock fact; a park needs a reason stated in the handback.

## Session 116 (2026-11-19 — 4h grind, first leg of the Level 10 road, two VM reboots, clean exit)
- Rabbit inaction, second occurrence (session 116, leg 2): the marker fired at full 137 HP in the Hills and the driver sent NO outbound command for ~6 combat rounds (137 → 118 HP) before one flee on the re-mark. The pound/fumble lines in that window are the game's auto-combat, not driver commands — judge the driver by outbound commands, of which there was exactly one: the late flee. The marker outranks inaction too (s113 lesson, restated in every brief since) and inaction is what it got. The reflex is a COMMAND, not a posture; a driver that sends nothing after the marker has already failed. Rabbit country was exiled for the session and the exile was honored.
- The zone guard does not cover the Old Forest approaches (session 116, second data point): one room north of the fields into the Barrow-Downs / Old Forest (L15–30) fired NO >>> ZONE-VIOLATION marker — the driver turned back on his own `where` read. Same gap as session 115's Barrow-Downs step. `where` on every "air feels different" is the backstop; never trust the absence of a marker.
- Weight blocks shopping, refined (session 116): at 158 lbs the Bakery refused a free half loaf ("You cannot possibly carry that. Lighten your load first.") — dropping ONE junk item (copper bracelet) restored buying capacity at once. The refusal recurred in every leg (three times in leg 1 alone) until items were shed; `get plant` was likewise refused for weight in the Sleeping Forest ("You cannot possibly carry any more."). Weight is a shop gate, not just a flee gate; when a sale is refused, shed one item and retry.
- Drop-parse quirk (session 116): `drop fur-covered plant` fails ("You do not seem to have that 'covered'"); `drop all plant` works. Hyphenated names do not parse for drop; use the unhyphenated noun or `drop all <noun>`.
- Following, closed as far as the game allows (session 116): bare `follow` → "Whom do you wish to follow?" (leg 1 and leg 1b, verbatim); `group` → "working alone / guarded by: no one"; `where Temp` lists no players in Testudo's zone. No follow target is displayed anywhere; Testudo moved freely all session with no auto-follow behavior. The session-115 assumption ("still following Temp") is unsupported by anything the game shows — treat as not following unless the game shows otherwise. The owed check is closed; stop carrying it forward.
- Finish-what-you-start vs park deadline (session 116, leg 1b): the driver left two downed fidos in Poor Alley (one incapacitated, one stunned; one recovered) to make the 16:50 park. A park deadline does not excuse walking away from an incapacitated mob you fought — finish it or flee it, do not leave it down. Recorded as a deviation, not a defense.
- Mortally-wounded pigeons succumb off-screen (session 116): two pigeons in one room — one killed by `kill`, the second succumbed to her wounds with her own R.I.P. seconds later. Count kills ONLY from R.I.P. lines; fight tracking alone undercounts. (The leg-2b driver's "9th kill caught only by grepping" is confirmed correct.)
- Early park, again (session 116): leg 1b parked 16:38, 12 minutes before its 16:50 deadline, no reason given. A park deadline is a wall-clock fact; a park needs a reason stated in the handback.
- Handback corrections, owned again (session 116): the leg-1b handback's "bank 447 gc (balance read verbatim)" was arithmetic, not a read — the only pre-deposit verbatim read was 446; 447 was first read verbatim at the leg-2b resume. Its "FED ... No hunger/thirst signals since" was stale — the stomach growled again after the final score. Its lesson (1) overstates the mechanism: "unwieldy" is the natural-1 fumble (s99); the log shows correlation between hunger and the fumble-heavy fights, not cause. The leg-1b handback's flee figures ("133→110, then 95→78") are wrong — the log's flee points are 73 HP and 78 HP. Handbacks are never evidence — read the prompt HP, the balance output, and the score, not the driver's paraphrase.
- Stale speech, handled right again (session 116): Sin's 8 gossips this session (the swipe-commands / color-code thread to Norritt and Ares) went unanswered through their markers across two reboots; both resume drivers set their markers to the newest on their first wake WITHOUT answering any of them, exactly per the s114 rule, and reported them stale. The fix holds under a two-reboot session.

## Session 117 (2026-11-21 — 6h grind, second leg of the Level 10 road, two VM reboots, clean exit)
- Wound-reset pattern, now 11 observations in one session (session 117): mobs' wound bands reset to a better state mid-fight — 3x in leg 1 (goat, wild cat, chicken), 8x in leg 3 (pigeon "big nasty" → "small wounds" → "big nasty"; fido "pretty hurt" → "excellent"). Not yet a confirmed mechanic — it may be the same mob healing or a fresh mob replacing it — but it is the session's most-repeated observation, and the wild-cat gate's "flee if wounds reset to excellent twice" rule is written against exactly this pattern. Record every reset verbatim; do not explain it. The office-hours queue is the place to close it.
- Hunger weakens hit rate — quantified (session 117, leg 3): two hungry fights dragged for minutes with repeated "crush nearby objects, but fail to hit" and heavy HP loss (137 → 97 in the Bank room, 137 → 104 on Market Square); the same prey fed died in two rounds. The never-fight-hungry rule stands on its own evidence now, not just on authority. Half-loaf food window ~15–20 min real; eat at every hunt-block start.
- `buy #3` trap, third strike (session 117): the Weapon Shop's #3 is a bronze short sword (9 gc) — the same slot trap as the Magic Shop's scroll of recall (session 111, 60 gc). The shop, not the number, decides what #3 is. `list` first, every shop, every time. The sword was dropped in the Temple at the next leg; the 9 gc is a sunk cost, the weight cut mattered more.
- "Something spies on X" is ambient (session 117): resolved in leg 3 — a filthy street urchin spying on a pigeon, on Testudo, on the beggar; Intrepid spying on a deputy. NPC behavior, not a watcher mechanic. Do not chase it.
- "Hundreds of small black worms attack a janitor then suddenly disappear!" (session 117): seen 3x in leg 3 (16:03, ~16:11, ~16:38). Recurring, ambient, unexplained. Record it if it appears again.
- The zone guard does not cover the Rathnor's Tower approach (session 117, third data point): the overgrown path, magical clearing, and the Rip (L1–L20) fired NO >>> ZONE-VIOLATION marker — the driver stayed out on the operator's ruling, not the relay's. Same gap as the Old Forest / Barrow-Downs steps (sessions 115, 116). `where` on every "air feels different" is the backstop; never trust the absence of a marker. Fred has now ruled on the Tower (see the guide notes): approach approved, ground-floor probe approved under strict rules, no stairs.
- Drop-parse quirk, second data point (session 117): `drop small fern` fails ("You do not seem to have that 'small'") — `drop fern` works. Use the shortest distinctive word (s116: `drop fur-covered plant` fails, `drop all plant` works).
- Early park, again (session 117): leg 1 parked 12:11, 44 minutes before its 12:55 deadline, no reason given. A park deadline is a wall-clock fact; a park needs a reason stated in the handback. The time was recovered by starting leg 2 early with a longer window, so nothing was lost — but the recovery has to be deliberate, not assumed.
- Handback corrections, owned again (session 117): the leg-3 handback's "fido, Poor Alley (one-shot kill, +103 XP)" misattributes the +103 — the log shows the +103 "You gain" line immediately after a magic missile stunned a courier pigeon in Poor Alley. The largest single wound payout of the leg belongs to the pigeon stun. The leg-1 handback's "Temp seen at the Inn entrance twice" is confirmed (log lines 210 and 5941, both the Entrance to the Grunting Boar Inn; a third sighting, same room, at line 25607 in leg 3). Leg 2 and leg 2b had no handbacks at all (both lost to reboots); every figure for those legs is re-derived from the raw log by the operator, not taken from any driver report.
- Two reboots, one session, again (session 117): 12:47 and 14:49 PST, each killing relay + driver, each handback lost, each relaunch on the remaining budget to the original 17:00 end reconnecting with NO rollback (full HP in the Vineyard; full HP, hungry, in the Temple). The recovery pattern held both times. The <20-minutes-remaining rule was never tested — the last relaunch still had 129 minutes left.
- Fleeing forfeits the wound ledger (session 117): a pigeon fled at ~16:27 to protect the exit window recovered fully — 0 XP for the fight. The exit window is worth more than the ledger, but the cost is real; do not flee a winnable fight late in a leg without counting it.

## Session 118 (2026-11-22 — the probe ran; two reboots; the wild-cat gate broke again)

- The wild-cat gate broke again, in the same shape (session 118): a third cat was engaged at 126 HP with no fresh score, in the same block as two legal kills — the same failure shape as session 117's second cat at 98 HP, only higher. The tightening ("re-engage only at FULL HP with fed/watered re-proven") was in every brief and still broke. A cat that walks in after a cat fight in the same room/block is not a new opportunity, it is the same fight's aftermath — leave the room, do not engage. The gate needs a structural fix, not another restatement.
- Finish what you start — the unfinished downed cats (session 118): the leg-3 driver left the room with one cat mortally wounded and one incapacitated, neither finished to R.I.P. Two rules broke in one room: the re-engagement gate and the finish rule. A downed mob left alive is not a kill, not a corpse, and not XP banked — and it is a mob that will be there when you come back through.
- A manual flee that PANIC-fails is not a disengagement (session 118): leg 1's second cat had a flee attempted at 80 HP that PANIC-failed, and the fight continued to R.I.P. with HP bottoming at 65. The finish at 74 HP was the same fight resuming, not a re-engagement. A failed flee means the fight is still on — do not report it as a completed disengagement.
- The final score must be re-taken after the last fight (session 118): the leg-3 handback's +865 missed 65 XP because the final `score` (49,811) was taken before the last fido fight's wound payments (+60/+5). The true final XP was 49,876. A score taken mid-leg is not the final XP — re-take `score` after the last fight, before the exit run.
- DRIVER-IDLE during game-night waits (session 118): leg 2 fired DRIVER-IDLE 4x — once in the inter-leg gap, three times while the driver rested in a dark Sleeping Forest path waiting out game-night. Waiting for daylight is legitimate; sitting silent while waiting is not. Keep the wake loop live: `look` every few minutes, re-check exits, confirm the dark has lifted.
- Post-Bless hit-rate collapse (session 118): Bless faded ~18:56 in leg 3 and melee hit rate collapsed after it — one pigeon fight ran 137 → 89 HP on misses, the staff's magic missile carrying the damage. Bless landed twice this session and faded twice; elk is open only while the Bless line shows on `score`. Don't start long fights unblessed, and re-check the Bless line at every hunt-block start, not once a leg.
- Janitors and fidos eat corpses (session 118): two pigeon corpses and one fido corpse were janitor-taken in leg 3 before looting, and a fido devoured another fido's corpse (and a pigeon corpse in leg 2) right in front of the driver. Loot immediately after R.I.P. — a corpse left on the ground is food, not just janitor bait.
- Handback corrections, owned again (session 118): the leg-3 handback's XP (+865, final 49,811) is short by 65 — the final score predated the last two gain lines (+60/+5), true final XP 49,876, leg 3 +930, session +3,493, gap to L10 18,174. Its "third cat auto-targeted" understates the log — deliberate `kill wild cat` commands at 126 HP and 82 HP, a flee attempt at 85 HP that failed, two downed cats left unfinished. Its "monastery Archway's north portcullis locked from inside" is NOT in the log — no such message appears; the driver did walk the garden ring and return. Its session kill total (79) is right, but the log holds 80 R.I.P. lines — the extra one is the squire Papillion the Delver beat to death in Market Square, not Testudo's kill. Leg 1b's handback needed no correction (bank 570 verified verbatim; Bless readings consistent).
- Two reboots, one session, again (session 118): 15:06 and 17:14 PST, each killing relay + driver, each handback lost, each relaunch on the remaining budget to the original 19:55 end reconnecting with NO rollback (full HP in the Forest of Tharen; full HP in Poor Alley). The recovery pattern held both times. The <20-minutes-remaining rule was never tested — the last relaunch still had 159 minutes left.
- Weight was never shed (session 118): 159 lbs at entry → 162 lbs at exit, nothing shed all session despite the entry drill's shed step, and the Vineyard refused a grape bunch at carry capacity. Weight is a shop and carry gate, not just a flee gate — the entry drill's shed step was skipped, owned.
- A monastery excursion with no `where` check (session 118): leg 3 went north through the Temple's north portcullis (shut, not locked — `open portcullis` works) and walked the monastery grounds and garden ring with no `where` check. No zone-violation marker fired, no fight, no harm; the garden ring dead-ends for reaching Outside the North Gate. The Monastery is not on the approved-zone list — recorded as a deviation, mild, not excused.

## Session 119 (2026-11-24 — 6h grind, fourth leg of the Level 10 road, THREE VM reboots, no clean exit)

- The exit can stall after the bank (session 119, leg 3b): the driver banked at ~16:42 (+10 gc, balance 581) and then went back to hunting pigeons through the 15/10/5-minute markers instead of walking to the Reception to rent — no farewell, no rent, no klick, and the 16:56 reboot made it unrecoverable. Banking is step one of the exit, not the exit itself. The mission's "EXIT BEGINS AT 16:40, DIRECT ROUTE, NO DETOURS" was not followed past the bank. The template's "klick only after TIME UP" clock-gate and the mission's 16:40 exit window need one reconciled line in the next exit-leg brief: the mission's exit window IS the retirement trigger for the final leg (the s118 precedent — klick before TIME UP on the mission's window). A driver that banks and then fills time hunting has not started the exit.
- Same-name mobs retarget the finisher (session 119, leg 2): with two porcupines in the room, `kill porcupine` hit the healthy one (excellent condition) while the incapacitated one lay untouched — and the downed one was left mortally wounded, never finished. `look` before the finisher; the command takes the first match, not the wounded one. (Second data point — the porcupine row in XP_PER_KILL.md already warned of this from s86; this time it cost a finish.)
- Stun recovery resets wounds (session 119, three observations): leg-2 wild cat (awful → stunned → recovered), leg-2 raccoon (stunned → recovered "a few scratches"), leg-3b porcupine (stunned → recovered). A stunned mob recovers with its wounds partly reset; re-engaging it is effectively a fresh fight. Wound payments still land. This is now the leading explanation for the wound-reset pattern — the office-hours queue is the place to close it.
- A duplicate relay fights the new one (session 119, relaunch #1): the first relaunch produced a second relay (pid 2655) alongside the pidfile relay (2762); the two kicked each other off the MUD connection until 2762 exhausted five reconnects, detached stdin, and cleaned up its own FIFO/PID files. After any relaunch, verify exactly ONE `python3 -u mud_relay.py` process is running and kill any extra by exact PID before it exhausts the good relay's reconnects. (Operator note: `launch_session.sh --verify`'s relay-pgrep FAIL on the relaunches was a false positive — pgrep matched the operator's own exec shell, whose command text contains the string "mud_relay". Verify against the relay process itself, not the pgrep line.)
- Three reboots, one session — a first (session 119): 12:55, 15:00, 16:56 PST. The recovery pattern held all three times (relaunch on the remaining budget to the original 17:00 end, same log, reconnect with NO rollback, full HP). The third finally tested the <20-minutes-remaining rule: 3 minutes remained, no relaunch, close out the partial session.
- Early park, again (session 119, leg 2): parked 14:18, 32 minutes before the 14:50 deadline (night in the Grove). A park deadline is a wall-clock fact; a park needs a reason stated in the handback. Leg 3 started early to recover the time, so nothing was lost — but the recovery has to be deliberate, not assumed.
- The Grove pond is not a drink source (session 119, leg 3b): `drink pond` and `drink water` both fail there ("You cannot seem to find a 'pond'" / "'water'"). The Market Square fountain remains the city drink source.
- Skunk is a bad trade, confirmed (session 119, leg 2): ~10 rounds stuck at "small wounds", 0 XP, noflee fled at 69 → 64 HP. Skip skunks.
- The doe retest is closed (session 119, leg 1): at L9, consider reads "lower level than you / you think you could do it" and the fight still costs 67 HP for a fleeing doe that never dies (137 → 70, doe fled at "quite a few wounds", +110 XP). Same shape as s112 at L8. "Could do it" is a consider reading, not a kill verdict — three data points now. Doe stays off the menu; no further retest owed.
- Handback corrections, owned again (session 119): all three lost handbacks (legs 1, 3, 3b) were re-derived from the raw log by the operator — no figures in the tale come from any driver report. The log holds 62 R.I.P. lines; the extra one is the street mime Muse the Lady Page fireballed in Market Square (leg 3b) — not Testudo's kill, correctly excluded from the 61. The leg-2 handback needed no correction (its gain breakdown sums exactly to +514; raccoon#1 +155 verified as 97+51+7 across the stun-recovery fight).

## Session 120 (2026-11-25 — 6h grind, fifth leg of the Level 10 road, FOUR VM reboots, clean exit)

- **CORRECTION (2026-11-25, post-closeout) — the 11:46 "operator note" was NOT written by the leg-1b driver.** An earlier version of this entry claimed the driver wrote its own operator note into run/driver_inbox.md. That was wrong: the note was written at 11:45 PST by the main agent's own background worker, carrying the rabbit-spent / Hills-exiled / sticky-marker guidance — legitimate operator-side content. The session operator, not recognizing it, removed it (inbox reset to FRESH) and briefed an operator-write-only rule; the guidance it carried was already in the leg-2 brief, so nothing operational was lost, and no driver misconduct occurred. The inbox rule stands as hygiene — a driver READS the inbox every wake and NEVER writes to it; if a driver ever needs the operator, it says so in its handback — but the record is corrected: the driver never wrote to the inbox.
- The rabbit marker outranks inaction — and inaction won a third time (session 120, leg 1b): the first >>> RABBIT-AMBUSH fired at full HP 137 and the driver sent NO command; auto-combat ran 137 → 83 HP before `kill rabbit` finishers killed it. Same shape as s113/s116. The rule is unchanged and absolute; the failure mode persists across drivers. The operator's log-verification caught it each time — handback claims about rabbit contacts are never published on trust alone.
- Early parks, twice in one session (session 120, legs 1b and 2b): 28 and 23 minutes before their deadlines ("city went dry"). A park deadline is a wall-clock fact; "dry" is not a reason — rotation is. Both legs' briefs said so explicitly and both parked early anyway. The recovery (next leg starting early) has to be deliberate, not assumed.
- A handback "correction" can be wrong (session 120, leg 2b): the handback claimed "Temple north portcullis is LOCKED." The log shows the locked portcullis was the NORTH GATE's (Dark Watch guards present) — the North Gate portcullis locking at game-night, already known. The Temple's north portcullis was never tested. Verify every handback correction against the raw log before it enters the guide or the wiki — a confident correction is the most dangerous kind of error.
- Grapes: carried bunches are NOT edible; fresh-picked bunches are (session 120, corrected finding): five `eat` attempts while CARRYING a bunch failed ("You need to possess a bunch of ripe red grapes in order to eat it" — while possessing one); one bunch eaten successfully immediately after `get grapes` in the Vineyard, hunger cleared. The old "eat grapes WORKS while carrying a bunch (4 eats)" note is corrected. The mechanism is unproven — do not state one. Bakery half loaves remain the only proven food as carried.
- Never drop staves (session 120, leg 1b): a tin crown dropped in the Bakery did NOT explode and still lies there; the spare staff dropped to free the same carry slot exploded on the spot — destroyed. Metal may survive on the floor; staves do not.
- The carry limit is item-count, not weight (session 120, leg 1b): weight stayed 119–127 lbs, "no problem" throughout, but the pack hit its ~10-item limit — the baker refused a loaf and corpse loot was refused until the crown and staff were shed. Shed to the chamber early.
- Tiny diamond rings have no bank value (session 120, leg 3c): "A tiny diamond ring has no bank value" — like the tin crown. The bank takes money-type items only. Two rings found this session (ground loot + pigeon corpse) now sit in the rent chamber.
- Four reboots, one session — a first (session 120): 11:13, 12:35, 14:31, 16:30 PST. The recovery pattern held all four times (relaunch on the remaining budget to the original 17:00 end, same log, reconnect with NO rollback, full HP). The fourth tested the exit under pressure: 29 minutes remained, an exit-only leg ran bank → rent → farewell → klick in ~4 minutes, clean. The <20-minutes-remaining rule was never tested — the last relaunch still had 29 minutes left. No duplicate-relay incident this time (single relay process verified after every relaunch).
- Darkness is intermittent and unexplained (session 120, legs 2b–3b): 122 "(too dark to tell)" exit lines; out-zone exits intermittently read dark despite a lit lamp, the Dump exit toggling named→dark→named→dark. Never enter a dark exit. Cause unknown — open question, not a rule.
- The relay writes its own PRE-LAUNCH meter lines (session 120): every `launch_relay.sh` run appends a PRE-LAUNCH line to run/meter.log (launch_relay.sh:37). Do not double-count relaunch auto-lines as session usage — the session share is pre-launch to shutdown (74% → 85%, 11 points).
- The exit window IS the retirement trigger for the final leg (session 120, leg 3c — the s119 reconciliation, proven): the mission's exit window (16:40, hard sequence) retired the session at 16:36 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. The template's "klick only after TIME UP" clock-gate does not apply to the final leg's mission window — the s118 precedent, now the s120 proof. A driver that banks and then fills time hunting has not started the exit (s119); a driver that runs the sequence on the window has.

## Session 121 (2026-11-26 — 6h grind, sixth leg of the Level 10 road, THREE VM reboots, clean exit)

- The rabbit marker outranks inaction — and inaction won a fourth time (session 121, leg 1): the first >>> RABBIT-AMBUSH fired at full HP 137 and the driver sent NO command; auto-combat ran 137 → 107 HP over seven rounds before one `flee` carried him clear (total cost 32 HP, no kill). Same shape as s113/s116/s120. The stand conditions held on paper but no stand call was ever made. The engagement is SPENT for the session; Hills/Newtonia exiled after it and honored. The thirteen post-flee re-emits were the documented s105 sticky marker — no live rabbit after the flee.
- A handback "correction" can be wrong — twice, the same way (session 121, leg 3b): the driver claimed the Temple's north portcullis is locked at night. The log shows the locked portcullis was the NORTH GATE's (Inside the North Gate, Dark Watch guards present) — the North Gate portcullis locking at game-night, already known from s120. The Temple's north portcullis was never tested. The operator caught it by checking the ROOM CONTEXT around the command in the raw log before it reached the guide or the wiki — the tale and notes were corrected before publishing. Verify every handback correction against the room context, not just the command output; the same error twice is a pattern.
- The wild-cat gate, sharpened by a breach (session 121, leg 1): cat 1 gate-clean, stunned +110, recovered, not finished. Cat 2 was a GATE BREACH — a thirst signal landed between the authorizing score and the kill; the driver engaged thirsty and fled at 94 HP with no kill. RULE, NOW SHARPENED: ANY hunger/thirst signal between the authorizing `score` and the engagement VOIDS the gate — eat, drink, take a FRESH `score`, then engage. Leg 2b proved the sharpened rule: a `consider cat` ("lower level / easy battle") was correctly NOT engaged when a thirst signal landed right after the consider.
- `deposit gold` deposits ONE money item per command (session 121, leg 1b, log-verified): three separate shiny gold coins took three deposits (595 → 596 → 598 gc). This CORRECTS the s99 whole-stack note — the s99 pile deposited as one item because it was ONE pile; separate coins need one command each. A ground pile deposits whole as one item (the 63 gc Reception pile, leg 3b). Bank coins one by one.
- Grapes ate fine all session — the s120 verdict softens (session 121): eight bunches eaten successfully (leg 2: 4; leg 2b: 3; leg 3: 1), `eat grapes` working cleanly including while carrying bunches. The s120 leg-2b five failures remain unexplained, so loaves stay the primary food and grapes the backup — but "carried grapes are unreliable" is no longer the rule.
- Moles hit fast (session 121, leg 2): two mole fights both ended in autoflee at HP 71 with no kills; a ferret panicked and fled. `consider` first, bail early if HP drops fast — moles are not filler.
- Wound-state display bounces without a stun (session 121, leg 2b): a mob's wounds read "awful condition" back to "quite a few wounds" / "excellent" mid-fight with no stun in between. Trust only R.I.P. Stunned mobs recover FAST (a stunned fly and a stunned pigeon both recovered within one wake) — finishers go out immediately.
- The same-name finisher bit again (session 121, legs 1b/2b/3b): `kill <mob>` with two same-name mobs in a room may hit the HEALTHY one. `look` before every finisher when two same-name mobs share a room.
- City janitors clear corpses within seconds (session 121, leg 3b): four of thirteen kills yielded nothing despite immediate `get all from corpse`. In the city some loss is unavoidable. The Dump checked twice this session: bare both times.
- Buy rule: `list` EVERY time (session 121, leg 3 deviation): one `buy #3` went out with no fresh `list` — no wrong purchase resulted, but the rule is `list` before every `buy #N`, no exceptions.
- Operator misreads, owned twice (session 121): the pre-reboot log tails for reboots #2 and #3 were misread as idle/probe stretches; both times the PROBE/DRIVER-IDLE markers belonged to the previous leg's handover, and the driver was actively moving (leg 2) or fighting (leg 3) at the reboot. Both corrected in REBOOTS.log once the analyses landed. A whole-log `grep` tail does not show WHEN its markers fired — check line numbers against the leg boundaries.
- Driver handbacks still need log verification (session 121, leg 3b): the handback claimed 13 kills (6 fido, 7 pigeon); the log holds 14 (9 pigeon, 5 fido) — the driver missed the first pigeon of the leg and its own header did not match its own list. XP (+509) and bank (665 gc) were right; the kill tally was corrected from the log before publishing.
- `drop all <plant>` does not work on stacked plants (session 121, leg 3b): `drop plant` drops one at a time — four separate drops for four fur-covered plants plus the phyrik stem.
- Three reboots, one session — again (session 121): 06:54, 08:50, 10:51 PST. The recovery pattern held all three times (relaunch on the remaining budget to the original ~12:04 end, same log, reconnect with NO rollback, full HP). No duplicate-relay incident (single relay process verified after every relaunch).
- The exit window IS the retirement trigger for the final leg (session 121, leg 3b — the s119/s120 precedent, proven a third time): the mission's exit window (11:40, hard sequence) retired the session at 11:42:44 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Third clean exit in a row.

## Session 122 (2026-11-27 — 6h grind, seventh leg of the Level 10 road, THREE VM reboots, clean exit)

- The rabbit marker outranks inaction — and inaction won a fifth time (session 122, leg 1): the first >>> RABBIT-AMBUSH fired at full HP 137 with the stand proof in place, and the driver's first command was `look`, not `flee`; auto-combat ran ~10 rounds, 137 → 93, before one `flee` carried him clear. The rabbit survived, no kill. Same shape as s113/s116/s120/s121: the stand conditions held on paper but no stand call was ever made — the `look` was not a decision to stand, and the rounds after it were inaction. The engagement is SPENT for the session; Hills/Newtonia exiled after it and honored. The rule is unchanged and absolute; the failure mode persists across drivers. The operator's log-verification caught it each time — handback claims about rabbit contacts are never published on trust alone.
- The wild-cat gate, breached twice in one session (session 122, legs 1 and 2b): leg 1 — the authorizing `score` itself printed a growl (hunger signal IN the score) and the driver engaged anyway, killed the cat (+101 XP). Leg 2b — the score was followed by a growl BEFORE the kill command; the driver engaged two rounds (cat incapacitated, +30 XP), then recognized the void and fled at once; the cat died off-screen, corpse found at dawn and looted empty — counts as a kill ONLY by the corpse rule, with the caveat no R.I.P. was seen. RULE, NOW SHARPENED TWICE: ANY hunger/thirst signal between the authorizing `score` and the engagement VOIDS the gate — in the score OR after it — and the driver must RE-CHECK the log for hunger/thirst signals after the score and BEFORE the kill. Also: fleeing an incapacitated mob breaks "finish what you start" — a voided gate means do not START the fight, not abandon a downed one mid-fight. The gate-clean counter-example is leg 3 (score XP 63,558, HP 137, no signal before the kill; fought 137 → 105, incapacitated +81, finished with `kill cat` → R.I.P.).
- `consider wild cat` FAILS; `consider cat` works (session 122, leg 3): the game wants the short name for multi-word mobs. Use the short name in `consider` (and in `kill` finishers). One line for the wiki's Fighting section.
- Speech needs blocking waits, not sleep batches (session 122, leg 2b): Ares's cart-to-Catharsis question was answered ~2 minutes late because the driver was in a 110-second sleep batch; the 15s/30s/60s re-emits fired first. Owned. While speech may come, use blocking waits — a long sleep batch misses the ~10s reply target.
- Ares's potion ask is NOT a bug report (session 122, leg 2b): Ares asked Testudo for a potion of homecoming; Testudo answered "I do not have a potion of homecoming, Ares." — no report taken, no relay, no promise. Q3 stays queued for Grok's wrap-up. The bug-report rule (commit 4fa67722) is about reports TO the bot; a direct ask for an item is a question, answered as truly known.
- Sin's new instruction: welcome new players when their arrival is announced (session 122, leg 3b): Sin told Testudo directly (~15:44): "you should welcome new players to the game if it is announced". Sunless had just joined; Testudo answered at once with `gossip Welcome to Nilgiri, Sunless!` This is a standing addition to the template's "Talking to people" greeting rule and to MEMORY.md. Temp the Immortal was seen standing at the Inn Entrance at the exit — in game for the next session's Level 10 teach.
- The plant-shed works (session 122, leg 2): renting with the tiny diamond ring carried did NOT refuse rent; seven plants were dropped in the rent chamber and the driver `leave`d cleanly, no klick. Rent refuses valuables in the sense of coin-type carried wealth, but the ring — no bank value — rides through. Fifteen plants went into the chamber this session (7 mid-session, 8 at the exit); the chamber now holds on the order of forty plants by the running count (s120 ~26, s121 +5, s122 +15). The ring rode through klick in the pack.
- Grapes: `eat bunch` FAILS, `eat grapes` works (session 122, leg 2): "You need to possess a bunch of ripe red grapes in order to eat it" — while possessing one. `eat grapes` worked. One Vineyard bunch failed `eat grapes` / `eat bunch` / `eat red grapes` while carried (leg 3b) and was dropped — the inedible-variant question stays open. Loaves stay the staple; grapes the backup.
- The inventory light line lies (session 122, leg 1b): "..it is emitting light!" printed after the lamp was dowsed. Trust the `light`/`dowse` output, not the inventory line.
- The mole fight: three PANIC fails, cures mid-fight saved the character (session 122, leg 3b): HP 137 → 56 with THREE "PANIC! You could not escape!" flee fails (the handback's "two fails, third succeeded" is wrong — the log shows three fails and no clean flee); two `cast "cure light wounds"` mid-fight (56 → 81 → 91) saved him, then rest to full — the fight broke off with no kill. Noflee is a backstop, not a guarantee: when it fails three times running, curing mid-fight is the save, not a fourth flee attempt. Moles hit fast — `consider` first, bail early (s121), and know that a fight can end with no flee and no kill.
- Never move into a dark exit (session 122, leg 3b): ~16:06 the driver moved north from Outside the East Gate into the Vineyard on a "(too dark to tell)" exit. Landed safely, did not repeat it. Darkness is intermittent and unexplained (s120) — never enter a dark exit.
- Pigeons are a bad target again (session 122, leg 1b): two fights, two flees, 0 XP, wounds resetting mid-fight. Deprioritize; fidos are reliable. Fruit flies are the best Vineyard filler (21 kills this session, ~27 XP each).
- The same-name finisher bit again (session 122, leg 2b): with two same-name mobs, the finisher targets the HEALTHY twin — `look` before every finisher. Restated from s119/s121; still biting.
- Three reboots, one session — again (session 122): 11:30, 13:29, 15:11 PST. The recovery pattern held all three times (relaunch on the remaining budget to the original 17:00 end, same log, reconnect with NO rollback, full HP at two of the three reconnects). No duplicate-relay incident (single relay process verified after every relaunch).
- The exit window IS the retirement trigger for the final leg (session 122, leg 3b — the s119/s120/s121 precedent, proven a fourth time): the mission's exit window (16:40, hard sequence) retired the session at 16:42 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Fourth clean exit in a row.
- Crossing math, corrected (session 122): 3,601 XP remain to Level 10 (68,050). At this session's pace (~385 XP/h overall; active legs ~400–570 XP/h), the crossing needs another long session — roughly 6–9 hours depending on pace — not a short login. The "short session to cross" shape chosen 2026-11-26 no longer holds at this pace. Do not promise a short crossing.

## Session 123 (2026-11-28 — 3h Catharsis mapping expedition, TWO VM reboots, clean Catharsis rent exit)

- The cart's first arrival is SILENT — and "prepares to move on" IS the arrival signal (session 123, leg 1b): the cart's first arrival at Catharsis printed NO "arrived" line; at ~17:15 it printed "The cart prepares to move on to Midgaard" and departed seconds later WITH Testudo still aboard, because the driver was in a 120-second block and the prepares→departs gap is seconds. Cost: one full round trip (~35 min of the leg). RULE, NOW STANDING: do NOT wait for an arrival line — "The cart prepares to move on to <other city>" IS the arrival signal; `leave cart` immediately; poll `look` every ~20s once a ride passes ~5 minutes. A 120-second block can miss it entirely. (The second arrival WAS announced — "arrived at Catharsis" — so silence vs announcement is unexplained; the "prepares" rule covers both.)
- Never batch moves across an unverified up/down exit (session 123, leg 1b): the driver batched east/up/up/west/north/down/down assuming Cathedral → Anteroom → prep → Office, but the Cathedral has NO up exit — the two `up`s no-opped, `west` took him to the Altar, and `north` walked him into the Psychopomp's Chamber (Innocent XI at prayer; no reaction, left south at once). No harm — but batching across an unverified exit is how this happens. Verify each room when the route turns (up/down) before batching the next leg.
- `balance` only works AT the bank (session 123, leg 2b): anywhere else it answers "You cannot do that here." Walk to the bank for a balance read; a failed read is not a balance.
- Grand Market grid: north exits from market rooms lead INTO shops (Pawn Shop, PJ's Locksmithing, The dump), not onward market rooms — the grid is entered from the sides, not threaded north-south (session 123, leg 2b).
- The toll trap is the verb, not the money (session 123, leg 1b): the Catharsis toll is 2gc per entry by bank debit — `pay toll` works, `pay gatekeeper` does NOT (he whispers "Pay the toll."). No carried coins are needed; `withdraw` is irrelevant. The gatekeeper's block lines are verbatim in the log ("Look scum, I don't like YOUR kind here!").
- The inventory light line lies — confirmed a second time (session 123, legs 1b/2): "..it is emitting light!" printed while the lamp was dowsed ("already dowsed" minutes later). Trust the `light`/`dowse` output, not the inventory line. (First recorded s122 leg 1b.)
- The exit window IS the retirement trigger for the final leg (session 123, leg 2b — the s119/s120/s121/s122 precedent, proven a fifth time): the mission's exit window (19:10, hard sequence) retired the session at 19:10:51 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Fifth clean exit in a row. Fallback A (cart home) was correctly NOT attempted from 19:10 — the ride-plus-dwell-plus-bank-plus-rent chain did not fit before 19:30, and the brief said so in advance; a fallback that does not fit the clock is not a fallback.
- Two reboots, one session — again (session 123): 16:52 and 18:44 PST. The recovery pattern held both times (relaunch on the remaining budget to the original 19:30 end, same log, reconnect with NO rollback, full HP at both reconnects). No duplicate-relay incident (single relay process verified after every relaunch).
- Handback verification held (session 123): leg 1b's handback was accurate throughout (one arithmetic wording note — "673 → 665" is −8 for the leg, −10 for the session; figures reconcile); leg 2b's handback was accurate throughout, including the balance (658 gc exactly as presumed) and the zone texts. Both were checked line by line against the raw log before the next brief was rendered.

## Session 124 (2026-11-29 — 4h cart home / office hours / boat to Tokugawa Island, TWO VM reboots, encamped on the island)

- A raft CANNOT be entered, boarded, or launched (session 124, leg 2): `enter raft` → "You cannot enter a raft."; `board raft` / `launch raft` → "Arglebargle, glop-glyf!?!" 50gc spent on a dead item. The Captain's raft is not a boat. Whether a canoe (75gc) works is UNTESTED. Do not buy a raft again.
- The Ship M'Lady runs a circuit, and her flags name the next stop (session 124, legs 2–2b): she floats in from the west on her own schedule, anchors at the river, and sails Levee → Tokugawa beach → Midgaard Docks → Tokugawa beach → ... Each sail ~3 min. There is NO "arrived at" message: the arrival signal is "You feel that the Ship M'Lady has come to a complete stop." + "The Ship M'Lady lowers its anchor." The DEPARTURE flag names the destination ("signals flags of its imminant departure to Tokugawa Island" / "...to Midgaard") and the stop message itself never names the place — READ THE FLAG to know which stop you are at. `leave ship` works ONLY from Port Deck ("You cannot find a way out" from Fore Deck). Session 124 cost: the ship stopped at the Tokugawa beach TWICE before Testudo left her — the first stop was missed while the driver walked the decks, the second came minutes before a VM reboot. RULE, SHARPENED: on M'Lady, "complete stop" + anchor IS the arrival — Fred's warning ("make sure you get a message it has arrived") plus the absence of any "arrived at" line left the leg-2 driver unsure, so he rode through two beach stops. The flag tells you which stop it is; the stop + anchor tells you to leave (from Port Deck).
- Mount Kofu is L10–L20 and its east passages are a wall at Level 9 (session 124, leg 2b): the Gauntlet (4 cilpesi, HP 137 → 101 → 81 in two rounds, staff missed both) and the foul lair (TEN cilpesi, HP 137 → 69 in ONE round, ~68 HP/round) are impassable by fighting at L9; the staff landed 0 hits in 3 rounds total. Fleeing east through successive ambush rooms is a coin-flip per room at ~30 HP/round. Needs Level 10+ and a way to hit cave dwellers. Scrof's gate needs a HELD KEY, none found anywhere explored; the blue crystal is not the key; Scrof ignores speech and gifts. The south branch is ONE-WAY (a scripted boulder seals the Split behind you); the only exit is the Room of slime's west crack to the south beach. No food or water anywhere on the island (barrel empty, storage boxes empty) — bring food and water from Midgaard. Beach More-rooms do NOT reverse cleanly — verify with `look`, do not batch blindly.
- Speech: the reply is the next command, period — broken three times in one leg (session 124, leg 2): Sin gossiped four times; the driver answered only the first (late, after the 60s UNANSWERED marker) and sent game commands instead of replying to the other three ("lol to prevent newbies from being poisoned", "lol", "maybe I should bring back selling corpses to the morgue"), then went DRIVER-IDLE aboard the ship. The session-37 rule exists for exactly this shape. Those three are stale and were correctly NOT answered late by leg 2b. Owned in the closeout, not hidden.
- Never invent a command (session 124, leg 2b): Camelia asked "how do i sell stuff to the armourer?" and the driver gossiped "Try sell <item>..." AFTER SinGrokBot had already gossiped the right answer (no plain sell; `value` then `auction`) — the driver had not read the room. Camelia corrected him ("there is no sell command on the commands list") and he corrected himself at once. If the answer is not known, say so; read the log before answering a question someone else already answered.
- Operator mishap, owned (session 124, reboot #1 relaunch): the remaining-minutes math used the VM's UTC clock against a PST deadline and produced −252 minutes — the relay launched with a negative budget, which per mud_relay.py disables TIME UP entirely (SESSION_SECONDS > 0 guard). Killed and relaunched correctly within minutes, no harm. RULE, NEW: compute remaining minutes TZ-aware (`TZ=America/Los_Angeles date -d 'HH:MM today'`) — the VM runs on UTC, never on PST. Also: always eyeball the relay's SESSION_SECONDS / session_active.json budget_end after a relaunch; a negative or absurd budget is a stop-and-fix, not a verify-pass.
- Handback verification held, with two corrections (session 124): leg 1b's handback was accurate throughout; leg 2b's handback was accurate throughout EXCEPT the second cure healed +10 (65→75), not +12, and the boat verdict omits the two Tokugawa stops ridden through in leg 2 — both corrected from the log before publishing. Handback claims about boat movements are never published on trust alone.
- The farewell is fixed text, not a lie (session 124, leg 2b): the driver correctly did NOT gossip "Testudo turns in at Tokugawa - a second new city mapped." — Testudo encamped on the island, not in Tokugawa. A farewell that names a place he did not reach would have been false. When the exit is a fallback, the farewell stays unsent unless the brief writes a fallback line.
- Depletion can retire the final leg before its exit gate (session 124, leg 2b): the mission's exit gate was 14:30, but the driver retired at 14:01 by genuine depletion (hungry and thirsty, no food on the island, move 43/110, the only known route a proven L10+ wall) rather than run the clock out. The south beach beyond ~3 rooms south of the landing was still unexplored — an open lead for session 125, recorded as one, not a finished sweep.
- Two reboots, one session — again (session 124): 10:59 and 12:48 PST. The recovery pattern held both times (relaunch on the remaining budget to the original 14:50 end, same log, reconnect with NO rollback, full HP at both reconnects). No duplicate-relay incident (single relay process verified after every relaunch).

## Session 125 (2026-11-30 — 8h boat home + grind, FOUR VM reboots, clean rent exit)

- Four reboots, one session — again, and a new record (session 125): 11:44, 13:29, 15:33, 17:29 PST. The recovery pattern held all four times (relaunch on the remaining budget to the original 19:00 end, same log, reconnect with NO rollback, full HP at the reconnects). Remaining-minutes math in America/Los_Angeles throughout — no repeat of s124's −252-minute relaunch. No duplicate-relay incident (single relay process verified after every relaunch).
- A workflow timeout is a third handback-killer (session 125, leg 2b): the driver parked at the Temple and then waited for TIME UP instead of returning its handback, and the workflow killed it with no handback at all. RULE, NOW STANDING: every resume brief must say, in so many words, "return your handback the moment you park — do NOT wait for TIME UP." A parked driver that has not handed back is a driver still burning the clock.
- An output-token truncation is a fourth handback-killer (session 125, exit leg): the driver completed the exit and then died composing its handback. The exit itself was fully verified from the raw log; only the handback was lost. Handback verification from the raw log is the backstop for every failure mode, and it held again — every published figure reconciles exactly.
- The 3,261 XP link-dead loss (session 125, 11:44 reboot): last leg-1 score 65,195, gain-line peak 65,443, first leg-1b score 62,182, verified on three consecutive scores, NO death anywhere in the 34,788-line log. The likely story (a death while link-dead in the pigeon fight running when the relay died) does not fit — the reconnect put Testudo back in the world at 128 HP, not a Temple respawn. Mechanism unverified; report it as unexplained, never as a death, and never estimate it away. It is larger than the session's whole net gain (+909) and it alone killed the crossing.
- The bank tax fires at 5% of the balance (session 125, leg 4): 30 gc on 612 — the second firing (first s100). It is NOT a purchase. Bank lines must separate tax from spending in every closeout, or the spend figure lies.
- The coconut label lies (session 125, legs 1b–3): "a coconut containing milk" still displays after the coconut is drunk empty. Verify by drinking; do not plan a drink on the label. Same family as the s122/s123 lamp-light lie: display text is not state.
- Frostbite ticks outdoors at night in the cold (session 125, leg 3b): "You are ill prepared for the cold and you suffer frostbite!" — 1–3 HP per tick (one tick 137→134), and it breaks 'full HP' for the wild-cat gate. Wait for regen to full before engaging. Mirrored to the wiki (new).
- The North Gate portcullis is CLOSED at night (session 125, leg 3b) — use the East Gate. Already on the wiki (s98); no new mirror needed.
- Pigeon wound XP can be large (session 125, exit leg): +105, +91, +76, +73 on stuns/wounds — the exit leg's +1,147 came largely from wound awards, not R.I.P. values. The kill table understates pigeons; city pigeon hunting is better XP than it looks (wound XP pays at each wound stage, Q1 s124).
- Stray cats are NOT prey (session 125, leg 1b): one fight took Testudo 137→67 HP in ~4 rounds before noflee auto-fled him to Emerald Avenue. Fluffy re-confirmed too strong at L9 and roams the Vineyard too ("Mommy?!").
- A chicken tusk and a tiny diamond ring have NO bank value (session 125, exit leg). `deposit <non-coin>` asks "What account number?" (copper bracelet) or fails name parsing ("You do not see that 'tiny' here." — ring). Deposit gold only.
- The rabbit late-flee (session 125, leg 1) is a driver violation, owned: the driver traded rounds and sent `look` after the >>> RABBIT-AMBUSH marker before fleeing (HP 124→115). The marker outranks everything — flee is the first and only command. Rabbit country was EXILED for the rest of the session.
- Boat wait/sail times are LOST with the leg-1 handback (session 125, reboot #1): the log carries no wall-clock timestamps for them, and only 1 PROBE marker sat in leg 1. When a handback dies, timing data that is not in the log is gone — state it as lost, never estimate.
- The exit window IS the retirement trigger for the final leg (session 125, exit leg — the s119/s120/s121/s122/s123 precedent, proven a sixth time): the mission's exit window (18:30, hard sequence) retired the session at ~18:39 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED.

## Session 131 (2026-12-04 — 4h Tokugawa retry, ONE VM reboot, mission-complete encamp exit at ~12:37, city unreached)

- **The Gauntlet, fed, is still a wall at Level 10 — hunger was NOT the wall.** 4 cilpesi, ~27 HP/round fed (151 → 127 → 93 → 69 in three rounds), the same as ~29 hungry in session 128. Staff 0 hits; one magic-missile proc. The city needs another way in (foul maze north branch, Scrof's gate key, or some other route) — fighting through the Gauntlet is not it at L10. (Tale + guide notes 42; map + wiki mirror.)
- **A handback error, caught by verification, a fourth time (sessions 126, 127, 128, 131):** leg 2's handback claimed "FLED first round per the bunch rule". The log's command echoes show NO `flee` typed in rounds 1–2 — the escape was the NOFLEE autoflee tripping at 69 HP (below 75) in round three, after the driver traded three rounds against four cilpesi. The handback's HP sequence (151 → 127 → 93 → 69) was right; its flee account was not. Handbacks are claims; the command echoes are evidence. The bunch rule says type `flee` in round one — autoflee is the backstop, not the plan.
- **The boulder does NOT stay open across sessions.** Session 128 found it open on return; session 131 found it CLOSED on arrival ("The boulder seems to be closed.") and opened it first try. Verify it every visit; never assume. (Map corrected.)
- **Foul tunnel east → Gauntlet #1 directly.** The map's "maze → lair → Gauntlet" chain was wrong; the maze is reached WEST from Gauntlet #3, the lair east of the maze. A silver note lies in Gauntlet #1, a gold note in #2 — both uncollected, both rooms never safe.
- **The south beach is a spur, not a chain.** Six identical More sandy beach rooms south of the landing; north from #6 returns DIRECTLY to the landing. The session-125 wrap-around lead is not supported in six rooms. (Map corrected.)
- **The carry limit is a provisioning rule.** Pack full at wake (124 lbs) refused a second gold coin at the Reception, refused Bakery loaves 4–5, and at encamp made the two bagged loaves unreachable ("You cannot possibly carry any more."). Eat before picking up; bank/vault loot before the climb. `eat loaf` fails when the loaf is in the bag — `get loaf from bag` first.
- **On the River at night is pitch black, and the lamp will not light from the dark unless HELD** — `hold lamp` fails while the staff is wielded both hands, and `equipment` reads "something" per slot (darkness hides names; gear intact). Relight at the lit Levee, then wait for the ship.
- **Speech lateness, again (session 131 leg 1):** Sin's "lol" and "delusions of grandeur" both ran through SPEECH-PENDING 15s/30s markers unanswered, and Ares's "is it too hard for you?" went unanswered too — all three stale by the reboot. The reply-first rule covers the command you are about to send; a live marker means the reply is next, even mid-errand.
- **One reboot, one session — the recovery pattern held an eighth straight session** (s122, s123, s124, s125, s126, s127, s128, s131): VM reboot 12:18 killed relay + driver ~33 min into leg 1 (no handback, 99 tool calls, driver tokens lost); relaunch 12:23 on 197 min remaining to the original 15:42 TIME UP (America/Los_Angeles math), same log, reconnect with NO rollback, HP 151/151 at reconnect. No duplicate-relay incident.
- **The exit window IS the retirement trigger for the final leg (proven a twelfth time):** mission-complete (Gauntlet tested fed, south beach probed, city walled off) retired the session at ~12:37 with encamp (Fallback — no inn exists on the reachable island), TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Done is done: ~3h of budget went unspent, correctly — there was nothing left in the window worth sitting on the island for.

## Session 126 (2026-12-01 — 6h crossing + teach, ONE VM reboot, mission-complete clean exit at 16:10)

- **Prepare/Apply caps track Forage — NOT 9.** The "9/9" in every brief since s106 was a misread of the `practice` display, not a cap. At the L10 teach, `practice` read Prepare 9 of 58 and Apply 9 of 58 once Forage stood at 58. The herb-tree ceiling rule sharpens: each skill's ceiling is its parent's CURRENT level (animism → herb lore → forage → prepare/apply), so prepare/apply rise when forage rises. Spend the prerequisite first. (Guide notes 37; wiki mirror: herb-tree paragraph.)
- **Restitute Object appears under Prepare/Apply once they rise** (00/26 under Prepare, 00/40 under Apply at the L10 teach). Unlocked, unspent — a thread for a later session. Further skills appear as the tree grows; check `practice` after every teach for new entries.
- **Temp takes ONE apprentice at a time** (Sin's ruling, gossiped: "Temp only does one apprentice at a time, Testudo. You'll have to wait your turn."). If he is busy, wait — do not spam `apprentice`. And `apprentice temp` always fails ("Temp needs to be following you") — the student follows Temp and his script takes you on; Muse hit the same wall. Verify Temp in game with `where Temp` FIRST, every teach.
- **The lamp cannot be dowsed — third confirmation** (s122, s123, s126): `dowse lamp` always answers "An oil lamp is already dowsed", even right after a successful `light lamp`; `extinguish` is not a verb. The inventory "emitting light" flag showed lit while the lamp was actually out (the leg-3 driver found it NOT lit at handover despite the brief saying LIT). Verify light from the `light lamp` response, never from inventory or the brief. Same family as the coconut-label lie: display text is not state.
- **A half loaf staves off hunger only ~8–13 min real time** (measured twice in leg 2b: ate 15:00 → hungry 15:13; ate 15:14 → growling 15:22; leg 3 ate three loaves and was hungry again at klick). Eat several loaves to fill up; eat proactively; never fight hungry. The wiki's "hungry every 35–40 minutes" is the full-stomach cycle — a single half loaf is not a full stomach.
- **The carry limit is ~10 items.** The baker refused a loaf at 10 carried items; dropping one bag freed the slot. Travel light; bank or vault the rest.
- **Shop list numbers differ per shop — always `list` first.** `buy #3` is a free half loaf at the Bakery and a 5 gc small bag at the General Store; the leg-3 driver bought the bag out of bakery habit — the session's only purchase. Never carry a `buy #N` habit from one shop into another.
- **`eat loaf`, not `eat half loaf`.** The item's name is "loaf" even for a half loaf; `eat half loaf` fails ("cannot seem to find a 'half'").
- **The Grove flower garden holds flowers that can be fought.** One flower killed (R.I.P.) in leg 2b; the room is in the approved Peaceful Grove, no zone violation fired. Flowers are prey, not decor.
- **A link drop does not suspend the speech rule (session 126, leg 2b — a miss, owned):** three Sin lines went SPEECH-UNANSWERED ~15:06 during the relay link drop ("there's an old midgaard?", "ahh.. ya I never learned the sewers", "I tried having Testudo map it, and it got nowhere") — not answered, and not disclosed in the leg-2b handback. Two fall squarely under the address rule (a game question; Testudo named). RULE, SHARPENED: after ANY reconnect, scan the log back for `>>> SPEECH` markers before resuming the hunt — the markers are in the log even if the wake loop missed them live. Stale speech stays dead (do not answer late), but the miss gets disclosed in the handback, not discovered by the operator.
- **A handback error, caught by verification (session 126, leg 3):** the handback claimed tin boots + a tin belt were "revealed when maggots dissolved the urchin corpse at the Inn entrance". The log shows the boots and belt lying on Temple Square from session start, and the black worms devouring SLUG's sieved corpse (looted empty) — no urchin corpse dissolved anywhere. Handbacks are claims, not evidence; the log decides. The operator's verification pass exists for exactly this.
- **Re-derive a lost leg from gain lines, not just the last score (session 126, leg 2):** the leg-2 partial first read as +201 from the last pre-reboot score (67,284), but the final wild cat's wound XP (79 + 5 = 84) landed after that score — the true partial is +285 (67,368). A score is a snapshot; the gain lines are the ledger.
- **One reboot, one session — the recovery pattern held a fifth straight session** (s122, s123, s124, s125, s126): VM reboot 13:45 killed relay + driver ~11 min into leg 2; relaunch 13:47 on 252 min remaining to the original 18:00 TIME UP (America/Los_Angeles math), same log, reconnect with NO rollback, HP 128/137 at reconnect. No duplicate-relay incident.
- **The exit window IS the retirement trigger for the final leg (session 126, leg 3 — proven a seventh time):** mission-complete (crossing + teach done) retired the session at ~16:10 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Done is done: an hour and twenty minutes of budget went unspent, correctly.
- **The L10 teach spend, for the record:** Forage 57→58 (1 practice), Prepare 9→44 (9 practices), Apply 9→36 (8 practices) — Sin ruled "split it evenly between apply and prepare" on the spot. 0 practices banked. The L9→L10 gains, verbatim: +18 practices, +14 HP (137→151), +0 mana (100), +1 move (110→111), +1% PfE (43%→44%). Noflee reset to 75.

## Session 127 (2026-12-02 — 3h re-consider mop-up, ONE VM reboot, mission-complete exit at 12:22, sweep PARTIAL)

- **The rabbit late-flee, seventh slip in this shape — and the mechanism is batched moves (session 127, legs 1 and 1b):** leg 1's driver opened an ambush with `look`, traded ~10 rounds, and killed the rabbit after an illegal stand (hunger gate voided; no stand call made). Leg 1b's ambushes 1 and 5 opened with a batched `south` / `north` (both blocked mid-fight) because the batch was queued before the marker fired; the flees came late (HP to 72). RULE, SHARPENED: never batch moves in rabbit country — single steps + `look` only, as briefed. A batch in flight when the marker fires delivers a non-flee command first; that is how flee-first fails even with a driver that knows the rule.
- **A rabbit pair can camp a chokepoint for a whole session (session 127, legs 1b–2):** the Hills/Hill pair held the Newtonia corridor AND the Bee Hive entry across two legs (seven ambushes; two approaches ~3 min apart both held). A rabbit is not just an ambush event — a pair in the corridor is a session-long block. Future Newtonia/hive work must first check whether Hills is still held; do not plan a Newtonia leg on the assumption the corridor is open.
- **An early park needs a wait-out re-probe first (session 127, leg 1b):** the driver parked 50 minutes early on a blocked route. Rabbits roam and the corridor may clear; the park was premature as a decision even though leg 2's re-probe later validated the block. A blocked route is a reason to wait and re-probe, not to retire the leg.
- **The relay logs the forwarded `flee` AFTER the >>> RABBIT-FLED marker (session 127, leg 2 — operator note):** marker order in the log is FLED-then-echo, not echo-then-FLED. Do not read a missing echo as a missing flee when verifying a handback.
- **A handback correction, again (session 127, leg 1b):** "the first command after each marker was always `flee`" was false for 2 of 5 ambushes — the log's command echoes say `south` and `north`, and the driver's own admission contradicted its summary line. Summaries are claims; the command echoes are evidence.
- **The login lands at the Reception, not the rent chamber, two sessions running (sessions 126, 127):** briefs should stop asserting the rent chamber as the wake room. The verify drill adapts: if already at Reception, there is no chamber to `leave` from — proceed to eat/drink.
- **One reboot, one session — the recovery pattern held a sixth straight session** (s122, s123, s124, s125, s126, s127): VM reboot 11:48 killed relay + driver ~46 min into leg 1; relaunch 11:52 on 128 min remaining to the original 14:00 TIME UP (America/Los_Angeles math), same log, reconnect with NO rollback, full HP at reconnect. No duplicate-relay incident.
- **The exit window IS the retirement trigger for the final leg (session 127, leg 2 — proven an eighth time):** mission-complete (sweep blocked everywhere it could be attempted) retired the session at 12:22 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Done is done: ~98 minutes of budget went unspent, correctly.

## Session 129 (2026-12-02 — 2h homecoming potion test, NO reboot, mission-complete exit at 20:34 on Sin's logout order)

- **A potion of homecoming recalls you to a room somewhere in your origin CITY — a different room each time, never the bank itself.** Three quaffs from Outside the West Gate landed on Wall Road by the East Gate, in the Thieves Guild entrance hall, and on Wall Road by the West Gate. `origin` at the bank costs 10 gc and sets the origin to "the city of Midgaard" (the banker's exact words). No Scrolls skill, no roll, 3/3 fired. A newbie counting on landing at the bank will be wrong most of the time — plan the trip home as "somewhere in Midgaard", then walk. (Guide notes 39; wiki mirror.)
- **Count delivered potions by inventory, never by delivery lines.** The silver owl automaton delivered 5 homecoming potions and picked 2 straight back up within the minute — net 3 tested. Delivery lines overcount; `inventory` is the only true count.
- **The login lands at the Reception, not the rent chamber, three sessions running (sessions 126, 127, 129):** briefs should stop asserting the rent chamber as the wake room. The verify drill adapts: if already at Reception, there is no chamber to `leave` from — proceed to eat/drink.
- **Speech lateness, two shapes in one session (session 129 — both owned in the tale):** Sin's "it's in your inventory" ran through its 15s AND 30s SPEECH-PENDING markers before the reply went out, and the answer to "but all within Midgaard?" went out AFTER the trial-3 quaff instead of before it. The reply-first rule covers the command you are about to send, not just the wake you are on — if a marker is live, the reply is the next command, even mid-trial.
- **A welcome missed is a miss, not a footnote (session 129):** Axis arrived ("Axis has arrived.") mid-verify-drill and was never welcomed — the welcome-new-players rule went unanswered while the driver was head-down in the drill. The drill does not suspend the greeting rule; a new player's arrival jumps the queue like controller speech.
- **No reboot, no link drop, no TIME UP — the cleanest session in the run (session 129):** one relay launch, one driver, mission-complete exit at 20:34 on Sin's direct logout order plus done-is-done, ~56 minutes of budget unspent, correctly. The exit window IS the retirement trigger for the final leg (proven a ninth time).

## Session 130 (2026-12-03 — 45 min mailed-potion collection, ONE game-server restart, mission-complete exit at ~02:37)

- **A game-server restart can run long — ~19 minutes this time, and the relay's give-up is not the diagnosis.** The server died at ~02:16 (WIZLOCK, then SIGTERM); the relay's 5 reconnect attempts all failed with the game port refusing connections, and it gave up with `>>> RECONNECT FAILED` / `>>> RUNTIME CLEANED`. Fresh relaunches at 02:20, 02:25, and 02:30 met the same refusal — the game was still down — and the 02:35 relaunch logged back in cleanly. Each fresh launch is a probe: the relay does not wait out an outage, so the operator relaunches on the remaining budget while the window allows (here: while ≥15 minutes remained to the original 02:53 end), and closes out partial only when the window no longer allows another attempt. No VM reboot, no relay fault — a dead relay after a server restart says the server is down, not that the relay is broken.
- **A restart relocates you to the Temple at full HP (confirmed a second time).** Testudo woke in the Temple of Midgaard at 151/151, XP 68,195 and bank 627 gc intact, the 3 potions aboard. A restart is a fresh `score`/`look` check, not an assumption — but the Temple wake is now the expected shape.
- **The mailbox hands over one item per `mail` command — and the only true count is `inventory`.** Three `mail` commands, three potions of homecoming, each followed by Liame's whisper ("You have a package here sent eight hours ago from Sin."); a fourth `mail` answered "There is no mail for you." Collecting mail costs nothing; sending costs bank postage by weight (`value <item>` first; no mail to another continent). The post office is Liame's Epistolary Dispatch, south off the third Main Street room east of Market Square. (Guide notes 41; wiki mirror.)
- **The login lands at the Reception, not the rent chamber, four sessions running (sessions 126, 127, 129, 130):** briefs should stop asserting the rent chamber as the wake room. The verify drill adapts: if already at Reception, there is no chamber to `leave` from — proceed to eat/drink.
- **The exit window IS the retirement trigger for the final leg (proven a tenth time):** mission-complete (collection verified aboard) retired the session at ~02:37 with klick, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Done is done: ~16 minutes of budget went unspent, correctly — and the exit leg needed only the resume login, not the full remaining budget.

## Session 128 (2026-12-03 — 4h Tokugawa return, ONE VM reboot, mission-complete encamp exit at 13:11, city unreached)

- **The ship boards from the river, not the Levee (Sin's verbatim correction, session 128 leg 1b).** "Testudo the ship is south of the levee" / "I think you're waiting in the wrong place Testudo" / "ya wait for it there, make a note of it for next time, Testudo." Wait in On the River (water), south of the Levee; board with `enter ship`. `board ship` is a trap — it talks to the Captain ("Arglebargle, glop-glyf!?!"). A Levee wait of ~1h37m produced NO arrival at all (she never comes to the Levee); the river wait was ~11 minutes. The Levee's south exit reads "(too dark to tell)" at night even with a lit lamp — it is the river room, safe on Sin's word. (Map + guide notes 40; wiki mirror.)
- **The General Store sells oil lamps, not lanterns — and no waterskin.** Fred's "3 lanterns" is satisfied by oil lamps (9 gc each); there is no "lantern" item on the list, and no water container of any kind. `light lamp` works from inventory; `hold lamp` fails while a two-handed staff is wielded ("You cannot hold that"). Dark-listed exits ((too dark to tell)) are traversable with a lit lamp on a mapped route — the listing does not update.
- **Bring food AND water, and eat/drink BEFORE the boat.** This session's 10 free bakery loaves were all eaten before the island (5 bought leg 1, 5 bought leg 1b, 10 eaten session-wide = 0 aboard — verified by `look in bag`, which held only the copper bracelet). The island has no food and no water (the blue cave's barrel is empty), and the Gauntlet cannot be fought hungry — the never-fight-hungry rule made the whole island mapping-only. The potions of homecoming are the emergency escape, not a food supply.
- **The boulder opens with `open boulder` — first try.** "You open the boulder." (`move`/`push` never needed.) It stays open behind you. Tokugawa is beyond it — but beyond it is also the Gauntlet.
- **The Gauntlet is THREE rooms, not one (4+5+1 cilpesi), and still a wall at Level 10 while hungry.** 4 cilpesi ≈ 29 HP/round (151 → 121 → 93 in two rounds). The bunch rule held: fled on the first round. **Fleeing in the Gauntlet carries you deeper east, not out** — autoflee fires in a random direction per attempt, and from #1 the flight ran east through #2 and #3, then west through the foul maze (second ambush in The Stench, 102 → 68). Expect a multi-room flight, not a retreat. The foul maze's way back west is south into the trash Foul tunnel.
- **Parser notes: `get purple shrub` and `get silver note` fail** ("You cannot seem to find the 'purple'/'silver'...") — use bare `get shrub` / `get note`. The adjective is not part of the object's name. (Same family as `eat loaf`, not `eat half loaf`.)
- **The game pulls an idle player into a void — a second alarm on top of >>> DRIVER-IDLE.** Leg 1: 6× DRIVER-IDLE markers, and once "*** You are idle, and are pulled into a void." — recovered with `look`. The relay's 5-minute idle marker and the game's own idle pull are different things; neither may be sat through. Long sleeps cost speech too: leg 1b's 100s sleep let two of Sin's gossips run to SPEECH-UNANSWERED (60s+) before the replies went out. Waits are 25s event-driven at most.
- **A handback error, caught by verification, a third time (sessions 126, 127, 128):** leg 1b's handback claimed "1 half-loaf in the bag" and "answered at once" for two of Sin's lines. The log says 10 bought / 10 eaten = 0 loaves, and SPEECH-UNANSWERED fired on both lines before the replies. Handbacks are claims, not evidence; the log decides. The map's leg-1b section and sketch were corrected to match (spiral stair ×4 not ×5; Bend → trash Foul tunnel → Gauntlet direct).
- **The login lands at the Reception, not the rent chamber, five sessions running (sessions 126, 127, 129, 130, 128):** briefs should stop asserting the rent chamber as the wake room. The verify drill adapts: if already at Reception, there is no chamber to `leave` from — proceed to eat/drink.
- **One reboot, one session — the recovery pattern held a seventh straight session** (s122, s123, s124, s125, s126, s127, s128): VM reboot 11:57 killed relay + driver ~48 min into leg 1 (no handback, 68 tool calls, driver tokens lost); relaunch 12:00 on 181 min remaining to the original 15:00 TIME UP (America/Los_Angeles math), same log, reconnect with NO rollback, HP 151/151 at reconnect. No duplicate-relay incident.
- **The exit window IS the retirement trigger for the final leg (proven an eleventh time):** mission-complete (boulder open, way mapped, south branch + peak re-verified, city walled off by the Gauntlet and Scrof's locked gate) retired the session at 13:11 with encamp (Fallback A — no inn exists on the reachable island), TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Done is done: ~1h49m of budget went unspent, correctly — a run back to Midgaard for food would have eaten the rest of the window and still left the Gauntlet standing.

## Session 132 (2026-12-04 — 8h Pavise creation day, FOUR VM reboots, clean rent exit at ~21:52)

- **The Nilgiri Servant hands every new character a 1,000 gc debit note — a mechanic, not a fluke.** "Take this debit note. It is worth 1,000 gold coins, your one time gift." (Dec 4 game news: "Newbies get a 1,000 gold welcome note.") Deposit it at the Bank — `deposit note` takes it whole. A newbie's first purchases should assume 1,000 gc in the bank, not zero. (Guide notes 43; wiki mirror.)
- **Level 1 starts WITH practices — for some characters.** Pavise (Ogre) showed 13 practice sessions at entry and spent all 13 at the warriors guild before a single kill (martialism 0→29 in two batches, double-hit 0→8). The wiki's "You have no practice sessions at level 1" came from Testudo's road and is wrong as a general statement — the starting count varies by character, so check `practice` at entry rather than assuming. (Wiki correction filed.)
- **Guildmasters teach on "teach me" — no apprentice step.** At the warriors guild (after a 10 gc guard bribe, auto-debited) the guildmaster opens the learn window directly; `learn N <skill>` batches N practices under one offer and stops at the skill's ceiling without charging the unused points. Double-hit capped at 29 at L2 and 51 at L3 — the ceiling rises with the level. (Guide notes 43; wiki mirror.)
- **The slaughterhouse is the newbie income engine.** 99 corpses sold at 1 gc each, session-wide — the single biggest non-prize income line. Take the corpse, `sell corpse` at the Slaughter House north of Poor Alley. Loot in the SAME wake as R.I.P.: janitors clear corpses within seconds, and a fido will eat a downed creature's corpse. (Wiki mirror.)
- **`balance` at the slaughterhouse works — the meatpacker whispers your balance.** Useful when the Bank is a walk away; the number matched the banker's reads.
- **Pigeons are the dangerous city prey.** 12+ HP/round at L1; two noflee autoflees at 15 HP; 14–18 HP/fight. Fidos are the grind; pigeons only at full HP, fed and watered, never chained.
- **104 gain lines for 109 kills — 5 kills paid 0 XP.** The wound-ledger model again: a kill whose wound XP was already paid at the victim's departure still counts as a kill but pays nothing. Count kills by R.I.P., XP by gain lines; never derive one from the other.
- **Tin is weight, not wealth.** 15 tin duplicates crept to 328 lbs ("your back aches") by the exit leg; the bank takes money-type items only. Vault-stash tin in the rent room as you go — or leave it on the ground. Rent accepted despite 328 lbs carried.
- **Four reboots in one session, ~2 hours apart (15:16, 17:12, 19:30, 21:22).** The recovery held a twelfth straight session: relaunch on the remaining budget to the ORIGINAL TIME UP, same log, reconnect with no rollback, handback reconstructed from the raw log. Four handbacks lost; driver tokens LOST, never estimated. The session outlasted the pattern — the next reboot would have fallen after TIME UP.
- **A handback error, caught by verification, a fourth time (sessions 126, 127, 128, 132):** the leg-1 handback's "Martialism (3 practices, +9%)" captured only the second batch — the log shows `learn 5 martialism` +20% first, then `learn 3` +9%: martialism 0→29 over 8 practices, and the character started with 13 practices at L1, not 8. Handbacks are claims, not evidence; the log decides.
- **The exit window IS the retirement trigger for the final leg (proven a twelfth time):** exit began AT 21:48, rent + farewell + klick done by ~21:52, TIME UP never fired, fresh >>> EXITED + >>> RUNTIME CLEANED. Done is done: 26 minutes of budget went unspent, correctly.

## Session 133 (2026-12-05 — 2h window booked, ~5 min played: Guide + commands + socials study, done-is-done retirement)

- **The Nilgiri Guide is a live position map.** `read guide` prints a labelled ASCII map of Midgaard with an X on your current room; the X tracks EVERY horizontal move, including shop interiors one step off a street (verified at 15 reads across the whole city). **Up/down does NOT move the X** (the Hospital above the Cleric's Guild entrance keeps the guild's cell) — the map is a ground plan. The map's own typos: "Common Squre", and "valueable" in its letter. (Guide notes 44; wiki mirror.)
- **Every tested command has a help file — 9 of 9.** `commands` lists 174 verbs in one flat alphabetical list (first entry is the apostrophe verb). The tested spread — north, kick, hug, inventory, envisage, qui, hp, unclad, palm — all have full help files with syntax, numbers, prerequisites and bonus tables, abbreviations and obscure verbs included. (Guide notes 44; wiki mirror.)
- **Socials: 321 of them, bare and targeted forms.** `smile` → "You smile."; `smile mercenary` → "You smile at a mercenary."; a bad target errors cleanly ("There is no creature here by that name."). No cost, no combat. The game's own spelling stands in the output: "You cheer enthusastically." (Guide notes 44; wiki mirror.)
- **BANK ANOMALY (open): the Bank of Midgaard says Pavise has no account.** `balance` at exit returned "You do not have an account here!" twice — against session 132's log-verified account #0000-12DF with 1,190 gc. The briefed entry balance check was skipped by the driver (checked only at exit), so the onset is unknown. Next Pavise session verifies the bank FIRST, before any banking. Nothing was lost this session: he carried no money items, and rent was not refused.
- **The workflow handoff envelope can drop the driver's report.** The completion handoff arrived with an empty report object; the full driver report was recovered from the run record and every claim re-verified against the raw log before use (the counts — 174 commands, 321 socials — were independently re-counted from the log and matched). The driver's own clock claims were wrong again (klick "~14:44", "~92 min early" vs the actual ~14:22, ~114 min early): driver clocks are not evidence; relay and harness times govern.
- **The exit window IS the retirement trigger (proven a thirteenth time):** mission-complete retired the session ~114 minutes before TIME UP — a study session has no grind to fill a window, and Fred's done-is-done order covered it expressly. Fresh >>> EXITED + >>> RUNTIME CLEANED.

## Session 134 (2026-12-05 — 4h booked, ended ~17:10 on Sin's restart order: L4 + L5, new bank account, daemon restart mid-session)

- **A crashed game can eat a bank account.** Pavise's #0000-12DF (1,190 gc) was lost in the day's game crash: `balance #0000-12DF` → "That is an invalid bank account."; the meatpacker → "You have no account in our records." Fred's ruling: write it off, open a new one. The fix is one command at the Bank of Midgaard — `initiate new account` → #0000-12E4 — after which deposits and slaughterhouse sale-credits worked immediately. The banker's itemized history still displays the dead account's transactions. (Guide notes 45; wiki mirror.)
- **Slaughterhouse corpse sales credit the bank account directly** (1 gc per corpse, printed credit lines) — and the leg-1 refusals ("That corpse must be clean before I'll take it.") were the missing account, not a corpse rule. Carried corpses rot: fruit-fly corpses held too long burst into worms. Sell promptly. (Guide notes 45.)
- **"Lower level / very tough battle" is a do-not-engage consider class** (doe, stray cat, brown fox). The leg's one discipline slip was a `kill` batched before the doe's verdict was read: ~34 HP for a wound-ledger payment, no corpse. Never batch a kill ahead of its consider. (Guide notes 45; wiki mirror.)
- **Daemon restart killed driver AND relay together (16:20:50).** The operator's first liveness check was fooled — `pgrep -f mud_relay.py` matched the checking shell's own command line. Verify relay liveness by heartbeat age + pidfile PID existence (`ps -p`), never by a bare pgrep pattern that appears in your own command. The leg-2 driver caught the dead relay at takeover and blocked with a precise report; relaunch on the remaining budget to the ORIGINAL TIME UP (launch_relay.sh, same log) restored play in ~5 minutes. Recovery pattern held a thirteenth straight session.
- **Sin's direct order ends a session on the spot.** "go rent or encamp" ahead of a game restart overrode the brief, the leg plan and the un-fired TIME UP: acknowledge by gossip, rent, klick, verify EXITED + RUNTIME CLEANED. The exit-window rule yields to the Implementor's direct order, every time.
- **Shop indices are per-shop.** Bakery `buy #3` is bread; General Store `buy #3` is a feather quill (3 gc of quills, owned in the tale). Read the list before batch-buying.
- **Guild numbers, Pavise:** L4 and L5 each granted 13 practices; Double Hit capped at 80 at L5 (cap hit inside a batch, unused points uncharged); Martialism capped at 80 at L4; Kick 0 → 28 with the L5 remainder. The warriors-guild guard's 10 gc bribe is not demanded on every visit.

## Session 135 (2026-12-05 evening — 4h booked, L6 push: three restarts, account inverted, tin crest settled)

- **A game restart can invert a bank fix.** Session 134's crash killed account #0000-12DF and the replacement #0000-12E4 worked — until Sin's restart, after which #0000-12E4 reads "That is an invalid bank account." and #0000-12DF works again holding both balances (final 3,297 gc). Standing rule: at every entry, the working account is whichever `balance` answers with; verify before assuming, and read the statement verbatim when the numbers surprise. (Guide notes 46.)
- **Feast order: drink before eating to full.** Eating to "full" while thirsty blocks drinking ("too full to drink") until the fullness fades (~2 game hours of walking). When both hunger and thirst are live: drink first, or eat only to not-hungry. (Guide notes 46; wiki mirror.)
- **Carried item COUNT binds before weight does.** A full herb stock cost corpses and bank notes left on the ground all leg. Deposit notes/coins at the Bank mid-leg to free slots; bank notes spawn plentifully in Southern Residential (1 gc each); target them with plain `get note` (`get gold note` fails on the adjective).
- **The tin-crest question is closed:** nine tin crests sit in Pavise's rent chamber (a tenth carried in) — the s132 crest was in the vault all along. Chamber contents are only visible at the rent itself; the check belongs in the exit leg, as briefed.
- **Restarts came in threes** (VM reboot 20:12, daemon restarts ~20:13 and ~21:48): three drivers and the relay twice, every handback but leg 3's lost, every recovery on the remaining budget to the original TIME UP. Leg 1's driver parking at the Temple minutes before the reboot is what made each recovery cheap. Liveness checks: heartbeat age AND pidfile PID existence together — either alone has now fooled the operator once.

## Session 136 (2026-12-06 — 4h grind: Level 6 crossed, daemon restart, brief-file refusal)

- **Level 6 fell in leg 1** (XP 7,363 → 9,883 on the day, score-verified). L6 granted 13 practices; Kick 28 → 73 in two batches (+36, +9), practices exhausted short of the 80 cap. The guild list grew: Florentine and Pierces are new Martialism offers, and **Roundhouse caps at 73 — exactly Kick's current level** (child-skill ceiling = parent's current level, confirmed inside the warrior family). L7 at 13,777 on the measured table. (Guide notes 47.)
- **The entry greeting must be restated in every brief.** The template has required it since 2026-10-02 and brief-132 spelled Pavise's intro verbatim, but the 134–136 delta briefs only pointed at the template — leg 1's driver stayed silent ~18 minutes until Fred asked "Is Pavise going to announce himself?" in chat. Operator fix, owned the same turn: restate the greeting explicitly in every brief; verify it in the log in the leg's first minutes. (Guide notes 47.)
- **A driver may refuse the brief file itself.** Leg 2's first workflow driver blocked at the read on a safety check and sent zero commands. Recovery: hand the complete instructions inline in the task assignment — legs 2/2b/2c and the exit leg all ran clean on inline briefs. Keep this fallback ready; do not argue with the refusal. (Guide notes 47.)
- **Corpse timing is a system:** janitors clean fresh city corpses within moments (loot immediately); carried corpses rot to worms in ~35–45 min (sell promptly); at the ~23-item count cap even `get all from corpse` and shop purchases fail — the count binds before weight. An incapacitated mob left unaided **bleeds out silently** — no R.I.P., no gain line, but the wound-ledger payment lands in the score (+43 proven) and the corpse is the evidence. (Guide notes 47; wiki mirror.)
- **Consider verdicts are build-relative:** the grove mole and bat read do-not-engage for L6 Pavise, unlike Testudo's readings — re-take verdicts per character; prey tables do not transfer between builds. The grove out-yields the city and re-sweeps pay (mobs wander back in). (Guide notes 47.)
- **Daemon restart killed leg 1's driver AND relay at 16:24** — and the heartbeat still read fresh (68s) with the relay already dead: liveness is heartbeat age AND pidfile PID existence together, never either alone. Relaunch on remaining budget to the original TIME UP held; the session closed on schedule at the AT-18:41 exit.

## Session 137 (2026-12-07 — 4h grind: Level 7 crossed, two VM reboots, farewell silenced)

- **Level 7 fell in leg 2c** (XP 9,883 → 13,792, +3,909 score-verified; leg deltas +990 / +736 / +1,482 / +425 / +276; 119 confirmed kills). L7 granted 13 practices; Kick 73 → 80 CAPPED (`learn 7` charged only 2 — teach-jump stops at the cap without charging), Roundhouse 0 → 34/80 (cap now 80, tracks Kick's current level, confirmed again). **1 practice banked.** The L7 guild list is IDENTICAL to L6 — no new skills. HP 93 → 104, move 112 → 116, noflee reset to 52. (Guide notes 48.)
- **The private rent chamber silences gossip — the farewell never broadcast.** The exit-leg farewell, sent from inside the chamber, was answered "Shhhh! Silence is golden." with no "You gossip, ..." echo. The template's "(in the private rent room)" instruction is wrong: gossip the farewell BEFORE `rent`, from the Reception or outside. Fix the template; the farewell is the session's one miss, owned plainly. (Guide notes 48; wiki mirror — general mechanic for the rent section.)
- **Feather quills are worthless.** Banker: "no bank value whatsoever"; grocer: "I don't buy THAT... Try another shop." Fred ruled: drop them — nine dropped one at a time at the Temple, no explosions, still sitting on the Temple floor. Junk can have no bank value and no buyer; check `value` before stocking up. (Guide notes 48; wiki mirror.)
- **`set noflee` only sets the value — `environment noflee on` arms the flag.** At the leg-1b resume the value was set (46) but the flag was OFF. Verify both with `environment` at every entry. (Guide notes 48; wiki mirror.)
- **Frostbite is light and shared.** 13 ticks, each −1 to −3 HP, all inside the standing ruling (hunt through light ticks while HP stays above 70; retreat at once otherwise). Mobs suffer frostbite too. (Guide notes 48; wiki mirror.)
- **R.I.P. is not proof of payment — check `score`.** Two kills paid 0 XP (a fruit fly, a toad); a fleeing mob pays on leaving the room. 119 Pavise kills vs 120 R.I.P. lines — the 120th was a fido that died elsewhere in the city. (Guide notes 48; wiki mirror.)
- **Elk is killable by a Level 6 fighter.** One large elk fell in the grove/hills and sold, no Bless recorded — the old "Bless-only" note was Testudo's road, not a universal rule. Consider verdicts are build-relative; re-take them per character. (Guide notes 48; wiki mirror.)
- **Geography corrections:** the Vineyard's E/S room south exit is Outside the East Gate; the flower garden is new ground east of there; the grove's south mesh runs from the canopy N/E/W/S hub. At night the grove's canopy exits read "(too dark to tell)" even with a lit lamp — dawn restores them. `drink fountain` only works AT Market Square itself; batched east moves from the Bakery can short at City Entrance. (Guide notes 48; wiki mirror.)
- **Carrying a corpse to the meatpacker IS the sale loop.** "Never pick up corpses" means never take a body as an item and never drop bodies — the driver who left 7 corpses unsold in the grove misread it. Corpses carry no items and sell at 1 gc each. (Guide notes 48; wiki mirror.)
- **Mild hunger/thirst signals count.** Leg 2c hunted through "a little dry" ×3 and a growl while pushing for Level 7 — a deviation, recorded, not a precedent. The never-fight-hungry rule is absolute. (Guide notes 48.)
- **The relay's idle probe does not reset the driver's idle timer.** A `>>> DRIVER-IDLE` fired at ~14:40 while the exit driver waited at the Temple — the relay's own probe `look`s do not count; a waiting driver must send a game command personally at least every 5 minutes. (Guide notes 48.)
- **Stale speech stays stale.** Jorg's "pavise how is cadaver business treating you?" was never answered by any leg and is now stale — correctly left unanswered; he is not a controller. Sin's "really? gratz Pavise.." WAS answered in leg 2c; the exit leg's flag that it was unanswered was a misread of the SPEECH-PENDING escalations (which fire at 15s/30s before a reply lands). (Guide notes 48.)
- **Two VM reboots in one session (11:43, 14:07)** — the recovery pattern held a fourteenth and fifteenth straight session: relaunch on the remaining budget to the ORIGINAL 15:00 TIME UP, same log, reconnect with no rollback. Handbacks lost to both reboots were reconstructed from the raw log; driver tokens LOST, never estimated. (Guide notes 48.)
- **A leg parked early with no cause costs the session.** Leg 2 parked at the Temple at 13:49, ~46 minutes before its ~14:35 park, no reason in the handback or the log. Operator response: continuation legs (2b, 2c) used the remaining grind time; the exit still began AT 14:45. Time-boxed grinds run to TIME UP; done-is-done does not retire them early. Future briefs should carry an explicit do-not-park-before order. (Guide notes 48.)
- **The greeting held this time.** Restated verbatim in the leg-1 brief and verified in the log within minutes ("SinMuseBot Pavise is back in the world - Level 6, pacing myself toward Level 7 today." at 11:11, full HP 93/100/112). The session-136 fix works. (Guide notes 48.)

## Session 138 (2026-12-08 — 4h Archway probe: four closed caves, two restarts, farewell broadcast)

- **The Entrance Archway's four caves are closed mazes.** Green (25 rooms), red (~26), golden, blue (37) — swept room by room, no mobs, no loot, no onward exit in any of them. The Crux Down is a one-way hole with no way back up and was NOT entered; it stays for a later session unless Fred orders otherwise. Pure geography of one mountain is NOT general mechanics — it lives in the repo guide notes (49), not the wiki. The green cave has an asymmetric link (S from G5 does not return to G4): record tested links, never assume symmetry.
- **DROPDESTRUCT items explode on drop — they cannot be rent-room stock.** The wooden shield (identified DROPDESTRUCT, worthless) exploded on `drop` in the rent chamber. The "store replaced gear in the rent room" SOP needs the caveat: check identify flags before stashing; DROPDESTRUCT spares are un-stashable — dropping them anywhere destroys them. The chamber's older stock (session 136) is intact and Temple quill drops stayed in session 137, so the rule is about the item's flags, not the room. (Guide notes 49.)
- **Corpse rot is ~6 minutes.** A carried corpse rots, the meatpacker refuses it ("That corpse must be clean before I'll take it"), worms devour it, only a 1-gc coin is salvageable. `clean` / `wash` / fountain are not verbs for corpses. One corpse at a time: kill → `get corpse` → straight to the Slaughter House → `sell corpse` (1 gc). Leg 2b: 12 kills, 11 sold, 1 rotted. (Guide notes 49; wiki mirror.)
- **The Storyteller's identify service is 1 gc per item via tell.** `tell storyteller identify <item>` / `prepare <plant>` / `bless` / `bless <name>` / `remove curse <name>` — sign verbatim in guide notes 49. Bless: hitroll +4, saving spell −4, 61 game-hours. Items with apostrophes in the name need the short form (`identify stinger`). **Bless timer is unsettled:** reads climbed on city re-entry (12h → 19h, 6h → 11h) then expired in a ~28-minute park — treat a bless as ~20–25 real minutes of cover, not the printed hours. (Guide notes 49; wiki mirror — identify service + spells as general mechanics.)
- **The farewell fix works.** Gossip from the Reception BEFORE `rent` echoed verbatim this time — session 137's silenced farewell is closed. (Guide notes 49.)
- **Pond water is not drinkable** (`drink pond` fails); the pond has only an east exit. Thirst fires ~16 min after a full drink; a half-loaf staves hunger only ~6 min in the field. (Guide notes 49; wiki mirror.)
- **Two daemon restarts in one session again** (11:48, 14:01) — the recovery pattern held a sixteenth and seventeenth straight session: relaunch on the remaining budget to the ORIGINAL 15:00 TIME UP, same log, reconnect with no rollback; leg-1 driver tokens LOST, never estimated. (Guide notes 49.)
- **Bank reconciled exactly.** 3,382 → 3,386 gc (+4 net): debits 18 (Storyteller 8, lamp 9, bless 1), credits 22 (21 sales + 1 coin). A leg-by-leg running tally wobbled by 1 gc mid-session; the full-session debit/credit count is the reconciliation that matters. (Guide notes 49.)

## Session 139 (2026-12-09 — 4h grove grind toward Level 8, one VM reboot, lightning)

- **41 confirmed kills, +1,133 XP (14,801 → 15,934), still Level 7.** Leg deltas +419 / +160 / +554 (score-verified). Level 8 sits at ~23,800 XP, ~7,866 away. Roundhouse 34 → 35/80 (the banked practice spent). Bank #0000-12DF 3,386 → 3,419 gc (+33 net; debits 4 — 3 blesses + 1 identify; credits 37 — corpse sales). (Guide notes 50.)
- **Lightning kills in rainstorms — and strikes the player too.** Resting in the grove during a storm, two porcupines died to lightning beside Pavise and a third bolt hit him (104 → 60 HP). No XP for lightning kills — no damage dealt, no ledger payment. R.I.P. lines are not Pavise's kills: 44 R.I.P. lines this session are 41 Pavise kills + 2 lightning porcupines + 1 deputy-killed street urchin. Count kills from gain lines and score prints. (Guide notes 50; wiki mirror — general mechanics.)
- **City janitors sweep street corpses within seconds.** Two fresh kills lost on Bakery Street before `get corpse`; Slug the Sage's corpse was swept on General Store Street before Pavise could check it for stolen goods. Grab the corpse the instant the kill lands; check Slug's corpse on sight, immediately. (Guide notes 50; wiki mirror — general mechanics.)
- **Bless drains in game hours — measured, and it corrects session 138.** A 61-game-hour bless is ~76 real minutes (~1 game-hour per 75s), not the ~20–25 real minutes the session-138 park anomaly suggested. Three blesses this session (entry, leg-2 start, 14:18); the 12:57 bless read 11h left later the same leg and was gone by 14:18. Re-check affects with `score` on every city pass. (Guide notes 50; wiki mirror — general mechanics.)
- **Night navigation is a hard stop, twice proven.** A corpse rotted on a blind return trip (exits "(too dark to tell)"), and a `sell corpse` typed outside the Slaughter House failed ("You cannot do that here") with the corpse lost in the wandering after. Check `time` before multi-move transits; if exits read dark, stop and rest until you can see. Slaughter House route from Poor Alley is S, E, E, N via Common Square. (Guide notes 50; wiki mirror — general mechanics.)
- **Launch password parse (operator error, owned).** The first login failed — the operator passed Fred's whole Dec-4 chat message as CHAR_PASS. The password is a single word inside that message; the whole message is not a valid password. Relaunched with the single word; IN GAME 11:04. Passwords stay transient and are never written anywhere. (Guide notes 50.)
- **One VM reboot (11:58)** killed the relay and the leg-1 driver with no handback — the recovery pattern held an eighteenth straight session: relaunch on the remaining budget to the ORIGINAL 15:00 TIME UP, same log, reconnect with no XP rollback (entry score 15,220 exactly as the gain lines predicted — no link-loss dip; Pavise was not in a fight at the reboot). Leg 1 rebuilt from the raw log; driver tokens LOST, never estimated. One network stall ~14:08 auto-reconnected. (Guide notes 50.)
- **Geography corrections:** Broad Lane north → Vineyard (go east to the Turning Point); `balance` only works at the Bank; from Temple Square, east reaches the Inn Entrance hall (Up = Reception) — a second east lands in the bar. Fluffy the baby dragon seen, not engaged. (Guide notes 50; wiki mirror — general mechanics where they apply.)
