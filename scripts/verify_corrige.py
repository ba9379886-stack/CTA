#!/usr/bin/env python3
"""Independent arithmetic and coverage checks for the correction (stdlib only).

This checks the listed numerical answers, unit conversions and exercise headings.
It does not substitute for visually reading the scanned exercise statements.
"""
import math
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent.parent

# label, computed value in the stated unit, reported rounded answer, tolerance
CASES = [
    ('p25 four ohms', 230/6.5, 35.4, .05),
    ('p25 convecteur A', 230/25, 9.2, 1e-10),
    ('p29 plancher ohms', 400/12, 33.3, .05),
    ('p29 lave-linge A', 240/14.5, 16.6, .05),
    ('p29 halogene V', 2.4*5, 12, 1e-10),
    ('p29 halogene reduite V', 2.4*4.5, 10.8, 1e-10),
    ('p29 lampe ohms', 24/.6, 40, 1e-10),
    ('p30 aerotherme ohms', 235/24.5, 9.59, .005),
    ('p31 convecteur W', 20*8.5**2, 1445, 1e-10),
    ('p31 tension impliquee V', 20*8.5, 170, 1e-10),
    ('p31 autre hypothese W', 230**2/20, 2645, 1e-10),
    ('p35 projecteur ohms', 500/2.5**2, 80, 1e-10),
    ('p35 radiant W', 42.5*5.4**2, 1239.3, 1e-8),
    ('p36 chauffe-eau A', 1800/230, 7.83, .005),
    ('p36 accumulation A', math.sqrt(3300/15.9), 14.4, .05),
    ('p37 eolienne Wh', 4500*1000, 4500000, 1e-10),
    ('p37 eolienne J', 4500*3600000, 16200000000, 1e-10),
    ('p37 pizza Wh', 230*6.5*.5, 747.5, 1e-10),
    ('p37 pizza J', 230*6.5*1800, 2691000, 1e-10),
    ('p37 convecteur kWh', (230**2/23)*5/1000, 11.5, 1e-10),
    ('p38 rendement', 12/15, .8, 1e-10),
    ('p38 pertes MJ', (15-12)*3.6, 10.8, 1e-10),
    ('p41 conversion J', 176*3600000, 633600000, 1e-10),
    ('p41 lave-linge kWh', 528*1.8/1000, .9504, 1e-10),
    ('p41 radiateur kW', 140/80, 1.75, 1e-10),
    ('p41 lampe min', 11.3/45*60, 15.07, .005),
    ('p41 eclairage kWh', .2*8*103, 164.8, 1e-10),
    ('p42 rendement pourcent', 980/1180*100, 83.05, .005),
    ('p42 moteur kW', 4/.82, 4.88, .005),
    ('p42 micro-ondes kWh', 5.47*.7, 3.829, 1e-10),
    ('p42 radiateur kWh', 8.9*15**2*3/1000, 6.0075, 1e-10),
    ('p42 chauffe-eau h', 6000/(5.6*12**2), 7.4405, .00005),
    ('p42 aerotherme A', math.sqrt(8600/2/4.2), 32.0, .05),
    ('p42 conversion kJ', 145*3.6, 522, 1e-10),
    ('p42 conversion Wh', 45000/3600, 12.5, 1e-10),
    ('p43 serie ohms', 250+1500+500, 2250, 1e-10),
    ('p43 identiques ohms', 4*300, 1200, 1e-10),
    ('p44 guirlande ohms', 230/.5, 460, 1e-10),
    ('p44 UR2 V', 50-15-20, 15, 1e-10),
    ('p44 R2 ohms', (50-15-20)/.1, 150, 1e-10),
    ('p47 serie ohms', 458+962, 1420, 1e-10),
    ('p47 courant mA', 50/(458+962)*1000, 35.2, .05),
    ('p47 trois ohms', 3*22, 66, 1e-10),
    ('p47 R2 kOhm', 125-56, 69, 1e-10),
    ('p47 maille V', 140+80+380, 600, 1e-10),
    ('p48 UR1 V', 2000*.87, 1740, 1e-10),
    ('p48 UR2 V', 590*.87, 513.3, 1e-10),
    ('p48 UG V', (2000+590)*.87, 2253.3, 1e-10),
    ('p48 DEL V', 4.5-1.4, 3.1, 1e-10),
    ('p48 DEL ohms', (4.5-1.4)/.020, 155, 1e-10),
    ('p49 parallele ohms', 1/(1/250+1/1500+1/500), 150, 1e-10),
    ('p49 identiques ohms', 300/4, 75, 1e-10),
    ('p49 deux ohms', 250*1500/(250+1500), 214.3, .05),
    ('p50 equivalent ohms', 230/19.5, 11.8, .05),
    ('p51 chaque convecteur ohms', 3*230/19.5, 35.4, .05),
    ('p51 noeud A', 2-.8, 1.2, 1e-10),
    ('p54 equivalent ohms', 458*962/(458+962), 310.3, .05),
    ('p54 generateur mA', (50/458+50/962)*1000, 161.1, .05),
    ('p54 identiques ohms', 22/3, 7.33, .005),
    ('p54 R2 kOhm', 12.5*56/(56-12.5), 16.1, .05),
    ('p55 courant mA', 1.4+.8+3.8, 6.0, 1e-10),
    ('p55 equivalent ohms', 6/.006, 1000, 1e-10),
    ('p55 I2 mA', 8.5/590*1000, 14.41, .005),
    ('p55 I1 mA', 8.5/640*1000, 13.28, .005),
    ('p55 IG mA', (8.5/640+8.5/590)*1000, 27.69, .005),
    ('p55 equivalent ohms', 640*590/(640+590), 307.0, .05),
    ('p55 P2 mW', 8.5**2/590*1000, 122.5, .05),
]


class CorrectionChecks(unittest.TestCase):
    def test_arithmetic(self):
        for label, actual, expected, tolerance in CASES:
            with self.subTest(answer=label):
                self.assertLessEqual(abs(actual-expected), tolerance)

    def test_scope(self):
        source = (ROOT/'CORRIGE_CTA_p5-55.md').read_text()
        for chapter in range(1, 9):
            self.assertRegex(source, rf'(?m)^# {chapter} — ')
        self.assertNotRegex(source, r'(?m)^# (9|10|11|12) — ')
        for page in [5,6,7,10,11,13,14,17,18,19,20,23,24,25,26,29,30,
                     31,32,35,36,37,38,41,42,43,44,47,48,49,50,51,54,55]:
            self.assertRegex(source, rf'(?m)^## Pages? [^\n]*\b{page}\b')
        self.assertIn('plaque absente', source)
        self.assertIn('schéma absent', source)
        self.assertIn('1 450 mAh', source)
        self.assertIn('1 445 W', source)


if __name__ == '__main__':
    unittest.main(verbosity=2)
