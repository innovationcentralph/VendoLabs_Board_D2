# I2C Display main board: schematic review

## 1. Header and run metadata
| Field | Value |
|---|---|
| Schematic | `I2C_Display_Main.kicad_sch`, KiCad 9 format, 1 sheet, A3, 54 symbols, 26 nets |
| Intent | `main-board-architecture.json` (block diagram rev I) |
| Tools run | KiCad 7 netlist, kicad-happy, schematic_review_check.py, netlist trace |
| ERC | Not run yet on revision 5 (revision 4 was clean). Run `run_checks.cmd` |
| Passes | 8 of the 10 allowed |
| Date | 2026-12-24 |

I drew and reviewed this myself, so it is a self-check, not an independent sign-off.

## 2. Verdict
> **INCOMPLETE until KiCad 9 ERC has run on revision 5.** No open blockers, 4 warnings carried over from revision 4.

| Severity | Open |
|---|---:|
| BLOCKER | 0 |
| WARNING | 4 |
| Tool findings judged false or intended | 8 |
| Skipped | 1 (KiCad 9 ERC) |

## 3. Findings
### Changed in this revision
| Item | Change | Effect |
|---|---|---|
| J4 | 2x3 header, one jumper for each address pin (was a 3-pin header plus solder pad JP3, now removed) | 7 boards by jumper, 0x77 to 0x71. With no jumper the board is 0x77 |
| R4-R6 | All three pull up to +3V3; a jumper pulls the pin to GND | Same part, no new feeder |
| J1, J2 (revision 4) | Both use your J10 order: GND, INT, SDA, SCL, +5V (J2 was mirrored until revision 3) | Any straight cable works in either port |
| Resistors | Every resistor is now 4.7 kΩ 0603. The two arrays became R10-R17 | One feeder instead of six types |
| Ceramic capacitors | All are now 10 µF 25 V 0603 | One feeder instead of four types |
| JP4 | PCB bridge replaces the 0 Ω link between INT and RESET# | Cut it to separate them |
| D2, D3 | LED current is 0.66 mA at 5 V and about 0.3 mA at 3.3 V | D3 is noticeably dimmer |

### Fixed during the earlier passes
| Item | Problem | Fix |
|---|---|---|
| C7 added | Plugging in a live supply through 2.5 m of wire could ring to 6.6 V with four display boards and 7.3 V with one. The display driver's limit is 6.5 V | 100 µF electrolytic. Simulated peak is now 5.2-5.7 V with normal capacitor resistance, 6.2 V in the worst case (one display, very poor capacitor) |
| TP9 added | +5V_F had no test pad | Pad after F1 |
| C4, C5 added | ESD arrays had no local capacitor on their supply pin | One 10 µF each |

### Open warnings
| # | Item | Action |
|---|---|---|
| W1 | D1 (SMAJ5.0A) clamps at up to 9.2 V, above the drivers' 6.5 V limit. C7 handles hot-plug ringing; D1 is only a backup. A wrong supply (12 or 24 V) still destroys the drivers, which you accepted | Print "5 V ONLY" beside J3 |
| W2 | Some XC6206 look-alikes swap the input and output pins | Buy the Torex part, C5446. Don't accept a substitute without checking pins 2 and 3 |
| W3 | J3 uses KiCad's Phoenix 5.0 mm footprint for the KF301. Pitch is 5.0 mm on both. The largest hole or pin callout on the KF301 drawing is 1.2 mm and the footprint drill is 1.3 mm, so the pins fit. The drawn outline (9.8 mm deep) is larger than the KF301 (about 7.7 mm) | Point the wire side at the board edge. Try a real part on the first PCB |
| W4 | The MCU board's J11 is mirrored. A straight cable from it swaps +5V and GND, and this logic supply has no reverse protection | Use only J10 on the MCU board, and only straight cables. Check each cable batch with a meter |

## 4. Intent
Every main-board block is present. Additions beyond the diagram: C4, C5, C7, C8, TP9, and power LEDs D2 and D3 (your house rule).

| Block | Parts |
|---|---|
| Display power in | J3, F1, Q1, R1, D1, C1, C7, C8 |
| I2C ports and ESD | J1, J2, U3, U4 |
| Bus pull-ups | JP1, JP2, R7, R8 |
| INT to reset | R9, JP4 |
| 3.3 V LDO | U2, C2, C3 |
| Address | J4, R4, R5, R6 |
| I2C switch | U1, C6, R10-R17 |
| Ribbon ports | P1-P4 |

## 5. Electrical
### Pin check against datasheets
| Ref | Part | Result |
|---|---|---|
| U1 | TCA9548APWR | All used pins match TI's TSSOP-24 table. Channels 4-7 unconnected; firmware must not enable them |
| U2 | XC6206P332MR-G | 1 GND, 2 output, 3 input, as in Torex's table. 10 µF in and out; Torex allows more than its 1 µF |
| Q1 | AO3401A | 1 gate, 2 source (load), 3 drain (input). Gate limit 12 V |
| U3, U4 | SRV05-4 | Match MSKSEMI's table. I/O 4 unused |
| D1 | SMAJ5.0A | Pin 1 cathode to +5V_D |

### Independent netlist trace
A separate script checks the netlists of both boards: 96 checks, 0 failures. It reads the TCA9548A and HT16K33A pin tables straight from the datasheet PDFs. It covers all eight channel pull-ups, both bus pull-ups, all eight jumper combinations, both I2C ports, all four ribbon ports and the reverse-polarity path.

### Tool findings that are not defects
| Finding | Why |
|---|---|
| 2 × "no pull-up" on I2C_SDA and I2C_SCL | R7 and R8 through JP1 and JP2. Open by design; closed on one board per chain |
| 3 × block "not matched" (address, pull-ups, reset link) | Made of generic resistors, so there is no part number to match. All present |
| 2 × "no declared source" on +5V_IN and +5V_F | Fed from J3 through F1 |

## 6. House rules and test access
- Test pads: +5V_IN, +5V_F, +5V_D, +5V_L, +3V3, GND, SDA, SCL, INT.
- 10 SMD part types, 34 placements. 28 of them come from four feeders: 4.7 kΩ, 10 µF, LED and SRV05-4.
- A 10 µF 0603 loses much of its capacitance at 5 V. C1, C8 and the 100 µF C7 share the bulk job.
- Every purchased part has an LCSC number. JP1, JP2 and JP4 are pads only.
- Two jumper caps per board are in the BOM (C5305). No valid address needs three, and three would give 0x70, which clashes with the display drivers.

## 7. Still to do
0. Run KiCad 9 ERC on revision 5.
1. The XC6206 and SRV05-4 datasheets failed to download. Their pins were checked against the makers' tables online instead.
