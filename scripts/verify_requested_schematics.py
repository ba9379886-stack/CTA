#!/usr/bin/env python3
"""Regression checks for the drawings completed directly on the scanned subject.

The virtual segments below are the pre-existing, visible wire stubs in CTA.pdf.
They are only used to check continuity with the newly drawn routes.
Visual inspection is still necessary to verify the placement on photographs.
"""
from collections import defaultdict
from pathlib import Path
import unittest
import pymupdf as fitz
from complete_requested_schematics import (
    ROOT,PRINTED,SOURCE_INDICES,OUTPUT,HANDLERS,Markup,PH,N,PE,
)


SEEDS={
    31:[(PH,[(337,959),(337,859),(620,859),(620,913)])],
    32:[(PH,[(366,320),(641,320),(641,474)])],
    35:[(PH,[(105,762),(512,762)])],
    38:[(PH,[(287,328),(398,328),(398,435)])],
    44:[(PH,[(296,407),(296,280),(418,280),(418,407)])],
    50:[(PH,[(274,985),(274,829),(397,829),(397,985)])],
}
# Expected pairs of connected terminals, separated by measurement / supply net.
CHECKS={
    30:[(PH,(104,465),(613,467)),(PH,(305,419),(613,467)),
        (N,(104,445),(616,451)),(N,(320,419),(616,451)),(PE,(104,485),(614,484))],
    31:[(PH,(167,959),(620,969)),(N,(155,959),(600,969))],
    32:[(PH,(188,421),(641,474)),(PH,(410,452),(641,474)),
        (N,(177,421),(620,451)),(N,(396,452),(620,451))],
    35:[(PH,(105,762),(550,845)),(PH,(384,881),(550,845)),
        (N,(225,880),(550,863)),(N,(370,881),(550,863))],
    38:[(PH,(195,443),(619,435)),(PH,(337,443),(619,435)),
        (N,(185,443),(640,435)),(N,(325,443),(640,435)),
        (PH,(190,705),(386,705)),(N,(174,705),(397,705)),
        (PH,(443,705),(609,740)),(N,(432,705),(609,757)),(PE,(182,705),(609,748))],
    43:[(PH,(384,1021),(548,960)),(N,(384,1033),(763,960))],
    44:[(PH,(192,407),(579,408)),(PH,(519,407),(579,408)),
        (N,(176,407),(585,441)),(N,(502,407),(585,441)),(PE,(184,407),(584,430))],
    50:[(PH,(454,422),(535,418)),(PH,(454,422),(637,418)),(PH,(454,422),(738,418)),
        (N,(414,410),(515,418)),(N,(414,410),(615,418)),(N,(414,410),(717,418)),
        (PH,(186,985),(519,985)),(PH,(186,985),(621,985)),(PH,(186,985),(721,985)),
        (PH,(457,985),(721,985)),(N,(168,985),(539,985)),(N,(168,985),(641,985)),
        (N,(168,985),(741,985)),(N,(437,985),(741,985))],
}


def on(p,segment):
    a,b=segment
    return (min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and
            min(a[1],b[1])<=p[1]<=max(a[1],b[1]) and
            abs((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))<1e-7)


def touches(s,t):
    if any(on(p,t) for p in s) or any(on(p,s) for p in t):return True
    a,b=s;c,d=t
    if a[0]==b[0] and c[1]==d[1]: return on((a[0],c[1]),s) and on((a[0],c[1]),t)
    if a[1]==b[1] and c[0]==d[0]: return on((c[0],a[1]),s) and on((c[0],a[1]),t)
    return False


def connected(segments,start,end):
    reached={i for i,s in enumerate(segments) if on(start,s)}
    frontier=list(reached)
    while frontier:
        i=frontier.pop()
        if on(end,segments[i]):return True
        for j,s in enumerate(segments):
            if j not in reached and touches(segments[i],s):
                reached.add(j);frontier.append(j)
    return False


class OnSubjectChecks(unittest.TestCase):
    def test_scope_and_page_count(self):
        with fitz.open(ROOT/OUTPUT) as pdf:
            self.assertEqual(len(pdf),19)
            self.assertEqual(len(pdf.get_toc()),19)
            self.assertEqual(PRINTED[0],29)
            self.assertEqual(PRINTED[-1],55)
            self.assertEqual(set(HANDLERS),{29,30,31,32,35,38,41,43,44,47,48,50,51,54})

    def test_scanned_questions_are_preserved(self):
        with fitz.open(ROOT/'CTA.pdf') as original,fitz.open(ROOT/OUTPUT) as result:
            for i,source_i in enumerate(SOURCE_INDICES):
                with self.subTest(page=PRINTED[i]):
                    source_hashes=[x['digest'] for x in original[source_i].get_image_info(hashes=True)]
                    output_hashes=[x['digest'] for x in result[i].get_image_info(hashes=True)]
                    self.assertEqual(output_hashes,source_hashes)

    def test_no_extra_diagrams_on_calculation_only_pages(self):
        with fitz.open(ROOT/OUTPUT) as pdf:
            for i,n in enumerate(PRINTED):
                with self.subTest(page=n):
                    if n in HANDLERS:self.assertGreater(len(pdf[i].get_drawings()),3)
                    else:self.assertEqual(len(pdf[i].get_drawings()),0)

    def test_terminal_connections(self):
        for number,checks in CHECKS.items():
            doc=fitz.open();page=doc.new_page(width=595.32,height=841.92)
            m=Markup(page);HANDLERS[number](m)
            networks=defaultdict(list)
            routes=list(m.routes)+[(points,color) for color,points in SEEDS.get(number,[])]
            for points,color in routes:
                networks[color].extend(zip(points,points[1:]))
            for color,a,b in checks:
                with self.subTest(page=number,start=a,end=b):
                    self.assertTrue(connected(networks[color],a,b))
            doc.close()

    def test_annotations_inside_page_and_no_missing_glyph(self):
        with fitz.open(ROOT/OUTPUT) as pdf:
            for i,page in enumerate(pdf):
                with self.subTest(page=PRINTED[i]):
                    self.assertNotIn('\ufffd',page.get_text())
                    for block in page.get_text('blocks'):
                        self.assertGreaterEqual(block[0],0)
                        self.assertGreaterEqual(block[1],0)
                        self.assertLessEqual(block[2],page.rect.width+.1)
                        self.assertLessEqual(block[3],page.rect.height+.1)


if __name__=='__main__': unittest.main(verbosity=2)
