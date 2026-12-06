"""Contextual, vector electrical diagrams for the CTA correction.

Drawing coordinates are in points. Junctions are dots; crossings without a dot
are not junctions. Current clamps encircle an unbroken conductor.
"""
import math
from reportlab.graphics.shapes import Drawing, Line, Rect, Circle, String, Polygon, PolyLine
from reportlab.lib import colors

INK = colors.HexColor('#183c49')
MUTED = colors.HexColor('#5a6d77')
PH = colors.HexColor('#bd414b')
N = colors.HexColor('#256fa5')
U = colors.HexColor('#007e78')
I = colors.HexColor('#b4750b')
PALE = colors.HexColor('#eff6f7')
WHITE = colors.white


class Circuit:
    def __init__(self, height=220):
        self.w, self.h = 480, height
        self.d = Drawing(self.w, self.h)
        self.d.add(Rect(1, 1, 478, height-2, rx=8, ry=8,
                        fillColor=WHITE, strokeColor=colors.HexColor('#d2e0e4'), strokeWidth=.6))

    def text(self, x, y, value, size=9, color=INK, anchor='middle', bold=False):
        self.d.add(String(x, y, str(value), fontName='DV-Bold' if bold else 'DV',
                          fontSize=size, fillColor=color, textAnchor=anchor))

    def line(self, x1, y1, x2, y2, color=INK, width=1.5, dash=None):
        self.d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=width,
                        strokeDashArray=dash))

    def path(self, points, color=INK, width=1.5):
        for a,b in zip(points, points[1:]): self.line(*a, *b, color, width)

    def node(self, x, y, color=INK):
        self.d.add(Circle(x,y,2.5,fillColor=color,strokeColor=color))

    def arrow(self, x1,y1,x2,y2, text='',color=U,offset=(0,8),size=8):
        self.line(x1,y1,x2,y2,color,1.3)
        angle=math.atan2(y2-y1,x2-x1)
        a,b=6,2.8
        points=[x2,y2,x2-a*math.cos(angle)+b*math.sin(angle),
                y2-a*math.sin(angle)-b*math.cos(angle),
                x2-a*math.cos(angle)-b*math.sin(angle),
                y2-a*math.sin(angle)+b*math.cos(angle)]
        self.d.add(Polygon(points,fillColor=color,strokeColor=color))
        if text: self.text((x1+x2)/2+offset[0],(y1+y2)/2+offset[1],text,size,color)

    def resistor(self,x,y,name='R',value='',vertical=False):
        w,h=(17,46) if vertical else (58,18)
        self.d.add(Rect(x-w/2,y-h/2,w,h,fillColor=PALE,strokeColor=INK,strokeWidth=1.4))
        if vertical:
            self.text(x+17,y+5,name,9,anchor='start',bold=True)
            if value: self.text(x+17,y-9,value,8,anchor='start')
        else:
            self.text(x,y-3,name,9,bold=True)
            if value: self.text(x,y+17,value,8)

    def lamp(self,x,y,name='L',value=''):
        self.d.add(Circle(x,y,13,fillColor=WHITE,strokeColor=INK,strokeWidth=1.5))
        self.line(x-9,y-9,x+9,y+9); self.line(x-9,y+9,x+9,y-9)
        self.text(x+21,y+3,name,9,anchor='start',bold=True)
        if value: self.text(x+21,y-11,value,8,anchor='start')

    def switch(self,x,y,closed=False,name='S'):
        self.d.add(Rect(x-4,y-4,43,22,fillColor=WHITE,strokeColor=None))
        self.line(x-4,y,x,y)
        self.line(x+32,y,x+39,y)
        for xx in [x,x+32]: self.d.add(Circle(xx,y,2.2,fillColor=WHITE,strokeColor=INK))
        self.line(x+2,y,x+30,y if closed else y+13)
        self.text(x+16,y+25,name,9,bold=True)

    def source(self,x=55,top=160,bottom=45,value='',ac=False,name='G'):
        mid=(top+bottom)/2
        self.line(x,top,x,bottom)
        self.d.add(Rect(x-17,mid-18,34,36,fillColor=WHITE,strokeColor=None))
        if ac:
            self.line(x,top,x,mid+16)
            self.line(x,mid-16,x,bottom)
            self.d.add(Circle(x,mid,16,fillColor=WHITE,strokeColor=INK,strokeWidth=1.5))
            pts=[]
            for j in range(31):
                xx=x-10+20*j/30
                yy=mid+5*math.sin(2*math.pi*j/30)
                pts.extend([xx,yy])
            self.d.add(PolyLine(pts,strokeColor=INK,strokeWidth=1.1))
        else:
            self.line(x,top,x,mid+6)
            self.line(x,mid-6,x,bottom)
            self.line(x-14,mid+6,x+14,mid+6,width=1.7)
            self.line(x-8,mid-6,x+8,mid-6,width=2)
            self.text(x-22,mid+4,'+',9)
            self.text(x-22,mid-10,'−',9)
        self.text(x+25,mid+4,name,9,anchor='start',bold=True)
        if value: self.text(x,22,value,9,color=U)
        return mid

    def meter(self,x,y,name='V',value='',mode=''):
        self.d.add(Circle(x,y,15,fillColor=WHITE,strokeColor=U,strokeWidth=1.6))
        self.text(x,y-3,name,8,U,bold=True)
        if value: self.text(x,y+24,value,9,U,bold=True)
        if mode: self.text(x,y-29,mode,7,U)

    def clamp(self,x,y,name='A',value='',below=False):
        self.d.add(Circle(x,y,10,fillColor=None,strokeColor=I,strokeWidth=2))
        yy=y-24 if below else y+20
        self.text(x,yy,name+(f' : {value}' if value else ''),8,I,bold=True)

    def notes(self,*lines):
        for j,line in enumerate(lines): self.text(240, self.h-18-j*13,line,8.3,MUTED)

    def motor(self,x,y,name='M'):
        self.d.add(Circle(x,y,14,fillColor=WHITE,strokeColor=INK,strokeWidth=1.5))
        self.text(x,y-3,name,9,bold=True)

    def led(self,x,y):
        self.d.add(Rect(x-17,y-14,35,29,fillColor=WHITE,strokeColor=None))
        self.line(x-17,y,x-11,y)
        self.line(x+9,y,x+18,y)
        self.d.add(Polygon([x-11,y-11,x-11,y+11,x+9,y],fillColor=PALE,strokeColor=INK,strokeWidth=1.4))
        self.line(x+9,y-12,x+9,y+12)
        self.arrow(x+1,y+14,x+12,y+25,color=I)
        self.arrow(x+11,y+13,x+22,y+24,color=I)
        self.text(x,y-27,'DEL',8)

    def scope(self,x,y,channels=('CH1','CH4')):
        self.d.add(Rect(x,y,112,88,rx=5,ry=5,fillColor=PALE,strokeColor=INK))
        self.d.add(Rect(x+14,y+29,84,47,fillColor=WHITE,strokeColor=INK,strokeWidth=.6))
        trace_colors=[U,I] if channels[1] else [I]
        for k,col in enumerate(trace_colors):
            pts=[]
            for j in range(81): pts += [x+17+j,y+52+14*math.sin(j*.16)]
            # Same parallel supply voltage on CH1 and CH4: coincident traces.
            self.d.add(PolyLine(pts,strokeColor=col,strokeWidth=1.5 if k==0 else 1,
                                strokeDashArray=None if k==0 else [2,2]))
        for i,ch in enumerate(channels): self.text(x+28+i*57,y+12,ch,7,U if i==0 else I)
        self.text(x+56,y-13,'OSCILLOSCOPE ISOLÉ',7,MUTED)


def series(values, supply='', labels=None, voltage_labels=None, current='', led=False):
    c=Circuit(215)
    c.source(value=supply)
    if supply.startswith('UG'):
        c.arrow(19,65,19,140,'UG',U,(-9,0),size=7)
    c.path([(55,160),(425,160),(425,45),(55,45)])
    n=len(values)
    xs={1:[250],2:[205,345],3:[155,275,390],4:[120,210,300,390]}[n]
    for k,(x,v) in enumerate(zip(xs,values)):
        if led and k==n-1: c.led(x,160)
        else: c.resistor(x,160,labels[k] if labels else f'R{k+1}',v)
        if voltage_labels:
            c.arrow(x+29,112,x-29,112,voltage_labels[k],U,offset=(0,-15))
    if current: c.arrow(110,187,155,187,current,I)
    return c.d


def parallel(values,supply='',currents=None,total='',labels=None):
    c=Circuit(225)
    c.source(top=170,bottom=45,value=supply)
    if supply.startswith('UG'):
        c.arrow(19,65,19,150,'UG',U,(-9,0),size=7)
    n=len(values)
    xs={2:[225,365],3:[165,280,395],4:[135,225,315,405]}[n]
    # The rails STOP at the last resistor branch. A separate right-hand return
    # wire would bypass every resistor and short the source.
    c.line(55,170,xs[-1],170)
    c.line(xs[-1],45,55,45)
    for k,(x,v) in enumerate(zip(xs,values)):
        c.line(x,170,x,45)
        c.resistor(x,103,labels[k] if labels else f'R{k+1}',v,True)
        c.node(x,170); c.node(x,45)
        if currents: c.arrow(x-22,153,x-22,122,currents[k],I,offset=(-12,0),size=7)
    if total: c.arrow(78,191,128,191,total,I,offset=(0,9))
    return c.d


def measurement(kind,load='R',voltage='',current='',supply='230 V ~',parallel_loads=False,ac=True):
    """A clamp is always upstream of a branch node; voltage is measured at load terminals."""
    height=260 if parallel_loads else 225
    c=Circuit(height)
    top=height-58; bottom=43; mid=(top+bottom)/2
    ohm=kind=='ohm'
    if ohm:
        c.notes('HORS TENSION • Alimentation déconnectée • Fonction Ω')
        c.line(60,top,60,bottom)
        c.meter(60,mid,'Ω',voltage,'V/Ω • COM')
    else:
        c.source(55,top,bottom,supply,ac)
        c.line(55,top,440,top,PH if ac else INK)
        c.line(440,bottom,55,bottom,N if ac else INK)
        c.clamp(130,top,'W' if kind=='watt' else 'A',current)
        c.text(130,top-25,'W AC' if kind=='watt' else 'A AC' if ac else 'A DC',7,I)
        if kind in ['va','watt']:
            c.path([(185,top),(185,mid+4),(215,mid+4)],PH)
            c.meter(230,mid+4,'W' if kind=='watt' else 'V',voltage,'W AC' if kind=='watt' else 'V AC' if ac else 'V DC')
            c.path([(245,mid+4),(280,mid+4),(280,bottom)],N)
            c.node(185,top,PH);c.node(280,bottom,N)
    if parallel_loads:
        for k,x in enumerate([315,370,425]):
            c.line(x,top,x,bottom)
            c.resistor(x,mid,f'R{k+1}', '',True)
            c.node(x,top);c.node(x,bottom)
        if ohm:
            c.line(60,top,425,top);c.line(60,bottom,425,bottom)
        else: c.line(425,bottom,440,bottom);c.line(425,top,440,top)
        c.text(370,mid-43,'3 convecteurs',8)
    else:
        if ohm: c.path([(60,top),(390,top),(390,bottom),(60,bottom)])
        else: c.line(390,top,390,bottom)
        if load=='Guirlande':
            for k in range(5):
                yy=149-22*k
                c.d.add(Circle(390,yy,7.5,fillColor=WHITE,strokeColor=INK,strokeWidth=1.2))
                c.line(385,yy-5,395,yy+5);c.line(385,yy+5,395,yy-5)
                c.text(405,yy-3,f'H{k+1}',7,anchor='start')
            c.text(390,top+17,'Guirlande série',8)
        elif load in ['L','H']: c.lamp(390,mid,load)
        else: c.resistor(390,mid,load,'',True)
        if not ohm:
            c.line(390,top,440,top,PH if ac else INK)
            c.line(390,bottom,440,bottom,N if ac else INK)
    if not ohm:
        c.text(240,9,'Pince : un seul conducteur. PE conservé si nécessaire.',7.5,MUTED)
    return c.d


def two_lamps():
    c=Circuit(220);c.source(top=165,bottom=40,value='Batterie')
    c.path([(55,165),(420,165),(420,40),(55,40)])
    c.switch(125,165)
    c.line(215,165,215,100);c.line(215,100,420,100)
    c.lamp(320,165,'H1');c.lamp(320,100,'H2')
    c.node(215,165);c.node(420,100)
    return c.d


def grh():
    c=Circuit(210);c.source()
    c.path([(55,160),(425,160),(425,45),(55,45)])
    c.switch(125,160);c.resistor(260,160);c.lamp(425,105,'H')
    return c.d


def mixed_classify():
    c=Circuit(250);c.source(top=190,bottom=45)
    c.path([(55,190),(425,190),(425,45),(55,45)])
    c.resistor(200,190,'R1');c.resistor(200,45,'R5')
    c.resistor(425,155,'R2',vertical=True)
    # Branch below R2: R3 and R4 share the same upper and lower nodes.
    c.line(335,119,425,119);c.line(335,119,335,45)
    c.resistor(335,79,'R4',vertical=True)
    c.resistor(425,79,'R3',vertical=True)
    c.node(425,119);c.node(335,45)
    c.text(235,12,'G, R1, R2 et R5 : même courant ; R3 // R4.',8,U)
    return c.d


def voltage_arrows():
    c=Circuit(245);c.source(top=175,bottom=48,value='UG')
    c.path([(55,175),(410,175),(410,48),(55,48)])
    c.switch(200,175);c.lamp(410,110)
    c.arrow(25,66,25,155,'UG',U,(-14,0))
    c.arrow(245,143,188,143,'US',U,(0,-16))
    c.arrow(365,72,365,145,'UL',U,(-15,0))
    c.text(240,12,'UG = US + UL ; S ouvert : UL = 0, US = UG (modèle idéal).',8)
    return c.d


def voltmeters(dc=False):
    c=Circuit(250)
    c.source(top=190,bottom=45,value='6 V continus' if dc else 'Réseau 230 V ~',ac=not dc)
    c.path([(55,190),(425,190),(425,45),(55,45)])
    if dc: c.switch(220,190,closed=True)
    c.line(350,190,350,45)
    if dc: c.lamp(350,118,'L')
    else:
        c.resistor(350,118,'R',vertical=True)
        c.text(350,79,'Convecteur',8)
    for x,name in [(130,'V1'),(425,'V2')]:
        c.line(x,190,x,45);c.meter(x,112,name,'6 V' if dc else '≈ 230 V','DC' if dc else 'AC')
        c.node(x,190);c.node(x,45)
    if dc:
        c.path([(195,190),(195,140),(215,140)])
        c.meter(230,140,'V3')
        c.path([(245,140),(285,140),(285,190)])
        c.node(195,190);c.node(285,190)
        c.text(240,12,'Indications affichées pour S fermé : V1 = V2 = 6 V ; V3 = 0 V.',7.8)
    else:
        c.text(240,12,'Chaque voltmètre est en dérivation : rouge V/Ω, noir COM.',8)
    return c.d


def scope(kind):
    c=Circuit(270)
    c.source(45,210,65,'Réseau AC',True)
    c.path([(45,210),(260,210),(260,65),(45,65)],PH)
    c.line(260,65,45,65,N)
    c.resistor(260,138,'Four','',True)
    c.scope(342,90,('CH1','CH4') if kind=='voltage' else ('CH1',''))
    if kind=='voltage':
        c.path([(95,210),(95,235),(355,235),(355,178)],U)
        c.path([(95,65),(95,40),(370,40),(370,90)],U)
        c.path([(260,210),(402,210),(402,178)],I)
        c.path([(260,65),(420,65),(420,90)],I)
        c.node(95,210);c.node(95,65);c.node(260,210);c.node(260,65)
        c.text(240,252,'CH1 : réseau ; CH4 : bornes du four.',9,U)
    else:
        c.clamp(160,210,'Sonde I')
        c.path([(170,210),(315,210),(315,185),(370,185),(370,178)],I)
        c.arrow(185,229,220,229,'vers le four',I,offset=(0,10),size=7)
        c.text(240,252,'Sonde de courant → voie 1 ; pince autour de la phase seule.',8.5,U)
    c.text(240,17,'Tension secteur : entrées isolées / sondes différentielles adaptées.',7.5,MUTED)
    return c.d


def currents(clamps=False):
    c=Circuit(250)
    c.source(top=180,bottom=45,value='G ~' if clamps else 'G continu',ac=clamps)
    c.path([(55,180),(420,180),(420,45),(55,45)])
    c.switch(145,180)
    for x in [295,420]: c.line(x,180,x,45)
    c.resistor(295,105,'R',vertical=True);c.lamp(420,105)
    c.node(295,180);c.node(295,45)
    if clamps:
        for x,y,name,below in [(100,180,'A1',False),(220,180,'A4',False),(295,150,'A2',False),(420,150,'A3',False)]:
            c.clamp(x,y,name,below=below)
        c.text(240,12,'AC • A1 et A4 : conducteur principal ; A2 et A3 : branches séparées.',7.4)
    else:
        c.arrow(25,70,25,146,'IG',I,(-12,0))
        c.arrow(260,149,260,80,'IR',I,(-13,0))
        c.arrow(385,149,385,80,'IL',I,(-13,0))
        c.text(240,12,'IG = IR + IL lorsque S est fermé ; S ouvert : tous les courants sont nuls.',7.5)
    return c.d


def minimal():
    c=Circuit(270)
    # Two complete schematic panels, source represented by terminals for clarity.
    for off,closed in [(0,False),(235,True)]:
        x=off+28
        c.text(off+120,244,'2 • FERMÉ' if closed else '1 • OUVERT',10,U,bold=True)
        c.path([(x,200),(off+205,200),(off+205,85),(x,85),(x,200)],
               U if closed else INK,width=2.2 if closed else 1.5)
        c.source(x,200,85,ac=False)
        c.switch(off+106,200,closed)
        c.lamp(off+205,140)
        if closed: c.arrow(off+62,219,off+93,219,'I',I)
        c.text(off+120,52,'Courant dans toute la boucle' if closed else 'Aucun courant permanent',8)
    c.text(240,20,'Circuit fermé : énergie transférée du générateur vers la lampe.',8,MUTED)
    return c.d


def projector():
    c=Circuit(220)
    c.source(top=160,bottom=45,value='U = P / I = 200 V',ac=True)
    c.path([(55,160),(410,160)],PH)
    c.line(410,160,410,103,PH)
    c.path([(410,103),(410,45),(55,45)],N)
    c.lamp(410,103,'L')
    c.arrow(170,181,260,181,'I = 2,5 A',I)
    c.text(240,76,'P = 500 W',10,U,bold=True)
    c.text(240,56,'R à chaud = P / I² = 80 Ω',9,U)
    return c.d


def energy_chain():
    c=Circuit(140)
    labels=[('Énergies','primaires'),('Centrales','électriques'),('Réseau de','distribution'),('Utilisation','énergies utiles')]
    xs=[15,133,251,369]
    for x,lines in zip(xs,labels):
        c.d.add(Rect(x,53,96,47,rx=4,fillColor=PALE,strokeColor=U,strokeWidth=.8))
        c.text(x+48,81,lines[0],8,bold=True);c.text(x+48,66,lines[1],8)
    for x in [114,232,350]: c.arrow(x,76,x+16,76,color=I)
    c.text(236,117,'Énergie électrique',8,U)
    c.text(350,28,'Énergie électrique distribuée',8,U)
    return c.d


def energy_meter():
    c=Circuit(210)
    c.d.add(Rect(175,75,130,85,rx=7,fillColor=PALE,strokeColor=U))
    c.text(240,126,'COMPTEUR',10,U,bold=True)
    c.text(240,106,'index final − initial',8,U)
    for y,label,col in [(150,'Phase',PH),(85,'Neutre',N)]:
        c.line(35,y,175,y,col);c.line(305,y,445,y,col)
        c.text(35,y+10,label,8,col,anchor='start')
        c.text(185,y-11,'E',8);c.text(295,y-11,'S',8)
    c.text(445,178,'MINI-FOUR',9,anchor='end',bold=True)
    c.line(35,46,445,46,U);c.text(240,30,'PE : liaison de protection directe à la masse du four',8,U)
    c.text(240,190,'Entrées réseau E → compteur → sorties S vers récepteur',8,MUTED)
    return c.d


def nodes():
    c=Circuit(255);c.source(top=190,bottom=45,value='UG = 100 V')
    c.path([(55,190),(410,190),(410,45),(55,45)])
    c.resistor(170,190,'R')
    for x,name in [(290,'R1'),(410,'R2')]:
        c.line(x,190,x,45);c.resistor(x,110,name,vertical=True)
    c.node(290,190);c.node(290,45)
    c.text(306,212,'Nœud 1',8);c.text(306,24,'Nœud 2',8)
    c.arrow(94,214,140,214,'IT = 2 A',I,(0,11))
    c.arrow(265,165,265,105,'0,8 A',I,(-21,0))
    c.arrow(385,165,385,105,'1,2 A',I,(-21,0))
    c.text(240,6,'IT = IR1 + IR2 = 0,8 + 1,2 = 2 A',8,U)
    return c.d


# Each figure belongs to a specific exercise, not a generic appendix.
FIGURES = {
    'p05-energie': ('Chaîne de production, transport et utilisation',energy_chain),
    'p06-ouvert-ferme': ('Deux états du circuit minimal',minimal),
    'p11-deux-lampes': ('Activité 3.1 — H1 et H2 en dérivation, commande commune',two_lamps),
    'p11-serie-grh': ('Activité 3.2 — Montage série G, S, R et H',grh),
    'p11-groupement-mixte': ('Activité 4 — R3 et R4 en parallèle dans une branche série',mixed_classify),
    'p13-deux-voltmetres': ('V1 sur le réseau ; V2 aux bornes du convecteur',lambda:voltmeters(False)),
    'p14-oscilloscope': ('Mesure différentielle des tensions — voies 1 et 4',lambda:scope('voltage')),
    'p17-fleches-tension': ('Orientations de référence des trois tensions',voltage_arrows),
    'p18-trois-voltmetres': ('V1, V2 et V3 raccordés aux bornes de G, L et S',lambda:voltmeters(True)),
    'p19-pince-four': ('Pince AC sur un seul conducteur du four',lambda:measurement('clamp','Four',current='12,9 A')),
    'p20-sonde-courant': ('Sonde de courant sur la phase et sortie vers CH1',lambda:scope('current')),
    'p23-fleches-courant': ('IG, IR et IL — sens conventionnels de référence',lambda:currents(False)),
    'p24-quatre-pinces': ('A1 et A4 sur le tronc commun ; A2 sur R ; A3 sur L',lambda:currents(True)),
    'p25-ohmmetre': ('Élément de chauffe isolé — mesure à l’ohmmètre',lambda:measurement('ohm','R four')),
    'p26-voltampere': ('Méthode voltampèremétrique — four alimenté, mesure U et I',lambda:measurement('va','R four')),
    'p29-lampe-ohm': ('Lampe déconnectée et ohmmètre à ses bornes',lambda:measurement('ohm','L',voltage='40 Ω')),
    'p30-aerotherme': ('Mesure en fonctionnement : R = 235 / 24,5 ≈ 9,59 Ω',lambda:measurement('va','R chauffe',voltage='235 V',current='24,5 A')),
    'p31-pince-convecteur': ('Données de l’image : 8,5 A ; R = 20 Ω ; P = 1 445 W',lambda:measurement('clamp','20 Ω',current='8,5 A',supply='170 V (R × I)')),
    'p32-wattmetre': ('Pince wattmétrique : mâchoire + deux cordons de tension',lambda:measurement('watt','Convecteur')),
    'p35-projecteur': ('Courant de référence de la phase vers la lampe, puis vers le neutre',projector),
    'p35-radiant': ('Radiant : puissance active mesurée avec un seul appareil',lambda:measurement('watt','Radiant',voltage='≈ 1,24 kW',current='5,4 A')),
    'p36-chauffeeau': ('Chauffe-eau instantané : pince sur la phase seule',lambda:measurement('clamp','29,4 Ω',current='≈ 7,83 A')),
    'p38-puissance-temps': ('Four : mesure de P ; relever séparément la durée au chronomètre',lambda:measurement('watt','Four')),
    'p38-compteur': ('Compteur d’énergie entre réseau et mini-four',energy_meter),
    'p43-serie-a': ('Application 1a — Groupement série : Req = 2 250 Ω',lambda:series(['250 Ω','1,5 kΩ','500 Ω'])),
    'p43-parallele-b': ('Application 1b — Groupement parallèle, donc pas en série',lambda:parallel(['250 Ω','1,5 kΩ','500 Ω'])),
    'p43-quatre-serie': ('Quatre résistances de 300 Ω en série : Req = 1 200 Ω',lambda:series(['300 Ω']*4)),
    'p43-test-guirlande': ('Guirlande débranchée : mesure de continuité à l’ohmmètre',lambda:measurement('ohm','Guirlande',voltage='20 Ω')),
    'p44-guirlande': ('Guirlande en fonctionnement : Req = 230 / 0,5 = 460 Ω',lambda:measurement('va','Guirlande',voltage='230 V',current='0,5 A')),
    'p44-maille50': ('Loi des mailles : 50 = 15 + 15 + 20 V',lambda:series(['','150 Ω',''],supply='UG = 50 V',voltage_labels=['UR1 = 15 V','UR2 = 15 V','UR3 = 20 V'],current='0,1 A')),
    'p47-serie458962': ('Deux résistances en série sous 50 V : I ≈ 35,2 mA',lambda:series(['458 Ω','962 Ω'],'UG = 50 V',current='35,2 mA')),
    'p47-serie22': ('Trois résistances en série : Req = 66 Ω',lambda:series(['22 Ω']*3)),
    'p47-serie-inconnue': ('Req = R1 + R2 : R2 = 125 − 56 = 69 kΩ',lambda:series(['56 kΩ','69 kΩ'],'Req = 125 kΩ')),
    'p47-maille600': ('Somme des chutes de tension égale à 600 V',lambda:series(['','',''],'UG = 600 V',voltage_labels=['140 V','80 V','380 V'])),
    'p48-serie2590': ('UR1 = 1 740 V ; UR2 = 513,3 V ; UG = 2 253,3 V',lambda:series(['2 kΩ','590 Ω'],'UG = 2 253,3 V',voltage_labels=['1 740 V','513,3 V'],current='0,87 A')),
    'p48-del': ('DEL passante et résistance de limitation : R1 = 155 Ω',lambda:series(['155 Ω',''],'UG = 4,5 V',labels=['R1','DEL'],voltage_labels=['UR1 = 3,1 V','UDEL = 1,4 V'],current='20 mA',led=True)),
    'p49-parallele': ('Application 1b — Trois branches en dérivation : Req = 150 Ω',lambda:parallel(['250 Ω','1,5 kΩ','500 Ω'])),
    'p49-quatre-parallele': ('Quatre résistances identiques : Req = 300 / 4 = 75 Ω',lambda:parallel(['300 Ω']*4)),
    'p49-deux-parallele': ('Deux résistances en parallèle : Req ≈ 214,3 Ω',lambda:parallel(['250 Ω','1,5 kΩ'])),
    'p50-ohm-trois': ('Trois convecteurs parallèles, déconnectés de l’alimentation',lambda:measurement('ohm',voltage='20 Ω',parallel_loads=True)),
    'p50-va-trois': ('La pince mesure le courant total avant la séparation des branches',lambda:measurement('va',voltage='230 V',current='19,5 A',parallel_loads=True)),
    'p51-noeuds': ('Deux nœuds : le courant total se partage puis se réunit',nodes),
    'p54-parallele458962': ('Deux branches de 50 V : IG ≈ 161,1 mA',lambda:parallel(['458 Ω','962 Ω'],'UG = 50 V',total='161,1 mA')),
    'p54-parallele22': ('Trois résistances de 22 Ω : Req ≈ 7,33 Ω',lambda:parallel(['22 Ω']*3)),
    'p54-parallele-inconnue': ('Req = 12,5 kΩ ; R1 = 56 kΩ ; R2 ≈ 16,1 kΩ',lambda:parallel(['56 kΩ','16,1 kΩ'],'Req = 12,5 kΩ')),
    'p54-parallele6': ('Sous 6 V : IG = 1,4 + 0,8 + 3,8 = 6 mA',lambda:parallel(['','',''],'UG = 6 V',currents=['1,4 mA','0,8 mA','3,8 mA'],total='6 mA')),
    'p55-parallele85': ('Sous 8,5 V : Req ≈ 307 Ω ; IG ≈ 27,69 mA',lambda:parallel(['640 Ω','590 Ω'],'UG = 8,5 V',currents=['13,28 mA','14,41 mA'],total='27,69 mA')),
}


def build_figure(key):
    return FIGURES[key][1]()
