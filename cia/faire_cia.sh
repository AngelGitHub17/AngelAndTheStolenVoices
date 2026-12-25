#!/bin/bash
# Après « make » : fabrique le .cia (makerom et bannertool nécessaires)
cd "$(dirname "$0")/.."; O=${OUTILS:-/home/claude/outils3ds}
MK=$(command -v makerom || echo $O/Project_CTR/makerom/bin/makerom); BT=$(command -v bannertool || echo $O/bannertool_bin)
python3 - <<'P'
import numpy as np,wave
a=np.fromfile('romfs/s_comptine.raw','<i2')[:int(22050*2.9)].astype(float); n=len(a); a*=np.minimum(1,(n-np.arange(n))/9000); a=np.repeat(a[:,None],2,1)
w=wave.open('build/banniere.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(22050); w.writeframes(a.astype('<i2').tobytes())
P
$BT makebanner -i cia/banniere.png -a build/banniere.wav -o build/banniere.bnr
$BT makesmdh -s "Angel and the Stolen Voices" -l "Angel and the Stolen Voices - Démo 0.2" -p "DidiKaria - NounoursCorp" -i gfx/icon.png -f visible,allow3d -o build/icone.icn
$MK -f cia -target t -exefslogo -o build/AngelAndTheStolenVoices.cia -elf build/jeu.elf -rsf cia/jeu.rsf -icon build/icone.icn -banner build/banniere.bnr
