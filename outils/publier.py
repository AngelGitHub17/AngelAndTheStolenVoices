#!/usr/bin/env python3
"""Publication automatique, lancée par .github/workflows/publier.yml (jeu : DidiKaria).

  python3 outils/publier.py prepare   choisit jeu complet ou mise à jour, fabrique le .cia et le met dans sortie/
  python3 outils/publier.py publie    crée la release vX.Y avec le contenu de sortie/

Règles de NounoursStore : une mise à jour ne contient que ce qui change depuis le dernier jeu complet publié.
S'il n'y a pas de jeu complet en ligne, ou si la mise à jour dépasse la moitié du jeu, on publie un jeu complet.
« maj_natives »: false dans paquet.json : toujours un jeu complet (la 0.5, en petite mise à jour, n'était pas prise en compte sur une vraie 3DS)."""
import glob, json, os, re, shutil, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V = open('version.txt').read().strip(); PAQUET = json.load(open('paquet.json')); NOM = PAQUET['nom']
def sh(*a): subprocess.run(a, check=True)
def lit(*a): return subprocess.run(a, check=True, capture_output=True, text=True).stdout
def releases(): return {r['tag_name']: {f['name']: f['size'] for f in r['assets']} for r in json.loads(lit('gh', 'api', f"repos/{os.environ['GITHUB_REPOSITORY']}/releases?per_page=100")) if not r['draft']}
def dit(**k):
    print(k)
    if os.environ.get('GITHUB_OUTPUT'): open(os.environ['GITHUB_OUTPUT'], 'a').write(''.join(f'{a}={b}\n' for a, b in k.items()))
def notes(genre):
    t = open('nouveautes.md').read() if os.path.exists('nouveautes.md') else ''; m = re.search(rf'^## {re.escape(V)}\s*\n(.*?)(?=^## |\Z)', t, re.M | re.S)
    if not m: sys.exit(f'Ajoute une partie « ## {V} » dans nouveautes.md : elle sert de texte à la release.')
    return m[1].strip() + '\n\n' + ("Mise à jour : à installer par-dessus le jeu complet. La sauvegarde est gardée." if genre == 'maj' else "Jeu complet, à installer par-dessus l'ancienne version. La sauvegarde est gardée.") + \
        "\n\nLe plus simple est de passer par **NounoursStore** sur la console. Sinon : `.cia` avec FBI, ou `.3dsx` (toujours complet) dans `/3ds/` sur la carte SD.\n"
def prepare():
    R = releases()
    if 'v' + V in R: dit(faire='non', raison=f'v{V} est déjà publiée'); return
    base = max((json.load(open(f)) for f in glob.glob('base-*.json')), key=lambda b: b['numero'], default=None)
    taille = R.get('v' + base['version'], {}).get(f"{NOM}-{base['version']}.cia") if base else None; genre = 'base'
    if taille and base['version'] != V and PAQUET.get('maj_natives', True):
        sh('bash', 'cia/faire_cia.sh', 'maj'); t = os.path.getsize(f'build/{NOM}-{V}-maj.cia'); genre = 'maj' if t * 2 <= taille else 'base'; print(f'Mise à jour : {t / 1e6:.1f} Mo pour un jeu de {taille / 1e6:.1f} Mo -> {genre}')
    if genre == 'base': sh('bash', 'cia/faire_cia.sh', 'base')
    shutil.rmtree('sortie', ignore_errors=True); os.makedirs('sortie')
    shutil.copy(f"build/{NOM}-{V}{'-maj' if genre == 'maj' else ''}.cia", 'sortie'); shutil.copy('build/jeu.3dsx', f'sortie/{NOM}-{V}.3dsx'); open('build/notes.md', 'w').write(notes(genre))
    dit(faire='oui', genre=genre, version=V, premiere='non' if R else 'oui')
def publie():
    f = f'base-{V}.json'
    if os.path.exists(f) and lit('git', 'status', '--porcelain', '--', f):      # l'empreinte du jeu complet servira aux mises à jour suivantes
        sh('git', 'add', f); sh('git', '-c', 'user.name=Publication automatique', '-c', 'user.email=github-actions[bot]@users.noreply.github.com', 'commit', '-m', f'Empreinte du jeu complet {V}'); sh('git', 'push', 'origin', 'HEAD:main')
    sh('gh', 'release', 'create', 'v' + V, '--target', lit('git', 'rev-parse', 'HEAD').strip(), '--title', f'Démo {V}', '--notes-file', 'build/notes.md', *sorted(glob.glob('sortie/*')))
{'prepare': prepare, 'publie': publie}[sys.argv[1]]()
