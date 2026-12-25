# Angel and the Stolen Voices

Jeu d'horreur **Nintendo 3DS** (homebrew). Histoire et personnages imaginés par **DidiKaria** (NounoursCorp), dans l'univers
de [Angel and The Life Broken](https://github.com/AngelGitHub17/AngelAndTheLifeBroken), mais dans une histoire à part.

Blue présente Niko à Angel et Elior pendant un dîner. Cette nuit-là, quelque chose dans la maison apprend à parler comme eux.

> Projet en cours de développement — **démo 0.2** : le perron et l'entrée (chapitre 1, scènes 1 et 2).

![Captures de la démo](conception/apercu.png)

## Jouer

Il faut une 3DS ou 2DS avec un custom firmware (Luma3DS).

- Depuis la boutique **NounoursStore**, sur la console ;
- ou le `.cia` avec FBI, ou le `.3dsx` dans `/3ds/` sur la carte SD.

| Touche | Action |
|---|---|
| Pad circulaire | Bouger |
| L / R (ou stick C) | Tourner la caméra |
| A (ou écran tactile) | Agir, parler |
| B (maintenir) | Marcher plus vite |
| START | Pause |
| SELECT | Images par seconde |

Au lancement, le jeu mesure le bruit de la pièce avec le micro. Rien n'est enregistré ni envoyé.
La partie se sauvegarde à l'horloge de l'entrée (`sdmc:/3ds/AngelStolenVoices/partie.sav`).

Pas de son ? Menu Rosalina (L + Bas + SELECT), *Miscellaneous options*, *Dump DSP firmware*, puis relancer le jeu.

## Compiler

Prérequis : [devkitARM](https://devkitpro.org/) avec `3ds-dev`, Python 3 avec `numpy` et `pillow`.

```sh
make donnees        # modèles 3D, décor, sons, icône
make                # build/jeu.3dsx
cia/faire_cia.sh    # build/AngelAndTheStolenVoices.cia (makerom et bannertool nécessaires)
```

- `romfs/textes.txt` : dialogues et mise en scène
- `outils/` : générateurs (modèles, sons, interface)
- `source/` : le jeu et son éclairage

Test automatique : `make SUF=_test DEF=-DAUTOTEST=3`, un robot joue la démo du début à la fin (journal dans `sdmc:/personne_test.txt`).

Moteur repris de [Angel and the Freezing Memory](https://github.com/AngelGitHub17/AngelAndTheFreezingMemory).
Polices : Jersey 15 et Cinzel, licence SIL OFL (`gfx/licences/`).
