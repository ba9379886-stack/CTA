#!/usr/bin/env python3
"""Check the annotated answer PDF, independently recalculating its key results."""
import math
import unittest
import pymupdf as fitz
import complete_requested_answers as answers
from complete_requested_schematics import ROOT, PRINTED, SOURCE_INDICES, OUTPUT as DRAWINGS

# page, independently evaluated result, displayed rounded value, decimals, printed token
CALCULATIONS = [
    (29,400/12,33.3,1,'33,3 Ω'),
    (29,240/14.5,16.55,2,'16,55 A'),
    (29,2.4*5,12,0,'12 V'),
    (29,2.4*4.5,10.8,1,'10,8 V'),
    (29,24/.6,40,0,'40 Ω'),
    (30,235/24.5,9.59,2,'9,59 Ω'),
    (31,20*8.5**2,1445,0,'1 445 W'),
    (35,500/2.5**2,80,0,'80 Ω'),
    (35,42.5*5.4**2,1239.3,1,'1 239,3 W'),
    (36,1800/230,7.83,2,'7,83 A'),
    (36,math.sqrt(3300/15.9),14.41,2,'14,41 A'),
    (37,4500*1000,4500000,0,'4 500 000 Wh'),
    (37,4500*1000*3600,16200000000,0,'16 200 000 000 J'),
    (37,230*6.5*.5,747.5,1,'747,5 Wh'),
    (37,230**2/23*5/1000,11.5,1,'11,5 kWh'),
    (38,12/15,.8,1,'0,8'),
    (38,15-12,3,0,'3 kWh'),
    (41,176*3600000,633600000,0,'633 600 000 J'),
    (41,528*1.8,950.4,1,'950,4 Wh'),
    (41,140/80,1.75,2,'1,75 kW'),
    (41,11.3/45*60,15.07,2,'15,07 min'),
    (41,.2*8*103,164.8,1,'164,8 kWh/an'),
    (42,980/1180*100,83.05,2,'83,05 %'),
    (42,1180-980,200,0,'200 kWh'),
    (42,4/.82,4.88,2,'4,88 kW'),
    (42,.7*5.47,3.829,3,'3,829 kWh'),
    (42,8.9*15**2*3/1000,6.0075,4,'6,0075 kWh'),
    (42,6/(5.6*12**2/1000),7.44,2,'7,44 h'),
    (42,math.sqrt(8600/2/4.2),32,0,'32 A'),
    (42,145*3.6,522,0,'522 kJ'),
    (42,45000/3600,12.5,1,'12,5 Wh'),
    (43,250+1500+500,2250,0,'2 250 Ω'),
    (43,4*300,1200,0,'1 200 Ω'),
    (44,230/.5,460,0,'460 Ω'),
    (44,50-15-20,15,0,'15 V'),
    (44,(50-15-20)/.1,150,0,'150 Ω'),
    (47,458+962,1420,0,'1 420 Ω'),
    (47,50/(458+962)*1000,35.21,2,'35,21 mA'),
    (47,3*22,66,0,'66 Ω'),
    (47,125-56,69,0,'69 kΩ'),
    (48,2000*.87,1740,0,'1 740 V'),
    (48,590*.87,513.3,1,'513,3 V'),
    (48,(2000+590)*.87,2253.3,1,'2 253,3 V'),
    (48,4.5-1.4,3.1,1,'3,1 V'),
    (48,(4.5-1.4)/.02,155,0,'155 Ω'),
    (49,1/(1/250+1/1500+1/500),150,0,'150 Ω'),
    (49,300/4,75,0,'75 Ω'),
    (49,250*1500/(250+1500),214.29,2,'214,29 Ω'),
    (50,230/19.5,11.795,3,'11,795 Ω'),
    (51,3*230/19.5,35.38,2,'35,38 Ω'),
    (51,2-.8,1.2,1,'1,2 A'),
    (54,458*962/(458+962),310.28,2,'310,28 Ω'),
    (54,50/(458*962/(458+962))*1000,161.1,1,'161,1 mA'),
    (54,22/3,7.33,2,'7,33 Ω'),
    (54,12.5*56/(56-12.5),16.1,1,'16,1 kΩ'),
    (55,1.4+.8+3.8,6,0,'6 mA'),
    (55,6/.006,1000,0,'1 000 Ω'),
    (55,8.5/590*1000,14.41,2,'14,41 mA'),
    (55,8.5/640*1000,13.28,2,'13,28 mA'),
    (55,(8.5/590+8.5/640)*1000,27.69,2,'27,69 mA'),
    (55,640*590/(640+590),306.99,2,'306,99 Ω'),
    (55,8.5**2/590,.12246,5,'0,12246 W'),
]


class CompletedAnswerChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        answers.build()
        cls.pdf = fitz.open(ROOT/answers.OUTPUT)
        cls.drawings = fitz.open(ROOT/DRAWINGS)
        cls.source = fitz.open(ROOT/'CTA.pdf')

    @classmethod
    def tearDownClass(cls):
        cls.pdf.close();cls.drawings.close();cls.source.close()

    def test_all_scoped_pages_have_answers(self):
        self.assertEqual(set(answers.HANDLERS),set(PRINTED))
        self.assertEqual(len(self.pdf),19)
        self.assertEqual(len(self.pdf.get_toc()),19)
        self.assertGreaterEqual(len(answers.LAYOUT),150)
        for i,number in enumerate(PRINTED):
            with self.subTest(page=number):
                self.assertGreater(len(self.pdf[i].get_text()),len(self.drawings[i].get_text()))

    def test_62_independently_calculated_results_are_printed(self):
        for number,value,expected,precision,token in CALCULATIONS:
            with self.subTest(page=number,value=token):
                self.assertEqual(round(value,precision),expected)
                self.assertIn(token,self.pdf[PRINTED.index(number)].get_text())

    def test_no_answer_overflow_or_missing_characters(self):
        for number,page in zip(PRINTED,self.pdf):
            with self.subTest(page=number):
                self.assertNotIn('\ufffd',page.get_text())
                for block in page.get_text('blocks'):
                    self.assertTrue(page.rect.contains(fitz.Rect(block[:4])))
        for item in answers.LAYOUT:
            with self.subTest(answer=item['text']):
                self.assertGreaterEqual(item['size'],11)
                # No new response rectangle intersects another response rectangle.
                rect=fitz.Rect(item['rect'])
                for other in answers.LAYOUT:
                    if item is other or item['page']!=other['page']:continue
                    intersection=rect & fitz.Rect(other['rect'])
                    self.assertLess(intersection.get_area(),.01)

    def test_scans_and_previous_drawings_preserved(self):
        for i,source_i in enumerate(SOURCE_INDICES):
            with self.subTest(page=PRINTED[i]):
                self.assertEqual(
                    [x['digest'] for x in self.pdf[i].get_image_info(hashes=True)],
                    [x['digest'] for x in self.source[source_i].get_image_info(hashes=True)])
                previous=self.drawings[i].get_drawings()
                updated=self.pdf[i].get_drawings()
                self.assertGreaterEqual(len(updated),len(previous))
                self.assertEqual([p['items'] for p in updated[:len(previous)]],
                                 [p['items'] for p in previous])

    def test_personal_assessments_not_filled_or_obscured(self):
        areas={30:(110,1060,805,1090),36:(110,1085,800,1111),
               42:(110,1105,805,1140),48:(110,1012,805,1048),55:(92,950,790,977)}
        for number,coords in areas.items():
            with self.subTest(page=number):
                clip=fitz.Rect(*(x/1.5 for x in coords));i=PRINTED.index(number)
                before=self.drawings[i].get_pixmap(clip=clip,matrix=fitz.Matrix(2,2))
                after=self.pdf[i].get_pixmap(clip=clip,matrix=fitz.Matrix(2,2))
                self.assertEqual(before.samples,after.samples)

    def test_missing_data_is_not_invented(self):
        self.assertIn('plaque du convecteur manque',self.pdf[PRINTED.index(31)].get_text())
        self.assertIn('indéterminables sans les connexions',self.pdf[PRINTED.index(51)].get_text())


if __name__=='__main__':unittest.main(verbosity=2)
