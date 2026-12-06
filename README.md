# CTA — Corrigé illustré, pages 5 à 55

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
