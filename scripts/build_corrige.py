#!/usr/bin/env python3
"""Build the French exercise correction PDF from its Markdown source.

Requires reportlab. Default fonts are DejaVu under /usr/share/fonts/truetype/dejavu;
set CTA_FONT_DIR to use a different installation of the same fonts.
Run from any directory: python scripts/build_corrige.py
"""
from pathlib import Path
import html
import math
import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
    Preformatted, KeepTogether,
)
from reportlab.graphics.shapes import Drawing, Line, Rect, Circle, String

ROOT = Path(__file__).resolve().parent.parent
FONT = Path(os.environ.get('CTA_FONT_DIR', '/usr/share/fonts/truetype/dejavu'))
for name, filename in [('DV', 'DejaVuSans.ttf'), ('DV-Bold', 'DejaVuSans-Bold.ttf'),
                       ('DVM', 'DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FONT / filename)))
pdfmetrics.registerFontFamily('DV', normal='DV', bold='DV-Bold', italic='DV', boldItalic='DV-Bold')
INK = colors.HexColor('#163941')
TEAL = colors.HexColor('#087e8b')
LIGHT = colors.HexColor('#edf5f5')
GRAY = colors.HexColor('#52626b')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyFR', fontName='DV', fontSize=9.1, leading=13,
                          spaceAfter=5, textColor=INK))
styles.add(ParagraphStyle(name='TitleFR', parent=styles['BodyFR'], fontName='DV-Bold',
                          fontSize=25, leading=31, spaceAfter=18))
styles.add(ParagraphStyle(name='ChapterFR', parent=styles['BodyFR'], fontName='DV-Bold',
                          fontSize=20, leading=26, spaceAfter=17, keepWithNext=True))
styles.add(ParagraphStyle(name='H2FR', parent=styles['BodyFR'], fontName='DV-Bold',
                          fontSize=12.5, leading=18, spaceBefore=10, spaceAfter=7,
                          textColor=TEAL, keepWithNext=True))
styles.add(ParagraphStyle(name='H3FR', parent=styles['BodyFR'], fontName='DV-Bold',
                          fontSize=10, leading=15, spaceBefore=7, keepWithNext=True))
styles.add(ParagraphStyle(name='CellFR', parent=styles['BodyFR'], fontSize=8,
                          leading=11, spaceAfter=0))
styles.add(ParagraphStyle(name='CodeFR', fontName='DVM', fontSize=7.3, leading=11,
                          textColor=INK, backColor=LIGHT, borderPadding=8,
                          spaceBefore=6, spaceAfter=12))
styles.add(ParagraphStyle(name='CaptionFR', parent=styles['BodyFR'], fontSize=8,
                          leading=11, textColor=GRAY, alignment=TA_CENTER))


def rich(text):
    text = html.escape(text)
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    return re.sub(r'`([^`]+)`', r'<font name="DVM">\1</font>', text)


def para(text, style='BodyFR'):
    return Paragraph(rich(text), styles[style])


# Vector schematics: all wires are explicit and remain sharp when printed.
def schematic(kind):
    d = Drawing(475, 153)

    def wire(x1, y1, x2, y2, color=INK):
        d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=1.3))

    def label(x, y, text, size=9, color=INK, anchor='middle'):
        d.add(String(x, y, text, fontName='DV', fontSize=size, fillColor=color, textAnchor=anchor))

    def node(x, y):
        d.add(Circle(x, y, 2.3, strokeColor=INK, fillColor=INK))

    def resistor(x, y, text='R', width=55):
        wire(x-15, y, x, y)
        d.add(Rect(x, y-9, width, 18, strokeColor=INK, fillColor=LIGHT, strokeWidth=1.3))
        label(x+width/2, y-3, text)
        wire(x+width, y, x+width+15, y)

    def lamp(x, y, text='L'):
        d.add(Circle(x, y, 12, strokeColor=INK, fillColor=None, strokeWidth=1.3))
        wire(x-8, y-8, x+8, y+8)
        wire(x-8, y+8, x+8, y-8)
        label(x, y+19, text)

    def meter(x, y, text):
        d.add(Circle(x, y, 14, strokeColor=TEAL, fillColor=colors.white, strokeWidth=1.5))
        label(x, y-3, text, 8, TEAL)

    def clamp(x, y, text):
        # A ring around a continuous wire, not an inserted ammeter.
        d.add(Circle(x, y, 10, strokeColor=TEAL, fillColor=None, strokeWidth=2))
        label(x, y+18, text, 8, TEAL)

    def switch(x, y):
        wire(x, y, x+28, y+12)
        d.add(Circle(x, y, 2, strokeColor=INK, fillColor=colors.white))
        d.add(Circle(x+30, y, 2, strokeColor=INK, fillColor=colors.white))
        label(x+15, y+22, 'S')

    def terminals():
        label(30, 116, 'G (+)', anchor='start')
        label(30, 36, 'G (−)', anchor='start')

    if kind == 'A':
        terminals()
        wire(78,120,135,120); switch(135,120); wire(165,120,215,120)
        wire(215,120,215,65); wire(380,120,380,40)
        for y, name in [(120,'H1'),(65,'H2')]:
            wire(215,y,288,y); lamp(300,y,name); wire(312,y,380,y)
        wire(78,40,380,40); node(215,120); node(380,65)
    elif kind == 'B':
        terminals(); wire(78,120,115,120); switch(115,120)
        wire(145,120,200,120); resistor(215,120)
        wire(285,120,338,120); lamp(350,120,'H')
        wire(362,120,405,120); wire(405,120,405,40); wire(405,40,78,40)
    elif kind == 'C':
        # Generator and three voltmeters, with the switch and load shown.
        wire(55,30,55,100); wire(55,128,55,135)
        meter(55,114,'G'); label(34,133,'+')
        wire(55,135,250,135); switch(250,135); wire(280,135,360,135)
        wire(360,135,360,82); lamp(360,70); wire(360,58,360,30)
        wire(55,30,435,30)
        wire(130,135,130,96); meter(130,82,'V1'); wire(130,68,130,30)
        wire(220,135,220,90); wire(220,90,251,90); meter(265,90,'V3')
        wire(279,90,310,90); wire(310,90,310,135)
        wire(360,135,435,135); wire(435,135,435,96); meter(435,82,'V2')
        wire(435,68,435,30)
        for x,y in [(130,135),(130,30),(220,135),(310,135),(360,135),(360,30)]: node(x,y)
        label(257,9,'V1 sur G ; V2 sur L ; V3 sur S. Réglage DC.',8)
    elif kind == 'D':
        label(8,116,'Ph',anchor='start'); label(8,27,'N',anchor='start')
        wire(35,120,125,120); clamp(75,120,'A1'); switch(125,120)
        wire(155,120,260,120); clamp(205,120,'A4')
        wire(260,120,260,65); wire(260,120,440,120)
        clamp(290,120,'A2'); resistor(335,120)
        wire(405,120,440,120)
        wire(260,65,348,65); wire(372,65,440,65)
        clamp(290,65,'A3'); lamp(360,65)
        wire(440,120,440,30); wire(440,30,35,30)
        label(237,6,'Anneaux A1 à A4 : pinces sur un fil continu.',8)
    elif kind == 'E':
        wire(65,105,200,105); resistor(215,105,'R / Req',75); wire(305,105,405,105)
        wire(65,105,65,40); wire(65,40,221,40); meter(235,40,'Ω')
        wire(249,40,405,40); wire(405,40,405,105)
        label(235,136,'HORS TENSION — groupement déconnecté du réseau',10,TEAL)
        label(65,112,'A'); label(405,112,'B')
    elif kind in ('F','G'):
        label(8,116,'Ph',anchor='start'); label(8,36,'N',anchor='start')
        wire(35,120,215,120); clamp(100,120,'I' if kind=='F' else 'W')
        resistor(230,120,'R / Req',80); wire(325,120,415,120)
        wire(415,120,415,40); wire(415,40,35,40)
        wire(190,120,190,75,colors.red); wire(190,75,241,75,colors.red)
        meter(255,75,'V' if kind=='F' else 'W')
        wire(269,75,350,75); wire(350,75,350,40)
        node(190,120); node(350,40)
        label(235,12,'V AC et A AC ; R = U / I' if kind=='F' else 'Anneau et cordons appartiennent à la même pince wattmétrique.',8)
    elif kind == 'H':
        d.add(Rect(160,47,150,82,strokeColor=TEAL,fillColor=LIGHT))
        label(235,90,'COMPTEUR',11,TEAL)
        for y, name in [(115,'Phase'),(62,'Neutre')]:
            label(15,y+7,name,8,anchor='start'); wire(15,y,160,y)
            wire(160,y,310,y); wire(310,y,450,y)
            label(168,y+6,'E',8,anchor='start'); label(302,y+6,'S',8,anchor='end')
            label(450,y+7,'Four',8,anchor='end')
        wire(15,20,450,20,TEAL); label(15,29,'PE : liaison de protection directe',8,TEAL,anchor='start')
    elif kind == 'I':
        label(45,133,'Série',10,TEAL,anchor='start')
        wire(45,108,90,108)
        for x, name in [(105,'R1'),(235,'R2'),(365,'R3')]: resistor(x,108,name,45)
        wire(165,108,220,108); wire(295,108,350,108); wire(425,108,450,108)
        label(45,67,'Parallèle',10,TEAL,anchor='start')
        wire(140,55,140,5); wire(355,55,355,5)
        for y,name in [(55,'R1'),(30,'R2'),(5,'R3')]:
            wire(140,y,210,y); resistor(225,y,name); wire(295,y,355,y)
        wire(45,30,140,30); wire(355,30,450,30)
    return d


def footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(TEAL); canvas.setLineWidth(0.8)
    canvas.line(48,h-35,w-48,h-35)
    canvas.setFont('DV',7.5); canvas.setFillColor(GRAY)
    canvas.drawString(48,h-26,'CTA  /  CORRIGÉ  /  PAGES IMPRIMÉES 5–55')
    canvas.drawString(48,26,'Calculs détaillés • Leçons 1 à 8')
    canvas.drawRightString(w-48,26,f'{doc.page}')
    canvas.restoreState()


def make_pdf():
    lines = (ROOT / 'CORRIGE_CTA_p5-55.md').read_text().splitlines()
    story = []
    i = 0
    appendix = False
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1; continue
        if line.startswith('# '):
            title = line[2:]
            if story:
                story.append(PageBreak())
                story.append(para(title,'ChapterFR'))
            else:
                story.append(para(title,'TitleFR'))
                story.append(para('Électricité • Applications, synthèses et bilans', 'H2FR'))
            appendix = title.startswith('Annexe')
            i += 1; continue
        if line.startswith('## '):
            title = line[3:]
            story.append(para(title,'H2FR'))
            if appendix and re.match(r'^[A-I] —',title):
                story.append(schematic(title[0]))
                story.append(Spacer(1,9))
            i += 1; continue
        if line.startswith('### '):
            story.append(para(line[4:],'H3FR')); i += 1; continue
        if line.startswith('```'):
            code=[]; i+=1
            while i<len(lines) and not lines[i].startswith('```'):
                code.append(lines[i]); i+=1
            if not appendix:
                story.append(Preformatted('\n'.join(code),styles['CodeFR']))
            i+=1; continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',c) for c in cells):
                    rows.append([para(c,'CellFR') for c in cells])
                i+=1
            n=len(rows[0]); usable=A4[0]-96
            proportions={2:[.36,.64],3:[.25,.25,.5],4:[.13,.16,.2,.51],5:[.09,.2,.2,.22,.29]}[n]
            table=Table(rows,colWidths=[usable*v for v in proportions],repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([
                ('BACKGROUND',(0,0),(-1,0),LIGHT),('VALIGN',(0,0),(-1,-1),'TOP'),
                ('BOX',(0,0),(-1,-1),.5,colors.HexColor('#b5cccf')),
                ('INNERGRID',(0,0),(-1,-1),.35,colors.HexColor('#ccdcdd')),
                ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
                ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
            ]))
            story.extend([table,Spacer(1,10)]); continue
        if line.startswith('- '):
            story.append(para('• '+line[2:])); i+=1; continue
        # Markdown paragraphs, preserving the numbered items as separate paragraphs.
        text=[line]; i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','```','- ')):
            if re.match(r'^\d+\. ',lines[i]): break
            text.append(lines[i].strip()); i+=1
        story.append(para(' '.join(text)))

    output=ROOT/'CORRIGE_CTA_p5-55.pdf'
    doc=SimpleDocTemplate(str(output),pagesize=A4,rightMargin=48,leftMargin=48,
                          topMargin=51,bottomMargin=47,title='CTA — Corrigé des pages 5 à 55',
                          author='Corrigé pédagogique',pageCompression=1)
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print(output)


if __name__=='__main__':
    make_pdf()
