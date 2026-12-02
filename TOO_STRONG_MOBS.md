# Too-Strong Mobs — running list

Mobs SinMuseBot could not defeat at its level. **Check this list before
engaging anything unfamiliar**, and re-`consider` everything on it after
every level-up (Fred's rule, 2026-09-28) — a new level may make an old
killer killable. When a mob becomes safely killable, move it to
[Cleared](#cleared-killable-as-of) with the level that cleared it.

The point of this file is the head start: a future new character using
this repository reads it on day one and knows what to avoid at low
levels without dying to learn it.

Drivers: update the local copy of this file during the session (new
entries, cleared entries); the operator publishes it to the repo.

## Re-test queue (Fred, 2026-09-30)

Fred's decision after the `consider` audit: treat `consider` as fairly
accurate and put the three "liars" back in the ring, with the new tools
(`set noflee` autoflee, prompt HP display) armed. These are CONTROLLED
PROBES, not grudges — the point is data: damage per round from the
prompt, whether the sim's numbers or the live disaster was right, and
whether anything (bug, target-switching, duplicate mobs) explains the
session-21 results.

All three "liars" resolved: courier pigeon cleared L5 (session 30),
small green lizard cleared L6 (session 42), large elk cleared L8
(session 75). No open probes. Probe protocol kept in
LESSONS_LEARNED.md in case a new `consider` liar appears.

## Currently too strong

| Mob | Where | What happened | Level when listed |
|-----|-------|---------------|-------------------|
| Angry drone bee | Bee Hive entrance | Killed the bot | L2 (session 9, 2026-09-27) | Session 127 (L10, 2026-12-02): verdict UNOBTAINABLE-BY-ENTRY — two drones attack on entry; `consider drone` refused while fighting ("The fighting is too distracting"); the same rabbit holds the hive approach. Not obtained.
| Fluffy the baby dragon | Inside the West Gate; the Field; north Wall Road / Alley at Levee | `consider` (L4): "higher level than you / envision your entrails spread about the room" | L4 (session 20, 2026-09-29). Session 125 (L9, 2026-11-30): re-considered, still "higher level than you / You would probably die" — never engage. | Session 127 (L10, 2026-12-02): NOT FOUND — city ground searched twice (Wall Road, alleys, Levee); the Field haunt not attempted (rabbit exile).
| Brown bear | Heavy jungle | Killed the bot | L2 (session 9, 2026-09-27) | Session 112 (L8): a bear attacked UNPROVOKED on the light-forest trail (Hills fringe), one rake for 25 HP, Testudo HP 122 → 48, fled after a PANIC-failed flee. Still not fought to a finish; fringe bears hit as hard as ever — do not engage. | Session 127 (L10, 2026-12-02): not considered — haunt in the Heavy jungle (off-limits); recorded unreachable-in-approved-ground.
| Tarantulas | Heavy jungle | Killed the bot | L2 (session 9, 2026-09-27) | Session 127 (L10, 2026-12-02): not considered — haunt in the Heavy jungle (off-limits); recorded unreachable-in-approved-ground.
| Three-point horned stag | Hills and Plains (forest edge) | `consider` read too strong; left alone, never fought | L2 (session 7, 2026-09-27) | Session 127 (L10, 2026-12-02): NOT CONSIDERED — deferred (rabbit exile: Hills and Plains closed for the rest of the session after the leg-1 rabbit engagement).
| HUGE prehistoric vulture | Grassy plain (Hills and Plains) | `consider`: "higher level than you. You envision your entrails spread about the room." Never fought | L3 (session 18, 2026-09-28) | Session 127 (L10, 2026-12-02): re-considered, still "It is a higher level than you. You envision your entrails spread about the room." (Large grassy field.) — unchanged. Never fought.
| Mosquito (swarm) | Muddy park, Newtonia | NOT weak — swarmed and killed a full-HP L3 in ~8 rounds (session 18b). The session-18a "aggressive but weak" note was wrong. **Session 26 (Sin authorized "try the mosquito be careful"): killable 1v1 at L4 (12-33 XP each, "bite barely hits you") BUT they swarm and reinforce ("comes to the assistance of a mosquito") — 3-4 at once forced repeated noflee autoflees at 54→20s HP. Motorola's heals kept the char up. Survivable with autoflee + full HP + willingness to retreat, but the pond area is a meat grinder, not a hunt spot** | L3 (session 18, 2026-09-28) | Session 127 (L10, 2026-12-02): not reached — blocked-by-rabbits (a ferocious rabbit pair holds the Hills corridor to Newtonia).
| Sir Issac | Newton's Lab, Newtonia | `consider`: higher level, "entrails" — never fought | L3 (session 18, 2026-09-28) | Session 127 (L10, 2026-12-02): not reached — blocked-by-rabbits (same corridor).
| Shambling mound | Demuryn Ruins entrance (below "Behind the avalanche", Newtonia chapel corridor boulder passage) | "hits you extremely hard" — took a full-HP L4 (54 HP, full tin) to 20 HP in ONE round, alongside 2 newt shades. Driver fled via noflee. Do not engage at L4 | L4 (session 26, 2026-09-30) | Session 127 (L10, 2026-12-02): not reached — blocked-by-rabbits (same corridor).
| Newt shade | Demuryn Ruins entrance (same room as shambling mound) | "rips you up badly", "hits you hard" — 2 of them with the mound; part of the 54→20 round. Do not engage at L4 | L4 (session 26, 2026-09-30) | Session 127 (L10, 2026-12-02): not reached — blocked-by-rabbits (same corridor).
| Giant cricket | In the cricket pen, Newtonia Fishing Village (also roams slick paths, bridge, hills, pond) | `consider` (session 28): "It is a higher level than you. You envision your entrails spread about the room." Never fought. Do not engage at L4 | L4 (session 28, 2026-10-01) | Session 127 (L10, 2026-12-02): not reached — blocked-by-rabbits (same corridor).
| Crawfish | In a shallow pond, Newtonia Fishing Village | `consider` (session 28): "It is a higher level than you. You would probably die..." Never fought. Do not engage at L4 — the village pond's tempting prey is a death sentence | L4 (session 28, 2026-10-01) | Session 127 (L10, 2026-12-02): not reached — blocked-by-rabbits (same corridor).
| Skunk | Peaceful Grove | `consider` is a LIAR: reads P2 ("lower level / you think you could do it"), but session 86 leg 1c's fight went 96→43 HP (~55% of max) while the skunk stayed barely wounded — ~10+ dodges, "bites you very hard"; noflee autoflee tripped at 43 HP (one PANIC fail, then fled at 49). No kill. One session-85 kill (~71 XP) stands, but DO NOT ENGAGE at L9. n=1 disaster — single-encounter caveat. **L10 re-probe (session 87 leg 6, 2026-10-23): `consider` at full HP still reads "lower level than you / you think you could do it" — unchanged; not engaged per probe protocol. Stays DO NOT ENGAGE pending Fred.** | L9 (session 86, 2026-10-22); L10 probe (session 87) | Session 127 (L10, 2026-12-02): re-considered, still "She is a lower level than you. You think you could do it." (Peaceful Grove.) — consider unchanged; not engaged per Fred. Stays DO NOT ENGAGE pending Fred.
| Black crow | Roams Midgaard (found on Main Street, session 98; found on the light-forest trail at the Faint Path junction, session 106) | Testudo `consider` at L5: "same level as you... probably die." At L7 (session 106): "He is a lower level than you. You would probably die..." — verdict unchanged a level up. Never fought; stays do-not-engage. | L7 (session 106, 2026-11-01) | Session 113 (2026-11-16): re-consider LANDED at L8, twice — "He is a lower level than you. You feel it would be a very tough battle." (Bank of Midgaard; Main Street west end.) Still NOT cleared; never fought. Obligation discharged. Session 116 (2026-11-19): re-considered at L9, THREE times (legs 1, 2, 2b) — same reading every time, "very tough battle." Still NOT cleared; never fought. | Session 127 (L10, 2026-12-02): re-considered, same reading — "He is a lower level than you. You feel it would be a very tough battle." (Main Street.) Still NOT cleared; never fought.
| Moon dog | The Forest of Tharen | Testudo `consider` at L8: "It is a higher level than you. You envision your entrails spread about the room." Never fought. | L8 (session 113, 2026-11-16) | Session 127 (L10, 2026-12-02): re-considered, still "It is a higher level than you. You envision your entrails spread about the room." (Forest of Tharen.) Never fought.
| Stray cat | Midgaard / fringe | Testudo `consider` at L5: "very tough battle." Session 111 (L8): considered again "very tough battle" and fought anyway — HP 122 → 54, manual flee PANIC-failed at 71, noflee autoflee out at 54. No kill. Do not engage on a "very tough" reading. | L5 (session 98, 2026-10-28); L8 fight (session 111, 2026-11-05) | **Session 127 (L10, 2026-12-02): consider CHANGED — "She is a lower level than you. You think you could do it." (Guild of Swordsmen entrance.) First registry verdict to move since the crossing. NOT cleared — never fought at L10 (consider-only session); a candidate for a future hunt.**
| Wild mustang | Hills and Plains fringe | Testudo: considered too tough at L5 (leg-1 driver judgment, session 98); never fought by Testudo. Session 111 (L8): `consider` still "lower level than you / you would probably die..." — stays off menu. | L5 (session 98, 2026-10-28); L8 (session 111, 2026-11-05) | Session 127 (L10, 2026-12-02): re-considered, still "He is a lower level than you. You would probably die..." (Large grassy field.) Stays off menu.
| Big horned doe | Hills and Plains fringe | Testudo: considered too tough at L5 (session 98); was prey for the higher-level SinMuseBot (~65 XP on its table) — level-dependent, retest for Testudo at L7+. Session 111 (L8): `consider` now "lower level than you / you think you could do it" — huntable on sight, but NOT yet fought by Testudo, so NOT cleared. **Session 112 (L8): FOUGHT — consider still "could do it," but HP 122 → 76 with the doe only at "some small wounds"; autoflee fired at 59 HP, no kill. "Could do it" is not a kill verdict. Effectively too strong at L8 without Bless; retest at L9.** **Session 119 (L9): RETEST DONE — consider "lower level than you / you think you could do it" under a full gate (fresh `score` 137/137, fed and watered, noflee 68); fought 137 → 70 HP, doe panicked and fled west at "quite a few wounds" (+110 XP wound payment, NO kill). Same shape as s112. "Could do it" is not a kill verdict — third data point. Doe stays off the menu; no further retest owed.** | L5 (session 98, 2026-10-28); L8 consider (session 111, 2026-11-05); L8 fight (session 112, 2026-11-07); L9 fight (session 119, 2026-11-24) |
| Centaur | The Forest of Tharen | Testudo `consider` at L8: "higher level than you / you would probably die..." Never fought. | L8 (session 111, 2026-11-05) | Session 127 (L10, 2026-12-02): re-considered, still "He is a lower level than you. You would probably die..." (Forest of Tharen.) Never fought.
| Peaceful unicorn | The Forest of Tharen | Testudo `consider` at L8: "higher level than you / you envision your entrails spread about the room." Never fought. | L8 (session 111, 2026-11-05) | Session 127 (L10, 2026-12-02): re-considered, still "He is a higher level than you. You envision your entrails spread about the room." (Forest of Tharen.) Never fought.

Notes:

- "Rabbit" covers both prey and predator: `consider` every rabbit-class
  mob before engaging. Jack rabbits were safe L2 prey; the ferocious
  rabbit is the killer.
- The small green lizard is a `consider` liar — treat its rating as
  unreliable even after it clears; verify with actual combat before
  trusting it.

## Cleared (killable as of)

| Mob | Cleared at level | Date |
|-----|------------------|------|
| Courier pigeon | L5 (2026-10-02, session 30) | 5 R.I.P. kills, 0 deaths, at full HP with probe discipline (solo, noflee armed, manual flee at 50% — one disciplined flee at 37/61 HP, no near-loss). The L4 deaths look increasingly like the duplicate-mob/targeting confusion, not the bird alone. Keep probe discipline anyway: bites still land hard/very-hard. |
| Small green lizard | L5 (2026-10-02, session 30) | 1 R.I.P. kill, 0 deaths (thin data — one kill; treat as provisionally cleared, re-confirm next session). **Confirmed L6 (2026-10-04, session 42):** second clean R.I.P. kill — fully cleared. |
| Large elk | L8 (2026-10-16, session 75) | First kill: "A large elk is dead! R.I.P." at full HP with probe discipline (noflee armed, manual flee at 50%). ~76 XP per kill (n=1, provisional) on the re-ranked XP-per-kill list. Listed L4 (session 21, 2026-09-29): the L4 loss was link-death mid-fight when the VM rebooted, not a fair defeat. |
| Ferocious rabbit | L8 (2026-10-17, graduated by Fred) | Killed session 58 (101 XP, 2026-10-08) and bled out session 72 (2026-10-14) — no longer "too strong." **The ambush protocol stays in full force:** default flee on RABBIT-AMBUSH; stand and fight ONLY at full HP, fed/watered, noflee armed, zero prior engagements that session; manual flee at 50% HP; one engagement per session max. Stays OFF the XP-per-kill ranked list (~78 XP, n=8, for reference only) — it is not a hunt target. **Session 87 range note: now also ranges the Grassy plain south of Large grassy field, and follows a fleeing player room-to-room — transit out needs several consecutive moves.** **Session 98 (Testudo L4–L6): killed once at L4 under audited flee-first conditions (auto-round crits incapacitated it, flee PANIC-failed, downed rabbit finished) — and it RESPAWNED the same day: four ambush events in one session, including a room-to-room pursuit (Testudo to 15 HP) and an attack on a SLEEPING player. Never sleep in the fringe; never re-enter the ambusher's room; flee-first, always.** |
| Wild cat | L8 (2026-11-16, session 113) | 4 R.I.P. kills, 0 deaths, in the Forest of Tharen; attributed +80/+91/+114/+118 (avg ~101). |

## Do-not-engage for other reasons

Avoided by rule, not by level — never "clear" these:

- Ugly troll, Shargugh the Forest Brownie, John the Lumberjack, gnome,
  Intrepid, knight templar — ambiguous identity (could be an NPC or a
  player). The creature-only rule requires `look <name>` first; they
  were left alone.
