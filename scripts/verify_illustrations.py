#!/usr/bin/env python3
"""Check diagram references, vector bounds, text layout and component leads.

Run after build_corrige.py, with the dependencies in requirements.txt installed.
These checks complement, rather than replace, review of electrical topology.
"""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

# Importing the renderer registers the embedded DejaVu fonts.
import build_corrige
from cta_diagrams import FIGURES, build_figure, Circuit, parallel, series, two_lamps
from reportlab.graphics.shapes import Line, String, Rect

ROOT=Path(__file__).resolve().parent.parent


def lines(drawing):
    return {(obj.x1,obj.y1,obj.x2,obj.y2) for obj in drawing.contents if isinstance(obj,Line)}


class IllustrationChecks(unittest.TestCase):
    def test_contextual_figures_and_svg_files(self):
        text=(ROOT/'CORRIGE_CTA_p5-55.md').read_text()
        refs=re.findall(r'!\[[^\n]+\]\(schemas/([^/]+)\.svg\)',text)
        self.assertEqual(len(refs),48)
        self.assertEqual(set(refs),set(FIGURES))
        self.assertNotIn('```text',text)
        for key in set(refs):
            with self.subTest(figure=key):
                root=ET.parse(ROOT/'schemas'/f'{key}.svg').getroot()
                self.assertEqual(root.tag,'{http://www.w3.org/2000/svg}svg')
                self.assertIn('viewBox',root.attrib)
                self.assertTrue(root.find('{http://www.w3.org/2000/svg}title').text)

    def test_no_out_of_frame_elements(self):
        for key in FIGURES:
            with self.subTest(figure=key):
                d=build_figure(key)
                x0,y0,x1,y1=d.getBounds()
                self.assertGreaterEqual(x0,0)
                self.assertGreaterEqual(y0,0)
                self.assertLessEqual(x1,d.width)
                self.assertLessEqual(y1,d.height)

    def test_no_overlapping_text_labels(self):
        for key in FIGURES:
            text=[o for o in build_figure(key).contents if isinstance(o,String)]
            for i,a in enumerate(text):
                aa=a.getBounds()
                for b in text[i+1:]:
                    bb=b.getBounds()
                    dx=min(aa[2],bb[2])-max(aa[0],bb[0])
                    dy=min(aa[3],bb[3])-max(aa[1],bb[1])
                    with self.subTest(figure=key,labels=(a.text,b.text)):
                        self.assertFalse(dx>1 and dy>1)

    def test_battery_leads_reach_both_plates(self):
        c=Circuit();c.source(55,160,45)
        mid=(160+45)/2
        segments=lines(c.d)
        self.assertIn((55,160,55,mid+6),segments)
        self.assertIn((55,mid-6,55,45),segments)

    def test_ac_leads_reach_source_symbol(self):
        c=Circuit();c.source(55,160,45,ac=True)
        mid=(160+45)/2
        segments=lines(c.d)
        self.assertIn((55,160,55,mid+16),segments)
        self.assertIn((55,mid-16,55,45),segments)

    def test_switch_leads_reach_contacts(self):
        c=Circuit();c.switch(100,150,closed=True)
        segments=lines(c.d)
        self.assertIn((96,150,100,150),segments)
        self.assertIn((132,150,139,150),segments)
        self.assertIn((102,150,130,150),segments)

    def test_led_has_both_terminal_leads(self):
        c=Circuit();c.led(200,150)
        self.assertIn((183,150,189,150),lines(c.d))
        self.assertIn((209,150,218,150),lines(c.d))

    def test_parallel_has_no_unloaded_bypass_branch(self):
        for n in [2,3,4]:
            allowed={2:{225,365},3:{165,280,395},4:{135,225,315,405}}[n]
            drawing=parallel(['22 Ω']*n)
            full_height={obj.x1 for obj in drawing.contents if isinstance(obj,Line)
                         and obj.x1==obj.x2 and {obj.y1,obj.y2}=={45,170}}
            self.assertEqual(full_height-{55},allowed)
            self.assertIn((55,170,max(allowed),170),lines(drawing))
            self.assertIn((max(allowed),45,55,45),lines(drawing))

    def test_series_resistors_stay_on_the_top_wire(self):
        for n in [1,2,3,4]:
            drawing=series(['300 Ω']*n)
            bodies=[obj for obj in drawing.contents if isinstance(obj,Rect) and obj.height==18]
            self.assertEqual(len(bodies),n)
            for body in bodies:
                self.assertGreaterEqual(body.x,55)
                self.assertLessEqual(body.x+body.width,425)

    def test_parallel_rails_reach_source_terminals(self):
        for drawing,top,bottom in [(parallel(['22 Ω']*3),170,45),(two_lamps(),165,40)]:
            mid=(top+bottom)/2
            self.assertIn((55,top,55,mid+6),lines(drawing))
            self.assertIn((55,mid-6,55,bottom),lines(drawing))


if __name__=='__main__':
    unittest.main(verbosity=2)
