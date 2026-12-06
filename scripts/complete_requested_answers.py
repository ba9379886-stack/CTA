#!/usr/bin/env python3
"""Write the answers into the response spaces of the already drawn CTA subject.

Coordinates use the same 1.5× scan previews as complete_requested_schematics.
Only bilan bodies are reset to write the complete sentences legibly; exercise
prompts, photographs, diagrams and personal self-assessment boxes are retained.
"""
import hashlib
import json
import pymupdf as fitz
from complete_requested_schematics import ROOT, PRINTED, Markup, SCALE, ANSWER, OUTPUT as DRAWINGS

OUTPUT = 'CTA_CORRIGE_SUR_SUJET_p29-55.pdf'
MANIFEST = ROOT / '.cache/answers-layout.json'
LAYOUT = []


def box(m, rect, text, size=13, clear=False):
    """Fit an answer without silently truncating it. Minimum size: 11 preview px."""
    r = fitz.Rect(*(v / SCALE for v in rect))
    if clear:
        m.blank(*rect)
    fs = size
    while fs >= 11:
        shape = m.page.new_shape()
        remaining = shape.insert_textbox(r, text, fontname='CTAanswer', fontsize=fs/SCALE,
                                         color=ANSWER, lineheight=1.17)
        if remaining >= 0:
            shape.commit(overlay=True)
            LAYOUT.append({'page': m.number, 'rect': list(rect), 'size': round(fs,2), 'text': text})
            return
        fs = round(fs - .25, 2)
    raise ValueError(f'Page {m.number}: réponse trop longue pour {rect}: {text}')


def tick(m,x,y):
    m.line((x-6,y),(x-1,y+5),ANSWER,2.5)
    m.line((x-1,y+5),(x+8,y-7),ANSWER,2.5)


def bilan(m, rect, lines, size=13):
    # This is a completed version of the same fill-in-the-blank sentences.
    # The heading and the personal self-evaluation immediately below stay intact.
    m.blank(*rect)
    x0,y0,x1,y1 = rect
    step = (y1-y0) / len(lines)
    for i,line in enumerate(lines):
        box(m,(x0,y0+i*step,x1,y0+(i+1)*step),'• '+line,size)


def p29(m):
    box(m,(110,308,575,340),'R = U / I = 400 / 12 ≈ 33,3 Ω.')
    tick(m,115,383)
    box(m,(110,423,788,450),'32 Ω est proche de 33,3 Ω (écart ≈ 4 %) : en bon état, ni coupé ni en court-circuit.')
    box(m,(110,533,788,563),'I = U / R = 240 / 14,5 ≈ 16,55 A.')
    tick(m,115,607)
    box(m,(110,644,788,672),'16 A est proche de 16,55 A (écart ≈ 3,3 %) : bon état dans le modèle de l’exercice.')
    box(m,(110,760,788,790),'U = R × I = 2,4 × 5 = 12 V.')
    tick(m,222,831)
    box(m,(110,869,788,894),'À R constante : U = 2,4 × 4,5 = 10,8 V < 12 V ; tension trop faible.')
    box(m,(110,1100,790,1174),
        'R nominale = 24 / 0,6 = 40 Ω. Réponse attendue : lampe en bon état.\n'
        'Limite : pour un vrai filament, la résistance à froid est plus faible qu’à chaud ;\n'
        'cette seule comparaison ne suffit pas à garantir sa conformité.',12.5)


def p30(m):
    # The numerical answer to activity 5.2 is already written beside the drawing.
    bilan(m,(111,775,804,1058),[
        'Le passage du courant dans une résistance produit de la chaleur (effet Joule).',
        'La résistance électrique se note R.',
        'Son unité est l’ohm, de symbole Ω.',
        'Un bon conducteur présente une faible résistance, à géométrie comparable.',
        'Un matériau résistant présente une résistance plus élevée.',
        'Loi d’Ohm : U = R × I ; autres formes : I = U / R et R = U / I.',
        'Mesure : ohmmètre aux bornes du composant, hors tension et composant isolé.',
        'Sous tension : méthode voltampèremétrique, R = U / I pour l’élément résistif.'
    ],14)
    box(m,(112,1108,802,1155),
        'Mesure à chaud : R ≈ 9,59 Ω si le courant mesuré est celui de l’élément chauffant.\n'
        'Si le ventilateur est inclus dans ce courant, le résultat est une approximation.',12)


def p31(m):
    # Do not borrow the unrelated aerotherme ratings from page 30.
    box(m,(111,410,776,432),'U, I et P : indéterminables, car la plaque du convecteur manque dans le sujet.',12)
    box(m,(360,433,630,470),'R = U / I\nValeur numérique impossible sans la plaque.',12)
    box(m,(405,477,752,500),'P = U × I ; données numériques absentes.',12)
    box(m,(274,536,774,562),'Comparaison impossible sans la plaque : ne cocher ni Oui ni Non.',11.5)
    box(m,(109,1142,750,1174),'P = R × I² = 20 × 8,5² = 1 445 W ≈ 1,45 kW.',13)


def p32(m):
    box(m,(135,669,785,774),
        'Réponse : utiliser une pince multifonction wattmétrique en mode W AC.\n'
        'La mâchoire entoure uniquement la phase, orientée du réseau vers le convecteur.\n'
        'Les deux cordons mesurent la tension : rouge sur phase, COM sur neutre.\n'
        'La pince détermine la puissance active à partir de la tension et du courant.',13)


def p35(m):
    box(m,(150,487,394,516),'P = R × I² ; R = P / I²',12.5)
    box(m,(512,487,789,516),'R = 500 / 2,5² = 80 Ω',13)
    box(m,(185,523,790,556),'Résistance à chaud du projecteur : 80 Ω.',13)
    box(m,(111,661,787,691),'Une pince multifonction wattmétrique, en mode W AC.',13)
    box(m,(149,1008,396,1036),'P = R × I²',13)
    box(m,(512,1008,788,1038),'42,5 × 5,4² = 1 239,3 W',12.5)
    box(m,(184,1040,788,1067),'P ≈ 1,24 kW. Avec U × I : 1 242 W (données arrondies).',12.5)
    tick(m,112,1110)
    box(m,(111,1148,789,1183),'1 250 W est proche de 1,24 kW (écart < 1 %) : fonctionnement normal.',12.5)


def p36(m):
    box(m,(279,190,398,215),'230 V',13)
    box(m,(288,220,398,244),'1,8 kW',13)
    box(m,(111,271,396,288),'La pince doit indiquer ≈ 7,83 A.',12)
    box(m,(150,292,396,320),'I = P / U',13)
    box(m,(170,332,790,373),'I = 1 800 / 230 ≈ 7,83 A. Vérification : 230 / 29,4 ≈ 7,82 A.',13)
    box(m,(150,476,788,505),'P = R × I², donc I = √(P / R).',13)
    box(m,(202,509,788,543),'I = √(3 300 / 15,9) ≈ 14,41 A.',13)
    tick(m,313,585)
    box(m,(112,629,789,647),'Minimum proposé : 16 A, car 14,41 A < 16 A.',13)
    box(m,(112,689,789,767),
        '20 A est supérieur au courant nominal et cohérent avec le circuit annoncé,\n'
        'si les conducteurs et l’installation sont adaptés. Ne pas confondre ce choix\n'
        'd’installation avec le minimum arithmétique de 16 A. Le volume seul ne suffit\n'
        'pas à dimensionner une protection ; les prescriptions applicables sont à vérifier.',12.5)
    bilan(m,(111,834,802,1027),[
        'La puissance se note P ; son unité est le watt, de symbole W.',
        'Mesure directe : pince wattmétrique.',
        'Détermination indirecte : pince ampèremétrique et R connue ; P = R × I².',
        'Pour un récepteur résistif : P = R × I² = U × I = U² / R.',
        'Autres formes : I = √(P / R) ; R = P / I².',
        'Ces relations valent en continu et en alternatif (valeurs efficaces), pour un récepteur résistif.'
    ],13.5)
    tick(m,432,1042);tick(m,432,1070)


def p37(m):
    box(m,(111,431,785,467),'4 500 kWh = 4 500 × 1 000 = 4 500 000 Wh.',14)
    box(m,(111,494,785,524),'E = 4 500 000 × 3 600 = 16 200 000 000 J = 16,2 GJ.',13)
    box(m,(113,641,553,719),
        't = 30 min = 0,5 h. P = U × I = 230 × 6,5 = 1 495 W.\n'
        'E = P × t = 1 495 × 0,5 = 747,5 Wh = 0,7475 kWh.\n'
        'Soit 2 691 000 J, si la chauffe reste active sans coupure.',12.5)
    box(m,(113,805,552,876),
        'P = U² / R = 230² / 23 = 2 300 W = 2,3 kW.\n'
        'E = P × t = 2,3 × 5 = 11,5 kWh.\n'
        'Soit 11 500 Wh = 41 400 000 J.',13)


def p38(m):
    # Short explanations in unused photographic-background areas, clear of wiring.
    box(m,(135,496,785,513),'Chronométrer t ; E = P × t si P constante.',11)
    box(m,(261,799,789,821),'Compteur : E consommée = index final − index initial.',12)
    box(m,(128,963,550,990),'η = Eu / Ea = 12 / 15 = 0,8.',13)
    box(m,(128,1035,552,1064),'η = 0,8 × 100 = 80 %.',13)
    box(m,(111,1103,788,1141),'Ep = Ea − Eu = 15 − 12 = 3 kWh = 10,8 MJ, dissipés en chaleur.',13)


def p41(m):
    box(m,(184,400,290,426),'176 000 Wh',12)
    box(m,(355,400,788,426),'176 × 1 000',13)
    box(m,(184,433,290,459),'633 600 000 J',11.5)
    box(m,(355,433,788,459),'176 × 3 600 000',13)
    box(m,(150,572,305,599),'E = n × k',13)
    box(m,(375,572,611,599),'528 × 1,8 = 950,4 Wh',12.5)
    box(m,(184,604,613,630),'E = 950,4 Wh = 0,9504 kWh.',13)
    tick(m,489,699)
    box(m,(131,747,788,767),'0,9504 kWh s’arrondit à 0,95 kWh/cycle : conforme à l’étiquette.',12)
    box(m,(148,800,212,823),'P = E/t',11.5)
    box(m,(286,800,788,823),'140 / 80 = 1,75 kW',13)
    box(m,(184,830,788,858),'P = 1,75 kW = 1 750 W.',13)
    box(m,(149,898,192,923),'t=E/P',12)
    box(m,(375,898,788,923),'t = 11,3 / 45 = 0,2511 h',13)
    box(m,(233,930,352,954),'0,2511 h',12)
    box(m,(517,930,789,956),'0,2511 × 60 ≈ 15,07 min',12)
    box(m,(111,1048,515,1083),'t annuel = 8 × 103 = 824 h ; P = 0,2 kW.',12.5)
    box(m,(183,1105,515,1146),'E = 0,2 × 824 = 164,8 kWh/an.',13)


def p42(m):
    # Three narrow response columns: keep each answer clear of the printed labels.
    for y,law,calc,result in [
        (193,'η = Eu / Ea','980 / 1 180','0,8305 ≈ 83,05 %'),
        (247,'Ep = Ea − Eu','1 180 − 980','200 kWh'),
        (329,'Pa = Pu / η','4 / 0,82','≈ 4,88 kW'),
        (410,'Eu = η × Ea','0,70 × 5,47','3,829 kWh'),
        (514,'E = R × I² × t','8,9 × 15² × 3','6 007,5 Wh = 6,0075 kWh'),
        (571,'t = E / (R × I²)','6 / 0,8064','≈ 7,44 h = 7 h 26 min'),
        (674,'I = √(P / R)','√[(8 600/2)/4,2]','I ≈ 32 A')
    ]:
        box(m,(175,y,289,y+19),law,11.5)
        box(m,(355,y,501,y+19),calc,12)
        box(m,(575,y,788,y+19),result,12)
    box(m,(111,590,788,608),'Chauffe-eau : P = 5,6 × 12² = 806,4 W ; rendement supposé égal à 1.',11)
    box(m,(192,757,220,781),'522',12)
    box(m,(375,757,788,781),'145 × 3,6 = 522 kJ',13)
    box(m,(192,790,235,812),'12,5',13)
    box(m,(375,790,788,812),'45 000 / 3 600 = 12,5 Wh',13)
    bilan(m,(111,858,802,1103),[
        'L’énergie se note E. Unité SI : le joule, de symbole J.',
        'Autre unité courante : le wattheure, de symbole Wh.',
        'E = P × t ; P = E / t ; t = E / P.',
        'Pour une résistance : E = R × I² × t = (U² / R) × t = U × I × t.',
        'Formes utiles : I = √[E / (R × t)] ; R = E / (I² × t) ; t = E / (R × I²).',
        '1 kWh = 1 000 Wh ; 1 MWh = 1 000 kWh = 1 000 000 Wh.',
        '1 Wh = 3 600 J ; 1 kWh = 3,6 MJ.',
        'Mesure : compteur d’énergie ; ou pince wattmétrique et chronomètre si la puissance est constante.'
    ],13)
    # The source’s own personal self-assessment at y1120 remains untouched.


def p43(m):
    tick(m,291,478);tick(m,704,478)
    box(m,(111,510,427,539),'Req = 250 + 1 500 + 500 = 2 250 Ω.',12)
    box(m,(448,510,782,539),'En dérivation, pas en série : calcul non demandé.',11.5)
    box(m,(111,681,786,708),'Req = n × R = 4 × 300 = 1 200 Ω = 1,2 kΩ.',13)
    box(m,(512,1070,781,1093),'Req = 20 Ω.',13)
    tick(m,454,1110)
    box(m,(185,1124,784,1146),'Résistance finie : aucune lampe coupée (modèle sans shunt).',12)
    box(m,(111,1164,784,1190),'Une lampe coupée ouvre la série : affichage OL / hors calibre / ∞.',12)


def p44(m):
    box(m,(128,513,784,539),'Req = U / I = 230 / 0,5 = 460 Ω.',13)
    box(m,(113,863,784,891),'UG − UR1 − UR2 − UR3 = 0, soit UG = UR1 + UR2 + UR3.',13)
    box(m,(113,929,784,956),'UR2 = UG − UR1 − UR3 = 50 − 15 − 20 = 15 V.',13)
    box(m,(113,1006,784,1034),'R2 = UR2 / I = 15 / 0,1 = 150 Ω.',13)


def p47(m):
    box(m,(111,349,497,383),'Req = R1 + R2 = 458 + 962 = 1 420 Ω.',13)
    box(m,(111,410,497,455),'I = UG / Req = 50 / 1 420 ≈ 0,03521 A\nsoit 35,21 mA.',13)
    box(m,(111,577,497,624),'Trois résistances en série :\nReq = 3 × 22 = 66 Ω.',13)
    # Activity 2 values are already placed next to its diagram.
    box(m,(222,1072,783,1099),'UG − UR1 − UR2 − UR3 = 0.',13)
    box(m,(174,1103,497,1130),'600 − 140 − 80 − 380 = 0 V : loi vérifiée.',13)
    tick(m,660,1110)


def p48(m):
    box(m,(148,332,393,360),'UR1 = R1 × I',13)
    box(m,(482,332,639,360),'2 000 × 0,87',13)
    box(m,(712,332,800,361),'1 740 V',13)
    box(m,(148,391,393,418),'UR2 = R2 × I',13)
    box(m,(482,391,639,418),'590 × 0,87',13)
    box(m,(712,391,800,418),'513,3 V',13)
    box(m,(148,449,393,477),'UG = UR1 + UR2',13)
    box(m,(482,449,647,477),'1 740 + 513,3',13)
    box(m,(712,449,804,477),'2 253,3 V',12)
    box(m,(148,734,391,763),'UR1 = UG − UDEL',13)
    box(m,(482,734,647,763),'4,5 − 1,4',13)
    box(m,(712,734,804,763),'3,1 V',13)
    box(m,(148,794,391,821),'R1 = UR1 / I',13)
    box(m,(482,794,647,821),'3,1 / 0,020',13)
    box(m,(712,794,804,821),'155 Ω',13)
    box(m,(112,1070,800,1156),
        'Activité 4 : les tensions élevées résultent bien des données 0,87 A et 2 kΩ.\n'
        'Activité 5 : 20 mA = 0,020 A ; R1 théorique = 155 Ω.\n'
        'Choix pratique possible : 180 Ω (courant ≈ 17,2 mA, inférieur à 20 mA).\n'
        'Les cases « Je maîtrise… » sont à remplir personnellement par l’élève.',12.5)


def p49(m):
    tick(m,192,524);tick(m,459,524)
    box(m,(111,566,422,618),'Non : résistors en série.\nPour contrôle : Req = 2 250 Ω.',13)
    box(m,(452,566,780,642),'1 / Req = 1/250 + 1/1 500 + 1/500\n= 1/150 ; donc Req = 150 Ω.',13)
    box(m,(111,776,553,857),'Req = R / n = 300 / 4 = 75 Ω.',14)
    box(m,(111,1002,547,1098),'Req = (R1 × R2) / (R1 + R2)\n= (250 × 1 500) / (250 + 1 500)\n≈ 214,29 Ω.',14)


def p50(m):
    box(m,(462,552,778,580),'Req = 20 Ω (lecture de l’ohmmètre).',12)
    box(m,(128,1105,784,1141),'Req = U / IT = 230 / 19,5 ≈ 11,795 Ω ≈ 11,8 Ω.',13)


def p51(m):
    box(m,(113,167,749,199),'R = 3 × Req = 3 × (230 / 19,5) ≈ 35,38 Ω par convecteur.',13)
    box(m,(380,629,783,656),'IT = IR1 + IR2',13)
    box(m,(340,664,783,690),'IR2 = IT − IR1 = 2 − 0,8 = 1,2 A.',13)
    # Existing notice explains the missing mixed-group diagram, without invention.
    box(m,(151,849,642,903),
        'Req1, Req2, Req3 : indéterminables sans les connexions.\n'
        'Les seules valeurs R1, R2, R3, R4 ne suffisent pas.',12)


def p54(m):
    box(m,(113,372,517,416),'Req = (458 × 962) / (458 + 962)\n≈ 310,28 Ω.',13)
    box(m,(113,450,517,490),'IG = UG / Req = 50 / 310,28\n≈ 0,1611 A = 161,1 mA.',13)
    box(m,(113,606,517,651),'Trois branches identiques :\nReq = 22 / 3 ≈ 7,33 Ω.',13)
    box(m,(113,858,517,887),'R2 = (12,5 × 56) / (56 − 12,5) ≈ 16,1 kΩ.',12)
    box(m,(113,1061,515,1150),
        'Chaque branche reçoit UG = 6 V.\n'
        'Les courants sont placés sur le dessin.\n'
        'Leur somme vaut 6 mA (suite page 55).',13)


def p55(m):
    box(m,(148,139,290,166),'IG = I1 + I2 + I3',12)
    box(m,(357,139,545,166),'1,4 + 0,8 + 3,8',13)
    box(m,(607,139,790,166),'6 mA = 0,006 A',13)
    box(m,(111,197,788,232),'Req = UG / IG = 6 / 0,006 = 1 000 Ω = 1 kΩ.',13)
    # Each line gives the law, numerical substitution and result in its own column.
    for y,law,calc,result in [
        (483,'I2 = UG / R2','8,5 / 590','14,41 mA'),
        (540,'I1 = UG / R1','8,5 / 640','13,28 mA'),
        (597,'IG = I1 + I2','13,281 + 14,407','27,69 mA'),
        (654,'Req = R1 R2 / (R1 + R2)','(640 × 590) / 1 230','306,99 Ω'),
        (711,'P2 = UG² / R2','8,5² / 590','0,12246 W')
    ]:
        box(m,(149,y,292,y+27),law,11.5)
        box(m,(365,y,566,y+27),calc,12.5)
        box(m,(644,y,791,y+27),result,13)
    box(m,(111,994,790,1066),
        'P2 ≈ 122,46 mW. Le résistor absorbe la puissance électrique et la dissipe\n'
        'en chaleur : le mot « fournie » dans la question est impropre.\n'
        'Les sommes de courants ont été calculées avant arrondi.',12.5)


HANDLERS = {29:p29,30:p30,31:p31,32:p32,35:p35,36:p36,37:p37,38:p38,
            41:p41,42:p42,43:p43,44:p44,47:p47,48:p48,49:p49,50:p50,
            51:p51,54:p54,55:p55}


def build():
    LAYOUT.clear()
    original = ROOT / 'CTA.pdf'
    digest = hashlib.sha256(original.read_bytes()).hexdigest()
    doc = fitz.open(ROOT / DRAWINGS)
    for page, number in zip(doc, PRINTED):
        m = Markup(page)
        m.number = number
        HANDLERS[number](m)
    doc.set_metadata({'title':'CTA — Réponses et schémas sur le sujet, pages 29 à 55',
                      'author':'Corrigé pédagogique',
                      'subject':'Réponses chiffrées, justifications, bilans et schémas complétés'})
    doc.set_toc([[1,f'Page {n} — réponses et schémas',i+1] for i,n in enumerate(PRINTED)])
    doc.save(ROOT / OUTPUT, garbage=4, deflate=True)
    assert hashlib.sha256(original.read_bytes()).hexdigest() == digest
    MANIFEST.parent.mkdir(parents=True,exist_ok=True)
    MANIFEST.write_text(json.dumps(LAYOUT,ensure_ascii=False,indent=2))
    print(f'{OUTPUT}: {len(doc)} pages ; {len(LAYOUT)} blocs de réponses ; sujet original intact.')


if __name__ == '__main__': build()
