# I2C Display seven-segment board: post-route and DFT review

## 1. Header
| Field | Value |
|---|---|
| Revision | 4, routed |
| Board | `I2C_Display_7Seg.kicad_pcb`, 2 layers, 50 x 33 mm, origin (100, 60) |
| Tools | route_review_check.py, route_check.py, finish_router.py audit, KiCad 7 DRC engine, kicad-happy PCB and EMC, KiCad 9.0.4 DRC with schematic parity (2026-12-24 16:43) |
| Date | 2026-12-24 |

I routed and reviewed this myself, so it is a self-check, not an independent sign-off.

## 2. Verdict
> **PASS**

| Severity | Count |
|---|---:|
| BLOCKER | 0 |
| WARNING | 0 |
| Tool findings judged harmless | 27 |
| Skipped | 0 |

## 3. Open findings
None.

## 4. Standards, DRC and EMC
| Check | Result |
|---|---|
| Narrowest track | 0.20 mm (JLCPCB Basic minimum 0.15 mm) |
| Vias | 0.6 mm pad, 0.3 mm hole (standard, no surcharge) |
| Power tracks | 5 V and digit lines 0.4 mm. 137 mA peak needs far less. |
| Via in pad | None |
| KiCad 7 DRC engine | 0 errors, 0 unconnected |
| KiCad 9 DRC | 0 errors, 0 unconnected, 0 schematic differences. 17 warnings: 14 printed lines past the board edge (display and J1 outlines), 3 fiducials that differ from the library copy. All cosmetic |

## 5. Buses
SDA and SCL run side by side on the front from J1 to U1.

| Group | Nets | Length mm | Spacing median / P90 mm | Same layer | Status |
|---|---|---|---|---|---|
| I2C:DISP | DISP_SCL, DISP_SDA | 23.51 / 19.27 | 1.27 / 2.5 | 90.2 % | PASS |

There is no switching regulator, crystal, radio or mains on the board, so the noise rules have nothing to flag.

## 6. Soldering, copper and ground
- Ground copper on both sides, filled, with thermal reliefs (0.3 mm spokes, 0.25 mm gap).
- Tracks leave every IC pad straight. No 90 degree or acute corners, no staircases.
- 45 ground vias. Every data via has a ground via within 4 mm.

## 7. Test pads and harmless findings
All 4 test pads are connected on the bottom. Smallest pitch 2.75 mm, smallest edge distance 8.0 mm.

Moved since the approved placement:
- TP4 (SCL test pad) moved from (45.2, 12.45) to (41.95, 15.4), below TP3, for a shorter branch.

| Source | Where | Finding | Why it is harmless |
|---|---|---|---|
| kicad-happy GP-001 | 17 nets | Gaps in the ground under a track | Unavoidable where tracks cross on 2 layers. The fastest signal is I2C at 100 kHz; most others are static or change about once a millisecond |
| kicad-happy RP-001 | 8 nets | No ground via within 1 mm of a signal via | That limit is for fast signals. These have one within about 4 mm |
| kicad-happy PM-002 | DS1 | Courtyard overhangs the edge by 0.6 mm | The display body is 50.2 mm wide on a 50 mm board, by design |
| kicad-happy TE-001 | board | 8 % of nets have a test pad | Supply, GND, SDA and SCL are covered. Segment lines are checked by lighting the display |

## 8. Not verified
- Nothing measured on hardware yet.
