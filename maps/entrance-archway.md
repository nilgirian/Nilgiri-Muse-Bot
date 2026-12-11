# Entrance Archway and the Mysterious Caverns — map

Mapped session 138 (2026-12-08), by Pavise, on Fred's approved
probe (2026-12-07). Zone: "The Mysterious Caverns created by
Rivin... recommended for players level L1 to L30" (per `where`
at the Crux). **Verdict so far: four cave mazes swept, no mobs and no loot
found, no onward exit found, no connection to Mount Kofu —
but a handful of exits remain untested (see listings), so
"dead end" is not yet proven, green especially.** The one
unexplored feature is the hole in the floor of the lower stone
room below the Crux, left unentered on Fred's standing order.
Source notes: `leveling-guide/notes-49-day-forty.md`.

**ASCII diagrams and room/exit listings reconstructed
2026-12-11 from the raw session 138 log**
(`logs/session-20261208-pavise-archway.log`, local-only). The
session closeout recorded only maze summaries; the diagrams
below were rebuilt from the driver's actual moves and the
`Obvious exits` block printed on every room entry, across all
three cavern entries that day (log lines 1184-3255, 5441-7383,
9174-10892). Coordinates are relative to the Crux (0,0), north
=+y, east =+x, assigned by walking; a room ID is
`(x,y)` + its listed exit letters (e.g. `(8,5)ENS` = the room
reached at grid position 8,5 listing exits East/North/South).
`*` marks the two "rising over a hundred feet" green rooms.
Only walked links are drawn as connections; exits that were
listed but never walked are marked UNTESTED. Where two IDs
share a coordinate with different exit letters, they are
different rooms occupying the same naive grid position — the
green maze is genuinely non-Euclidean (see its section).
Reconstructed room counts differ from the closeout's sweep
counts, which counted visits, not rooms.

## Getting in

The Entrance Archway stands in the Peaceful Grove's NW cliff,
north into the mountain, Mount Kofu direction. Route in: from
the grove cliff room, **north through the Entrance Archway**
("A large stone arch stands about nine feet over the path
here... It looks too dark, unnaturally dark") → **A stone room**
(torch on the wall; NE steps down) → **down to The Crux**
("Cold, hard, gray stone... archways leading in all
directions... stairs leading both down and up... hole in the
south-west corner where stairs lead down").

Exits into dark rooms read "(too dark to tell)"; a lit lamp
keeps rooms readable.

## Overview

```
                         [GREEN CAVE MAZE]
                          ^             ^
                   branch zigzag     A doorway
                          |             |
                     [northern tunnel chain]
                                        |
[GOLDEN CAVE]--WT--WT--[THE CRUX]--ET--[RED CAVE]
                           |
                    [southern tunnel]
                           |
                       [BLUE CAVE]

grove cliff (field) -N-> Entrance Archway -N-> stone room (upper)
stone room (upper) -D-> THE CRUX -U-> stone room (upper)
THE CRUX -D-> stone room (lower) -D-> hole in floor: UNENTERED

WT = western tunnel (2 rooms), ET = eastern tunnel (1 room).
Crux exits: N/E/W/S tunnels, U upper stone room, D lower stone room.
```

Tunnel/anchor listing (walked destinations; UNTESTED = listed
but never walked):

- `(0,-2)` A grove (field) [cliff-archway, z=+1]: N->Entrance
  Archway; E, S lead back into the grove (see peaceful-grove.md).
- `(0,-1)` The Entrance Archway [z=+1]: N->stone room (upper);
  S->grove cliff room.
- `(0,0)` A stone room (upper) [z=+1]: S->Entrance Archway;
  D->The Crux.
- `(0,0)` The Crux: N->(0,1)NS northern tunnel; E->(1,0)EW
  eastern tunnel; W->(-1,0)EW western tunnel; S->(0,-1)NS
  southern tunnel; U->stone room (upper); D->stone room (lower).
- `(0,0)` A stone room (lower) [z=-1]: U->The Crux; D UNTESTED
  (hole in the floor, no way back up visible — unentered).
- Northern tunnel: `(0,1)NS` - `(0,2)NS` - `(0,3)ES` -
  `(1,3)EW` - `(2,3)ENW` [the split: N = branch zigzag to the
  green cave, E = on to the doorway] - `(3,3)EW` - `(4,3)EW` -
  `(5,3)EW` A doorway -E-> green `(6,3)NSW*`.
- Eastern tunnel: `(1,0)EW`: E->red `(2,0)ENSW`, W->Crux.
- Western tunnel: `(-1,0)EW` - `(-2,0)EW` -W-> golden
  `(-3,0)EN`.
- Southern tunnel: `(0,-1)NS`: N->Crux, S->blue `(0,-2)NSW`.

## The Crux — four tunnels, four closed mazes

- **North — northern tunnel → green cave maze.** Two entrances:
  a narrow branch, and split-east → A doorway. Rough terrain
  costs extra move. A green glow substance in the stone is NOT
  takeable (`look green` fails). **Asymmetric/overlapping
  links** (see green section) — record tested links, never
  assume symmetry. Swept: no mobs, no loot, no onward exit found.
- **East — eastern tunnel → red cave maze.** A clean 4x5 grid
  (20 rooms) around two adjacent "center of the red cave"
  rooms. Swept: no mobs, no loot, no onward exit found.
- **West — western tunnel (door, open) → golden cave maze.**
  "Walls here glint with gold... flecks of gold stone mixed in
  with the near black rock." No wall torches, lamp-lit only.
  9 rooms in a ring. Swept: no mobs, no loot, no onward exit found.
- **South — southern tunnel → blue cave maze.** "Rock gradually
  changes color from the dull gray... to a strange blue color."
  22 rooms; smooth translucent blue stone, close walls, 20-ft
  ceiling. Swept: no mobs, no loot, no onward exit found.

## Green cave (north) — ASCII sketch (tested links; NOT a simple grid)

The green maze does not fit one grid: parallel corridors
overlap at the same naive coordinates with different exit
sets, e.g. the eastward row `(8,5)ENS-(9,5)ESW-(10,5)NW` and
the westward row `(8,5)EW-(9,5)EW-(10,5)EW` are different
rooms. IDs below are coordinate+exits; same coordinate,
different letters = different room. Chains are walked links.

```
BRANCH ENTRANCE (from split (2,3)ENW):
(2,3)ENW-N-(2,4)SW-W-(1,4)EN-N-(1,5)ES-E-(2,5)EW-E-(3,5)NW
  -N-(3,6)ES-E-(4,6)NW-N-(4,7)ES-E-(5,7)EW*-E-(6,7)NW
  -N-(6,8)ES-E-(7,8)SW-S-(7,7)ENS-E-(8,7)ESW-E-(9,7)ESW-E-(10,7)W
                                  |S UNTESTED   |S
                                  ?             (9,6)NW
(7,7)ENS-S-(7,6)NS (S UNTESTED)                 |W
                                                (8,6)ES
DOORWAY ENTRANCE:                               |S
(5,3)EW doorway-E-(6,3)NSW*-N-(6,4)ENS-N-(6,5)NS-N-(6,6)ES
                                                |E        |E UNTESTED (6,4)
                                          (7,6)EW-E-(8,6)SW
                                                (both (8,6) rooms -S-> (8,5)ENS;
                                                 (8,5)ENS -N-> whichever (8,6)
                                                 room you came from — see note)
EASTWARD ROW:  (8,5)ENS-E-(9,5)ESW-E-(10,5)NW-N-(10,6)ES-E-(11,6)SW-S-(11,5)NW
WESTWARD ROW:  (7,5)ES-E-(8,5)EW-E-(9,5)EW-E-(10,5)EW-E-(11,5)NW
                    |S                              ((9,5)ESW S UNTESTED)
               (7,4)EN-E-(8,4)ESW-S-(8,3)EN-E-(9,3)SW-S-(9,2)ENW
                                  |E UNTESTED       (E,W UNTESTED)
               (8,5)ENS-S-(8,4)NS-S-(8,3)ENW (E,W UNTESTED)
SOUTH SPUR:    (6,3)NSW*-S-(6,2)ENS-S-(6,1)EN-E-(7,1)EW-E-(8,1)SW
                                  |E UNTESTED       -S-(8,0)EN-E-(9,0)NW
                                                                (N UNTESTED)
```

Notes:
- `(8,5)ENS` north is history-dependent in the log: arriving
  from `(8,6)ES` or west from `(9,5)ESW`, north returns to
  `(8,6)ES` (e.g. log 1673-1683); arriving from `(8,6)SW` or
  north from `(8,4)NS`, north goes to `(8,6)SW` (log
  1983-1993). Either there are two indistinguishable `(8,5)ENS`
  rooms, or the north exit is not fixed. The log cannot tell.
- `(8,3)EN` and `(8,3)ENW` may likewise be one room whose exit
  list differed between sweeps (west listed log 1964, absent
  log 10435), or two parallel rooms. East was walked only from
  the EN listing; west was never walked.
- `(10,7)W` lists only a west exit — a dead end reached east
  from `(9,7)ESW` (log 10286, second green sweep).

Green room/exit listing (branch + doorway + cave; 49 IDs):

- `(6,8)ES` The green cave (hill): E->(7,8)SW; S->(6,7)NW
- `(7,8)SW` The green cave (hill): S->(7,7)ENS; W->(6,8)ES
- `(4,7)ES` A branch off the north tunnel: E->(5,7)EW*; S->(4,6)NW
- `(5,7)EW*` The green cave (hill): E->(6,7)NW; W->(4,7)ES
- `(6,7)NW` The green cave (hill): N->(6,8)ES; W->(5,7)EW*
- `(7,7)ENS` The green cave (hill): E->(8,7)ESW; N->(7,8)SW; S->(7,6)NS
- `(8,7)ESW` The green cave (hill): E->(9,7)ESW; S UNTESTED; W->(7,7)ENS
- `(9,7)ESW` The green cave (hill): E->(10,7)W; S->(9,6)NW; W->(8,7)ESW
- `(10,7)W` The green cave (hill): W->(9,7)ESW
- `(3,6)ES` A branch off the north tunnel: E->(4,6)NW; S->(3,5)NW
- `(4,6)NW` A branch off the north tunnel: N->(4,7)ES; W->(3,6)ES
- `(6,6)ES` The green cave (hill): E->(7,6)EW; S->(6,5)NS
- `(7,6)EW` The green cave (hill): E->(8,6)SW; W->(6,6)ES
- `(7,6)NS` The green cave (hill): N->(7,7)ENS; S UNTESTED
- `(8,6)ES` The green cave (hill): E->(9,6)NW; S->(8,5)ENS
- `(8,6)SW` The green cave (hill): S->(8,5)ENS; W->(7,6)EW
- `(9,6)NW` The green cave (hill): N->(9,7)ESW; W->(8,6)ES
- `(10,6)ES` The green cave (hill): E->(11,6)SW; S->(10,5)NW
- `(11,6)SW` The green cave (hill): S->(11,5)NW; W->(10,6)ES
- `(1,5)ES` A branch off the north tunnel: E->(2,5)EW; S->(1,4)EN
- `(2,5)EW` A branch off the north tunnel: E->(3,5)NW; W->(1,5)ES
- `(3,5)NW` A branch off the north tunnel: N->(3,6)ES; W->(2,5)EW
- `(6,5)NS` The green cave (hill): N->(6,6)ES; S->(6,4)ENS
- `(7,5)ES` The green cave (hill): E->(8,5)EW; S->(7,4)EN
- `(8,5)ENS` The green cave (hill): E->(9,5)ESW; N->(8,6)ES/(8,6)SW; S->(8,4)NS
- `(8,5)EW` The green cave (hill): E->(9,5)EW; W->(7,5)ES
- `(9,5)ESW` The green cave (hill): E->(10,5)NW; S UNTESTED; W->(8,5)ENS
- `(9,5)EW` The green cave (hill): E->(10,5)EW; W->(8,5)EW
- `(10,5)EW` The green cave (hill): E->(11,5)NW; W->(9,5)EW
- `(10,5)NW` The green cave (hill): N->(10,6)ES; W->(9,5)ESW
- `(11,5)NW` The green cave (hill): N->(11,6)SW; W->(10,5)EW
- `(1,4)EN` A branch off the north tunnel: E->(2,4)SW; N->(1,5)ES
- `(2,4)SW` A branch off the north tunnel: S->(2,3)ENW; W->(1,4)EN
- `(6,4)ENS` The green cave (hill): E UNTESTED; N->(6,5)NS; S->(6,3)NSW*
- `(7,4)EN` The green cave (hill): E->(8,4)ESW; N->(7,5)ES
- `(8,4)ESW` The green cave (hill): E UNTESTED; S->(8,3)EN; W->(7,4)EN
- `(8,4)NS` The green cave (hill): N->(8,5)ENS; S->(8,3)ENW
- `(5,3)EW` A doorway: E->(6,3)NSW*; W->(4,3)EW
- `(6,3)NSW*` The green cave (hill): N->(6,4)ENS; S->(6,2)ENS; W->(5,3)EW
- `(8,3)EN` The green cave (hill): E->(9,3)SW; N->(8,4)ESW
- `(8,3)ENW` The green cave (hill): E UNTESTED; N->(8,4)NS; W UNTESTED
- `(9,3)SW` The green cave (hill): S->(9,2)ENW; W->(8,3)EN
- `(6,2)ENS` The green cave (hill): E UNTESTED; N->(6,3)NSW*; S->(6,1)EN
- `(9,2)ENW` The green cave (hill): E UNTESTED; N->(9,3)SW; W UNTESTED
- `(6,1)EN` The green cave (hill): E->(7,1)EW; N->(6,2)ENS
- `(7,1)EW` The green cave (hill): E->(8,1)SW; W->(6,1)EN
- `(8,1)SW` The green cave (hill): S->(8,0)EN; W->(7,1)EW
- `(8,0)EN` The green cave (hill): E->(9,0)NW; N->(8,1)SW
- `(9,0)NW` The green cave (hill): N UNTESTED; W->(8,0)EN

## Red cave (east) — ASCII sketch (verified grid)

20 rooms, 4 columns x 5 rows. Entry `(2,0)` from the eastern
tunnel. Both `(3,0)` and `(4,0)` are titled "The center of the
red cave" — west from `(4,0)` lands in `(3,0)` (log 7091), so
they are two adjacent center rooms, not one room seen twice.
All grid adjacencies exist in the exit lists; the five
UNTESTED directions in the listing are grid-adjacent
reciprocals of walked links, never walked themselves.

```
        x=2       x=3       x=4       x=5
y=+2   [ES ]-----[ESW]-----[ESW]-----[SW ]
         |         |         |         |
y=+1   [ENS]-----[ENSW]----[ENSW]----[NSW]
         |         |         |         |
y= 0  ET-[ENSW]---[CTR ]----[CTR ]----[NSW]
         |         |         |         |
y=-1   [ENS]-----[ENSW]----[ENSW]----[NSW]
         |         |         |         |
y=-2   [EN ]-----[ENW]-----[ENW]-----[NW ]
CTR = "The center of the red cave"; ET = eastern tunnel to Crux.
```

Red room/exit listing:

- `(2,2)ES` The red cave: E->(3,2)ESW; S->(2,1)ENS
- `(3,2)ESW` The red cave: E->(4,2)ESW; S->(3,1)ENSW; W->(2,2)ES
- `(4,2)ESW` The red cave: E->(5,2)SW; S->(4,1)ENSW; W->(3,2)ESW
- `(5,2)SW` The red cave: S->(5,1)NSW; W->(4,2)ESW
- `(2,1)ENS` The red cave: E->(3,1)ENSW; N->(2,2)ES; S->(2,0)ENSW
- `(3,1)ENSW` The red cave: E->(4,1)ENSW; N->(3,2)ESW; S->(3,0)ENSW; W->(2,1)ENS
- `(4,1)ENSW` The red cave: E->(5,1)NSW; N->(4,2)ESW; S UNTESTED; W->(3,1)ENSW
- `(5,1)NSW` The red cave: N->(5,2)SW; S->(5,0)NSW; W UNTESTED
- `(2,0)ENSW` The red cave: E->(3,0)ENSW; N->(2,1)ENS; S->(2,-1)ENS; W->(1,0)EW
- `(3,0)ENSW` The center of the red cave: E UNTESTED; N->(3,1)ENSW; S->(3,-1)ENSW; W->(2,0)ENSW
- `(4,0)ENSW` The center of the red cave: E->(5,0)NSW; N->(4,1)ENSW; S->(4,-1)ENSW; W->(3,0)ENSW
- `(5,0)NSW` The red cave: N->(5,1)NSW; S->(5,-1)NSW; W->(4,0)ENSW
- `(2,-1)ENS` The red cave: E->(3,-1)ENSW; N->(2,0)ENSW; S->(2,-2)EN
- `(3,-1)ENSW` The red cave: E->(4,-1)ENSW; N->(3,0)ENSW; S->(3,-2)ENW; W->(2,-1)ENS
- `(4,-1)ENSW` The red cave: E->(5,-1)NSW; N->(4,0)ENSW; S->(4,-2)ENW; W UNTESTED
- `(5,-1)NSW` The red cave: N->(5,0)NSW; S->(5,-2)NW; W->(4,-1)ENSW
- `(2,-2)EN` The red cave: E->(3,-2)ENW; N->(2,-1)ENS
- `(3,-2)ENW` The red cave: E->(4,-2)ENW; N->(3,-1)ENSW; W->(2,-2)EN
- `(4,-2)ENW` The red cave: E UNTESTED; N->(4,-1)ENSW; W->(3,-2)ENW
- `(5,-2)NW` The red cave: N->(5,-1)NSW; W->(4,-2)ENW

## Golden cave (west) — ASCII sketch (verified ring)

9 rooms. Entry `(-3,0)EN` from the western tunnel. One
asymmetric link: `(-1,1)NW` west lands in `(-2,1)ES`, but
`(-2,1)ES` lists no west exit (log 2584-2592). Its south exit
reads "(wall)" (log 2590) and was never walked.

```
        x=-3      x=-2      x=-1
y=+3   [ES ]-----[EW ]-----[SW ]
         |                   |
y=+2   [NS ]                 [NS ]
         |                   |
y=+1   [NS ]     [ES ]-----[NW ]
         |         : S="(wall)" UNTESTED
y= 0   [EN ]----WT----WT----CRUX
WT = western tunnel rooms (-2,0) and (-1,0).
```

Golden room/exit listing:

- `(-3,3)ES` The golden cave: E->(-2,3)EW; S->(-3,2)NS
- `(-2,3)EW` The golden cave: E->(-1,3)SW; W->(-3,3)ES
- `(-1,3)SW` The golden cave: S->(-1,2)NS; W->(-2,3)EW
- `(-3,2)NS` The golden cave: N->(-3,3)ES; S->(-3,1)NS
- `(-1,2)NS` The golden cave: N->(-1,3)SW; S->(-1,1)NW
- `(-3,1)NS` The golden cave: N->(-3,2)NS; S->(-3,0)EN
- `(-2,1)ES` The golden cave: E->(-1,1)NW; S UNTESTED
- `(-1,1)NW` The golden cave: N->(-1,2)NS; W->(-2,1)ES
- `(-3,0)EN` The golden cave: E->(-2,0)EW; N->(-3,1)NS

## Blue cave (south) — ASCII sketch (verified grid)

22 rooms. Entry `(0,-2)NSW` from the southern tunnel (north
edge, east end). The only untested exit in the maze is south
from `(-4,-3)NSW`, toward the empty grid cell `(-4,-4)` —
either a 23rd room or an asymmetric link elsewhere; the log
does not say.

```
        x=-5      x=-4      x=-3      x=-2      x=-1      x=0
y=-2              [ES ]-----[SW ]     [ES ]-----[ESW]-----[NSW]-N-southern tunnel
                    |         |         |         |         |
y=-3   [ES ]-----[NSW]-----[ENS]-----[NSW]     [NS ]     [NS ]
         |         :         |         |         |         |
y=-4   [NS ]       : S       [NS ]     [NS ]     [NS ]     [NS ]
         |         : UNTESTED|         |         |         |
y=-5   [EN ]-----[EW ]-----[ENW]-----[ENW]-----[ENW]-----[NW ]
```

Blue room/exit listing:

- `(-4,-2)ES` The blue cave: E->(-3,-2)SW; S->(-4,-3)NSW
- `(-3,-2)SW` The blue cave: S->(-3,-3)ENS; W->(-4,-2)ES
- `(-2,-2)ES` The blue cave: E->(-1,-2)ESW; S->(-2,-3)NSW
- `(-1,-2)ESW` The blue cave: E->(0,-2)NSW; S->(-1,-3)NS; W->(-2,-2)ES
- `(0,-2)NSW` The blue cave: N->(0,-1)NS; S->(0,-3)NS; W->(-1,-2)ESW
- `(-5,-3)ES` The blue cave: E->(-4,-3)NSW; S->(-5,-4)NS
- `(-4,-3)NSW` The blue cave: N->(-4,-2)ES; S UNTESTED; W->(-5,-3)ES
- `(-3,-3)ENS` The blue cave: E->(-2,-3)NSW; N->(-3,-2)SW; S->(-3,-4)NS
- `(-2,-3)NSW` The blue cave: N->(-2,-2)ES; S->(-2,-4)NS; W->(-3,-3)ENS
- `(-1,-3)NS` The blue cave: N->(-1,-2)ESW; S->(-1,-4)NS
- `(0,-3)NS` The blue cave: N->(0,-2)NSW; S->(0,-4)NS
- `(-5,-4)NS` The blue cave: N->(-5,-3)ES; S->(-5,-5)EN
- `(-3,-4)NS` The blue cave: N->(-3,-3)ENS; S->(-3,-5)ENW
- `(-2,-4)NS` The blue cave: N->(-2,-3)NSW; S->(-2,-5)ENW
- `(-1,-4)NS` The blue cave: N->(-1,-3)NS; S->(-1,-5)ENW
- `(0,-4)NS` The blue cave: N->(0,-3)NS; S->(0,-5)NW
- `(-5,-5)EN` The blue cave: E->(-4,-5)EW; N->(-5,-4)NS
- `(-4,-5)EW` The blue cave: E->(-3,-5)ENW; W->(-5,-5)EN
- `(-3,-5)ENW` The blue cave: E->(-2,-5)ENW; N->(-3,-4)NS; W->(-4,-5)EW
- `(-2,-5)ENW` The blue cave: E->(-1,-5)ENW; N->(-2,-4)NS; W->(-3,-5)ENW
- `(-1,-5)ENW` The blue cave: E->(0,-5)NW; N->(-1,-4)NS; W->(-2,-5)ENW
- `(0,-5)NW` The blue cave: N->(0,-4)NS; W->(-1,-5)ENW

## Crux Down — lower stone room entered; hole below NOT entered

Down from the Crux is a lower stone room (entered log
3203-3213): "a hole in the middle of the floor. It appears to
be a way down, but there does not appear to be any way back
up." Exits: Up to the Crux, Down (the hole) UNTESTED. The hole
stays unentered unless Fred orders otherwise.
