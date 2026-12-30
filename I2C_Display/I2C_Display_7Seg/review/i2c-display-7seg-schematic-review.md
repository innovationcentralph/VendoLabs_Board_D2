# Seven-segment display board: schematic review

## 1. Header and run metadata
| Field | Value |
|---|---|
| Schematic | `I2C_Display_7Seg.kicad_sch`, KiCad 9 format, 1 sheet, A3, 11 symbols, 25 nets |
| Intent | `display-board-architecture.json` (block diagram rev H) |
| Tools run | kicad-happy, schematic_review_check.py, KiCad 9.0.4 ERC and netlist, netlist trace |
| ERC | 0 errors, 0 warnings on this corrected sheet |
| Passes | 7 of the 10 allowed |
| Date | 2026-12-23 |

I drew and reviewed this myself, so it is a self-check, not an independent sign-off.

## 2. Verdict
> **PASS WITH WARNINGS.** No open blockers.

| Severity | Open |
|---|---:|
| BLOCKER | 0 |
| WARNING | 2 |
| Tool findings judged false or intended | 6 |
| Waived | 1 |
| Skipped | 0 |

### Fixed: wrong driver pinout (blocker)
Revisions 1 and 2 had the wrong pin numbers on all 20 pins of U1 (HT16K33A-20SOP). A board built from them would not work, and +5 V would have gone to the chip's ground pin. The symbol now follows Holtek's datasheet Rev. 1.11, page 5. An older Holtek datasheet and the pin-compatible VK16K33 agree.

ERC could not catch this, because it only checks the symbol, not the real chip. The earlier trace missed it because it used the same wrong table. The trace now reads the pins from the PDF, and it fails on the old sheet.

Changed in revision 2: C1 and C2 are both 10 µF 25 V 0603, the same part as on the main board. That leaves 3 SMD part types and 5 placements.

## 3. Open warnings
| # | Item | Action |
|---|---|---|
| W1 | DS1 has no LCSC number | Buy KW4-56NCLB-P (common cathode, 14 pins) or an exact match. Check a sample with a multimeter |
| W2 | The two colon dots share one 150 Ω resistor, as in the Adafruit reference, so each gets about half a segment's current | Judge the brightness on the prototype |

## 4. Wiring, checked from KiCad's netlist
| Driver pin | Name | Goes to | Display pin |
|---:|---|---|---:|
| 17 | ROW0 | Segment a | 13 |
| 16 | ROW1 | Segment b and colon anode | 9 and 8 |
| 15 | ROW2 | Segment c | 4 |
| 14 | ROW3 | Segment d | 2 |
| 13 | ROW4 | Segment e | 1 |
| 12 | ROW5 | Segment f | 12 |
| 11 | ROW6 | Segment g | 5 |
| 10 | ROW7 | Decimal point | 3 |
| 2 | COM0 | Digit 1 | 14 |
| 3 | COM1 | Digit 2 | 11 |
| 4 | COM2 | Colon cathode | 7 |
| 5 | COM3 | Digit 3 | 10 |
| 6 | COM4 | Digit 4 | 6 |

Display pins match the Luckylight datasheet page you sent. Driver pins match page 5 of Holtek's datasheet. A straight ribbon connects pin 1 to pin 1.

## 5. Margins
| Check | Value | Limit |
|---|---|---|
| Peak current per digit pin | 135 mA | 160 mA minimum rating |
| Resistor heat, worst case | 24 mW per element | 62.5 mW |
| Capacitor voltage | 25 V parts on 5 V | At least twice the rail |

## 6. Tool findings that are not defects
| Finding | Why |
|---|---|
| "No pull-up" on DISP_SDA and DISP_SCL (4 findings from two tools) | The 4.7 kΩ pull-ups are on the main board. Fitting them here too would double them |
| "No pull-up" on ROW7/K8/INT | Used as a segment output, not an interrupt |
| Segment resistor block "not matched" | RN1 and RN2 are present; the checker doesn't recognise arrays |
| Waived: no power LED | The rail's LED is on the main board. See `house-rules.md` |

## 7. Still to do
1. Compare the display footprint with a real sample. It has 14 holes, 2.54 mm pitch, rows 15.24 mm apart.
