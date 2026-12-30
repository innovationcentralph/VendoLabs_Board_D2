# Display board: placement review

**Verdict: READY TO ROUTE.** 0 blockers, 0 warnings. Placement check: 0 errors, 0 warnings.

| | |
|---|---|
| Board | 50 x 33 mm, 2 layers, four M3 holes 3.35 mm from each edge |
| Ratsnest | 258.9 mm, 15 crossings (limit about 1 per net) |
| Congestion peak | 51 % (hot above 100 %) |
| KiCad 7 DRC engine | No courtyard, clearance, hole or edge errors. Unrouted connections are expected |
| Not run | KiCad 9 DRC. Run `run_pcb_checks.cmd` in the parent folder |

I placed and reviewed this myself, so it is a self-check. "Ready to route" is an estimate; no routing has been done.

## Why it is laid out this way
- The display is on the front. The driver, resistors, capacitors and ribbon connector are on the back, so all SMD is placed from one side.
- U1 sits between the display's two pin rows, at least 1 mm from the display pads.
- The board is 50.0 mm wide and the display body 50.2 mm, so displays can stand side by side.

## Good to know
- Reflow the back first, then solder the display and the connector by hand.
- DRC reports silkscreen past the board edge. That is the display outline, 0.1 mm wider on each side. Harmless.
- DS1 is declared as a surface part in the placement JSON so parts may sit behind it. Its real pins were checked by the reviewer and DRC.
