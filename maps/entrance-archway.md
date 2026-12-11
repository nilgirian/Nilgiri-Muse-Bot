# Entrance Archway and the Mysterious Caverns — map

Mapped session 138 (2026-12-08), by Pavise, on Fred's approved
probe (2026-12-07). Zone: "The Mysterious Caverns created by
Rivin... recommended for players level L1 to L30" (per `where`
at the Crux). **Verdict so far: four cave mazes swept, no mobs and no loot
found, no onward exit found, no connection to Mount Kofu.
Session 141 (2026-12-11) exit check: blue's untested south
opens a 23rd blue room (dead end); golden's "(wall)" south is
an openable wall-door to the known western tunnel; green's
untested exits were walked but duplicate exit signatures mean
some destinations cannot be identity-resolved (see session 141
section at the end), so "dead end" is strongly supported but
still not formally proven for green/red.** The one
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

**How to read the diagrams:** maze rooms mostly share one title
("The green cave", "The red cave", ...), so each maze's rooms
carry short labels in the diagrams: **G1-G49** green, **R1-R20**
red, **Au1-Au9** golden, **B1-B22** blue. The listings below
give every label alongside its coordinate ID, e.g. **B7**
`(-4,-3)NSW`, so either form resolves. A `?` on a connector
means that direction is listed but was never walked (UNTESTED
in the listings) — those are the exits still to check. Plain
`--` and `|` connectors are walked links. Diagrams are not to
scale; connections are verified ones only.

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
                              [GREEN CAVE  G1-G49]
                               ^               ^
                        branch zigzag       A doorway (G20)
                               |               |
                               +-- northern tunnel --+
                               |   (7 rooms; split   |
                               |    at east end)     |
                               +----------+----------+
                                          |
   grove cliff -- Entrance Archway -- stone room (upper)
   (Peaceful Grove)                       | down / up
[GOLDEN CAVE]-- western tunnel -- [THE CRUX] -- eastern tunnel -- [RED CAVE]
   Au1-Au9          (2 rooms)          |              (1 room)        R1-R20
                                       +-- down: stone room (lower)
                                       |        |
                                  southern      +-- down: hole in floor
                                  tunnel            UNENTERED
                                       |
                                  [BLUE CAVE  B1-B22]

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

## Green cave (north) — ASCII sketch (not to scale; tested links; NOT a simple grid)

The green maze does not fit one grid: parallel corridors
overlap at the same naive coordinates with different exit
sets, e.g. the eastward row G27-G28-G29 and the westward row
G34-G35-G36 are different rooms on the same ground. The sketch
is drawn as the walked chains, in plain labels; the listing
below maps each label to its coordinate ID (same coordinate,
different exit letters = different room).

```
BRANCH ENTRANCE -- zigzag corridor from the northern-tunnel split:
  split --N-- [G1]--W--[G2]--N--[G3]--E--[G4]--E--[G5]--N--[G6]
        --E--[G7]--N--[G8]--E--[G9*]--E--[G10]--N--[G11]--E--[G12]
        --S--[G13]--E--[G14]--E--[G15]--E--[G16 dead end]
  spurs: [G13]--S--[G17] (its south exit ?)
         [G14] south ?
         [G15]--S--[G18]--W--[G19]--S--[G27]
DOORWAY ENTRANCE -- east end of the northern tunnel:
  [A doorway G20]--E--[G21*]--N--[G22]--N--[G23]--N--[G24]
        --E--[G25]--E--[G26]--S--[G27]
  [G22] east ?
EASTWARD ROW -- upper of two parallel east-west rows:
  [G27]--E--[G28]--E--[G29]--N--[G30]--E--[G31]--S--[G32]
  [G28] south ?
WESTWARD ROW -- lower parallel row (different rooms, same ground):
  [G33]--E--[G34]--E--[G35]--E--[G36]--E--[G32]
  [G33]--S--[G37]--E--[G38]--S--[G39]--E--[G40]--S--[G41]
  [G38] east ?   [G41] east ? and west ?
  parallel south column: [G27]--S--[G42]--S--[G43]
  [G43] east ? and west ?
SOUTH SPUR -- below the doorway entrance:
  [G21*]--S--[G44]--S--[G45]--E--[G46]--E--[G47]--S--[G48]--E--[G49]
  [G44] east ?   [G49] north ?
* = "rising over a hundred feet" rooms (G9, G21).
? = listed exit never walked (11 in green). G27's north exit is
history-dependent; G39/G43 may be one room or two (see Notes).
```

Notes:
- **G27** `(8,5)ENS` north is history-dependent in the log: arriving
  from `(8,6)ES` or west from `(9,5)ESW`, north returns to
  `(8,6)ES` (e.g. log 1673-1683); arriving from `(8,6)SW` or
  north from `(8,4)NS`, north goes to `(8,6)SW` (log
  1983-1993). Either there are two indistinguishable `(8,5)ENS`
  rooms, or the north exit is not fixed. The log cannot tell.
- **G39** `(8,3)EN` and `(8,3)ENW` may likewise be one room whose exit
  list differed between sweeps (west listed log 1964, absent
  log 10435), or two parallel rooms. East was walked only from
  the EN listing; west was never walked.
- **G16** `(10,7)W` lists only a west exit — a dead end reached east
  from `(9,7)ESW` (log 10286, second green sweep).

Green room/exit listing (branch + doorway + cave; 49 IDs):

- **G11** `(6,8)ES` The green cave (hill): E->(7,8)SW; S->(6,7)NW
- **G12** `(7,8)SW` The green cave (hill): S->(7,7)ENS; W->(6,8)ES
- **G8** `(4,7)ES` A branch off the north tunnel: E->(5,7)EW*; S->(4,6)NW
- **G9** `(5,7)EW*` The green cave (hill): E->(6,7)NW; W->(4,7)ES
- **G10** `(6,7)NW` The green cave (hill): N->(6,8)ES; W->(5,7)EW*
- **G13** `(7,7)ENS` The green cave (hill): E->(8,7)ESW; N->(7,8)SW; S->(7,6)NS
- **G14** `(8,7)ESW` The green cave (hill): E->(9,7)ESW; S UNTESTED; W->(7,7)ENS
- **G15** `(9,7)ESW` The green cave (hill): E->(10,7)W; S->(9,6)NW; W->(8,7)ESW
- **G16** `(10,7)W` The green cave (hill): W->(9,7)ESW
- **G6** `(3,6)ES` A branch off the north tunnel: E->(4,6)NW; S->(3,5)NW
- **G7** `(4,6)NW` A branch off the north tunnel: N->(4,7)ES; W->(3,6)ES
- **G24** `(6,6)ES` The green cave (hill): E->(7,6)EW; S->(6,5)NS
- **G25** `(7,6)EW` The green cave (hill): E->(8,6)SW; W->(6,6)ES
- **G17** `(7,6)NS` The green cave (hill): N->(7,7)ENS; S UNTESTED
- **G19** `(8,6)ES` The green cave (hill): E->(9,6)NW; S->(8,5)ENS
- **G26** `(8,6)SW` The green cave (hill): S->(8,5)ENS; W->(7,6)EW
- **G18** `(9,6)NW` The green cave (hill): N->(9,7)ESW; W->(8,6)ES
- **G30** `(10,6)ES` The green cave (hill): E->(11,6)SW; S->(10,5)NW
- **G31** `(11,6)SW` The green cave (hill): S->(11,5)NW; W->(10,6)ES
- **G3** `(1,5)ES` A branch off the north tunnel: E->(2,5)EW; S->(1,4)EN
- **G4** `(2,5)EW` A branch off the north tunnel: E->(3,5)NW; W->(1,5)ES
- **G5** `(3,5)NW` A branch off the north tunnel: N->(3,6)ES; W->(2,5)EW
- **G23** `(6,5)NS` The green cave (hill): N->(6,6)ES; S->(6,4)ENS
- **G33** `(7,5)ES` The green cave (hill): E->(8,5)EW; S->(7,4)EN
- **G27** `(8,5)ENS` The green cave (hill): E->(9,5)ESW; N->(8,6)ES/(8,6)SW; S->(8,4)NS
- **G34** `(8,5)EW` The green cave (hill): E->(9,5)EW; W->(7,5)ES
- **G28** `(9,5)ESW` The green cave (hill): E->(10,5)NW; S UNTESTED; W->(8,5)ENS
- **G35** `(9,5)EW` The green cave (hill): E->(10,5)EW; W->(8,5)EW
- **G36** `(10,5)EW` The green cave (hill): E->(11,5)NW; W->(9,5)EW
- **G29** `(10,5)NW` The green cave (hill): N->(10,6)ES; W->(9,5)ESW
- **G32** `(11,5)NW` The green cave (hill): N->(11,6)SW; W->(10,5)EW
- **G2** `(1,4)EN` A branch off the north tunnel: E->(2,4)SW; N->(1,5)ES
- **G1** `(2,4)SW` A branch off the north tunnel: S->(2,3)ENW; W->(1,4)EN
- **G22** `(6,4)ENS` The green cave (hill): E UNTESTED; N->(6,5)NS; S->(6,3)NSW*
- **G37** `(7,4)EN` The green cave (hill): E->(8,4)ESW; N->(7,5)ES
- **G38** `(8,4)ESW` The green cave (hill): E UNTESTED; S->(8,3)EN; W->(7,4)EN
- **G42** `(8,4)NS` The green cave (hill): N->(8,5)ENS; S->(8,3)ENW
- **G20** `(5,3)EW` A doorway: E->(6,3)NSW*; W->(4,3)EW
- **G21** `(6,3)NSW*` The green cave (hill): N->(6,4)ENS; S->(6,2)ENS; W->(5,3)EW
- **G39** `(8,3)EN` The green cave (hill): E->(9,3)SW; N->(8,4)ESW
- **G43** `(8,3)ENW` The green cave (hill): E UNTESTED; N->(8,4)NS; W UNTESTED
- **G40** `(9,3)SW` The green cave (hill): S->(9,2)ENW; W->(8,3)EN
- **G44** `(6,2)ENS` The green cave (hill): E UNTESTED; N->(6,3)NSW*; S->(6,1)EN
- **G41** `(9,2)ENW` The green cave (hill): E UNTESTED; N->(9,3)SW; W UNTESTED
- **G45** `(6,1)EN` The green cave (hill): E->(7,1)EW; N->(6,2)ENS
- **G46** `(7,1)EW` The green cave (hill): E->(8,1)SW; W->(6,1)EN
- **G47** `(8,1)SW` The green cave (hill): S->(8,0)EN; W->(7,1)EW
- **G48** `(8,0)EN` The green cave (hill): E->(9,0)NW; N->(8,1)SW
- **G49** `(9,0)NW` The green cave (hill): N UNTESTED; W->(8,0)EN

## Red cave (east) — ASCII sketch (not to scale; verified grid)

20 rooms, 4 columns x 5 rows. Entry `(2,0)` from the eastern
tunnel. Both `(3,0)` and `(4,0)` are titled "The center of the
red cave" — west from `(4,0)` lands in `(3,0)` (log 7091), so
they are two adjacent center rooms, not one room seen twice.
All grid adjacencies exist in the exit lists; the five
UNTESTED directions in the listing are grid-adjacent
reciprocals of walked links, never walked themselves.

```
                 north
                   ^
      [R1 ]--[R2 ]--[R3 ]--[R4 ]
        |       |       |       |
      [R5 ]--[R6 ]--[R7 ]<-?--[R8 ]
        |       |       ?v      |
      [R9 ]--[R10]--?->[R11]--[R12]   <- entry row: R9 from the
        |       |       |       |        eastern tunnel (west)
      [R13]--[R14]<-?--[R15]--[R16]
        |       |       |       |
      [R17]--[R18]--[R19]--?->[R20]

R10 and R11 are the two adjacent "center of the red cave" rooms.
? = that direction is listed but was never walked; every ? here
is the reverse of a walked link, so destinations are near-certain
(R7 south, R8 west, R10 east, R15 west, R19 east).
```

Red room/exit listing:

- **R1** `(2,2)ES` The red cave: E->(3,2)ESW; S->(2,1)ENS
- **R2** `(3,2)ESW` The red cave: E->(4,2)ESW; S->(3,1)ENSW; W->(2,2)ES
- **R3** `(4,2)ESW` The red cave: E->(5,2)SW; S->(4,1)ENSW; W->(3,2)ESW
- **R4** `(5,2)SW` The red cave: S->(5,1)NSW; W->(4,2)ESW
- **R5** `(2,1)ENS` The red cave: E->(3,1)ENSW; N->(2,2)ES; S->(2,0)ENSW
- **R6** `(3,1)ENSW` The red cave: E->(4,1)ENSW; N->(3,2)ESW; S->(3,0)ENSW; W->(2,1)ENS
- **R7** `(4,1)ENSW` The red cave: E->(5,1)NSW; N->(4,2)ESW; S UNTESTED; W->(3,1)ENSW
- **R8** `(5,1)NSW` The red cave: N->(5,2)SW; S->(5,0)NSW; W UNTESTED
- **R9** `(2,0)ENSW` The red cave: E->(3,0)ENSW; N->(2,1)ENS; S->(2,-1)ENS; W->(1,0)EW
- **R10** `(3,0)ENSW` The center of the red cave: E UNTESTED; N->(3,1)ENSW; S->(3,-1)ENSW; W->(2,0)ENSW
- **R11** `(4,0)ENSW` The center of the red cave: E->(5,0)NSW; N->(4,1)ENSW; S->(4,-1)ENSW; W->(3,0)ENSW
- **R12** `(5,0)NSW` The red cave: N->(5,1)NSW; S->(5,-1)NSW; W->(4,0)ENSW
- **R13** `(2,-1)ENS` The red cave: E->(3,-1)ENSW; N->(2,0)ENSW; S->(2,-2)EN
- **R14** `(3,-1)ENSW` The red cave: E->(4,-1)ENSW; N->(3,0)ENSW; S->(3,-2)ENW; W->(2,-1)ENS
- **R15** `(4,-1)ENSW` The red cave: E->(5,-1)NSW; N->(4,0)ENSW; S->(4,-2)ENW; W UNTESTED
- **R16** `(5,-1)NSW` The red cave: N->(5,0)NSW; S->(5,-2)NW; W->(4,-1)ENSW
- **R17** `(2,-2)EN` The red cave: E->(3,-2)ENW; N->(2,-1)ENS
- **R18** `(3,-2)ENW` The red cave: E->(4,-2)ENW; N->(3,-1)ENSW; W->(2,-2)EN
- **R19** `(4,-2)ENW` The red cave: E UNTESTED; N->(4,-1)ENSW; W->(3,-2)ENW
- **R20** `(5,-2)NW` The red cave: N->(5,-1)NSW; W->(4,-2)ENW

## Golden cave (west) — ASCII sketch (not to scale; verified ring)

9 rooms. Entry `(-3,0)EN` from the western tunnel. One
asymmetric link: `(-1,1)NW` west lands in `(-2,1)ES`, but
`(-2,1)ES` lists no west exit (log 2584-2592). Its south exit
reads "(wall)" (log 2590) and was never walked.

```
                 north
                   ^
      [Au1]--[Au2]--[Au3]
        |             |
      [Au4]           [Au5]
        |             |
      [Au6]     [Au7]--[Au8]
        |         |
      [Au9]       +-- S "(wall)" ?
        |
        +--E-- western tunnel --E-- THE CRUX

Au9 is the entry room. Au8 west lands in Au7, but Au7 lists no
west exit (only east, back to Au8, and the untested "(wall)"
south). ? = listed, never walked.
```

Golden room/exit listing:

- **Au1** `(-3,3)ES` The golden cave: E->(-2,3)EW; S->(-3,2)NS
- **Au2** `(-2,3)EW` The golden cave: E->(-1,3)SW; W->(-3,3)ES
- **Au3** `(-1,3)SW` The golden cave: S->(-1,2)NS; W->(-2,3)EW
- **Au4** `(-3,2)NS` The golden cave: N->(-3,3)ES; S->(-3,1)NS
- **Au5** `(-1,2)NS` The golden cave: N->(-1,3)SW; S->(-1,1)NW
- **Au6** `(-3,1)NS` The golden cave: N->(-3,2)NS; S->(-3,0)EN
- **Au7** `(-2,1)ES` The golden cave: E->(-1,1)NW; S->western tunnel via openable wall-door (session 141: "The wall seems to be closed."; `open wall` -> "You open the wall."; south to The western tunnel, exits N/E/W; closed after)
- **Au8** `(-1,1)NW` The golden cave: N->(-1,2)NS; W->(-2,1)ES
- **Au9** `(-3,0)EN` The golden cave: E->(-2,0)EW; N->(-3,1)NS

## Blue cave (south) — ASCII sketch (not to scale; verified grid)

23 rooms (session 141 found the 23rd). Entry `(0,-2)NSW` from
the southern tunnel (north edge, east end). South from
`(-4,-3)NSW` (B7) opens B23, a dead-end blue room listing
only its north exit back. No untested exits remain in blue.

```
                 north
                   ^
                                       southern tunnel
                                                     |
               [B1 ]----[B2 ]    [B3 ]----[B4 ]----[B5 ]   <- entry row (B5)
                 |        |        |        |        |
      [B6 ]----[B7 ]    [B8 ]----[B9 ]    [B10]    [B11]
        |        ?v       |        |        |        |
      [B12]      ?      [B13]    [B14]    [B15]    [B16]
        |                 |        |        |        |
      [B17]----[B18]----[B19]----[B20]----[B21]----[B22]

B7 south (?) is the maze's only untested exit: it points at the
empty cell below B7 -- either a 23rd room or an asymmetric link.
Note the gaps: B2-B3, B7-B8, B9-B10 and B10-B11 have no
connecting exit; the west block (B1/B2/B6/B7/B12/B17/B18) joins
the rest only along the bottom row.
```

Blue room/exit listing:

- **B1** `(-4,-2)ES` The blue cave: E->(-3,-2)SW; S->(-4,-3)NSW
- **B2** `(-3,-2)SW` The blue cave: S->(-3,-3)ENS; W->(-4,-2)ES
- **B3** `(-2,-2)ES` The blue cave: E->(-1,-2)ESW; S->(-2,-3)NSW
- **B4** `(-1,-2)ESW` The blue cave: E->(0,-2)NSW; S->(-1,-3)NS; W->(-2,-2)ES
- **B5** `(0,-2)NSW` The blue cave: N->(0,-1)NS; S->(0,-3)NS; W->(-1,-2)ESW
- **B6** `(-5,-3)ES` The blue cave: E->(-4,-3)NSW; S->(-5,-4)NS
- **B7** `(-4,-3)NSW` The blue cave: N->(-4,-2)ES; S->B23 (session 141); W->(-5,-3)ES
- **B23** `(-4,-4)N` The blue cave: N->B7 (session 141; 23rd room, dead end)
- **B8** `(-3,-3)ENS` The blue cave: E->(-2,-3)NSW; N->(-3,-2)SW; S->(-3,-4)NS
- **B9** `(-2,-3)NSW` The blue cave: N->(-2,-2)ES; S->(-2,-4)NS; W->(-3,-3)ENS
- **B10** `(-1,-3)NS` The blue cave: N->(-1,-2)ESW; S->(-1,-4)NS
- **B11** `(0,-3)NS` The blue cave: N->(0,-2)NSW; S->(0,-4)NS
- **B12** `(-5,-4)NS` The blue cave: N->(-5,-3)ES; S->(-5,-5)EN
- **B13** `(-3,-4)NS` The blue cave: N->(-3,-3)ENS; S->(-3,-5)ENW
- **B14** `(-2,-4)NS` The blue cave: N->(-2,-3)NSW; S->(-2,-5)ENW
- **B15** `(-1,-4)NS` The blue cave: N->(-1,-3)NS; S->(-1,-5)ENW
- **B16** `(0,-4)NS` The blue cave: N->(0,-3)NS; S->(0,-5)NW
- **B17** `(-5,-5)EN` The blue cave: E->(-4,-5)EW; N->(-5,-4)NS
- **B18** `(-4,-5)EW` The blue cave: E->(-3,-5)ENW; W->(-5,-5)EN
- **B19** `(-3,-5)ENW` The blue cave: E->(-2,-5)ENW; N->(-3,-4)NS; W->(-4,-5)EW
- **B20** `(-2,-5)ENW` The blue cave: E->(-1,-5)ENW; N->(-2,-4)NS; W->(-3,-5)ENW
- **B21** `(-1,-5)ENW` The blue cave: E->(0,-5)NW; N->(-1,-4)NS; W->(-2,-5)ENW
- **B22** `(0,-5)NW` The blue cave: N->(0,-4)NS; W->(-1,-5)ENW

## Crux Down — lower stone room entered; hole below NOT entered

Down from the Crux is a lower stone room (entered log
3203-3213): "a hole in the middle of the floor. It appears to
be a way down, but there does not appear to be any way back
up." Exits: Up to the Crux, Down (the hole) UNTESTED. The hole
stays unentered unless Fred orders otherwise.

## Session 141 exit check (2026-12-11)

Timeboxed check ordered by Fred; floor hole left unentered.
No mobs or loot found anywhere in the caves.

- **Blue:** B7 `(-4,-3)NSW` south -> "The blue cave", exits
  North only — a 23rd room (B23), dead end. Blue complete.
- **Golden:** Au7 `(-2,1)ES` south "(wall)": "The wall seems
  to be closed."; `open wall` -> "You open the wall."; south
  -> "The western tunnel" (exits North/East/West, the known
  second western-tunnel room; north is the wall-door back).
  Wall closed after. Golden complete — a second entrance
  route, not an onward exit.
- **Red (incidental):** R10 `(3,0)ENSW` "The center of the
  red cave" east -> "The center of the red cave" ENSW, east
  again -> NSW, returned west. Other red untested directions
  (R7 S, R8 W, R15 W, R19 E) not identity-resolved this trip.
- **Green:** all 11 listed untested exits were walked in
  some instance, plus the (8,5)ENS north exit from both
  approaches — destinations recorded in the session 141
  handback (notes-52). Duplicate signatures are proven:
  ENS north approached from (8,6)SW and from (8,6)ES lands
  differently, and one ENS room's south chain ends in a
  North-only dead end unlike the other's. Because signature
  does not prove identity in green, G38 `(8,4)ESW` east and
  G41 `(9,2)ENW` east/west cannot be claimed resolved, and
  one eastward chain from G44 `(6,2)ENS` reached an ENSW
  room matching no listing. No onward exit, mob, or loot.
