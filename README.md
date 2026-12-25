# Angel and the Stolen Voices

Jeu d'horreur **Nintendo 3DS** (homebrew). Histoire et personnages imaginés par **DidiKaria** (NounoursCorp), dans l'univers
de [Angel and The Life Broken](https://github.com/AngelGitHub17/AngelAndTheLifeBroken), mais dans une histoire à part.

Blue présente Niko à Angel et Elior pendant un dîner. Cette nuit-là, quelque chose dans la maison apprend à parler comme eux.

> Projet en cours de développement — **démo** : le perron et l'entrée (chapitre 1, scènes 1 et 2).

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
cia/faire_cia.sh base   # jeu complet, crée aussi base-X.Y.json (à garder dans le dépôt)
cia/faire_cia.sh maj    # mise à jour : seulement ce qui a changé depuis le dernier jeu complet
```

Il faut `makerom` et `bannertool`. La version est dans `version.txt`.

### Publier une version

1. Changer `version.txt`, compiler, puis `cia/faire_cia.sh maj` (ou `base` si la mise à jour dépasse la moitié du jeu).
2. Créer la release `vX.Y` et y joindre le `.cia` produit. NounoursStore la trouve tout seul.

Ne jamais changer `UniqueId` dans `cia/jeu.rsf`. Dans le code, ouvrir les données avec `majOuvrir` ou `majChemin` (`source/maj.h`), jamais avec `romfs:/`.

- `romfs/textes.txt` : dialogues et mise en scène
- `outils/` : générateurs (modèles, sons, interface)
- `source/` : le jeu et son éclairage

Test automatique : `make SUF=_test DEF=-DAUTOTEST=3`, un robot joue la démo du début à la fin (journal dans `sdmc:/personne_test.txt`).

Moteur repris de [Angel and the Freezing Memory](https://github.com/AngelGitHub17/AngelAndTheFreezingMemory).
Polices : Jersey 15 et Cinzel, licence SIL OFL (`gfx/licences/`).
