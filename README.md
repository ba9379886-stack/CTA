# CTA — Corrigé illustré, pages 5 à 55

## Version à utiliser : réponses + schémas directement sur le sujet (pages 29–55)

**[Ouvrir le PDF complété : réponses et schémas](CTA_CORRIGE_SUR_SUJET_p29-55.pdf)**

Les 19 pages du sujet comprises entre les **pages imprimées 29 et 55** réunissent maintenant les tracés et les réponses écrites : lois, substitutions numériques, unités, résultats, justifications, cases à cocher et bilans. Les réponses sont inscrites dans les espaces disponibles, sans remplacer les montages par des dessins génériques.

- Les schémas déjà réalisés sont conservés.
- Les bilans à trous sont réécrits en phrases complètes pour rester lisibles.
- Les autoévaluations « Je maîtrise… » restent personnelles et ne sont pas cochées.
- Les informations absentes restent signalées : plaque du convecteur page 31 et connexions du groupement mixte page 51. Aucun résultat correspondant n’est inventé.
- 62 résultats numériques sont recalculés par les tests ; la conservation des images, des tracés et des zones d’autoévaluation est également contrôlée.

Ce fichier complète la version avec tracés seuls ci-dessous. Le corrigé rédigé des **pages 5 à 55** reste disponible plus bas pour les explications développées et les pages antérieures.

## Nouveau : tracés directement sur le sujet, à partir de la page 29

**[Ouvrir le PDF avec les schémas complétés sur les pages du sujet](CTA_SCHEMAS_COMPLETES_p29-55.pdf)**

Ce fichier reprend les 19 pages du sujet comprises entre les pages imprimées 29 et 55. Les schémas et branchements demandés sont complétés directement dans les espaces de réponse, sur les photographies des appareils et sur les circuits fournis. Les pages ne demandant que des calculs ne reçoivent pas de schéma supplémentaire.

**[Liste des exercices graphiques traités](SCHEMAS_SUR_SUJET.md)**. Les explications et calculs détaillés restent disponibles dans le corrigé ci-dessous.

## Consulter le corrigé

**[Ouvrir le corrigé PDF](CORRIGE_CTA_p5-55.pdf)** — réponses, calculs détaillés et **48 schémas intégrés aux exercices**.

Sur la page du PDF, utiliser le bouton **Download raw file** (flèche de téléchargement) pour l’enregistrer.

- [Version texte avec illustrations](CORRIGE_CTA_p5-55.md)
- [Schémas individuels en SVG](schemas/) : dessins vectoriels modifiables et imprimables sans perte de netteté.
- [Sujet original](CTA.pdf), conservé sans modification.

Le périmètre suit les **pages imprimées 5 à 55**, soit les 35 premières pages du fichier d’origine : leçons 1 à 8. Les pages du manuel absentes du fichier ne sont pas inventées.

## Améliorations de la version illustrée

- Schémas placés au niveau des exercices, et non seulement en annexe.
- Circuits série et parallèle, groupement mixte fourni, DEL et résistance de limitation.
- Voltmètres, ohmmètres, pinces de courant et de puissance, sondes et oscilloscope, compteur d’énergie.
- Courants et tensions fléchés, valeurs connues, jonctions et polarités.
- Sommaire cliquable, signets PDF et repères de pages du sujet.
- Vérification des calculs, des fichiers SVG, des raccords des symboles, des marges des schémas et des chevauchements de légendes.

Les informations manquantes ou contradictoires dans le sujet sont explicitement signalées : notamment la plaque du convecteur à la page 31 et le schéma du groupement mixte à la page 51. Aucune connexion n’est inventée pour ce dernier.

> Les schémas de mesure sont pédagogiques. Toute manipulation sur secteur exige un encadrement et du matériel adaptés. Un ohmmètre s’utilise uniquement hors tension, sur un élément isolé de son alimentation.

## Régénérer et vérifier

Python 3 et les polices DejaVu sont nécessaires. Sous Linux, les polices sont recherchées dans `/usr/share/fonts/truetype/dejavu` ; le chemin peut être modifié avec `CTA_FONT_DIR`.

```sh
python -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/build_corrige.py
.venv/bin/python scripts/verify_corrige.py
.venv/bin/python scripts/verify_illustrations.py
```

La génération produit le PDF et les fichiers `schemas/*.svg` à partir du texte du corrigé et des dessins définis dans `scripts/cta_diagrams.py`. Elle ne modifie jamais le sujet `CTA.pdf`.

### Régénérer les tracés sur le sujet

```sh
.venv/bin/python scripts/complete_requested_schematics.py
.venv/bin/python scripts/verify_requested_schematics.py
```

Ces contrôles vérifient aussi la continuité des nouveaux raccordements avec les fils déjà présents sur les photographies, la conservation des images du sujet et l’absence de nouveaux schémas dans les questions purement numériques.

### Régénérer le sujet avec réponses et schémas

```sh
.venv/bin/python scripts/complete_requested_schematics.py
.venv/bin/python scripts/complete_requested_answers.py
.venv/bin/python scripts/verify_requested_answers.py
```

Le générateur refuse un bloc de réponse qui déborde de sa zone ou nécessite une police trop petite. La vérification contrôle les calculs, le périmètre, les chevauchements entre zones de réponse, les caractères, les tracés précédents et la conservation des autoévaluations non remplies. Une inspection visuelle des pages complète ces contrôles automatiques.
