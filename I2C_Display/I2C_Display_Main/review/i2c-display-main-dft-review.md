# I2C Display main board: post-route and DFT review

## 1. Header
| Field | Value |
|---|---|
| Revision | 5, routed |
| Board | `I2C_Display_Main.kicad_pcb`, 2 layers, 75 x 50 mm, origin (100, 60) |
| Tools | route_review_check.py, route_check.py, finish_router.py audit, KiCad 7 DRC engine, kicad-happy PCB and EMC, KiCad 9.0.4 DRC with schematic parity (2026-12-24 16:43) |
| Date | 2026-12-24 |

I routed and reviewed this myself, so it is a self-check, not an independent sign-off.

## 2. Verdict
> **PASS**

| Severity | Count |
|---|---:|
| BLOCKER | 0 |
| WARNING | 0 |
| Tool findings judged harmless | 32 |
| Skipped | 0 |

## 3. Open findings
None.

## 4. Standards, DRC and EMC
| Check | Result |
|---|---|
| Narrowest track | 0.20 mm (JLCPCB Basic minimum 0.15 mm) |
| Vias | 0.6 mm pad, 0.3 mm hole (standard, no surcharge) |
| Power tracks | 5 V input 1.2 mm, after the fuse 1.0 mm, display supply trunk 1.0 mm and bus 0.8 mm. 1.1 A needs 0.34 mm for a 10 °C rise. |
| Via in pad | None |
| KiCad 7 DRC engine | 0 errors, 0 unconnected |
| KiCad 9 DRC | 0 errors, 0 unconnected, 0 schematic differences. 1 warning: a line of J1's printed outline touches the board edge. All cosmetic |

## 5. Buses
Eight display lines were drawn by hand as four SDA/SCL pairs. The chain bus runs as one group between J1 and J2.

| Group | Nets | Length mm | Spacing median / P90 mm | Same layer | Status |
|---|---|---|---|---|---|
| I2C:CH0 | CH0_SCL, CH0_SDA | 52.08 / 50.23 | 0.6 / 3.22 | 80.3 % | PASS |
| I2C:CH1 | CH1_SCL, CH1_SDA | 37.98 / 36.13 | 0.65 / 3.56 | 75.0 % | PASS |
| I2C:CH2 | CH2_SCL, CH2_SDA | 24.02 / 22.2 | 0.65 / 3.74 | 61.7 % | PASS |
| I2C:CH3 | CH3_SCL, CH3_SDA | 35.23 / 33.48 | 0.65 / 3.56 | 74.0 % | PASS |
| I2C:I2C | I2C_SCL, I2C_SDA | 92.64 / 87.25 | 0.99 / 4.1 | 79.4 % | PASS |
| I2C:PU | /PU_SCL, /PU_SDA | 2.77 / 3.43 | 1.84 / 2.42 | 94.4 % | PASS |

There is no switching regulator, crystal, radio or mains on the board, so the noise rules have nothing to flag.

## 6. Soldering, copper and ground
- Ground copper on both sides, filled, with thermal reliefs (0.3 mm spokes, 0.25 mm gap).
- Tracks leave every IC pad straight. No 90 degree or acute corners, no staircases.
- 98 ground vias. Every data via has a ground via within 4 mm.

## 7. Test pads and harmless findings
All 9 test pads are connected on the bottom. Smallest pitch 4.0 mm, smallest edge distance 6.5 mm.

Moved since the approved placement:
- TP7 and TP8 (bottom test pads) moved out from under U1 to (29.5, 35.3) and (33.5, 35.3).
- C4 and C5 kept as turned by hand in KiCad.

| Source | Where | Finding | Why it is harmless |
|---|---|---|---|
| kicad-happy GP-001 | 13 nets | Gaps in the ground under a track | Unavoidable where tracks cross on 2 layers. The fastest signal is I2C at 100 kHz; most others are static or change about once a millisecond |
| kicad-happy RP-001 | 16 nets | No ground via within 1 mm of a signal via | That limit is for fast signals. These have one within about 4 mm |
| kicad-happy FD-001 | B.Cu | No fiducials on the bottom | Nothing is machine-placed there, only test pads and solder pads |
| kicad-happy TE-001 | board | 16 % of nets have a test pad | The nine planned pads cover every supply, GND and the bus. The rest are reachable at connectors |
| placement check DFT-003 | TP8 | 1.8 mm from JP2, target 2.0 mm | JP2 is a bare solder pad. A probe still fits |

## 8. Not verified
- Nothing measured on hardware yet.
