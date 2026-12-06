# CTA — Corrigé illustré des pages 5 à 55

## Périmètre et mode d’emploi

Ce corrigé suit les **numéros imprimés au bas des pages**, et non les numéros du lecteur PDF. Dans `CTA.pdf`, les pages imprimées 5 à 55 correspondent aux **35 premières pages du fichier**, qui comportent aussi une page de séparation. Les pages du manuel non présentes dans le fichier ne sont pas reconstituées. Les leçons 9 à 12, après la page 55, sont hors du périmètre demandé.

Les réponses sont classées dans l’ordre du document : applications, activités de synthèse et bilans. Les schémas sont **dessinés directement dans chaque exercice** : symboles électriques, connexions, nœuds, appareils de mesure et valeurs connues. Ce sont des équivalents électriques des montages photographiés, et non de simples consignes de tracé. Les données absentes et les contradictions de l’énoncé sont indiquées explicitement.

**Lecture des schémas :** traits rouges = phase ; bleus = neutre ; flèches vertes = tensions ; flèches et anneaux ocre = courants et pinces. Un point plein indique une jonction. Les anneaux des pinces entourent un fil continu et ne sont pas des ampèremètres à insérer. Les liaisons PE, lorsqu’elles ne sont pas dessinées, doivent rester raccordées aux masses des appareils de classe I.

**Conventions :** U en volts (V), I en ampères (A), R en ohms (Ω), P en watts (W). AC : alternatif ; DC : continu. « Série » signifie même courant sans dérivation entre les éléments ; « parallèle » ou « dérivation » signifie mêmes deux nœuds de raccordement.

**Sécurité :** raccordements théoriques, à préparer hors tension. Ohmmètre uniquement sur un élément isolé et hors tension. Sur secteur : matériel adapté et encadrement indispensable. Les précautions détaillées figurent en fin de corrigé.

Les cases « Je maîtrise… Oui/Non » sont des **autoévaluations personnelles**, à remplir par l’élève et non par le corrigé.

## Repérage rapide

| Leçon | Pages imprimées présentes dans le PDF |
| --- | --- |
| 1 — Circuit électrique | 5, 6, 7, 10, 11 |
| 2 — Tension électrique | 13, 14, 17, 18 |
| 3 — Courant électrique | 19, 20, 23, 24 |
| 4 — Résistance électrique | 25, 26, 29, 30 |
| 5 — Puissance d’un récepteur résistif | 31, 32, 35, 36 |
| 6 — Énergie électrique | 37, 38, 41, 42 |
| 7 — Résistances en série | 43, 44, 47, 48 |
| 8 — Résistances en parallèle | 49, 50, 51, 54, 55 |

# 1 — Circuit électrique

## Page 5 — Application 1 : appareils utilisant l’électricité

Exemples possibles dans une salle de classe : **éclairage, ordinateur et vidéoprojecteur**. En salle de TP : alimentation de laboratoire, moteur et appareil de mesure. Trois exemples suffisent ; ils sont à adapter aux appareils réellement présents.

## Page 5 — Application 2 : chaîne énergétique

Compléter de gauche à droite :

**Énergies primaires → Centrales électriques → Énergie électrique → Réseau de transport et de distribution → Énergie électrique distribuée → Utilisation → Énergies utiles.**

Dans les trois cases blanches : **Centrales électriques**, **Réseau de transport et de distribution**, **Utilisation**. Sur les deux flèches intermédiaires : **Énergie électrique**, puis **Énergie électrique distribuée**.

![Chaîne de production, transport et utilisation](schemas/p05-energie.svg)

## Page 5 — Application 3 : électricité électrostatique

- **a. Règle et papiers :** après frottement, la règle est électrisée. Elle attire les petits morceaux de papier, initialement neutres, par polarisation. Certains papiers peuvent ensuite retomber ou être repoussés après transfert de charge.
- **b. Deux ballons :** si la règle électrisée communique aux deux ballons des charges de même signe, **ils se repoussent**. Deux corps portant des charges de même signe se repoussent ; des charges opposées s’attirent. L’effet suppose que les ballons soient suffisamment chargés, ce qui dépend des conditions expérimentales.
- **c. Filet d’eau :** il est **dévié vers la règle électrisée**, du fait de la polarisation et de l’orientation des molécules d’eau.

## Page 6 — Application 4 : circuit minimal

| Circuit | État | Courant et trajet à surligner |
| --- | --- | --- |
| 1 | Ouvert : interrupteur S ouvert | Pas de courant permanent ; ne pas surligner une boucle complète. |
| 2 | Fermé : interrupteur S fermé | Courant dans toute la boucle : générateur → interrupteur → lampe → générateur. |

Le sens conventionnel du courant dans le circuit extérieur va de la borne **+** vers la borne **−** du générateur. La circulation du courant permet le transfert d’énergie au récepteur.

![Deux états du circuit minimal](schemas/p06-ouvert-ferme.svg)

## Pages 6–7 — Application 5 : reconnaître les fonctions

Pour les couleurs : **générateur en rouge**, **récepteur en vert**, **commande en bleu**. Les traits de liaison sont les conducteurs.

| Circuit | Générateur | Récepteur | Commande | Réponse |
| --- | --- | --- | --- | --- |
| 1 | Batterie | Plaque de DEL | Interrupteur sur ON | Fermé : courant. |
| 2 | Générateur GS | Lampe | Interrupteur ouvert | Ouvert : pas de courant. |
| 3 | Réseau, représenté par la prise | Lampe de bureau | Interrupteur sur ON | Fermé : courant. |
| 4 | Batterie | Lampe portative | Aucune commande représentée | Fermé tel que raccordé ; pas de commande distincte dans le schéma. |
| 5 | Aucun | Moteur M | Interrupteur ouvert | Pas de courant : absence de générateur, et interrupteur ouvert. |
| 6 | Pile | Aucun | Interrupteur ouvert | Ouvert : pas de courant ; récepteur manquant. |

**Cases « Ce circuit n’est pas un circuit électrique minimal » :** dans le modèle pédagogique du document, qui exige aussi un organe de commande, cocher **4, 5 et 6** et justifier respectivement par « commande absente », « générateur absent » et « récepteur absent ». Un circuit élémentaire peut physiquement fonctionner sans interrupteur : le montage 4 en est un exemple. Les montages 1 à 3 possèdent les fonctions attendues, même quand la commande est ouverte.

**Attention au montage 6 :** fermer son interrupteur relierait directement les bornes de la pile : ce serait un **court-circuit dangereux**, pas un fonctionnement normal.

## Page 10 — Synthèse, activité 1

### 1. Associer les photographies à leur fonction

- Fil électrique → **conducteur**.
- Interrupteur → **commande**.
- Four → **récepteur**.
- Pile → **générateur**.

### 2. Nom et fonction des symboles, de haut en bas

| Ordre | Nom | Fonction |
| --- | --- | --- |
| 1 | Pile / générateur continu | Fournir l’énergie électrique. |
| 2 | Lampe | Transformer l’énergie électrique en lumière et en chaleur. |
| 3 | Interrupteur ouvert | Commander l’ouverture ou la fermeture du circuit. |
| 4 | Résistor / résistance | Récepteur résistif ; limiter le courant et dissiper de la chaleur. |
| 5 | Moteur | Transformer l’énergie électrique en énergie mécanique. |
| 6 | Fil conducteur | Relier les éléments et conduire le courant. |

## Page 10 — Synthèse, activité 2

### 1. Guirlande

| Numéro(s) | Fonction |
| --- | --- |
| 3 | Générateur / alimentation par le réseau. |
| 1 et 5 | Récepteurs : lampes. |
| 2 | Commande. |
| 4 | Conducteurs de liaison. |

### 2. Circuit schématisé

| Numéro(s) | Fonction |
| --- | --- |
| 3 | Générateur G. |
| 1, 4 et 8 | Récepteurs : H1, H2 et R. |
| 5 | Commande : interrupteur S. |
| 2, 6 et 7 | Conducteurs de liaison. |

## Page 11 — Synthèse, activité 3

### 1. Schéma de la batterie et des deux blocs lumineux

**H1 et H2 sont en dérivation.** L’interrupteur S est commun aux deux branches et commande les deux récepteurs.


Il faut bien relier une borne de H1 et une borne de H2 à la sortie de S ; relier leurs deux autres bornes à G(−).

### 2. Montage correspondant au circuit G, S, R, H

Relier les appareils **en série**, dans cet ordre :


Repères : G = générateur ; S = interrupteur ; R = résistance ; H = lampe. Le schéma fourni montre S ouvert.

![Activité 3.1 — H1 et H2 en dérivation, commande commune](schemas/p11-deux-lampes.svg)

![Activité 3.2 — Montage série G, S, R et H](schemas/p11-serie-grh.svg)

## Page 11 — Synthèse, activité 4 : série ou dérivation

| Éléments | Réponse |
| --- | --- |
| R1 et R2 | En série. |
| R2 et R3 | Rien : ni en série, ni en dérivation. |
| R3 et R4 | En dérivation. |
| R4 et R5 | Rien : ni en série, ni en dérivation. |
| R5 et G | En série. |
| R5 et R1 | En série dans la branche principale : même courant, malgré la présence de G entre eux. |

Structure complète : **G — R1 — R2 — (R3 en parallèle avec R4) — R5 — retour à G**.

![Activité 4 — R3 et R4 en parallèle dans une branche série](schemas/p11-groupement-mixte.svg)

## Page 11 — Bilan complété

- L’électricité est une **forme d’énergie** dans la formulation scolaire. Plus précisément, l’énergie électrique est une forme d’énergie ; l’électricité désigne un ensemble de phénomènes liés aux charges électriques.
- Dans un métal, le courant électrique résulte du déplacement des **électrons** dans un matériau **conducteur**. Dans d’autres milieux, les porteurs de charge peuvent aussi être des ions.
- Dans le modèle du cours, un circuit électrique minimal est constitué d’un **générateur**, de **conducteurs**, d’une **commande** et d’un **récepteur**.
- L’énergie électrique est fournie par les **générateurs**, puis utilisée par les **récepteurs**.
- Elle peut être transformée en énergie **mécanique**, **lumineuse** ou **thermique**, notamment.

# 2 — Tension électrique

## Page 13 — Application 1 : lecture des plaques

| Appareil | Tension | Forme |
| --- | --- | --- |
| Lampe à DEL | 12 V | Continue, DC. |
| Console de jeux | 230 V | Alternative, symbole ~. |
| Smartphone | 3,8 V | Continue, symbole continu. |
| Four à micro-ondes | 230 V | Alternative, AC. |

Les caractéristiques du smartphone décrivent ici sa batterie, pas l’entrée secteur d’un éventuel chargeur.

## Page 13 — Application 2 : voltmètres V1 et V2

1. **V1 :** le raccorder **en dérivation entre phase et neutre** du réseau, sur les deux conducteurs d’alimentation.
2. **V2 :** le raccorder **en dérivation aux deux bornes d’alimentation du convecteur** : rouge sur phase, noir sur neutre.
3. Pour chaque appareil : cordon rouge dans **V/Ω**, cordon noir dans **COM**, réglage **V AC**. Ne pas brancher les cordons dans les entrées de courant.
4. Le convecteur doit lui-même être alimenté entre phase et neutre. En régime nominal, les deux voltmètres indiquent environ **230 V efficaces**. L’affichage décoratif « 1324 » des images n’est pas une donnée de calcul.

![V1 sur le réseau ; V2 aux bornes du convecteur](schemas/p13-deux-voltmetres.svg)

## Page 14 — Application 3 : oscilloscope

- Relier le four au réseau : phase sur son conducteur de phase, neutre sur son conducteur de neutre et PE vert/jaune sur sa borne de protection si l’appareil est de classe I.
- **Voie 1 :** mesure différentielle entre phase et neutre à la prise.
- **Voie 4 :** mesure différentielle entre phase et neutre aux bornes d’alimentation du four.
- Les voies sont donc branchées **en parallèle** sur les tensions étudiées, pas en série.
- Employer les entrées isolées ou sondes différentielles prévues pour le secteur et respecter leurs limites de tension. Le conducteur PE n’est pas le retour normal du courant d’alimentation.

![Mesure différentielle des tensions — voies 1 et 4](schemas/p14-oscilloscope.svg)

## Page 17 — Synthèse, activité 1

### 1. Associer un générateur et un récepteur compatibles

Entourer **la prise secteur en rouge** et **la table de cuisson 230/240 V en vert**. Le réseau 230 V alternatif peut alimenter ce récepteur prévu pour cette tension.

### 2. Alimentation de la télécommande

Cocher le **type de pile de 1,5 V** représenté en premier. Il en faut **deux en série** :

**U = 1,5 + 1,5 = 3 V continus.**

Respecter le format des piles et les polarités du logement. Les piles 9 V, 4,5 V et 6 V ne conviennent pas directement.

### 3. Récepteurs alimentés par le réseau 230 V AC

Cocher **fer à repasser, lave-linge, tondeuse/rasoir à cordon et lampe fluocompacte secteur**. Ne pas cocher le tracteur télécommandé ni la lampe de poche à piles.

## Page 17 — Synthèse, activité 2 : fléchage des tensions

Les flèches de tension du document sont les suivantes :

- **UG :** vers le haut, de la borne − vers la borne + de G.
- **UL :** vers le haut, de la borne inférieure de L vers sa borne supérieure.
- **US :** vers la gauche, de la borne droite de S vers sa borne gauche.

Avec ces orientations : **UG = US + UL**. Une flèche de tension ne représente pas le sens du courant.

![Orientations de référence des trois tensions](schemas/p17-fleches-tension.svg)

## Page 18 — Synthèse, activité 3

### 1. Raccordement sur le montage

- **V1 :** en parallèle sur la pile ; rouge sur +, noir sur −.
- **V2 :** en parallèle sur L ; rouge du côté relié à la sortie de S, noir du côté relié au − de la pile.
- **V3 :** en parallèle sur S ; rouge côté + de la pile, noir côté L.
- Réglage des trois multimètres : **V DC**, car la pile fournit une tension continue.
- Circuit fermé, en négligeant les chutes dans les fils et S : **V1 = 6 V ; V2 = 6 V**. En complément, **V3 = 0 V**.

### 2. Placement sur le schéma

Les symboles des trois voltmètres sont placés dans des branches reliées aux deux bornes de G, L et S, respectivement. Le schéma complet ci-dessous représente les trois voltmètres raccordés.

![V1, V2 et V3 raccordés aux bornes de G, L et S](schemas/p18-trois-voltmetres.svg)

## Page 18 — Bilan complété

- Dans un circuit fermé conducteur, la tension peut provoquer une **circulation de courant électrique**.
- Symbole de la tension : **U**.
- Unité : le **volt**, symbole **V**.
- Le courant conventionnel circule dans le circuit extérieur de la borne + vers la borne − ; les électrons se déplacent en sens inverse dans les métaux.
- Une tension continue garde une **polarité constante** ; dans le cas simple étudié, sa valeur est constante.
- Une tension alternative **change de signe au cours du temps** ; dans le cadre du cours, elle se reproduit périodiquement et sa valeur moyenne sur une période est nulle.
- La tension se mesure avec un **voltmètre placé en dérivation**.

# 3 — Courant électrique

## Page 19 — Application 1 : lecture des plaques

| Appareil | Intensité indiquée | Forme du courant |
| --- | --- | --- |
| Lampe à DEL | 0,25 A | Continu. |
| Console de jeux | 450 mA = 0,45 A | Alternatif, côté alimentation secteur indiqué. |
| Smartphone | Non indiquée | Continu, côté batterie. |
| Four à micro-ondes | 4,35 A | Alternatif. |

**Point important :** « 1 450 mAh » est une **capacité de batterie**, pas une intensité de 1 450 mA. Il est impossible de déduire le courant de fonctionnement du smartphone à partir de cette seule inscription. Les Wh sont une énergie et les W/kg ne sont pas une intensité électrique.

## Page 19 — Application 2 : pince ampèremétrique

1. Relier phase et neutre du départ protégé aux bornes correspondantes du four. Maintenir la liaison PE si elle est nécessaire.
2. Passer **la phase seule** dans la pince ; le neutre passe à l’extérieur. Le neutre seul conviendrait aussi pour mesurer la valeur du courant absorbé dans ce circuit monophasé.
3. Réglage : **A AC**.
4. Valeur affichée : **I = 12,9 A**.

![Pince AC sur un seul conducteur du four](schemas/p19-pince-four.svg)

## Page 20 — Application 3 : sonde de courant et oscilloscope

Alimenter le four entre phase et neutre. Placer la sonde autour de **la phase seule**, avec sa flèche orientée du réseau vers le four. Relier la sortie de la sonde à la **voie 1** de l’oscilloscope. Choisir la sensibilité de la sonde et renseigner son coefficient de conversion dans l’oscilloscope. La sonde ne se branche pas en parallèle aux bornes du four.

![Sonde de courant sur la phase et sortie vers CH1](schemas/p20-sonde-courant.svg)

## Page 23 — Synthèse, activité 1

### 1. Récepteurs

- **En vert — courant continu :** lampe de poche (4,5 V DC), jouet (3 × 1,5 V), télécommande (2 × 1,5 V).
- **En rouge — courant alternatif :** table de cuisson (~ 230 V), fer à repasser (AC 230 V).
- Pour justifier, surligner **DC, les indications de piles, ~ ou AC**, selon le cas. La fréquence « 3,2 GHz » du jouet n’est pas la fréquence du courant d’alimentation.

### 2. Générateurs

- **En vert — continu :** alimentation de laboratoire 0 à +30 V, pile 6 V, accumulateur 1,5 V.
- **En rouge — alternatif :** prise secteur 230 V–50 Hz, groupe électrogène 230 V ~.
- Justification : polarité fixe et piles/accumulateurs pour le continu ; symbole ~ ou fréquence secteur pour l’alternatif.

## Page 23 — Synthèse, activité 2 : fléchage des courants

- **IG :** dans G, vers le haut, de la borne − vers la borne + ; à la sortie +, le courant part vers S.
- **IR :** dans la branche R, du haut vers le bas.
- **IL :** dans la branche L, du haut vers le bas.
- Le courant revient à la borne − par le fil inférieur. Quand S est fermé : **IG = IR + IL**.
- Sur le dessin, S est **ouvert** : les flèches indiquent les sens de référence, mais les courants réels sont alors **nuls**.

![IG, IR et IL — sens conventionnels de référence](schemas/p23-fleches-courant.svg)

## Page 24 — Synthèse, activité 3

### 1. Montage réel : R et L en dérivation

Relier la phase à l’entrée de S, puis la sortie de S aux deux branches R et L. Relier les retours de R et L au neutre. Les conducteurs de protection, si nécessaires, restent raccordés aux masses et ne passent pas dans les pinces.

- **A1 :** autour de la phase principale, avant la séparation des branches.
- **A2 :** autour d’un seul conducteur de la branche R.
- **A3 :** autour d’un seul conducteur de la branche L.
- Réglage : **AC**, puisque l’alimentation provient du réseau alternatif 230 V.

### 2. Placement sur le schéma

- **A1 :** sur le conducteur principal relié à G, avant la dérivation.
- **A2 :** sur le conducteur propre à R, pas sur un tronçon commun aux deux récepteurs.
- **A3 :** sur le conducteur propre à L.
- **A4 :** sur le conducteur qui traverse S, dans la partie commune.

S fermé : **IA1 = IA4**. Les courants instantanés vérifient **iA1 = iA2 + iA3** ; pour les deux charges résistives de l’exercice, les valeurs efficaces s’additionnent également.

![A1 et A4 sur le tronc commun ; A2 sur R ; A3 sur L](schemas/p24-quatre-pinces.svg)

## Page 24 — Bilan complété

- Dans un circuit fermé, le générateur provoque un **courant électrique**.
- Symbole de l’intensité : **I**.
- Unité : l’**ampère**, symbole **A**.
- Le courant conventionnel circule à l’extérieur du générateur de + vers −.
- Un courant continu garde le **même sens** ; le cas étudié est de valeur constante.
- Un courant alternatif **change périodiquement de sens**.
- L’intensité peut être mesurée avec une **pince ampèremétrique**, autour d’un conducteur, ou un **ampèremètre inséré en série** avec les précautions de calibre nécessaires.

# 4 — Résistance électrique

## Page 25 — Application 1 : loi d’Ohm

### 1. Résistance du four

Données : U = 230 V ; I = 6,5 A.

**R = U / I = 230 / 6,5 = 35,38 Ω ≈ 35,4 Ω.**

### 2. Courant du convecteur

Données : R = 25 Ω ; U = 230 V.

**I = U / R = 230 / 25 = 9,2 A.**

## Page 25 — Application 2 : mesure à l’ohmmètre

- **Ne pas relier le four au secteur pour cette mesure.** Débrancher et isoler la résistance à mesurer du reste du circuit ; vérifier l’absence de tension selon la procédure adaptée.
- Régler le multimètre sur **Ω**.
- Cordon rouge sur **V/Ω**, cordon noir sur **COM**.
- Relier les deux pointes aux **deux bornes de l’élément chauffant**. Pas de polarité à respecter pour une résistance.
- Si l’on mesure par les bornes générales du four, un thermostat ou un interrupteur ouvert peut empêcher d’atteindre l’élément : la mesure directe de la résistance isolée est préférable.

![Élément de chauffe isolé — mesure à l’ohmmètre](schemas/p25-ohmmetre.svg)

## Page 26 — Application 3 : méthode voltampèremétrique

- Alimenter le mini-four entre phase et neutre, avec sa protection et son PE si nécessaire.
- Raccorder le voltmètre **en parallèle sur l’élément étudié**, réglage **V AC**, cordons V/Ω et COM.
- Placer la pince en **A AC autour d’un seul conducteur** alimentant cet élément.
- Relever U et I pendant une même phase de fonctionnement ; calculer **R = U / I**.

Pour un élément chauffant seul, le rapport donne sa résistance en fonctionnement. Si le courant mesuré comprend aussi moteur, ventilateur ou électronique, il ne permet pas d’isoler exactement la résistance de chauffe. L’énoncé ne fournit pas de paire de mesures U et I exploitable pour un résultat numérique supplémentaire.

![Méthode voltampèremétrique — four alimenté, mesure U et I](schemas/p26-voltampere.svg)

## Page 29 — Synthèse, activité 1 : plancher chauffant

Données : U = 400 V ; I = 12 A.

1. **R = U / I = 400 / 12 = 33,33 Ω ≈ 33,3 Ω.**
2. Pour une mesure de **32 Ω**, cocher **en bon état** dans le cadre de l’exercice. Cette valeur est proche de 33,3 Ω (écart d’environ 4 %), très différente d’un court-circuit proche de 0 Ω ou d’une coupure donnant une résistance infinie.

## Page 29 — Synthèse, activité 2 : résistance du lave-linge

Données : U = 240 V ; R = 14,5 Ω.

1. **I = U / R = 240 / 14,5 = 16,55 A ≈ 16,6 A.**
2. Si la pince indique **16 A**, cocher **en bon état** dans le modèle de l’exercice : la mesure est proche de la valeur attendue (écart d’environ 3,3 %). Une mesure de courant proche du nominal ne remplace toutefois pas un contrôle d’isolement.

## Page 29 — Synthèse, activité 3 : lampe halogène

Données : R = 2,4 Ω ; I nominal = 5 A.

1. **U = R × I = 2,4 × 5 = 12 V.**
2. Avec I = 4,5 A et en supposant R constante : **U = 2,4 × 4,5 = 10,8 V**. Cocher **trop faible**, car 10,8 V < 12 V.

Cette déduction est celle du modèle scolaire. En réalité, la résistance d’un filament varie avec sa température ; mesurer directement la tension est préférable pour confirmer une sous-tension.

## Page 29 — Synthèse, activité 4 : mesure d’une lampe

1. Représenter un **ohmmètre branché aux deux bornes de la lampe déconnectée**, hors tension. Aucun générateur ne reste raccordé à la lampe pour cette mesure.
2. Lampe marquée 24 V–0,6 A : **R nominale = U / I = 24 / 0,6 = 40 Ω**. Si l’appareil indique 40 Ω, la réponse attendue dans le modèle à résistance constante est **lampe en bon état**.

**Limite importante :** pour une vraie lampe à filament, 40 Ω est la résistance au régime nominal, à chaud ; sa résistance à froid est normalement plus faible. Cette comparaison seule ne prouve donc pas que la lampe réelle est conforme, même si elle permet de distinguer une coupure franche.

![Lampe déconnectée et ohmmètre à ses bornes](schemas/p29-lampe-ohm.svg)

## Page 30 — Synthèse, activité 5 : aérotherme

### 1. Raccordement

Voltmètre en **V AC aux bornes de l’élément de chauffe**, pince en **A AC autour d’un seul conducteur de cet élément**, appareil en fonctionnement. Ne pas utiliser la fonction ohmmètre sous tension.

### 2. Calcul

Lectures : **U = 235 V ; I = 24,5 A**.

**R = U / I = 235 / 24,5 = 9,592 Ω ≈ 9,59 Ω.**

Le calcul suppose que l’intensité affichée est celle de l’élément chauffant résistif ; un courant total incluant le ventilateur ne donnerait qu’une approximation de cette résistance.

![Mesure en fonctionnement : R = 235 / 24,5 ≈ 9,59 Ω](schemas/p30-aerotherme.svg)

## Page 30 — Bilan complété

- Le passage du courant dans une résistance produit de la **chaleur par effet Joule**.
- Symbole : **R**.
- Unité : l’**ohm**, symbole **Ω**.
- Un bon conducteur a une résistance **faible** ; un matériau résistant a une résistance **plus élevée**, à géométrie comparable.
- Loi d’Ohm : **U = R × I**.
- Autres formes : **I = U / R** ; **R = U / I**.
- La résistance se mesure avec un **ohmmètre placé aux bornes du composant**, hors tension et composant isolé.
- Sous tension, on peut la déterminer par la **méthode voltampèremétrique**, pour un élément résistif : mesurer U et I puis faire U / I.

# 5 — Puissance d’un récepteur résistif

## Page 31 — Application 1 : plaque signalétique absente

L’énoncé demande les caractéristiques du convecteur « en page précédente ». **La plaque signalétique nécessaire n’apparaît pas dans les pages fournies.** La page précédente du fichier montre un aérotherme en mesure, pas cette plaque de convecteur.

1. **U, I, P : non déterminables pour le convecteur demandé à partir de la plaque absente.**
2. À partir de données complètes, on calculerait **R = U / I**.
3. On calculerait **P = U × I** pour ce récepteur résistif.
4. La comparaison avec la plaque est **impossible sans cette plaque**. Ne pas cocher arbitrairement Oui ou Non.

Il ne faut pas reprendre les valeurs de l’aérotherme de la page 30 comme si elles étaient celles du convecteur : ce sont deux exercices distincts.

## Page 31 — Application 2 : convecteur de 20 Ω

### 1. Raccordement

Relier phase et neutre du départ protégé au convecteur. La **phase seule traverse la pince**, réglée en **A AC**. Le neutre revient directement au convecteur, hors de la pince.

### 2. Puissance à partir des données de l’image

Données inscrites : **R = 20 Ω ; I mesuré = 8,5 A**.

**P = R × I² = 20 × 8,5² = 1 445 W ≈ 1,45 kW.**

**Incohérence à signaler :** ces valeurs impliquent **U = R × I = 170 V**, et non 230 V. Si l’on impose une alimentation de 230 V et R = 20 Ω, on obtient **I = 11,5 A** et **P = U² / R = 2 645 W**. Le résultat fondé sur R et l’affichage de la pince est **1 445 W** ; on ne peut pas considérer simultanément 230 V, 20 Ω et 8,5 A comme exacts pour la même résistance.

![Données de l’image : 8,5 A ; R = 20 Ω ; P = 1 445 W](schemas/p31-pince-convecteur.svg)

## Page 32 — Application 3 : pince wattmétrique

- Alimenter le convecteur entre phase et neutre.
- Fermer la pince autour de **la phase seule**, flèche du réseau vers le récepteur.
- Cordon de tension rouge sur la **phase** du récepteur ; cordon noir sur le **neutre**.
- Sélectionner la mesure de **puissance active en W**, en alternatif.

La pince mesure à la fois tension et courant pour déterminer la puissance. Ne pas la confondre avec une pince qui ne mesure que les ampères.

![Pince wattmétrique : mâchoire + deux cordons de tension](schemas/p32-wattmetre.svg)

## Page 35 — Synthèse, activité 1 : projecteur halogène

Données : P = 500 W ; I = 2,5 A.

1. Flécher le courant de référence de la **phase vers la lampe**, puis de la lampe vers le **neutre**, comme sur le dessin. En alternatif, le courant réel change périodiquement de sens.
2. **P = R × I²**, donc **R = P / I² = 500 / 2,5² = 80 Ω**. C’est la résistance **à chaud**.

Ces données correspondent à U = P / I = 200 V pour un récepteur purement résistif ; l’énoncé n’indique pas ici une valeur de 230 V à imposer.

![Courant de référence de la phase vers la lampe, puis vers le neutre](schemas/p35-projecteur.svg)

## Page 35 — Synthèse, activité 2 : chauffage radiant

1. Mesureur : **pince multifonction wattmétrique** ; un wattmètre adapté conviendrait également.
2. Pince autour d’un seul conducteur de phase ; cordons de tension entre phase et neutre ; réglage puissance active AC.
3. Avec R = 42,5 Ω et I = 5,4 A : **P = R × I² = 42,5 × 5,4² = 1 239,3 W ≈ 1,24 kW**.
4. Autres calculs à partir des données arrondies : U × I = 230 × 5,4 = **1 242 W** ; U² / R = 230² / 42,5 = **1 244,7 W**. Les petits écarts proviennent des arrondis de la plaque.
5. Si le mesureur indique **1 250 W**, cocher **en fonctionnement**, au sens fonctionnement normal : la valeur est proche de la puissance calculée, avec moins de 1 % d’écart.

![Radiant : puissance active mesurée avec un seul appareil](schemas/p35-radiant.svg)

## Page 36 — Synthèse, activité 3 : chauffe-eau instantané

Données : **U = 230 V ; P = 1,8 kW = 1 800 W ; R = 29,4 Ω** (valeur corrigée dans l’erratum de l’énoncé).

**I = P / U = 1 800 / 230 = 7,826 A ≈ 7,83 A.**

Vérification : U / R = 230 / 29,4 = **7,823 A**, cohérent aux arrondis près. La pince doit entourer la phase seule, pas simultanément la phase et le neutre malgré leur proximité sur le dessin.

![Chauffe-eau instantané : pince sur la phase seule](schemas/p36-chauffeeau.svg)

## Page 36 — Synthèse, activité 4 : chauffe-eau de 300 L

Données : P = 3,3 kW = 3 300 W ; R = 15,9 Ω.

1. **I = √(P / R) = √(3 300 / 15,9) = 14,41 A ≈ 14,4 A.**
2. Parmi les calibres proposés, le plus petit supérieur au courant nominal est **16 A**, puisque 14,4 A < 16 A.
3. L’énoncé cite un disjoncteur de **20 A** pour le circuit du chauffe-eau : 20 A reste supérieur au courant de fonctionnement et convient au cadre annoncé, sous réserve d’un circuit et de conducteurs adaptés. Il faut distinguer le **minimum arithmétique de la question 2 (16 A)** et le **dimensionnement d’installation indiqué à la question 3 (20 A)**. Le volume de 300 L, à lui seul, ne suffit pas à dimensionner une protection ; la puissance, les conducteurs et les prescriptions applicables comptent aussi. Cette réponse explique l’énoncé et ne remplace pas une vérification normative d’installation.

## Page 36 — Bilan complété

- La puissance se note **P** et se mesure en **watts**, symbole **W**.
- Mesure directe : **pince wattmétrique**.
- Détermination indirecte : **pince ampèremétrique et valeur de R**, avec P = R × I² ; ou mesure de U et I pour un récepteur résistif.
- Lois : **P = R × I² = U × I = U² / R**.
- Autres formes utiles : **I = √(P / R)** et **R = P / I²**.
- Ces lois s’utilisent en **continu : Oui**, et en **alternatif : Oui**, pour un récepteur purement résistif, avec les valeurs efficaces en alternatif. Pour un récepteur non purement résistif, la puissance active n’est généralement pas simplement U × I.

# 6 — Énergie électrique

## Page 37 — Application 1 : éolienne

Énergie journalière : 4 500 kWh.

1. **4 500 kWh = 4 500 × 1 000 = 4 500 000 Wh.**
2. Comme 1 Wh = 3 600 J : **E = 4 500 000 × 3 600 = 16 200 000 000 J = 16,2 GJ**.

## Page 37 — Application 2

### 1. Four à pizza pendant 30 minutes

Données : U = 230 V ; I = 6,5 A ; t = 30 min = 0,5 h = 1 800 s.

- **P = U × I = 230 × 6,5 = 1 495 W.**
- **E = P × t = 1 495 × 0,5 = 747,5 Wh = 0,7475 kWh.**
- En joules : **E = 1 495 × 1 800 = 2 691 000 J**.

On suppose la chauffe active pendant toute cette durée, sans coupure thermostatique.

### 2. Convecteur pendant 5 heures

Données : R = 23 Ω ; U = 230 V ; t = 5 h.

- **P = U² / R = 230² / 23 = 2 300 W = 2,3 kW.**
- **E = P × t = 2,3 × 5 = 11,5 kWh = 11 500 Wh = 41 400 000 J.**

## Page 38 — Application 3 : pince wattmétrique et chronomètre

Alimenter le four entre phase et neutre. Placer la pince autour de la phase seule et les cordons de tension entre phase et neutre ; régler la mesure en W. Mesurer la durée avec le chronomètre.

**Si la puissance est constante : E = P × t.** Avec P en kW et t en h, E est en kWh. Si le thermostat coupe la chauffe, il faut tenir compte des temps réels de chauffe, ou utiliser un appareil qui intègre la puissance dans le temps. Aucune durée de fonctionnement exploitable n’est donnée pour un calcul numérique dans cette question.

![Four : mesure de P ; relever séparément la durée au chronomètre](schemas/p38-puissance-temps.svg)

## Page 38 — Application 4 : compteur d’énergie

- Relier **phase et neutre du réseau aux bornes d’entrée E** correspondantes du compteur.
- Relier **les bornes de sortie S** correspondantes à la phase et au neutre du mini-four.
- Maintenir la liaison PE directement entre la terre et la masse du four si nécessaire ; elle n’est pas utilisée comme retour d’alimentation.
- Suivre le repérage phase/neutre du compteur réel : la seule illustration E/S ne justifie pas d’inventer des numéros de bornes.
- Relever l’index initial et l’index final : **E consommée = index final − index initial**.

![Compteur d’énergie entre réseau et mini-four](schemas/p38-compteur.svg)

## Page 38 — Application 5 : rendement du moteur

Énergie absorbée Ea = 15 kWh ; énergie utile Eu = 12 kWh.

1. **η = Eu / Ea = 12 / 15 = 0,8.**
2. **η = 80 %.**
3. Pertes : **Ep = Ea − Eu = 15 − 12 = 3 kWh**, soit **10,8 MJ**. Dans le modèle de l’énoncé, elles sont dissipées en chaleur.

## Page 41 — Synthèse, activité 1

### 1. Récepteurs et énergie utile

- Radiateur → **énergie thermique**.
- Moteur → **énergie mécanique**.
- Lampe → **énergie rayonnante**, notamment lumineuse.

### 2. Conversions de 176 kWh

Les unités cibles ne sont pas visibles dans les blancs de la copie. Les deux conversions usuelles attendues sont :

- **176 kWh = 176 × 1 000 = 176 000 Wh.**
- **176 kWh = 176 × 3 600 000 = 633 600 000 J = 633,6 MJ.**

## Page 41 — Synthèse, activité 2

### 1. Lave-linge : 528 impulsions à 1,8 Wh/impulsion

**E = n × k = 528 × 1,8 = 950,4 Wh = 0,9504 kWh.**

- a. Entourer **0,95 kWh/cycle** sur l’étiquette.
- b. Cocher **Oui**.
- c. 0,9504 kWh s’arrondit à **0,95 kWh**, valeur annoncée par cycle.

### 2. Radiateur : 140 kWh en 80 h

**P = E / t = 140 / 80 = 1,75 kW = 1 750 W.**

### 3. Lampe de 45 W ayant absorbé 11,3 Wh

**t = E / P = 11,3 / 45 = 0,2511 h.**

En minutes : **t = 0,2511 × 60 = 15,07 min**, soit environ **15 min 4 s**.

### 4. Éclairage de classe

Données : P = 200 W = 0,2 kW ; 8 h/jour ; 103 jours/an.

**t annuel = 8 × 103 = 824 h.**

**E annuelle = 0,2 × 824 = 164,8 kWh/an.**

## Page 42 — Synthèse, activité 3 : rendements

### 1. Générateur

Ea = 1 180 kWh ; Eu = 980 kWh.

- a. **η = Eu / Ea = 980 / 1 180 = 0,8305 ≈ 83,05 %.**
- b. **Ep = Ea − Eu = 1 180 − 980 = 200 kWh.**

### 2. Moteur : rendement 82 %, puissance utile 4 kW

**Pa = Pu / η = 4 / 0,82 = 4,878 kW ≈ 4,88 kW.**

### 3. Four à micro-ondes

Ea = 5,47 kWh ; η = 70 % = 0,70.

**Eu = η × Ea = 0,70 × 5,47 = 3,829 kWh ≈ 3,83 kWh.**

## Page 42 — Synthèse, activité 4 : énergie d’un chauffage

### 1. Radiateur : R = 8,9 Ω ; I = 15 A ; t = 3 h

**P = R × I² = 8,9 × 15² = 2 002,5 W = 2,0025 kW.**

**E = P × t = 2,0025 × 3 = 6,0075 kWh ≈ 6,01 kWh.**

### 2. Chauffe-eau devant fournir 6 kWh

Données : R = 5,6 Ω ; I = 12 A.

**P = R × I² = 5,6 × 12² = 806,4 W = 0,8064 kW.**

En supposant toute l’énergie électrique transformée en chaleur utile : **t = E / P = 6 / 0,8064 = 7,4405 h ≈ 7 h 26 min 26 s.**

Avec des pertes thermiques, le temps nécessaire pour fournir réellement 6 kWh utiles serait plus long ; aucun rendement n’est fourni dans l’énoncé.

## Page 42 — Synthèse, activité 5 : aérotherme

Données : R = 4,2 Ω ; énergie fournie E = 8,6 kWh ; t = 2 h.

En assimilant énergie fournie et énergie dissipée par la résistance :

- **P = E / t = 8,6 / 2 = 4,3 kW = 4 300 W.**
- **I = √(P / R) = √(4 300 / 4,2) = 31,997 A ≈ 32,0 A.**

## Page 42 — Synthèse, activité 6 : conversions

- **145 Wh = 145 × 3,6 = 522 kJ.**
- **45 000 J = 45 000 / 3 600 = 12,5 Wh.**

## Page 42 — Bilan complété

- Symbole de l’énergie : **E** ; on peut aussi rencontrer W dans certains cours, à ne pas confondre avec l’unité watt.
- Unité SI : le **joule**, symbole **J**.
- Autre unité usuelle : le **wattheure**, symbole **Wh**, et son multiple le kWh.
- Loi : **E = P × t** ; autres formes : **P = E / t**, **t = E / P**.
- Pour une résistance : **E = R × I² × t = (U² / R) × t = U × I × t**.
- Formes inversées utiles : **I = √[E / (R × t)]**, **R = E / (I² × t)**, **t = E / (R × I²)**, avec des unités cohérentes.
- **1 kWh = 1 000 Wh ; 1 MWh = 1 000 kWh ; 1 MWh = 1 000 000 Wh.**
- **1 Wh = 3 600 J ; 1 kWh = 3,6 MJ.**
- Mesure : **compteur d’énergie**, ou **pince wattmétrique et chronomètre** si la puissance est constante ou correctement suivie dans le temps.

# 7 — Mise en série de résistances

## Page 43 — Application 1

### a. Premier circuit

Cocher **Oui : les résistors sont en série**.

Convertir R2 = 1,5 kΩ = 1 500 Ω.

**Req = R1 + R2 + R3 = 250 + 1 500 + 500 = 2 250 Ω = 2,25 kΩ.**

### b. Second circuit

Cocher **Non** : les résistors sont en dérivation, pas en série. Le calcul n’est pas demandé par la condition « si oui ». Pour vérification avec la loi de la leçon suivante : **Req = 1 / (1/250 + 1/1 500 + 1/500) = 150 Ω**.

![Application 1a — Groupement série : Req = 2 250 Ω](schemas/p43-serie-a.svg)

![Application 1b — Groupement parallèle, donc pas en série](schemas/p43-parallele-b.svg)

## Page 43 — Application 2 : quatre résistors identiques

**Req = n × R = 4 × 300 = 1 200 Ω = 1,2 kΩ.**

![Quatre résistances de 300 Ω en série : Req = 1 200 Ω](schemas/p43-quatre-serie.svg)

## Page 43 — Application 3 : test de la guirlande

1. **Guirlande débranchée du secteur**, ohmmètre aux deux extrémités du groupement série, cordons sur Ω et COM.
2. Valeur affichée : **Req = 20 Ω**.
3. Cocher **Non** : dans le modèle de l’exercice, aucune ampoule n’est coupée, car le circuit présente une résistance finie de quelques dizaines d’ohms.
4. Avec une ampoule grillée en circuit ouvert, l’ohmmètre afficherait une valeur **hors calibre / OL / ∞**, selon l’appareil. Le résultat suppose une guirlande série sans dispositif de shunt contournant une lampe coupée.

![Guirlande débranchée : mesure de continuité à l’ohmmètre](schemas/p43-test-guirlande.svg)

## Page 44 — Application 4 : méthode voltampèremétrique

1. Brancher la guirlande au réseau ; voltmètre en **V AC à ses bornes**, pince en **A AC autour de la phase seule**.
2. Lectures : U = 230 V ; I = 0,5 A.

**Req = U / I = 230 / 0,5 = 460 Ω.**

Cette valeur en fonctionnement n’a pas à être égale à la mesure à froid de l’application précédente : le montage illustré est différent et les filaments chauffés ont une résistance différente.

![Guirlande en fonctionnement : Req = 230 / 0,5 = 460 Ω](schemas/p44-guirlande.svg)

## Page 44 — Application 5 : loi des mailles

Données : UG = 50 V ; UR1 = 15 V ; UR3 = 20 V ; I = 0,1 A.

1. **UG − UR1 − UR2 − UR3 = 0**, soit **UG = UR1 + UR2 + UR3**.
2. **UR2 = UG − UR1 − UR3 = 50 − 15 − 20 = 15 V.**
3. **R2 = UR2 / I = 15 / 0,1 = 150 Ω.**

![Loi des mailles : 50 = 15 + 15 + 20 V](schemas/p44-maille50.svg)

## Page 47 — Synthèse, activité 1

### 1. Deux résistances : 458 Ω et 962 Ω, sous 50 V

- a. Tracer une seule boucle **G — R1 — R2 — retour G** ; noter UG = 50 V, R1 = 458 Ω, R2 = 962 Ω.
- b. **Req = 458 + 962 = 1 420 Ω = 1,42 kΩ.**
- c. **I = UG / Req = 50 / 1 420 = 0,03521 A ≈ 35,2 mA.**

### 2. Trois résistances de 22 Ω

- a. Tracer **G — R1 — R2 — R3 — retour G** ; inscrire 22 Ω sur chaque résistor.
- b. **Req = 3 × 22 = 66 Ω.** Aucune tension n’est donnée : ne pas inventer de courant.

![Deux résistances en série sous 50 V : I ≈ 35,2 mA](schemas/p47-serie458962.svg)

![Trois résistances en série : Req = 66 Ω](schemas/p47-serie22.svg)

## Page 47 — Synthèse, activité 2

Données : Req = 125 kΩ ; R1 = 56 000 Ω = 56 kΩ ; groupement série.

1. Schéma : **R1 — R2**, équivalent à Req = 125 kΩ.
2. **R2 = Req − R1 = 125 − 56 = 69 kΩ = 69 000 Ω.**

![Req = R1 + R2 : R2 = 125 − 56 = 69 kΩ](schemas/p47-serie-inconnue.svg)

## Page 47 — Synthèse, activité 3 : vérifier une maille

1. Tracer une seule boucle : générateur continu de **600 V**, puis **R1, R2, R3 en série**.
2. Placer **UR1 = 140 V**, **UR2 = 80 V**, **UR3 = 380 V**, flèches opposées au sens du courant dans les résistances, et UG vers le + du générateur.
3. **UG = UR1 + UR2 + UR3 = 140 + 80 + 380 = 600 V**. Cocher **Oui**, la loi des mailles est vérifiée. Sous forme algébrique : **600 − 140 − 80 − 380 = 0 V**.

![Somme des chutes de tension égale à 600 V](schemas/p47-maille600.svg)

## Page 48 — Synthèse, activité 4

Données : R1 = 2 kΩ = 2 000 Ω ; R2 = 590 Ω ; I = 0,87 A.

1. **UR1 = R1 × I = 2 000 × 0,87 = 1 740 V.**
2. **UR2 = R2 × I = 590 × 0,87 = 513,3 V.**
3. **UG = UR1 + UR2 = 1 740 + 513,3 = 2 253,3 V.**

Ces valeurs élevées sont bien les résultats des données imprimées ; il ne faut pas transformer 0,87 A en 0,87 mA pour obtenir une tension plus familière.

![UR1 = 1 740 V ; UR2 = 513,3 V ; UG = 2 253,3 V](schemas/p48-serie2590.svg)

## Page 48 — Synthèse, activité 5 : DEL sous 4,5 V

Données : UG = 4,5 V ; UDEL = 1,4 V ; I = 20 mA = 0,020 A.

1. Schéma : **G(+) — R1 — DEL passante — G(−)**. Flèche UG vers le + de G ; flèche UR1 opposée au courant dans R1, donc vers la gauche sur le dessin.
2. **UR1 = UG − UDEL = 4,5 − 1,4 = 3,1 V.**
3. **R1 = UR1 / I = 3,1 / 0,020 = 155 Ω.**

C’est la valeur théorique. Pour un choix réel dans une série courante E12/E24, **180 Ω** limiterait le courant à environ 17,2 mA et resterait sous 20 mA ; **150 Ω** donnerait environ 20,7 mA avec ces tensions idéalisées. La résistance théorique dissipe P = 3,1 × 0,020 = **0,062 W** ; une résistance de 0,25 W offre une marge dans ces conditions.

![DEL passante et résistance de limitation : R1 = 155 Ω](schemas/p48-del.svg)

## Page 48 — Bilan

- **Req = R1 + R2 + … + Rn.**
- Pour n résistances identiques : **Req = n × R**.
- Même courant dans toutes les résistances en série.
- Loi d’Ohm du groupement : **UT = Req × I**.
- Loi des mailles : **somme algébrique des tensions = 0**.

# 8 — Mise en parallèle de résistances

## Page 49 — Application 1

### a. Premier circuit

Cocher **Non** : les résistors sont en série. Le calcul conditionnel n’est donc pas demandé. Pour vérification : **Req = 250 + 1 500 + 500 = 2 250 Ω**.

### b. Second circuit

Cocher **Oui** : mêmes deux nœuds de raccordement, donc résistors en dérivation.

**1 / Req = 1/250 + 1/1 500 + 1/500 = 10/1 500 = 1/150.**

**Req = 150 Ω.** Le résultat est inférieur à la plus petite résistance, 250 Ω, comme attendu.

![Application 1a — Groupement série : Req = 2 250 Ω](schemas/p43-serie-a.svg)

![Application 1b — Trois branches en dérivation : Req = 150 Ω](schemas/p49-parallele.svg)

## Page 49 — Application 2 : quatre résistances identiques

**Req = R / n = 300 / 4 = 75 Ω.**

![Quatre résistances identiques : Req = 300 / 4 = 75 Ω](schemas/p49-quatre-parallele.svg)

## Page 49 — Application 3 : deux résistances en parallèle

R1 = 250 Ω ; R2 = 1,5 kΩ = 1 500 Ω.

**Req = (R1 × R2) / (R1 + R2) = (250 × 1 500) / (250 + 1 500) = 214,286 Ω ≈ 214,3 Ω.**

![Deux résistances en parallèle : Req ≈ 214,3 Ω](schemas/p49-deux-parallele.svg)

## Page 50 — Application 4 : mesure à l’ohmmètre

1. **Hors tension et alimentation isolée du groupement**, réunir une borne de chacun des trois convecteurs au nœud A, puis leurs trois autres bornes au nœud B. Brancher l’ohmmètre entre A et B. Ne pas raccorder ce montage au secteur pendant la mesure. Les thermostats et commandes doivent permettre d’atteindre les éléments chauffants ; idéalement mesurer les éléments isolés.
2. Valeur affichée : **Req = 20 Ω**.

Il s’agit d’un exercice distinct de l’application 5 : les deux valeurs ne doivent pas être artificiellement rendues égales.

![Trois convecteurs parallèles, déconnectés de l’alimentation](schemas/p50-ohm-trois.svg)

## Pages 50–51 — Application 5 : méthode voltampèremétrique

1. Alimenter les trois convecteurs **en dérivation** : chaque appareil entre phase et neutre. Mettre le voltmètre entre les deux nœuds communs et la pince autour de **la phase principale avant la séparation des branches**, afin de mesurer le courant total.
2. Lectures : **U = 230 V ; IT = 19,5 A**.

**Req = U / IT = 230 / 19,5 = 11,7949 Ω ≈ 11,8 Ω.**

3. Les trois résistances étant identiques : **Req = R / 3**, donc **R = 3 × Req = 3 × 11,7949 = 35,3846 Ω ≈ 35,4 Ω par convecteur**.

Vérification : chaque convecteur absorbe **19,5 / 3 = 6,5 A** ; 230 / 6,5 = 35,38 Ω.

![La pince mesure le courant total avant la séparation des branches](schemas/p50-va-trois.svg)

## Page 51 — Application 6 : loi des nœuds

Données : UG = 100 V ; IT = 2 A ; IR1 = 0,8 A.

1. **IT** va du générateur, sur le fil supérieur, à travers R vers le **nœud 1**. Il se partage en **IR1** et **IR2**, tous deux dirigés du nœud supérieur vers le nœud inférieur dans leurs résistances respectives. Les courants se rejoignent au **nœud 2** et reviennent au générateur.
2. Entourer le point de séparation des courants (**nœud 1**) et le point de réunion (**nœud 2**).
3. **IT = IR1 + IR2.**
4. **IR2 = IT − IR1 = 2 − 0,8 = 1,2 A.**

La résistance R à gauche est en série avec le parallèle R1/R2 ; on ne peut donc pas supposer que R1 et R2 ont chacun 100 V à leurs bornes.

![Deux nœuds : le courant total se partage puis se réunit](schemas/p51-noeuds.svg)

## Page 51 — Application 7 : groupement mixte, schéma absent

L’énoncé donne **R1 = 150 Ω ; R2 = 250 Ω ; R3 = 200 Ω ; R4 = 1 000 Ω**, mais demande le « groupement précédent » **sans fournir son schéma dans le PDF**. Le circuit de l’application 6 n’a pas ces quatre résistances repérées R1 à R4. Les blancs Req1, Req2 et Req3 ne décrivent pas les connexions.

**Il n’existe donc pas de réponse numérique unique justifiable pour cette application.** Il faut le schéma du groupement pour identifier quels éléments additionner et quels éléments mettre en parallèle.

Pour montrer pourquoi les valeurs seules ne suffisent pas : les quatre résistances en série donneraient **1 600 Ω**, tandis que les quatre en parallèle donneraient **60 Ω**. Ce sont seulement deux exemples de connexions différentes, **pas le corrigé supposé du schéma manquant**.

## Page 54 — Synthèse, activité 1

Données : R1 = 458 Ω ; R2 = 962 Ω ; UG = 50 V.

1. Relier R1 et R2 **aux mêmes deux bornes du générateur**, dans deux branches distinctes. Chaque résistance a **50 V** à ses bornes.
2. **Req = (458 × 962) / (458 + 962) = 440 596 / 1 420 = 310,279 Ω ≈ 310,3 Ω.**
3. **IG = UG / Req = 50 / 310,279 = 0,161145 A ≈ 161,1 mA.**

Vérification par les branches : **I1 = 50/458 ≈ 109,2 mA ; I2 = 50/962 ≈ 52,0 mA** ; leur somme est environ 161,1 mA avant arrondis.

![Deux branches de 50 V : IG ≈ 161,1 mA](schemas/p54-parallele458962.svg)

## Page 54 — Synthèse, activité 2

1. Tracer trois branches en parallèle, chacune avec **R = 22 Ω**, aux bornes du générateur.
2. **Req = R / 3 = 22 / 3 = 7,333 Ω ≈ 7,33 Ω.**

![Trois résistances de 22 Ω : Req ≈ 7,33 Ω](schemas/p54-parallele22.svg)

## Page 54 — Synthèse, activité 3

Données : Req = 12,5 kΩ ; R1 = 56 000 Ω = 56 kΩ.

1. Tracer R1 et R2 en dérivation, équivalentes à une seule Req = 12,5 kΩ.
2. **1/R2 = 1/Req − 1/R1**, donc :

**R2 = (Req × R1) / (R1 − Req) = (12,5 × 56) / (56 − 12,5) = 700 / 43,5 = 16,09195 kΩ ≈ 16,1 kΩ.**

Le dénominateur est une **différence**, pas une somme, lorsqu’on recherche une résistance de branche à partir de Req.

![Req = 12,5 kΩ ; R1 = 56 kΩ ; R2 ≈ 16,1 kΩ](schemas/p54-parallele-inconnue.svg)

## Pages 54–55 — Synthèse, activité 4

1. Tracer un générateur continu de **6 V** et **R1, R2, R3 en dérivation** ; chaque branche reçoit 6 V.
2. Placer les courants **IR1 = 1,4 mA**, **IR2 = 0,8 mA**, **IR3 = 3,8 mA**, du haut vers le bas dans les branches sur le dessin.
3. **IG = IR1 + IR2 + IR3 = 1,4 + 0,8 + 3,8 = 6,0 mA = 0,006 A.**
4. **Req = UG / IG = 6 / 0,006 = 1 000 Ω = 1 kΩ.**

![Sous 6 V : IG = 1,4 + 0,8 + 3,8 = 6 mA](schemas/p54-parallele6.svg)

## Page 55 — Synthèse, activité 5

Données : UG = 8,5 V ; R1 = 640 Ω ; R2 = 590 Ω ; résistances en dérivation.

### 1. Courant dans R2

**I2 = UG / R2 = 8,5 / 590 = 0,0144068 A ≈ 14,41 mA.**

### 2. Courant dans R1

**I1 = UG / R1 = 8,5 / 640 = 0,01328125 A ≈ 13,28 mA.**

### 3. Courant du générateur

**IG = I1 + I2 = 0,0276880 A ≈ 27,69 mA.**

### 4. Résistance équivalente

**Req = (R1 × R2) / (R1 + R2) = (640 × 590) / (640 + 590) = 377 600 / 1 230 = 306,992 Ω ≈ 307,0 Ω.**

Vérification : UG / IG donne la même valeur en conservant les courants non arrondis.

### 5. Puissance dans R2

**P2 = UG² / R2 = 8,5² / 590 = 72,25 / 590 = 0,122458 W ≈ 0,122 W = 122,5 mW.**

Le terme « puissance fournie par le résistor » de l’énoncé est impropre : R2 **absorbe** une puissance électrique et la **dissipe sous forme de chaleur**.

![Sous 8,5 V : Req ≈ 307 Ω ; IG ≈ 27,69 mA](schemas/p55-parallele85.svg)

## Page 55 — Bilan

- **1/Req = 1/R1 + 1/R2 + … + 1/Rn.**
- Pour n résistances identiques en parallèle : **Req = R / n**.
- Pour deux résistances : **Req = (R1 × R2) / (R1 + R2)**.
- Même tension aux bornes de toutes les branches parallèles.
- Loi d’Ohm du groupement : **UT = Req × IT**.
- Loi des nœuds : **somme des courants entrants = somme des courants sortants**, ou somme algébrique des courants au nœud égale à zéro.

# Guide de lecture et vérifications

## Ce qui est effectivement dessiné

Cette version contient des schémas intégrés aux questions concernées : circuits ouverts et fermés, associations série et parallèle, groupements mixtes présents dans le sujet, DEL avec sa résistance, tensions et courants fléchés, voltmètres, pinces ampèremétriques, ohmmètres, oscilloscope et compteur d’énergie. Les dessins restent nets à l’impression et sont aussi fournis individuellement au format SVG dans le dossier `schemas`.

## Énoncés incomplets : ne pas inventer les informations

- **Page 19 :** la capacité de 1 450 mAh du smartphone ne donne pas son courant de fonctionnement.
- **Page 31, application 1 :** la plaque signalétique du convecteur demandée par l’énoncé manque dans les pages fournies.
- **Page 31, application 2 :** 20 Ω et 8,5 A impliquent 170 V. Les calculs selon les deux hypothèses sont explicités.
- **Page 51, application 7 :** le schéma du groupement mixte n’est pas fourni. Il n’est donc pas possible de dessiner ce montage ni de calculer sa résistance équivalente sans inventer ses connexions.

## Précautions de mesure

**Sécurité :** les raccordements au secteur présentés ici sont des réponses théoriques. Toute intervention réelle nécessite un encadrement et des appareils adaptés. Préparer les câblages hors tension. Ne jamais utiliser l’ohmmètre sur un circuit sous tension ; isoler le composant à mesurer. Une pince de courant entoure un seul conducteur, jamais phase et neutre ensemble pour mesurer le courant absorbé. Sur le secteur, l’oscilloscope exige des entrées isolées ou une sonde différentielle adaptée : ne pas utiliser directement la masse d’un oscilloscope de table ordinaire.
