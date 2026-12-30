"""Main board, I2C 16-Digit Display System rev H.
Reference circuits: TI TCA9548A typical application, Torex XC6206, SRV05-4 rail clamp, P-FET reverse-battery protection.
Build: python build_schematic.py   (HW_SCHEMATIC = hw-schematic/scripts)"""
import os, sys
sys.path.insert(0, os.environ.get("HW_SCHEMATIC", r"C:\rms\hw-product-dev\skills\hw-schematic\scripts"))
from kisch import Sheet, print_report
NAME = "I2C_Display_Main"
s = Sheet(NAME, paper="A3")
s.use_lib(NAME, "lib/%s.kicad_sym" % NAME)
s.rail("+5V_D", "+5V_L", "+3V3")
P = NAME + ":"
# One resistor value and one ceramic value for the whole board (few pick-and-place feeders).
# 10 uF is shared with the display board.
R4K7 = dict(lcsc="C23162", mpn="0603WAF4701T5E", mfr="UNI-ROYAL")
C10U = dict(lcsc="C96446", mpn="CL10A106MA8NRNC", mfr="Samsung")
LED = dict(lcsc="C125099", mpn="LTST-C191KRKT", mfr="Lite-On")
SRV = dict(lcsc="C2836319", mpn="SRV05-4", mfr="MSKSEMI")
XH4 = dict(lcsc="C144395", mpn="B4B-XH-A(LF)(SN)", mfr="JST", footprint=NAME + ":JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical")
XH5 = dict(lcsc="C157991", mpn="B5B-XH-A(LF)(SN)", mfr="JST", footprint=NAME + ":JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical")
JP = dict(fields={"Note": "solder pads, no part to buy"})

# ---------------------------------------------------------------- display power
s.section("DISPLAY POWER IN  (5 V ONLY)", (12.7, 12.7), (165.1, 86.36))
j3 = s.part(P + "Screw_Terminal_01x02", "J3", (25.4, 38.1), mirror="y", value="5V ONLY",
            lcsc="C474881", mpn="KF301-5.0-2P", mfr="Cixi Kefa Elec")
s.nets(j3, {"1": "+5V_IN", "2": "GND"})
f1 = s.part(P + "Polyfuse", "F1", (53.34, 38.1), rot=90, value="1.1A hold 8V",
            lcsc="C126818", mpn="1206L110THYR", mfr="Littelfuse")
s.nets(f1, {"1": "+5V_IN", "2": "+5V_F"})
q1 = s.part(P + "AO3401A", "Q1", (78.74, 40.64), rot=90, ref_pos=(88.9, 43.18), val_pos=(90.17, 45.72), value="AO3401A", lcsc="C15127", mpn="AO3401A", mfr="AOS")
s.nets(q1, {"D": "+5V_F", "S": "+5V_D", "G": "Q1_GATE"})
s.lead_out(q1["G"], 12.7)
s.inline(q1["G"], "r", "R1", "4.7k", "GND", **R4K7)
s.decap(q1["S"], ("C1", "10uF 25V", C10U), ("C8", "10uF 25V", C10U))
d1 = s.part(P + "D_Zener", "D1", (111.76, 45.72), rot=270, value="SMAJ5.0A", lcsc="C83329", mpn="SMAJ5.0A", mfr="Littelfuse")
s.nets(d1, {"K": "+5V_D", "A": "GND"})
c7 = s.part(P + "C_Polarized", "C7", (99.06, 62.23), value="100uF 16V", lcsc="C72475", mpn="RVT1C101M0605", mfr="ROQANG",
            fields={"Note": "damps supply hot-plug ringing"})
s.nets(c7, {"1": "+5V_D", "2": "GND"})
s.r("R2", "4.7k", (132.08, 38.1), "+5V_D", "LED_5V_A", rot=90, **R4K7)
s.led("D2", "RED +5V_D", (156.21, 38.1), anode="LED_5V_A", cathode="GND", rot=180, **LED)
s.tp_on(f1["1"], "TP1", side=1)
s.tp_on(f1["2"], "TP9", side=1)
s.tp("TP2", "+5V_D", (127, 60.96))
s.tp("TP3", "GND", (142.24, 60.96))
s.flag("+5V_D", (139.7, 86.36))
s.flag("GND", (165.1, 86.36))
s.note("5 V +/-5 %, 1 A or more. A 12 V or 24 V supply destroys the display drivers.\n"
       "Q1 blocks swapped wires (body diode conducts first, then the channel at about 60 mR).\n"
       "D1 sits after Q1 so swapped wires cannot trip F1. It clamps short spikes only.\n"
       "C7 damps the ringing when a live supply is plugged in (long wire).\n"
       "+5V_D and +5V_L are separate supplies. Never join them; GND is common.", (17.78, 95.25))

# ---------------------------------------------------------------- 3.3 V LDO
s.section("3.3 V LDO  (LOGIC)", (182.88, 12.7), (104.14, 86.36))
u2 = s.part(P + "XC6206PxxxMR", "U2", (231.14, 38.1), ref_pos=(236.22, 45.72), val_pos=(241.3, 48.26), value="XC6206P332MR-G", lcsc="C5446", mpn="XC6206P332MR-G", mfr="Torex")
s.nets(u2, {"VI": "+5V_L", "VO": "+3V3", "GND": "GND"})
s.decap(u2["VI"], ("C2", "10uF 25V", C10U))
s.decap(u2["VO"], ("C3", "10uF 25V", C10U))
s.r("R3", "4.7k", (208.28, 63.5), "+3V3", "LED_3V3_A", rot=90, **R4K7)
s.led("D3", "RED +3V3", (233.68, 63.5), anode="LED_3V3_A", cathode="GND", rot=180, **LED)
s.tp("TP4", "+5V_L", (257.81, 60.96))
s.tp("TP5", "+3V3", (274.32, 60.96))
s.flag("+5V_L", (213.36, 83.82))
s.flag("+3V3", (238.76, 83.82))
s.note("Powered from the MCU board through the I2C port: logic only, a few mA.", (187.96, 95.25))

# ---------------------------------------------------------------- address
s.section("BOARD ADDRESS", (292.1, 12.7), (114.3, 86.36))
j4 = s.part(P + "Conn_02x03_Odd_Even", "J4", (325.12, 45.72), mirror="y", value="ADDRESS A0 A1 A2", lcsc="C65114", mpn="2.54-2*3P", mfr="BOOMELE",
            ref_pos=(325.12, 35.56), val_pos=(325.12, 53.34), fields={"Note": "one 2.54 mm jumper per address pin; ship with none fitted"})
s.nets(j4, {"1": "ADDR_A0", "3": "ADDR_A1", "5": "ADDR_A2"})
s.nets(j4, {"2": "GND", "4": "GND", "6": "GND"})
for ref, net, y in (("R4", "ADDR_A0", 27.94), ("R5", "ADDR_A1", 43.18), ("R6", "ADDR_A2", 58.42)):
    r = s.r(ref, "4.7k", (373.38, y), "+3V3", None, rot=90, **R4K7)
    s.nets(r, {"2": net}, label=True, anchor=False)
s.note("A jumper pulls its address pin to GND. A0 counts 1, A1 counts 2, A2 counts 4.\n"
       "Fitted jumpers add up to the board number minus 1. Address = 0x78 - board number.\n"
       "Board 1: none = 0x77      Board 2: A0 = 0x76      Board 3: A1 = 0x75      Board 4: A0+A1 = 0x74\n"
       "Board 5: A2 = 0x73        Board 6: A0+A2 = 0x72   Board 7: A1+A2 = 0x71\n"
       "Never fit all three: 0x70 is the address of the display drivers.", (297.18, 78.74))

# ---------------------------------------------------------------- I2C ports
s.section("I2C PORTS  (3.3 V LOGIC)", (12.7, 104.14), (114.3, 139.7))
# Both ports use the J10 order of the MCU board, so every chain cable is a straight 1:1 cable.
PORT = {"1": "GND", "2": "I2C_INT", "3": "I2C_SDA", "4": "I2C_SCL", "5": "+5V_L"}
for ref, y, t in (("J1", 134.62, "PORT A  (as J10)"), ("J2", 203.2, "PORT B  (as J10)")):
    j = s.header(ref, 5, (25.4, y), value=t, mirror="y", **XH5)
    s.nets(j, PORT, label=ref != "J1", anchor=ref == "J1")
for ref, cr, y in (("U3", "C4", 142.24), ("U4", "C5", 208.28)):
    u = s.part(P + "SRV05-4", ref, (83.82, y), value="SRV05-4", ref_pos=(96.52, y - 7.62), val_pos=(100.33, y + 8.89), **SRV)
    s.nets(u, {"1": "I2C_SDA", "3": "I2C_SCL", "4": "I2C_INT", "5": "+5V_L", "2": "GND"}, label=True, anchor=False)
    s.nc(u, "6")
    s.lead_out(u["5"], 15.24)
    s.decap(u["5"], (cr, "10uF 25V", C10U))
s.tp_bank([("TP6", "I2C_SDA"), ("TP7", "I2C_SCL"), ("TP8", "I2C_INT")], (45.72, 162.56), face="right")
s.note("J1 and J2 are identical: 1 GND | 2 INT | 3 SDA | 4 SCL | 5 +5V_L. Either one can be in or out.\n"
       "Use straight cables only (1 to 1). On the MCU board use J10: J11 is mirrored and swaps +5V and GND.\nPlace J1 and J2 facing the same way, U3 beside J1, U4 beside J2.", (17.78, 238.76))

# ---------------------------------------------------------------- pull-ups and reset
s.section("BUS PULL-UPS & RESET", (132.08, 104.14), (66.04, 139.7))
for jr, rr, net, y in (("JP1", "R7", "I2C_SDA", 124.46), ("JP2", "R8", "I2C_SCL", 142.24)):
    jp = s.part(P + "SolderJumper_2_Open", jr, (171.45, y), value="PULL-UP", **JP)
    s.nets(jp, {"1": "PU_%s" % net[4:], "2": net})
    s.r(rr, "4.7k", (148.59, y), "+3V3", "PU_%s" % net[4:], rot=90, **R4K7)
jp4 = s.part(P + "SolderJumper_2_Bridged", "JP4", (163.83, 185.42), value="INT-RESET", fields={"Note": "bridged on the PCB; cut to separate"})
s.nets(jp4, {"1": "I2C_INT", "2": "MUX_RST_N"})
s.pull(jp4["2"], "R9", "4.7k", "+3V3", **R4K7)
s.note("Bridge JP1 and JP2 on ONE board in the chain.\nMCU pulls INT low to reset the I2C switch\non every chained board. Cut JP4 to\nseparate INT from reset.", (137.16, 238.76))

# ---------------------------------------------------------------- I2C switch
s.section("I2C SWITCH  (3.3 V TO 5 V)", (203.2, 104.14), (127, 139.7))
u1 = s.part(P + "TCA9548APWR", "U1", (241.3, 175.26), ref_pos=(231.14, 152.4), val_pos=(254, 200.66), value="TCA9548APWR", lcsc="C130026", mpn="TCA9548APWR", mfr="Texas Instruments")
m = {"SCL": "I2C_SCL", "SDA": "I2C_SDA", "3": "MUX_RST_N", "A0": "ADDR_A0", "A1": "ADDR_A1", "A2": "ADDR_A2", "VCC": "+3V3", "GND": "GND"}
for n in range(4):
    m["SC%d" % n] = "CH%d_SCL" % n
    m["SD%d" % n] = "CH%d_SDA" % n
s.nets(u1, m)
s.nc(u1, *["SC%d" % n for n in range(4, 8)], *["SD%d" % n for n in range(4, 8)])
s.lead_out(u1["VCC"], 15.24)
s.decap(u1["VCC"], ("C6", "10uF 25V", C10U))
for i in range(8):
    r = s.r("R%d" % (10 + i), "4.7k", (307.34, 121.92 + 12.7 * i), None, "+5V_D", rot=90, **R4K7)
    s.nets(r, {"1": "CH%d_%s" % (i // 2, ("SCL", "SDA")[i % 2])}, label=True, anchor=False)
s.note("One control byte: 1 << n opens channel n after STOP; 0x00 closes all.\nVCC = 3.3 V limits the pass voltage to about 2.7 V, so the 3.3 V bus\nnever sees 5 V. Pull-ups on 5 V are always fitted.\nChannels 4-7 unused: never enable them.", (208.28, 238.76))

# ---------------------------------------------------------------- ribbon ports
s.section("RIBBON PORTS", (335.28, 104.14), (71.12, 139.7))
for n in range(4):
    j = s.header("P%d" % (n + 1), 4, (391.16, 127 + n * 27.94), value="DISPLAY %d" % (n + 1), **XH4)
    s.nets(j, {"1": "+5V_D", "2": "CH%d_SDA" % n, "3": "GND", "4": "CH%d_SCL" % n})
s.note("1 +5V_D | 2 SDA | 3 GND | 4 SCL, 5 V logic.", (340.36, 238.76))
rep = s.save(NAME + ".kicad_sch"); print_report(rep)
# solder jumpers are bare pads: keep them out of the BOM
import re
t = open(NAME + ".kicad_sch", encoding="utf-8").read(); out = []
for b in re.split(r"(?=\n\t?\s*\(symbol\s)", t):
    if re.search(r'\(property "Reference" "JP\d+"', b):
        b = b.replace("(in_bom yes)", "(in_bom no)", 1)
    out.append(b)
open(NAME + ".kicad_sch", "w", encoding="utf-8", newline="\n").write("".join(out))
