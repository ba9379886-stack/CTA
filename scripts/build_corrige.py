#!/usr/bin/env python3
"""Build the illustrated correction and individual SVG diagrams.

Usage: python scripts/build_corrige.py
Dependencies: scripts/requirements.txt
Set CTA_FONT_DIR if the DejaVu fonts are installed outside the default path.
The original scanned CTA.pdf is never modified.
"""
from pathlib import Path
import html
import os
import re

from reportlab.graphics import renderSVG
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
from reportlab.platypus.tableofcontents import TableOfContents

from cta_diagrams import FIGURES, build_figure, INK, U, MUTED, PALE

ROOT = Path(__file__).resolve().parent.parent
FONT = Path(os.environ.get('CTA_FONT_DIR', '/usr/share/fonts/truetype/dejavu'))
for name, filename in [('DV', 'DejaVuSans.ttf'), ('DV-Bold', 'DejaVuSans-Bold.ttf'),
                       ('DVM', 'DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FONT / filename)))
pdfmetrics.registerFontFamily('DV', normal='DV', bold='DV-Bold', italic='DV', boldItalic='DV-Bold')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyFR',fontName='DV',fontSize=9.5,leading=14.2,
                          spaceAfter=6,textColor=INK,allowWidows=0,allowOrphans=0))
styles.add(ParagraphStyle(name='TitleFR',parent=styles['BodyFR'],fontName='DV-Bold',
                          fontSize=23,leading=28,spaceAfter=14))
styles.add(ParagraphStyle(name='ChapterFR',parent=styles['BodyFR'],fontName='DV-Bold',
                          fontSize=21,leading=28,spaceAfter=16,keepWithNext=True))
styles.add(ParagraphStyle(name='H2FR',parent=styles['BodyFR'],fontName='DV-Bold',
                          fontSize=12.3,leading=18,spaceBefore=13,spaceAfter=8,
                          textColor=U,keepWithNext=True))
styles.add(ParagraphStyle(name='H3FR',parent=styles['BodyFR'],fontName='DV-Bold',
                          fontSize=10.2,leading=15,spaceBefore=8,spaceAfter=5,keepWithNext=True))
styles.add(ParagraphStyle(name='CellFR',parent=styles['BodyFR'],fontSize=8.2,leading=11.7,
                          spaceAfter=0))
styles.add(ParagraphStyle(name='CodeFR',fontName='DVM',fontSize=7.5,leading=11,
                          textColor=INK,backColor=PALE,borderPadding=8,spaceAfter=12))
styles.add(ParagraphStyle(name='CaptionFR',parent=styles['BodyFR'],fontSize=8.3,leading=12,
                          textColor=U,spaceBefore=8,spaceAfter=6))
styles.add(ParagraphStyle(name='TocFR',parent=styles['BodyFR'],fontName='DV-Bold',
                          fontSize=11,leading=20,spaceBefore=16,spaceAfter=9))


def rich(text):
    text=html.escape(text)
    text=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',text)
    return re.sub(r'`([^`]+)`',r'<font name="DVM">\1</font>',text)


def para(text,style='BodyFR'):
    return Paragraph(rich(text),styles[style])


class IllustratedDocument(SimpleDocTemplate):
    """Add PDF bookmarks and a linked table of contents from chapter headings."""
    def afterFlowable(self,flowable):
        if isinstance(flowable,Paragraph) and flowable.style.name=='ChapterFR':
            title=flowable.getPlainText()
            key='chapter-'+re.sub(r'[^a-zA-Z0-9]+','-',title)
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(title,key,level=0,closed=False)
            self.notify('TOCEntry',(0,title,self.page,key))


def footer(canvas,doc):
    canvas.saveState()
    w,h=A4
    canvas.setFillColor(U);canvas.rect(0,h-8,w,8,fill=1,stroke=0)
    canvas.setStrokeColor(colors.HexColor('#c6d9dd'));canvas.setLineWidth(.6)
    canvas.line(43,h-35,w-43,h-35)
    canvas.setFont('DV-Bold',7.3);canvas.setFillColor(U)
    canvas.drawString(43,h-26,'CTA  /  CORRIGÉ ILLUSTRÉ')
    canvas.setFont('DV',7.3);canvas.setFillColor(MUTED)
    canvas.drawRightString(w-43,h-26,'PAGES DU SUJET 5–55  •  LEÇONS 1–8')
    canvas.drawString(43,25,'Réponses détaillées et schémas vectoriels intégrés')
    canvas.drawRightString(w-43,25,f'{doc.page:02d}')
    canvas.restoreState()


def export_svgs():
    folder=ROOT/'schemas'
    folder.mkdir(exist_ok=True)
    for key in FIGURES:
        svg=renderSVG.drawToString(build_figure(key))
        svg=svg.replace('<title>...</title>',f'<title>{html.escape(FIGURES[key][0])}</title>')
        svg=svg.replace('<desc>...</desc>','<desc>Schéma électrique du corrigé CTA, pages 5 à 55.</desc>')
        # Preserve legible browser fallbacks in the editable vector files.
        svg=svg.replace('font-family: DV-Bold;', 'font-family: DejaVu Sans, sans-serif; font-weight: bold;')
        svg=svg.replace('font-family: DV;', 'font-family: DejaVu Sans, sans-serif;')
        (folder/f'{key}.svg').write_text(svg)


def make_pdf():
    lines=(ROOT/'CORRIGE_CTA_p5-55.md').read_text().splitlines()
    story=[]
    i=0
    number=0
    toc_inserted=False
    images=[]
    while i<len(lines):
        line=lines[i].strip()
        if not line:
            i+=1;continue
        image=re.fullmatch(r'!\[(.*?)\]\(schemas/([^/]+)\.svg\)',line)
        if image:
            key=image.group(2)
            if key not in FIGURES: raise ValueError(f'Unknown figure: {key}')
            number+=1;images.append(key)
            caption=para(f'**SCHÉMA {number:02d}** — {image.group(1)}','CaptionFR')
            story.append(KeepTogether([caption,build_figure(key),Spacer(1,9)]))
            i+=1;continue
        if line.startswith('# '):
            title=line[2:]
            if story:
                if not toc_inserted:
                    story.append(PageBreak())
                    story.append(para('Sommaire interactif','TitleFR'))
                    story.append(para('Clique sur une leçon pour accéder à ses réponses et à ses schémas.'))
                    toc=TableOfContents();toc.levelStyles=[styles['TocFR']]
                    story.append(toc)
                    story.append(Spacer(1,22))
                    story.append(para('Les numéros « Page… » dans les titres renvoient toujours aux pages imprimées du sujet. Les numéros en bas de ce corrigé servent à naviguer dans cette nouvelle version.'))
                    toc_inserted=True
                story.append(PageBreak());story.append(para(title,'ChapterFR'))
            else:
                story.append(para(title,'TitleFR'))
                story.append(para('Électricité • Réponses, calculs et schémas réalisés','H2FR'))
            i+=1;continue
        if line.startswith('## '):
            story.append(para(line[3:],'H2FR'));i+=1;continue
        if line.startswith('### '):
            story.append(para(line[4:],'H3FR'));i+=1;continue
        if line.startswith('```'):
            code=[];i+=1
            while i<len(lines) and not lines[i].startswith('```'):
                code.append(lines[i]);i+=1
            story.append(Preformatted('\n'.join(code),styles['CodeFR']));i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',c) for c in cells):
                    if not rows: cells=[f'**{c}**' for c in cells]
                    rows.append([para(c,'CellFR') for c in cells])
                i+=1
            n=len(rows[0]);usable=A4[0]-86
            proportions={2:[.39,.61],3:[.24,.27,.49],4:[.13,.17,.2,.5],5:[.08,.20,.19,.24,.29]}[n]
            table=Table(rows,colWidths=[usable*v for v in proportions],repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([
                ('BACKGROUND',(0,0),(-1,0),PALE),('VALIGN',(0,0),(-1,-1),'TOP'),
                ('BOX',(0,0),(-1,-1),.6,colors.HexColor('#b5cccf')),
                ('INNERGRID',(0,0),(-1,-1),.35,colors.HexColor('#ccdcdd')),
                ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
                ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
            ]))
            _,height=table.wrap(usable,800)
            story.extend([table,Spacer(1,10)])
            continue
        if line.startswith('- '):
            story.append(para('• '+line[2:]));i+=1;continue
        text=[line];i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','```','- ','![')):
            if re.match(r'^\d+\. ',lines[i]):break
            text.append(lines[i].strip());i+=1
        story.append(para(' '.join(text)))

    output=ROOT/'CORRIGE_CTA_p5-55.pdf'
    doc=IllustratedDocument(str(output),pagesize=A4,rightMargin=43,leftMargin=43,
                             topMargin=49,bottomMargin=45,
                             title='CTA — Corrigé illustré des pages 5 à 55',
                             author='Corrigé pédagogique',pageCompression=1)
    doc.multiBuild(story,onFirstPage=footer,onLaterPages=footer)
    print(f'{output}\n{number} schémas intégrés ; {len(set(images))} dessins distincts.')


if __name__=='__main__':
    export_svgs()
    make_pdf()
