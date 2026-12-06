#!/usr/bin/env python3
"""Complete the requested drawings directly on scanned CTA pages 29–55.

No generic replacement diagrams are added to numerical-only questions.
The source CTA.pdf is read-only. The output preserves the scanned questions.
Coordinates below refer to 1.5x previews of the original A4 pages.
Requires PyMuPDF and the DejaVu Sans font (or CTA_FONT_DIR).
"""
from pathlib import Path
import hashlib
import math
import os
import pymupdf as fitz

ROOT=Path(__file__).resolve().parent.parent
FONT=Path(os.environ.get('CTA_FONT_DIR','/usr/share/fonts/truetype/dejavu'))/'DejaVuSans.ttf'
PH=(.79,.12,.20)
N=(.04,.35,.72)
PE=(.04,.49,.23)
YELLOW=(.96,.82,.13)
ANSWER=(.00,.36,.39)
CURRENT=(.74,.36,.00)
NODE=(.64,.08,.51)
INK=(.10,.20,.25)
WHITE=(1,1,1)
SCALE=1.5
PRINTED=[29,30,31,32,35,36,37,38,41,42,43,44,47,48,49,50,51,54,55]
SOURCE_INDICES=list(range(16,35))
OUTPUT='CTA_SCHEMAS_COMPLETES_p29-55.pdf'


class Markup:
    def __init__(self,page):
        self.page=page
        self.font=fitz.Font(fontfile=str(FONT))
        page.insert_font(fontname='CTAanswer',fontfile=str(FONT))
        self.routes=[]

    @staticmethod
    def point(p): return fitz.Point(p[0]/SCALE,p[1]/SCALE)

    def line(self,a,b,color=ANSWER,width=2.1):
        self.page.draw_line(self.point(a),self.point(b),color=color,width=width/SCALE,overlay=True)

    def wire(self,points,color=PH,width=2.2,jumps=()):
        """Orthogonal wiring; explicit bridges indicate unconnected crossings."""
        self.routes.append((points,color))
        for a,b in zip(points,points[1:]):
            candidates=[]
            if a[0]==b[0]:
                candidates=[q for q in jumps if q[0]==a[0] and min(a[1],b[1])+4<q[1]<max(a[1],b[1])-4]
                candidates.sort(key=lambda q:q[1],reverse=b[1]<a[1])
            elif a[1]==b[1]:
                candidates=[q for q in jumps if q[1]==a[1] and min(a[0],b[0])+4<q[0]<max(a[0],b[0])-4]
                candidates.sort(key=lambda q:q[0],reverse=b[0]<a[0])
            cursor=a
            for x,y in candidates:
                sign=1 if (b[1]-a[1] if a[0]==b[0] else b[0]-a[0])>0 else -1
                if a[0]==b[0]:
                    approach=(x,y-sign*4)
                    arc=[(x+5*math.sin(math.pi*t/10),y+sign*(-4+8*t/10)) for t in range(11)]
                else:
                    approach=(x-sign*4,y)
                    arc=[(x+sign*(-4+8*t/10),y-5*math.sin(math.pi*t/10)) for t in range(11)]
                self.line(cursor,approach,color,width)
                self.page.draw_polyline([self.point(q) for q in arc],color=color,width=width/SCALE,overlay=True)
                cursor=arc[-1]
            self.line(cursor,b,color,width)

    def earth(self,points,jumps=()):
        self.wire(points,PE,3.1,jumps)
        # Yellow dashed centre line makes the protective conductor distinct.
        for a,b in zip(points,points[1:]):
            if any((a[0]==b[0]==q[0] and min(a[1],b[1])<q[1]<max(a[1],b[1])) or
                   (a[1]==b[1]==q[1] and min(a[0],b[0])<q[0]<max(a[0],b[0])) for q in jumps):
                continue
            self.page.draw_line(self.point(a),self.point(b),color=YELLOW,width=.8/SCALE,
                                dashes='[3 3]',overlay=True)

    def node(self,x,y,color=ANSWER,r=3):
        self.page.draw_circle(self.point((x,y)),r/SCALE,color=color,fill=color,width=.3,overlay=True)

    def circle(self,x,y,r,color=ANSWER,width=1.8):
        self.page.draw_circle(self.point((x,y)),r/SCALE,color=color,width=width/SCALE,overlay=True)

    def text(self,x,y,text,size=11,color=ANSWER,bg=False):
        p=self.point((x,y));fs=size/SCALE
        if bg:
            w=self.font.text_length(text,fontsize=fs)
            self.page.draw_rect(fitz.Rect(p.x-2,p.y-fs-1,p.x+w+2,p.y+2),fill=WHITE,color=None,overlay=True)
        self.page.insert_text(p,text,fontname='CTAanswer',fontsize=fs,color=color,overlay=True)

    def arrow(self,a,b,color=ANSWER,width=2.1,head=7):
        self.line(a,b,color,width)
        theta=math.atan2(b[1]-a[1],b[0]-a[0])
        c=(b[0]-head*math.cos(theta)+head*.45*math.sin(theta),
           b[1]-head*math.sin(theta)-head*.45*math.cos(theta))
        d=(b[0]-head*math.cos(theta)-head*.45*math.sin(theta),
           b[1]-head*math.sin(theta)+head*.45*math.cos(theta))
        self.page.draw_polyline([self.point(q) for q in [b,c,d,b]],color=color,fill=color,
                                width=.5,overlay=True)

    def blank(self,x0,y0,x1,y1):
        self.page.draw_rect(fitz.Rect(x0/SCALE,y0/SCALE,x1/SCALE,y1/SCALE),color=None,fill=WHITE,overlay=True)

    def replace_generator(self,box,x,y):
        """Replace an orange 'Générateur' placeholder with an actual battery symbol."""
        self.blank(*box)
        self.line((x,box[1]),(x,y-6))
        self.line((x-14,y-6),(x+14,y-6),width=2.2)
        self.line((x-8,y+6),(x+8,y+6),width=2.6)
        self.line((x,y+6),(x,box[3]))
        self.text(x-24,y-8,'+',10)
        self.text(x-24,y+12,'−',10)
        self.text(box[0]+5,box[3]+17,'G',10)

    def footer(self,number,changed):
        self.text(100,1240,
                  'Tracés sur le sujet • Rouge : phase ; bleu : neutre ; vert/jaune : PE. Points = jonctions.',
                  8.3,INK)
        self.text(100,1252,
                  'Ω : hors tension, élément isolé. Raccordements théoriques ; matériel et encadrement adaptés au secteur.',
                  8,INK)


# All targeted exercises, in their original page coordinates.
def page29(m):
    # Activity 4.1: a genuine isolated lamp + ohmmeter, in the answer space.
    m.wire([(205,1007),(205,975),(460,975),(460,1007)],ANSWER)
    m.wire([(205,1035),(205,1052),(460,1052),(460,1035)],ANSWER)
    m.circle(205,1021,14);m.text(198,1026,'Ω',15)
    m.circle(460,1021,14)
    m.line((450,1011),(470,1031));m.line((450,1031),(470,1011))
    m.text(480,1025,'L',12)
    m.text(255,996,'Lampe débranchée du générateur',11)
    m.text(250,1037,'Ohmmètre aux deux bornes de L',11)


def page30(m):
    # Activity 5.1: phase through the current clamp, voltage leads in parallel.
    m.wire([(104,465),(145,465),(145,496),(145,525),(286,525),(286,496),
            (286,477),(613,477),(613,467)],PH)
    m.wire([(104,445),(128,445),(128,650),(580,650),(580,451),(616,451)],N,
           jumps=[(580,477)])
    m.earth([(104,485),(115,485),(115,661),(600,661),(600,484),(614,484)])
    m.wire([(305,419),(305,447),(350,447),(350,477)],PH)
    m.node(350,477,PH)
    m.wire([(320,419),(320,434),(565,434),(565,650)],N,jumps=[(565,477)])
    m.node(565,650,N)
    m.text(340,402,'V AC',11)
    m.text(310,577,'A AC • phase seule',12)
    m.text(488,327,'N / L / PE : repérage fonctionnel',10,bg=True)
    m.text(488,341,'Identifier les conducteurs du cordon réel.',9.5,bg=True)
    m.text(585,448,'N',9,bg=True);m.text(585,464,'L',9,bg=True);m.text(582,500,'PE',9,bg=True)
    m.text(110,716,'R = U / I = 235 / 24,5 ≈ 9,59 Ω',13)


def page31(m):
    # Application 2.1: finish both power conductors on the actual photograph.
    m.wire([(167,959),(167,1010),(337,1010),(337,959)],PH)
    m.wire([(620,913),(620,969)],PH)
    m.wire([(155,959),(155,1060),(540,1060),(540,945),(600,945),(600,969)],N)
    m.text(434,932,'A AC',13)
    m.text(120,1088,'Attention : 20 Ω × 8,5 A = 170 V, pas 230 V.',11,bg=True)


def page32(m):
    # Application 3: complete the clamp's current loop AND its voltage leads.
    m.wire([(188,421),(245,421),(245,320),(366,320)],PH)
    m.wire([(177,421),(177,550),(565,550),(565,451),(620,451)],N)
    m.wire([(410,452),(455,452),(455,400),(641,400)],PH)
    m.node(641,400,PH)
    m.wire([(396,452),(396,550)],N);m.node(396,550,N)
    m.text(435,501,'W AC',14)
    m.text(135,621,'Mâchoire : phase seule. Cordons de tension : rouge sur phase, COM sur neutre.',12)
    m.text(135,641,'Le neutre ne traverse pas la mâchoire. Conserver le PE si l’appareil est de classe I.',11)


def page35(m):
    # Activity 1.1: current reference direction on the given lamp circuit.
    m.arrow((270,327),(350,327),CURRENT)
    m.arrow((444,386),(370,386),CURRENT)
    m.text(272,314,'I = 2,5 A',10,bg=True)
    # Activity 2.2: actual wattmetric clamp, including the pre-drawn phase tap.
    m.wire([(512,762),(532,762),(532,845),(550,845)],PH)
    m.wire([(225,880),(225,935),(535,935),(535,863),(550,863)],N)
    m.wire([(384,881),(384,903),(428,903),(428,762)],PH)
    m.node(428,762,PH)
    m.wire([(370,881),(370,935)],N);m.node(370,935,N)
    m.text(265,918,'W AC',12,bg=True)


def page38(m):
    # Application 3: four wires/segments which were left dangling around the watt clamp.
    m.wire([(195,443),(195,460),(268,460),(268,328),(287,328)],PH)
    m.wire([(398,435),(619,435)],PH)
    m.wire([(185,443),(185,472),(640,472),(640,435)],N)
    m.wire([(337,443),(337,455),(565,455),(565,435)],PH);m.node(565,435,PH)
    m.wire([(325,443),(325,472)],N);m.node(325,472,N)
    m.text(415,412,'W AC',11)
    # Application 4: E and S, phase and neutral kept distinct; PE bypasses meter.
    m.wire([(190,705),(190,721),(386,721),(386,705)],PH)
    m.wire([(174,705),(174,735),(397,735),(397,705)],N)
    m.wire([(443,705),(443,720),(594,720),(594,740),(609,740)],PH)
    m.wire([(432,705),(432,775),(609,775),(609,757)],N)
    m.earth([(182,705),(182,784),(584,784),(584,748),(609,748)],
            jumps=[(182,735),(584,775)])
    m.text(225,680,'Entrées E',10,bg=True)
    m.text(480,680,'Sorties S',10,bg=True)


def page41(m):
    # Activity 1.1 is also a graphical request: link each receiver to its useful energy.
    m.arrow((327,287),(549,347),ANSWER,2.2,7)
    m.arrow((327,317),(549,317),CURRENT,2.2,7)
    m.arrow((327,347),(549,287),N,2.2,7)
    # Activity 2.1a explicitly asks to circle the energy per cycle on the label.
    m.page.draw_oval(fitz.Rect(747/SCALE,685/SCALE,790/SCALE,711/SCALE),
                     color=ANSWER,width=1.5,overlay=True)


def page43(m):
    # Application 3.1: use the two existing guirlande terminals, not the sector stubs.
    m.wire([(384,1021),(478,1021),(478,960),(548,960)],PH)
    m.wire([(384,1033),(763,1033),(763,960)],N)
    m.text(416,938,'Ω • guirlande débranchée',11,bg=True)
    m.line((159,927),(180,952),NODE,2.4)
    m.line((180,927),(159,952),NODE,2.4)
    m.text(197,948,'Ne pas relier au secteur',10,bg=True)


def page44(m):
    # Application 4.1: voltage jack = upper red socket, COM = lower black socket.
    m.wire([(192,407),(192,430),(296,430),(296,407)],PH)
    m.wire([(418,407),(418,420),(579,420),(579,408)],PH)
    m.wire([(176,407),(176,451),(585,451),(585,441)],N)
    m.earth([(184,407),(184,440),(574,440),(574,430),(584,430)])
    m.wire([(519,407),(519,420)],PH);m.node(519,420,PH)
    m.wire([(502,407),(502,451)],N,jumps=[(502,420),(502,440)]);m.node(502,451,N)
    m.text(252,347,'A AC',11,bg=True)
    m.text(535,265,'V AC',11,bg=True)


def page47(m):
    # Activity 1, both generator placeholders become electrical source symbols.
    m.replace_generator((527,315,608,338),568,326)
    m.replace_generator((527,554,608,578),568,566)
    m.arrow((615,367),(615,310),ANSWER,1.7,6)
    # Activity 2: reinforce the actual series connections / known values.
    m.wire([(528,750),(568,750)],ANSWER,1.8)
    m.wire([(629,750),(671,750)],ANSWER,1.8)
    m.wire([(731,750),(770,750)],ANSWER,1.8)
    m.text(110,778,'R1 = 56 kΩ ; Req = 125 kΩ',12)
    m.text(110,801,'R2 = Req − R1 = 69 kΩ',12)
    # Activity 3: place the required voltage arrows on the given 600 V circuit.
    m.arrow((575,999),(575,936),ANSWER,1.8,6)
    m.arrow((688,935),(631,935),ANSWER,1.8,6)
    m.arrow((733,994),(733,935),ANSWER,1.8,6)
    m.arrow((631,994),(688,994),ANSWER,1.8,6)


def page48(m):
    # Activity 5.1 only. Activity 4 asks calculations, not another drawing.
    m.arrow((182,655),(182,599),ANSWER,2.2,7)
    m.arrow((303,592),(242,592),ANSWER,2.2,7)
    m.text(245,654,'UR1 = 3,1 V',12)
    m.text(245,676,'R1 = 155 Ω',11)


def page50(m):
    # Application 4.1: no connection whatsoever to the circuit breaker.
    m.wire([(454,422),(470,422),(470,389),(738,389)],PH)
    for x in [535,637,738]:
        m.wire([(x,389),(x,418)],PH);m.node(x,389,PH)
    m.wire([(414,410),(430,410),(430,375),(717,375)],N)
    for x in [515,615,717]:
        m.wire([(x,375),(x,418)],N,jumps=[(x,389)]);m.node(x,375,N)
    m.text(475,333,'Ω • HORS TENSION',11,bg=True)
    m.line((160,465),(190,495),NODE,2.4);m.line((190,465),(160,495),NODE,2.4)
    m.text(205,491,'Départ isolé',10,bg=True)
    # Application 5.1: three parallel branches, total current before branching.
    m.wire([(186,985),(186,1011),(274,1011),(274,985)],PH)
    m.wire([(397,985),(397,1002),(721,1002)],PH)
    for x in [519,621,721]:
        m.wire([(x,1002),(x,985)],PH);m.node(x,1002,PH)
    m.wire([(168,985),(168,1025),(741,1025)],N)
    for x in [539,641,741]:
        m.wire([(x,985),(x,1025)],N,jumps=[(x,1002)]);m.node(x,1025,N)
    m.wire([(457,985),(457,1002)],PH);m.node(457,1002,PH)
    m.wire([(437,985),(437,1025)],N,jumps=[(437,1002)]);m.node(437,1025,N)
    m.text(248,782,'A AC • courant total',11,bg=True)
    m.text(549,751,'V AC',11,bg=True)


def page51(m):
    # Application 6.1–2: current arrows and the two actual junctions.
    m.arrow((144,370),(174,370),CURRENT,2.3,6)
    m.arrow((288,373),(288,385),CURRENT,1.9,5)
    m.arrow((351,373),(351,385),CURRENT,1.9,5)
    m.arrow((253,462),(210,462),CURRENT,1.9,6)
    for x,y in [(288,370),(288,462)]:
        m.circle(x,y,9,NODE,2);m.node(x,y,NODE,2.5)
    m.text(520,398,'IT = 2 A',12)
    m.text(520,423,'IR1 = 0,8 A',12)
    m.text(520,448,'IR2 = 1,2 A',12)
    m.text(160,919,'Schéma du groupement non fourni dans le sujet.',12)
    m.text(160,941,'Aucune connexion inventée pour l’application 7.',11)


def page54(m):
    # Activities 1–2: convert the source placeholders into proper DC sources.
    m.replace_generator((548,339,632,363),590,351)
    m.replace_generator((547,597,631,622),588,609)
    m.arrow((636,392),(636,330),ANSWER,1.8,6)
    # Activity 3: mark the two common nodes of the parallel group.
    m.wire([(548,769),(609,769)],ANSWER,1.8)
    m.wire([(548,870),(609,870)],ANSWER,1.8)
    for x,y in [(568,769),(609,769),(568,870),(609,870)]: m.node(x,y,ANSWER,2.5)
    m.text(114,827,'R1 = 56 kΩ ; Req = 12,5 kΩ',11)
    m.text(114,850,'R2 ≈ 16,1 kΩ',12)
    # Activity 4: annotate currents on the actual three branches of the 6 V circuit.
    for x in [628,690,750]:
        m.arrow((x,968),(x,999),CURRENT,1.9,6)
        m.node(x,965,ANSWER,2.2)
        m.node(x,1126,ANSWER,2.2)
    m.arrow((567,965),(607,965),CURRENT,1.9,6)
    m.text(553,958,'IG = 6 mA',9.5,bg=True)


HANDLERS={29:page29,30:page30,31:page31,32:page32,35:page35,38:page38,41:page41,
          43:page43,44:page44,47:page47,48:page48,50:page50,51:page51,54:page54}


def build():
    source_path=ROOT/'CTA.pdf'
    digest=hashlib.sha256(source_path.read_bytes()).hexdigest()
    source=fitz.open(source_path)
    out=fitz.open()
    for printed,index in zip(PRINTED,SOURCE_INDICES):
        out.insert_pdf(source,from_page=index,to_page=index)
        m=Markup(out[-1])
        if printed in HANDLERS: HANDLERS[printed](m)
        m.footer(printed,printed in HANDLERS)
    out.set_metadata({'title':'CTA — Schémas complétés directement sur le sujet, pages 29 à 55',
                      'author':'Corrigé pédagogique','subject':'Tracés demandés, raccordements sur les photographies et fléchages'})
    out.set_toc([[1,f'Page {n}'+(' — tracés complétés' if n in HANDLERS else ' — questions sans nouveau tracé'),i+1]
                 for i,n in enumerate(PRINTED)])
    out.save(ROOT/OUTPUT,garbage=4,deflate=True)
    assert hashlib.sha256(source_path.read_bytes()).hexdigest()==digest
    print(f'{OUTPUT}: {len(out)} pages du sujet, {len(HANDLERS)} pages annotées ; original intact.')


if __name__=='__main__': build()
