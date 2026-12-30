# LCSC order: i2c-display-100

- Boards: **100**
- Buffer: small passives +10% (min 20), other +5% (min 2); price-break bump on
- Lines: 17 on LCSC (17 OK, 0 SHORT, 0 unknown stock), 1 not on LCSC, 0 DNP skipped
- Order total: **USD 342.41** (≈ USD 3.424 per board, spares included; 0 line(s) unpriced). Excludes shipping and duties.
- Stock and prices checked: 2026-10-29, 2026-10-30, 2026-11-01, 2026-11-03, 2026-11-07, 2026-12-02, 2026-12-05, 2026-12-14, 2026-12-19, 2026-12-21, 2026-12-22, 2026-12-23. Recheck anything older than a few days before paying.
- Upload: `i2c-display-100-lcsc-upload.csv` at lcsc.com/bom. Map Quantity and LCSC Part Number; leave Quantity Multiple at 1.

## Needs attention

- **Not on LCSC** (DS1, KW4-56NCLB-P, LED_7Seg_4Digit_0.56in_Clock_14pin, 4/board): source elsewhere or add an LCSC code

## Lines

| LCSC | MPN | Refs | /board | Base | Buffer | Need | MOQ | ×Mult | **Order** | Spares | Unit $ | Line $ | Stock | Status | Note |
|---|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|---|---|
| C96446 | CL10A106MA8NRNC | C1,C2,C3,C4,C5,C6,C8 | 15 | 1500 | 150 (small passive) | 1650 | 20 | 20 | **1660** | 160 | 0.0164 | 27.22 | 122,880 | OK | rounded 1650->1660 (moq 20, x20) |
| C72475 | RVT1C101M0605 | C7 | 1 | 100 | 5 (other) | 105 | 20 | 20 | **120** | 20 | 0.0279 | 3.35 | 57,540 | OK | rounded 105->120 (moq 20, x20) |
| C83329 | SMAJ5.0A | D1 | 1 | 100 | 5 (other) | 105 | 5 | 5 | **105** | 5 | 0.0948 | 9.95 | 38,430 | OK |  |
| C125099 | LTST-C191KRKT | D2,D3 | 2 | 200 | 10 (other) | 210 | 20 | 20 | **220** | 20 | 0.0148 | 3.26 | 341,300 | OK | rounded 210->220 (moq 20, x20) |
| C126818 | 1206L110THYR | F1 | 1 | 100 | 5 (other) | 105 | 10 | 10 | **110** | 10 | 0.0447 | 4.92 | 17,080 | OK | rounded 105->110 (moq 10, x10) |
| C157991 | B5B-XH-A(LF)(SN) | J1,J2 | 2 | 200 | 10 (other) | 210 | 5 | 5 | **210** | 10 | 0.0661 | 13.88 | 79,090 | OK |  |
| C474881 | KF301-5.0-2P | J3 | 1 | 100 | 5 (other) | 105 | 5 | 5 | **105** | 5 | 0.0847 | 8.89 | 70,615 | OK |  |
| C65114 | 2.54-2*3P | J4 | 1 | 100 | 5 (other) | 105 | 10 | 10 | **110** | 10 | 0.0360 | 3.96 | 75,330 | OK | rounded 105->110 (moq 10, x10) |
| C5305 | 2.54 | J4 | 2 | 200 | 10 (other) | 210 | 50 | 50 | **250** | 50 | 0.0099 | 2.48 | 636,850 | OK | rounded 210->250 (moq 50, x50) |
| C144395 | B4B-XH-A(LF)(SN) | P1,P2,P3,P4,J1 | 8 | 800 | 40 (other) | 840 | 10 | 10 | **840** | 40 | 0.0349 | 29.32 | 453,010 | OK |  |
| C15127 | AO3401A | Q1 | 1 | 100 | 5 (other) | 105 | 5 | 5 | **105** | 5 | 0.0631 | 6.63 | 769,125 | OK |  |
| C23162 | 0603WAF4701T5E | R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,R12,R13,R14,R15,R16,R17 | 17 | 1700 | 170 (small passive) | 1870 | 100 | 100 | **1900** | 200 | 0.0013 | 2.47 | 10,600,400 | OK | rounded 1870->1900 (moq 100, x100) |
| C11996 | 4D03WGJ0151T5E | RN1,RN2 | 8 | 800 | 80 (small passive) | 880 | 100 | 100 | **1000** | 200 | 0.0087 | 8.70 | 23,600 | OK | rounded 880->900 (moq 100, x100); price break 900->1000 saves 1.02 |
| C130026 | TCA9548APWR | U1 | 1 | 100 | 5 (other) | 105 | 1 | 1 | **105** | 5 | 0.5225 | 54.86 | 24,752 | OK |  |
| C5444733 | HT16K33A-20SOP | U1 | 4 | 400 | 20 (other) | 420 | 1 | 1 | **420** | 20 | 0.3507 | 147.29 | 6,174 | OK |  |
| C5446 | XC6206P332MR-G | U2 | 1 | 100 | 5 (other) | 105 | 5 | 5 | **105** | 5 | 0.1042 | 10.94 | 705,250 | OK |  |
| C2836319 | SRV05-4 | U3,U4 | 2 | 200 | 10 (other) | 210 | 20 | 20 | **220** | 20 | 0.0195 | 4.29 | 447,360 | OK | rounded 210->220 (moq 20, x20) |
