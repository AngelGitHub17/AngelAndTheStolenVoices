# Angel and the Stolen Voices

Jeu d'horreur **Nintendo 3DS** (homebrew). Histoire et personnages imaginés par **DidiKaria** (NounoursCorp), dans l'univers
de [Angel and The Life Broken](https://github.com/AngelGitHub17/AngelAndTheLifeBroken), mais dans une histoire à part.

Blue présente Niko à Angel et Elior pendant un dîner. Cette nuit-là, quelque chose dans la maison apprend à parler comme eux.

> Projet en cours de développement — **démo** : les chapitres 1 (« Cinq couverts »), 2 (« Les portes menteuses ») et 3 (« La voix dans le couloir »).

![Captures de la démo](conception/apercu.png)

## Jouer

Il faut une 3DS ou 2DS avec un custom firmware (Luma3DS).

- Depuis la boutique **NounoursStore**, sur la console ;
- ou, depuis les [**Releases**](../../releases), le `.cia` avec FBI ou le `.3dsx` dans `/3ds/` sur la carte SD.

| Touche | Action |
|---|---|
| Pad circulaire | Bouger |
| L / R (ou stick C) | Tourner la caméra |
| A (ou écran tactile) | Agir, parler |
| B (maintenir) | Marcher plus vite |
| X (ou écran tactile) | Changer de forme (Angel, Niko), voir la pièce comme avant (Blue) |
| Y (ou écran tactile) | Carnet |
| START | Pause |
| SELECT | Demander de l'aide |

Au lancement, le jeu mesure le bruit de la pièce avec le micro. Dans la cave, il écoute encore : un bruit fait vaciller la lampe. Au chapitre 3, on souffle une bougie, puis on enregistre un mot : il reste en mémoire vive, s'efface quand on quitte le jeu et n'est jamais écrit sur la carte SD ni envoyé.
La caméra intérieure sert à la photo de famille, gardée sur la carte SD (`photo.bin`, à côté de la sauvegarde) et jamais envoyée.
La partie se sauvegarde à l'horloge de l'entrée (`sdmc:/3ds/AngelStolenVoices/partie.sav`).

Pas de son ? Menu Rosalina (L + Bas + SELECT), *Miscellaneous options*, *Dump DSP firmware*, puis relancer le jeu.

## Compiler

Prérequis : [devkitARM](https://devkitpro.org/) avec `3ds-dev`. Python 3 avec `numpy` et `pillow` pour refaire les données.

```sh
make                    # build/jeu.3dsx
make donnees            # refait modèles 3D, décors, sons et icône (à lancer après une modification dans outils/)
cia/faire_cia.sh base   # jeu complet, crée aussi base-X.Y.json (makerom nécessaire)
cia/faire_cia.sh maj    # mise à jour : seulement ce qui a changé depuis le dernier jeu complet
```

### Publier une version : automatique

1. Écrire la partie `## X.Y` dans `nouveautes.md`.
2. Changer `version.txt` et envoyer sur `main`.

GitHub compile, puis crée la release `vX.Y`. NounoursStore la trouve tout seul.
Pour l'instant, c'est toujours un jeu complet : les petites mises à jour ne sont pas prises en compte sur une vraie 3DS (`maj_natives` dans `paquet.json`).
La toute première release se lance à la main : onglet *Actions*, *Publier la version*, *Run workflow*.

Ne jamais changer `UniqueId` dans `cia/jeu.rsf`. Dans le code, ouvrir les données avec `majOuvrir` ou `majChemin` (`source/maj.h`), jamais avec `romfs:/`.
Garder `romfs/` et les `base-X.Y.json` dans le dépôt.

- `romfs/textes.txt` : dialogues et mise en scène
- `outils/` : générateurs (modèles, sons, interface)
- `outils/pieces.py`, `outils/pieces2.py`, `outils/pieces3.py`, `outils/pieces4.py` : les pièces (décor, portes, objets, énigmes et textes)
- `source/` : le jeu et son éclairage

Test automatique : `make SUF=_test DEF=-DAUTOTEST=3`, un robot joue la démo du début à la fin (journal dans `sdmc:/personne_test.txt`).

Moteur repris de [Angel and the Freezing Memory](https://github.com/AngelGitHub17/AngelAndTheFreezingMemory).
Polices : Jersey 15 et Cinzel, licence SIL OFL (`gfx/licences/`).
