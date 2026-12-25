#!/bin/bash
# Après « make » : cia/faire_cia.sh base (jeu complet) ou cia/faire_cia.sh maj (mise à jour native). makerom nécessaire.
# cia/faire_cia.sh visuels refait la bannière et l'icône (bannertool nécessaire), seulement si l'image ou le son changent.
set -e; cd "$(dirname "$0")/.."; O=${OUTILS:-/home/claude/outils3ds}
if [ "$1" = visuels ]; then
	BT=$(command -v bannertool || echo $O/bannertool_bin); mkdir -p build
	python3 - <<'P'
import numpy as np,wave
a=np.fromfile('romfs/s_comptine.raw','<i2')[:int(22050*2.9)].astype(float); n=len(a); a*=np.minimum(1,(n-np.arange(n))/9000); a=np.repeat(a[:,None],2,1)
w=wave.open('build/banniere.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(22050); w.writeframes(a.astype('<i2').tobytes())
P
	$BT makebanner -i cia/banniere.png -a build/banniere.wav -o cia/banniere.bnr
	$BT makesmdh -s "Angel and the Stolen Voices" -l "Angel and the Stolen Voices" -p "DidiKaria - NounoursCorp" -i gfx/icon.png -f visible,allow3d -o cia/icone.icn; exit
fi
export MAKEROM=${MAKEROM:-$(command -v makerom || echo $O/Project_CTR/makerom/bin/makerom)}
python3 paquet3ds.py "${1:?base, maj ou visuels}" "$(cat version.txt)" paquet.json
