# Main board rev 5: placement review

**Verdict: READY WITH FIXES.** 0 blockers, 1 warning, accepted (see below). Placement check: 0 errors, 0 warnings.

| | |
|---|---|
| Board | 75 x 50 mm, 2 layers, four M3 holes 4 mm from each edge |
| Ratsnest | 769.2 mm, 39 crossings over 25 nets (guideline about 1 per net) |
| Congestion peak | 60 % (hot above 100 %) |
| KiCad 7 DRC engine | No courtyard, clearance, hole or edge errors. One silkscreen line of J1 touches the board edge, harmless |
| Not run | KiCad 9 DRC. Run `run_pcb_checks.cmd` in the parent folder |

I placed and reviewed this myself, so it is a self-check. "Ready to route" is an estimate; no routing has been done.

## The open warning
ROUTE-002: 39 straight-line crossings, against a guideline of 25. The layout before the tidy-up showed 21, but that count was misleading: parts lined up exactly on one line hid crossings. With every part nudged by up to 0.15 mm the same layout gave 31 to 38. This one has shorter connections and lower congestion, so the warning is accepted. Each crossing is normally one pair of vias.

## Why it is laid out this way
- J1 left and J2 right, same height, pin 1 at the same end: a straight cable runs flat between boards.
- P1 to P4 stand in one row, in display order, 2 mm apart.
- 5 V enters at the top: J3, F1, Q1, then C7 and D1.
- J4 sits beside the address table printed on the board.
- All SMD parts are on top. The nine test pads and the pull-up solder pads JP1 and JP2 are on the bottom.
- R7 and R8, the pull-up resistors, stay on top so only one side needs pick and place and reflow.
- Small parts stand in rows: R4 to R6 under their jumpers, the 3.3 V group beside U2, the 5 V group under Q1 and D1, and R7 to R9 with C6 beside U1.
- M3 washers up to 7 mm fit.

## Good to know
- U4, the ESD chip for J2, sits below J2, about 6 to 16 mm from its pins. Moving it beside the pins added 6 or more crossings. U3 is directly beside J1.
- The address table and the row labels were added to the board after the label clean-up, so they are in the .kicad_pcb but not in the placement JSON.
