"""Seven-segment display board (one of four identical), I2C 16-Digit Display System rev G.
Pinouts: HT16K33A 20-pin SOP (Holtek) and KW4-56NCLB-P (Luckylight).
Reference circuits: Holtek HT16K33A application circuit; Adafruit 0.56" 7-segment backpack.
Build: python build_schematic.py   (HW_SCHEMATIC = hw-schematic/scripts)"""
import os, sys
sys.path.insert(0, os.environ.get("HW_SCHEMATIC", r"C:\rms\hw-product-dev\skills\hw-schematic\scripts"))
from kisch import Sheet, print_report
NAME = "I2C_Display_7Seg"
s = Sheet(NAME, paper="A3")
s.use_lib(NAME, "lib/%s.kicad_sym" % NAME)
s.rail("+5V_D")
P = NAME + ":"
C10U = dict(lcsc="C96446", mpn="CL10A106MA8NRNC", mfr="Samsung")
RN150 = dict(lcsc="C11996", mpn="4D03WGJ0151T5E", mfr="UNI-ROYAL")
XH4 = dict(lcsc="C144395", mpn="B4B-XH-A(LF)(SN)", mfr="JST",
           footprint=NAME + ":JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical")

s.section("RIBBON INPUT", (12.7, 25.4), (86.36, 137.16))
j1 = s.header("J1", 4, (30.48, 63.5), value="RIBBON IN", mirror="y", **XH4)
s.nets(j1, {"1": "+5V_D", "2": "DISP_SDA", "3": "GND", "4": "DISP_SCL"})
s.tp("TP1", "+5V_D", (27.94, 91.44))
s.tp("TP2", "GND", (45.72, 91.44))
s.tp_bank([("TP3", "DISP_SDA"), ("TP4", "DISP_SCL")], (83.82, 91.44), face="right")
s.flag("+5V_D", (35.56, 124.46))
s.flag("GND", (63.5, 124.46))
s.note("1 +5V_D | 2 SDA | 3 GND | 4 SCL, 5 V logic.\nPull-ups are on the main board (4.7k per channel).\nRibbon 20-50 cm, 26 AWG or thicker.", (17.78, 154.94))

s.section("LED DRIVER & 4-DIGIT CLOCK DISPLAY", (104.14, 25.4), (215.9, 137.16))
u1 = s.part(P + "HT16K33A-20SOP", "U1", (167.64, 81.28), value="HT16K33A-20SOP",
            lcsc="C5444733", mpn="HT16K33A-20SOP", mfr="Holtek")
SEG = ["SEG_A", "SEG_B", "SEG_C", "SEG_D", "SEG_E", "SEG_F", "SEG_G", "SEG_DP"]
m = {"20": "+5V_D", "19": "DISP_SDA", "18": "DISP_SCL", "1": "GND"}
for i, p in enumerate(("17", "16", "15", "14", "13", "12", "11", "10")):
    m[p] = "ROW%d" % i
for p, n in (("2", "DIG1_K"), ("3", "DIG2_K"), ("4", "COLON_K"), ("5", "DIG3_K"), ("6", "DIG4_K")):
    m[p] = n
s.nets(u1, m)
s.nc(u1, "7", "8", "9")
s.decap(u1["20"], ("C1", "10uF 25V", C10U), ("C2", "10uF 25V", C10U))
Y0 = 81.28 - 22.86                       # ROW0 / segment A line
rn1 = s.part(P + "R_Pack04", "RN1", (208.28, Y0 + 5.08), rot=270, ref_pos=(208.28, Y0 - 6.35), val_pos=(208.28, Y0 - 3.81), value="150R x4", **RN150)
rn2 = s.part(P + "R_Pack04", "RN2", (223.52, Y0 + 15.24), rot=270, ref_pos=(223.52, Y0 + 21.59), val_pos=(223.52, Y0 + 24.13), value="150R x4", **RN150)
for rn, k in ((rn1, 0), (rn2, 4)):
    s.nets(rn, {"1": "ROW%d" % k, "2": "ROW%d" % (k+1), "3": "ROW%d" % (k+2), "4": "ROW%d" % (k+3),
                "8": SEG[k], "7": SEG[k+1], "6": SEG[k+2], "5": SEG[k+3]})
ds1 = s.part(P + "KW4-56NCLB-P", "DS1", (271.78, 81.28), value="KW4-56NCLB-P",
             mpn="KW4-56NCLB-P", mfr="Luckylight", fields={"Note": "not on LCSC; common cathode, 14 pins"})
s.nets(ds1, {"13": "SEG_A", "9": "SEG_B", "4": "SEG_C", "2": "SEG_D", "1": "SEG_E", "12": "SEG_F", "5": "SEG_G",
             "3": "SEG_DP", "8": "SEG_B", "14": "DIG1_K", "11": "DIG2_K", "7": "COLON_K", "10": "DIG3_K", "6": "DIG4_K"})
for i, n in enumerate(("DIG1_K", "DIG2_K", "COLON_K", "DIG3_K", "DIG4_K")):
    s.spine(n, (187.96, 83.82 + 2.54*i), (251.46, 83.82 + 2.54*i))
for i, x in enumerate((198.12,)*4 + (213.36,)*4):
    s.spine("ROW%d" % i, (187.96, Y0 + 2.54*i), (x, Y0 + 2.54*i))
s.note("Fixed I2C address 0x70 (7-bit). Wait 1 ms after power-on. VDD must fall to 0 V to reset, so set up at every MCU boot.\n"
       "Start-up: 0x21 oscillator on, 0xA0 ROW output, 0xEF full brightness, 0x81 display on.\n"
       "RAM: 0x00 digit 1, 0x02 digit 2, 0x04 colon (bit 1), 0x06 digit 3, 0x08 digit 4. Bit 0 = a ... bit 6 = g, bit 7 = dp.\n"
       "150R keeps the peak digit current near 135 mA (160 mA minimum rating). Do not fit less.", (109.22, 154.94))
s.note("DS1 must be common cathode with 14 pins (KW4-56NCLB-P).\nColon: pin 7 cathode, pin 8 anode, tied to segment b as in the\nAdafruit reference. The -NALB- version is common anode: do not fit.", (204.47, 130.81))
rep = s.save(NAME + ".kicad_sch"); print_report(rep)
