# ================================================================ CHAPITRE 2 : le labyrinthe. Est : Niko et Blue. Ouest : Angel et Elior.
BLEU,ROUGE=(.26,.32,.46),(.44,.20,.23); AMB2=(.19,.19,.24)
def couloir2(id,nom,d,c,t): return Piece(id,nom,2.5,d,papier=c,tapis=(.5,.5,d-.5,t),amb=AMB2,lam=(.85,.60,.36),couloir=True,son="s_pas")
PC2=(.30,.17,.12)
# ---------------------------------------------------------------- est
p=couloir2("e_c1","Le couloir bleu",13,BLEU,(.18,.22,.38)); G="e_ch,e_li,e_bn,e_c1"
for i,(c,u) in enumerate((("D",2.5),("G",4.5),("D",6.5),("G",8.5))): p.porte("p%d"%i,c,u,"%d"%i,"Toucher la porte",groupe=G,plaque=True,col=PC2)
p.porte("bleue","D",10.5,"e_c2:s","La porte bleue",cond="e2_ouv",refus="e_bleue",col=(.14,.22,.44))
p.horloge("A",0,(9,0)); p.lampe("G",3.2); p.lampe("D",8.3); p.lampe("G",11.6,.8); p.mur("tableau_","D",4.4,k=1); p.mur("tableau_","G",6.5,k=0); p.mur("tableau_","G",1.2,k=2)
o=p.mur("rideau","G",10.6,c=(.20,.24,.44)); p.cache(o,"Se cacher derrière le rideau")
o=dict(x=0,z=1.0,lx=0,ly=1.4,lz=0,ry=0)
p.obj(o,"Toucher le mur du fond","e_mur","""
*|Du papier peint, bien collé, un peu poussiéreux. Il est là depuis des années.
N|Il y avait un escalier, ici. On l'a monté.
B|Je sais.
N|Dis-moi que tu sais aussi où il est passé.""")
p.dit("e_bleue","""
@|si i_poi_ee
*|La poignée bleue entre dans son logement, avec un petit bruit content.
@|son ouvre
N|Voilà. C'était sa place.
@|efface i_poi_ee
@|marque e2_ouv
@|stop
@|fsi
*|Une porte bleue. Il y a un trou carré à la place de la poignée.
N|Je peux crocheter une serrure. Je ne peux pas crocheter un trou.
@|si !e_bl
B|Quelqu'un l'a enlevée. De ce côté.
@|marque e_bl
@|fsi""")

p=Piece("e_ch","La chambre d'amis",5.5,5.5,papier=(.36,.42,.40),tapis=(1.2,1.5,4,(.22,.30,.36)),amb=AMB2,son="s_bois")
p.porte("s","F",-1.5,"<","Ressortir",col=PC2); p.lampe("G",1.4,.6); p.lune("A",-1.7)
o=p.mur("lit","A",.9); p.bougie(2.0,.62,5.2); p.mur("chevet","A",2.05)
p.obj(dict(o,x=o["x"]-1.15,z=4.2,lx=.9,ly=.5,lz=4.5),"Regarder le lit","e_lit","""
*|Le lit est fait pour deux. Sur l'oreiller, une forme de tête, encore tiède.
N|Il y a trois creux.
B|Tu comptes mal.
N|Je compte très bien. C'est la seule chose que je fais très bien quand j'ai peur.""")
o=p.mur("valise","G",3.0)
p.obj(o,"Ouvrir la valise de Niko","e_valise","""
@|si pa_f
*|Tout est plié. Mieux que ça ne l'était.
@|sinon
*|La valise de Niko. Tout a été sorti, replié, puis rangé.
N|Je ne plie pas mes chaussettes en triangle, moi.
*|Entre deux chemises, un petit papier : « première porte à gauche ».
@|marque pa_f
@|son crayon
@|fsi""")
o=p.mur("armoire","D",2.2); p.cache(o,"Se cacher dans l'armoire")
o=p.mur("fenetre","A",-1.7,rec=.01)
p.obj(o,"Regarder par la fenêtre","e_fen","""
*|Il pleut. En face, l'autre aile. Une seule fenêtre est allumée, tout en haut.
N|Il y a quelqu'un ?
@|si !ouest_vu
B|C'est l'observatoire de papa. Il n'y monte plus depuis des années.
@|sinon
B|L'observatoire. Papa et Elior y sont peut-être.
@|fsi""")
o=p.mur("tuyau","G",4.4,rec=.01)
p.obj(o,"Parler dans le tuyau","e_tuyau","""
@|si tuy_e
N|Non. On ne lui parle plus.
@|stop
@|fsi
*|Un tuyau acoustique. On parle d'un côté, on écoute de l'autre.
B|(dans le tuyau) Il y a quelqu'un ?
~|1.6
@|son voix
@|peur niko 4
V|Entre, tu vas prendre froid.
N|C'est Elior !
B|Elior ? Tu es où ?
~|1.8
V|Entre, tu vas prendre froid.
B|… Il l'a dit exactement pareil.
@|marque tuy_e""")

p=Piece("e_li","La lingerie",5.5,6,papier=(.50,.50,.44),sol=("carrelage",(.58,.58,.56)),amb=AMB2,son="s_linge")
p.porte("s","F",-1.5,"<","Ressortir",col=PC2); p.lustre(.2,2.2,.55,5.)
o=p.pose("etendoir",-.9,3.4,0); p.cache(dict(o,x=-.9,z=4.35,lx=-.9,lz=3.4,ry=math.pi),"Se cacher derrière les draps")
p.obj(dict(o,z=2.95),"Toucher les draps","e_draps","""
*|Les draps sont encore mouillés.
N|Qui fait une lessive à neuf heures du soir ?
@|si rode
*|Au milieu d'un drap, une empreinte de main. Elle est du côté où ils ne sont pas.
@|peur niko 2
@|fsi""")
o=p.mur("etagere","G",1.9,quoi="linge")
p.obj(o,"Fouiller l'étagère à linge","e_linge","""
@|si cintre
*|Des taies, des nappes. Il manque un cintre.
@|stop
@|fsi
*|Des taies, des nappes, et un vieux cintre en fil de fer.
N|Un cintre. Avec ça, j'ouvre une voiture, un volet ou une huître.
@|marque i_cintre
@|marque cintre
@|son cles
@|si rode
@|stop
@|fsi
~|.8
@|son pas
~|1
@|son pas
@|regarde blue niko
@|cam blue
B|Chut.
~|.9
@|son pas
~|.9
B|(tout bas) Quelqu'un marche. Dans le couloir.
@|peur niko 5
@|cam niko
N|(tout bas) Ton père ?
@|cam blue
B|(tout bas) Papa ne marche pas comme ça. Derrière les draps. Et plus un bruit.
@|marque rode
@|vient 11""")
o=p.mur("monteplats","D",3.2,rec=.01)
p.obj(o,"Le monte-plats","e_monte","""
@|si !mont_ok
*|Un monte-plats. La corde est bien tendue, mais rien ne bouge.
N|Il est bloqué de l'autre côté. Il lui manque sa manivelle.
B|L'autre côté, c'est l'aile ouest.
@|marque e_mp
@|stop
@|fsi
@|si b_poi_e
@|son monte
*|Le plateau descend. Dessus, une poignée de porte bleue, posée bien au milieu.
N|Quelqu'un nous répond.
B|Quelqu'un de gentil ?
N|Quelqu'un de bien rangé.
@|efface b_poi_e
@|marque i_poi_ee
@|fsi
@|si b_rem
@|son monte
*|Une clé à remonter les horloges, encore froide.
N|Une clé d'horloge. On a une horloge. Ça tombe bien.
@|efface b_rem
@|marque i_rem
@|fsi
@|si i_poi_o
*|Niko pose la poignée blanche sur le plateau.
@|son monte
*|La corde file toute seule. Quelqu'un tire, de l'autre côté.
N|De rien ?
@|efface i_poi_o
@|marque b_poi_o
@|stop
@|fsi
@|si i_bal
*|Niko pose le balancier sur le plateau. Il pèse son poids.
@|son monte
*|La corde file, lentement.
@|efface i_bal
@|marque b_bal
@|stop
@|fsi
*|Le plateau est vide. La corde se balance un peu.""")
o=p.mur("table","A",1.2,quoi="fer")
p.obj(o,"Regarder le fer à repasser","e_fer","""
*|Le fer est encore chaud.
N|Blue. Le fer est chaud.
B|Débranche-le.
*|Il n'est pas branché.""")
o=p.mur("panier","A",-1.9)
p.obj(o,"Lire l'étiquette du panier","e_panier","""
*|« À raccommoder ». Quatre chemises et un tout petit pyjama d'enfant.
N|Il est à toi ?
B|Sans doute. Je ne m'en souviens pas.
N|Il a été repassé aujourd'hui.""")

p=Piece("e_bn","La salle de bain",4.5,5,papier=("faience",(.56,.64,.70)),bas=("faience",(.30,.40,.52)),sol=("carrelage",(.62,.64,.68)),amb=AMB2,lam=(.72,.74,.74),son="s_eau")
p.porte("s","F",-1,"<","Ressortir",col=PC2); p.lampe("D",1.4,.8); p.lampe("G",3.6,.5)
o=p.mur("baignoire","A",.8,cond="!bain",eau=(.02,.02,.04)); p.mur("baignoire","A",.8,cond="bain",eau=None)
p.obj(o,"Regarder la baignoire","e_bain","""
@|si bain
*|La baignoire est vide. Au fond, des traces de doigts, comme des touches de piano.
@|stop
@|fsi
@|si i_cintre
*|Niko plonge le cintre dans l'eau noire. Il cherche la bonde à tâtons.
@|son accroche
@|peur niko 3
*|Quelque chose tire de l'autre côté. Une fois. Puis lâche.
N|Le cintre. Il a tiré sur le cintre.
@|son eau
@|marque bain
*|L'eau descend. Au fond, il y a une poignée de porte en porcelaine blanche.
*|Un O est peint dessus.
B|O. Comme ouest.
N|Ou comme zéro. Comme nos chances.
@|efface i_cintre
@|marque i_poi_o
@|son porcelaine
@|stop
@|fsi
*|La baignoire est pleine d'une eau noire, immobile. La chaîne de la bonde est cassée.
N|Je ne mets pas la main là-dedans. J'aime mes mains. J'en vis.
B|Il faudrait quelque chose de long. Avec un crochet.
@|marque e_bn_vu""")
o=p.mur("lavabo","G",2.2); p.mur("glace","G",2.2,rec=.01,c=(.62,.68,.72))
p.obj(o,"Essuyer le miroir","e_miroir","""
*|Le miroir est couvert de buée. Personne n'a fait couler d'eau chaude.
@|si bain
*|On a écrit dessus, du bout du doigt : « rassure-moi ».
@|peur niko 3
N|Non. Non merci.
@|sinon
*|Niko passe sa manche. Il se voit, il voit Blue, et la porte entrouverte.
B|On l'avait fermée.
@|fsi""")
o=p.mur("paravent","D",3.0); p.cache(o,"Se cacher derrière le paravent")
o=p.mur("pharmacie","F",1.1,rec=.01)
p.obj(o,"Ouvrir l'armoire","e_pharma","""
@|si pa_g
*|Un verre à dents, plein de petites clés qui n'ouvrent rien.
@|sinon
*|Un verre à dents, plein de petites clés. Et un papier roulé au milieu.
*|« tu as ta place ici ». Le T est à l'envers.
N|C'est ce que ton père m'a dit à table.
B|Tu l'as gardé pour toi ?
N|Je croyais être le seul à l'avoir gardé.
@|marque pa_g
@|son crayon
@|fsi""")

p=couloir2("e_c2","Le second couloir",10,(.22,.28,.44),(.16,.20,.36)); G="e_at,e_c2,e_c1"
p.porte("s","F",0,"e_c1:bleue","Revenir au couloir bleu",col=(.14,.22,.44))
for i,(c,u) in enumerate((("D",2.5),("G",4),("D",6))): p.porte("p%d"%i,c,u,"%d"%i,"Toucher la porte",groupe=G,plaque=True,col=PC2)
p.porte("deb","G",7,"e_de:s","La porte du débarras",cond="deb_ouv",refus="e_deb",col=(.26,.22,.20))
p.horloge("A",0,(9,40)); p.lampe("G",2.4); p.lampe("D",7.8,.8); p.mur("tableau_","D",4.2,k=2)
o=p.mur("rideau","D",8.8,c=(.20,.24,.44)); p.cache(o,"Se cacher derrière le rideau")
p.dit("e_deb","""
@|si i_cle_deb
@|son cles
@|son ouvre
*|La clé trouvée dans la commode ouvre la porte.
@|efface i_cle_deb
@|marque deb_ouv
@|stop
@|fsi
*|« Débarras ». C'est écrit à la craie, à hauteur d'enfant.
N|Serrure à garnitures, faite main. Je peux l'ouvrir en… une nuit.
B|On a une nuit.
N|On en a une à l'horloge. À ma montre, je ne sais plus.""")

p=Piece("e_at","L'atelier de couture",6.5,6,papier=(.46,.40,.46),tapis=(1.5,1.5,4.5,(.34,.26,.38)),amb=AMB2,son="s_couture")
p.porte("s","F",-2,"<","Ressortir",col=PC2); p.lustre(0,3,.55,5.5); p.lampe("D",1.2,.6)
o=p.mur("table","D",3.6,quoi="couture")
p.obj(o,"Regarder la machine à coudre","e_machine","""
@|son couture
*|La machine se met en marche, coud trois points, et s'arrête.
@|peur niko 2.5
N|J'ai vu. Tu as vu. On a vu.
*|Sur le tissu, trois points et un début de lettre. Peut-être un B.""")
o=p.mur("commode","A",1.4,n=3)
p.obj(o,"La commode aux symboles","e_commode","""
@|si commode
*|Les tiroirs sont ouverts. Des rubans, des boutons, rien d'autre.
@|stop
@|fsi
*|Une commode de couturière. À la place des poignées, cinq roues à symboles.
B|Papa a fait ça. Il dessinait des étoiles sur tout.
N|Cinq roues, six symboles. Ça fait sept mille sept cent soixante-seize. J'ai compté.
@|marque com_vu
@|code 5 symb 65453 e_com_ok e_com_ko""")
p.dit("e_com_ko","""
@|son accroche
N|Non. Il y a un ordre. Quelqu'un l'a forcément noté, avec ses étoiles.""")
p.dit("e_com_ok","""
@|son tiroir
*|Rose, œil, clé, œil, chat. Les trois tiroirs s'ouvrent en même temps.
*|Une clé de porte. Et une photo de la maison, avec une fenêtre de trop.
N|Une de trop où ?
B|Ici. Là où il y a un mur.
@|marque commode
@|marque i_cle_deb
@|son cles""")
o=p.mur("etagere","G",3.4,quoi="tissus")
p.obj(o,"Toucher les tissus","e_tissus","""
@|si pa_h
*|Du velours, du lin, du coton. Une odeur de lavande.
@|sinon
*|Entre deux rouleaux, un petit papier piqué d'une aiguille.
*|« toi qui les comptes ». L'écriture est plus sûre que sur les autres.
N|Elle s'applique.
B|Qui, « elle » ?
N|L'écriture. Je parlais de l'écriture.
@|marque pa_h
@|son crayon
@|fsi""")
for x,z,a,c,rb in((-1.5,5.3,math.pi,None,(.30,.34,.52)),(-.6,5.4,math.pi,None,None),(-2.5,5.3,math.pi,None,(.50,.16,.20))): p.pose("mannequin",x,z,a,cond="!commode",robe=rb); p.pose("mannequin",x,z,a+2.6,cond="commode",robe=rb)
p.obj(dict(x=-1.0,z=4.35,lx=-1.0,ly=1.3,lz=5.1),"Regarder les mannequins","e_manneq","""
@|si commode
*|Les mannequins se sont tournés vers la porte.
@|peur niko 3
N|Ils regardaient le mur. Je te jure qu'ils regardaient le mur.
@|sinon
*|Trois mannequins, face au mur, comme des enfants punis.
N|Bonsoir. Excusez-nous. On ne fait que passer.
@|fsi""")
o=p.mur("rideau","F",1.9,c=(.44,.32,.50)); p.cache(o,"Se cacher dans la cabine")

p=Piece("e_de","Le débarras",5.5,5,papier=(.36,.33,.30),bas=("bois",(.30,.22,.17)),sol=("bois",(.40,.30,.22)),amb=(.17,.165,.20),lam=(.70,.48,.28),son="s_bois")
p.porte("s","F",0,"e_c2:deb","Ressortir",col=(.26,.22,.20)); p.lampe("G",1.2,.8,4.6)
o=p.mur("coffre_m","A",1.2)
p.obj(o,"Le coffre à quatre chiffres","e_coffre","""
@|si coffre
*|Le coffre est vide. Il sent le cuivre.
@|stop
@|fsi
*|Un coffre de marine. Quatre cadrans, et une étiquette mouillée, illisible.
N|Dix mille possibilités. J'ai de la patience, mais pas ce soir.
B|Le code était peut-être écrit quelque part. Sur une vitre, sur un mur.
@|marque cof_vu
@|code 4 7203 e_cof_ok e_cof_ko""")
p.dit("e_cof_ko","""
@|son accroche
N|Non plus.""")
p.dit("e_cof_ok","""
@|son ouvre
*|Le coffre s'ouvre. Dedans, un balancier d'horloge enroulé dans un châle.
*|Une étiquette y est attachée : « Ouest ».
B|Sans lui, l'horloge de l'aile ouest ne peut pas marcher.
N|Alors on l'envoie. On commence à avoir l'habitude.
@|marque coffre
@|marque i_bal""")
o=p.mur("cheval","G",3.2)
p.obj(o,"Pousser le cheval à bascule","e_cheval","""
@|son bois
~|.6
@|son bois
*|Le cheval se balance, une fois, deux fois, puis s'arrête net.
B|Il était à moi, je crois.
N|Tu crois ?
B|Papa dit que je l'avais perdu. On ne perd pas un cheval.""")
o=p.mur("armoire","D",2.6,c=(.38,.28,.20)); p.cache(o,"Se cacher dans l'armoire")
o=p.mur("etagere","A",-1.4,quoi="caisses")
p.obj(o,"Fouiller les cartons","e_cartons","""
@|si pa_i
*|Des guirlandes, un arrosoir, une lampe sans pied.
@|sinon
*|Un carton marqué « Blue, 6 ans ». Il est vide.
@|si n19
*|Au fond, un petit papier : « il lui gardait du dessert ».
@|cam blue
B|C'est ce qu'Elior a dit, à table. Sur mon ami imaginaire.
@|sinon
*|Au fond, un petit papier : « tu t'y feras ».
@|cam blue
B|Ça, c'est moi. À table. Je te l'ai dit à l'oreille.
@|fsi
@|marque pa_i
@|son crayon
@|fsi""")

# ---------------------------------------------------------------- ouest
p=couloir2("o_c1","Le couloir rouge",13,ROUGE,(.38,.11,.14)); G="o_ch,o_ga,o_cu,o_c1"
for i,(c,u) in enumerate((("D",2.5),("G",4.5),("D",6.5),("G",8.5))): p.porte("p%d"%i,c,u,"%d"%i,"Toucher la porte",groupe=G,plaque=True,col=PC2)
p.porte("blanche","D",10.5,"o_c2:s","La porte blanche",cond="o2_ouv",refus="o_blanche",col=(.70,.68,.64))
p.horloge("A",0,(9,0)); p.lampe("G",3.2); p.lampe("D",8.3); p.lampe("G",11.6,.8); p.mur("tableau_","D",4.4,k=2); p.mur("tableau_","G",6.5,k=1); p.mur("tableau_","G",1.2,k=0)
o=p.mur("rideau","G",10.6); p.cache(o,"Se cacher derrière le rideau")
o=dict(x=0,z=1.0,lx=0,ly=1.4,lz=0,ry=0)
p.obj(o,"Regarder le mur avec l'œil","o_mur","""
@|son focus
*|Sous le papier peint, l'œil voit des marches. L'escalier est toujours là, derrière.
A|Elle ne l'a pas enlevé. Elle l'a caché.
E|Qui, « elle » ?
A|La maison.
E|Tu dis toujours « la maison » quand tu veux dire autre chose.""",oeil=True)
p.dit("o_blanche","""
@|si i_poi_oo
*|La poignée de porcelaine entre dans la porte. Le O se place bien droit.
@|son ouvre
E|Je l'avais choisie avec toi, celle-là.
A|Tu l'avais choisie. J'avais porté le sac.
@|efface i_poi_oo
@|marque o2_ouv
@|stop
@|fsi
*|Une porte blanche, sans poignée. Un trou carré, propre.
E|C'est nouveau, ça.
@|si !o_bl
A|Quelqu'un ne veut pas qu'on sorte de ce couloir.
@|marque o_bl
@|fsi""")

p=Piece("o_ch","La chambre rouge",6.5,6,papier=(.40,.24,.28),tapis=(1.5,1.5,5,(.34,.12,.18)),amb=AMB2,son="s_boite")
p.porte("s","F",-2,"<","Ressortir",col=PC2); p.lustre(0,2.6,.5,5.5); p.lune("A",-2.2)
o=p.mur("lit","A",.6,c=(.46,.14,.20)); p.mur("chevet","A",1.8); p.mur("chevet","A",-.6)
p.obj(dict(o,x=1.85,z=4.95,lx=1.0,ly=.5,lz=5.6),"Passer la main derrière le lit","o_journal","""
@|si journal
*|Le journal est retourné à sa place, sous l'oreiller d'Elior.
@|stop
@|fsi
@|si !femme
*|Il y a quelque chose, coincé entre le lit et le mur. La main ne passe pas.
E|Tu as des épaules, mais pas des poignets.
A|(X, ou l'écran du bas : changer de forme.)
@|stop
@|fsi
*|La main passe tout juste. C'est le journal d'Elior.
E|Ah non. Pas celui-là.
*|« La pendule de la chambre s'est arrêtée la première. Puis la cuisine. »
*|« Le salon a tenu jusqu'à l'hiver. L'entrée s'est arrêtée la dernière. »
E|C'est la seule que j'ai fait réparer. Les autres, tu les as gardées cassées.
A|Je les aimais bien, à ces heures-là.
@|marque journal
@|son crayon""")
p.obj(dict(o,x=-.55,z=4.55,lx=.2,ly=.55,lz=5.4),"Regarder sous l'oreiller","o_oreiller","""
@|si oreil
*|L'oreiller d'Angel. Il est froid.
@|stop
@|fsi
*|Sous l'oreiller d'Angel, une poignée de porte bleue.
E|Tu dors avec des poignées de porte, maintenant ?
A|Ce matin, elle n'y était pas.
*|Un E est peint dessus. Comme est.
@|marque oreil
@|marque i_poi_e
@|son porcelaine""")
o=p.mur("armoire","D",2.4); p.cache(o,"Se cacher dans l'armoire")
o=p.mur("console","G",3.4,vase=False); p.mur("glace","G",3.4,rec=.01)
p.obj(o,"Ouvrir la boîte à musique","o_boite","""
@|son piano
~|.5
@|son piano
*|La boîte joue cinq notes et se bloque sur la dernière.
E|C'est l'air de Blue. Je croyais qu'il l'avait inventé.
~|1
@|cam angel
A|Moi aussi.
@|cam elior
*|Elior attend une suite. Elle ne vient pas.""")
o=p.mur("fenetre","A",-2.2,rec=.01)
p.obj(o,"Regarder par la fenêtre","o_fen","""
*|En face, l'aile est. Tous les volets sont fermés, sauf ceux de la salle de bain.
E|Blue et Niko sont là-bas. Ils dorment, j'espère.
A|Niko ne dort pas.
E|Tu le vois ?
A|Je le connais depuis trois heures. Ça suffit.""")
o=p.mur("tuyau","G",1.4,rec=.01)
p.obj(o,"Parler dans le tuyau","o_tuyau","""
@|si tuy_o
A|Non. Laisse-le.
@|stop
@|fsi
*|Un tuyau acoustique, relié à la chambre d'amis.
E|(dans le tuyau) Blue ? Vous êtes bien installés ?
~|1.6
@|son voix
V|C'est une vieille maison.
E|… Ce n'est pas Blue, ça.
A|Non.
E|C'est moi. C'est ma voix.
@|cam angel
~|1.2
A|Les tuyaux gardent l'écho. Viens.
@|marque tuy_o""")

p=Piece("o_ga","La garde-robe",5.5,5.5,papier=(.38,.30,.36),tapis=(1.2,1,4.5,(.30,.16,.26)),amb=AMB2,son="s_linge")
p.porte("s","F",-1.5,"<","Ressortir",col=PC2); p.lampe("F",.2,.9); p.lampe("G",4.6,.6)
o=p.mur("penderie","G",2.8); p.cache(o,"Se cacher entre les manteaux")
o=p.mur("armoire","D",2.8,cond="!arm_poussee"); p.mur("armoire","D",1.35,cond="arm_poussee"); m_=p.mur("monteplats","D",2.8,cond="arm_poussee",rec=.01)
del p.obst[-1]                                                                    # l'armoire poussée ne bloque pas le passage
p.obj(o,"Pousser l'armoire","o_arm","""
@|si femme
*|L'œil voit un trou dans le mur, derrière l'armoire. Elle ne bouge pas d'un doigt.
E|Il faudrait tes autres épaules. (X, ou l'écran du bas.)
@|sinon
*|Angel pousse. Le parquet grince. L'armoire glisse d'un bon mètre.
@|son chaise
*|Derrière, il y a un monte-plats.
E|On a une armoire devant un monte-plats depuis combien de temps ?
A|Depuis que Blue sait marcher.
@|marque arm_poussee
@|fsi""",cond="!arm_poussee",oeil=True)
p.obj(o,"Le monte-plats","o_monte","""
@|si !mont_ok
@|si i_maniv
*|La manivelle entre dans l'axe. Un tour, deux tours. La corde se met à chanter.
@|son monte
E|Il marche encore.
@|efface i_maniv
@|marque mont_ok
@|sinon
*|Un axe carré dépasse du mur. Il manque la manivelle.
A|Je l'avais rangée. Dans le cabinet.
E|En lieu sûr ?
A|… Sous clé.
@|marque maniv_vu
@|stop
@|fsi
@|fsi
@|si b_poi_o
@|son monte
*|Le plateau remonte. Une poignée de porcelaine blanche, encore mouillée.
E|Qui nous envoie ça ?
A|Quelqu'un qui a trouvé la baignoire.
@|efface b_poi_o
@|marque i_poi_oo
@|fsi
@|si b_bal
@|son monte
*|Un balancier d'horloge, dans un vieux châle.
A|Celui du second couloir. Je le croyais perdu.
@|efface b_bal
@|marque i_bal_o
@|fsi
@|si i_poi_e
*|Elior pose la poignée bleue sur le plateau, bien au milieu.
@|son monte
E|Bon voyage.
@|efface i_poi_e
@|marque b_poi_e
@|stop
@|fsi
@|si i_rem_o
*|Elior pose la clé d'horloge sur le plateau.
@|son monte
*|La corde file, de l'autre côté.
@|efface i_rem_o
@|marque b_rem
@|stop
@|fsi
*|Le plateau est vide, pour l'instant.""",cond="arm_poussee")
o=p.mur("glace","A",1.3,rec=.01,w=.9,h=1.5,y=.5)
p.obj(o,"Se regarder dans la grande glace","o_glace","""
@|si femme
*|Une robe d'intérieur, des cheveux trop longs. Le reflet sourit un peu trop tard.
E|Ça te va bien.
A|Elle me regarde.
E|Qui ?
A|Moi. J'espère.
@|sinon
*|Le manteau rouge, les épaulettes. Dans la glace, il y a un manteau rouge.
*|Et derrière, dans la penderie, un manteau qui bouge.
E|C'est un courant d'air.
A|Il n'y a pas de fenêtre.
@|fsi""")
o=p.mur("commode","A",-1.0,n=3)
p.obj(o,"Fouiller les gants","o_gants","""
@|si pa_j
*|Des gants, par paires. Une seule paire a servi.
@|sinon
*|Des gants, par paires. Dans l'un d'eux, un petit papier.
*|« là je m'en souviendrai ».
A|J'ai dit ça ce soir, tout bas. Il n'y avait personne.
E|Tu es sûr ?
@|marque pa_j
@|son crayon
@|fsi""")

p=Piece("o_cu","Les curiosités",6.5,6,papier=(.26,.32,.28),tapis=(1.5,1,5,(.24,.28,.20)),amb=AMB2,lam=(.86,.70,.42),son="s_tic")
p.porte("s","F",-2,"<","Ressortir",col=PC2); p.lustre(0,2.8,.5,5.5); p.lampe("G",.9,.5)
H=(("salon",(3,0),"D",1.6),("la chambre",(7,0),"D",2.6),("l'entrée",(1,0),"D",3.6),("la cuisine",(9,0),"D",4.6))
for n,(nom,h,c,u) in enumerate(H): o=p.mur("pendule",c,u,h=h,c=((.44,.27,.17),(.36,.18,.20),(.30,.22,.16),(.50,.36,.22))[n])
for (nom,h,c,u),t in zip(H,("le salon","la chambre","l'entrée","la cuisine")):
    x,z,ry=p.pos(c,u); p.obj(dict(x=x-.78,z=z,lx=x-.1,ly=1.75,lz=z),"Lire la pendule","o_pen_"+t[-4:].replace("é","e"),"""
*|Une plaque de cuivre : « %s ». Elle est arrêtée à %s."""%(t.capitalize(),"une heure" if h[0]==1 else {3:"trois",7:"sept",9:"neuf"}[h[0]]+" heures"),r=.55)
o=p.mur("vitrine","A",0,quoi="outil",cond="!vitri"); p.mur("vitrine","A",0,quoi="os",cond="vitri")
p.obj(o,"La vitrine fermée","o_vitrine","""
@|si vitri
*|La vitrine est ouverte. Il ne reste que le crâne du chat d'avant.
@|stop
@|fsi
*|Une vitrine blindée. Dedans, une manivelle sur du velours.
*|Sur la plaque : « Les heures où tout s'est arrêté, dans l'ordre. »
E|Tu as mis une manivelle sous alarme.
A|C'est une très bonne manivelle.
@|marque vit_vu
@|code 4 7931 o_vit_ok o_vit_ko""")
p.dit("o_vit_ko","""
@|son accroche
E|Quatre pendules, quatre heures. Il faut l'ordre où elles se sont arrêtées.
@|si !journal
E|Je l'avais noté dans mon journal. Il doit être tombé derrière notre lit.
@|fsi""")
p.dit("o_vit_ok","""
@|son ouvre
*|La chambre, la cuisine, le salon, l'entrée. La vitrine s'ouvre.
E|Sept, neuf, trois, une. Je suis marié à un cadenas.
A|Tu n'es pas marié.
E|Je sais. J'attends que le cadenas demande.
@|cam angel
~|1.2
@|marque vitri
@|marque i_maniv
@|son cles""")
o=p.mur("vitrine","G",2.4,quoi="papillons")
p.obj(o,"Regarder les papillons","o_papillons","""
*|Douze papillons épinglés. Le dernier bat encore d'une aile.
E|Dis-moi que c'est mécanique.
A|C'est mécanique.
E|Tu réponds vite.""")
o=p.mur("paravent","G",4.6); p.cache(o,"Se cacher derrière le paravent")
o=p.mur("globe","F",1.0)
p.obj(o,"Soulever le globe","o_globe","""
@|si pa_k
*|Un globe céleste. Il manque une étoile, grattée à l'ongle.
@|sinon
*|Un globe céleste. Dessous, un petit papier : « je t'aime quand même ».
@|cam elior
E|Tu m'as dit ça au dîner.
A|À toi. Pas au globe.
@|marque pa_k
@|son crayon
@|fsi""")

p=couloir2("o_c2","La galerie rouge",10,(.40,.17,.20),(.34,.10,.13)); G="o_ob,o_c2,o_c1"
p.porte("s","F",0,"o_c1:blanche","Revenir au couloir rouge",col=(.70,.68,.64))
for i,(c,u) in enumerate((("D",2.5),("G",4),("D",6))): p.porte("p%d"%i,c,u,"%d"%i,"Toucher la porte",groupe=G,plaque=True,col=PC2)
p.porte("vide","G",7,"o_vi:s","La porte coincée",cond="vid_ouv",refus="o_vide",col=(.20,.18,.18))
p.horloge("A",0,(9,40)); p.lampe("G",2.4); p.lampe("D",7.8,.8); p.mur("tableau_","D",4.2,k=0)
o=p.mur("rideau","D",8.8); p.cache(o,"Se cacher derrière le rideau")
p.dit("o_vide","""
@|si femme
*|La porte est gonflée par l'humidité. Elle ne bouge pas.
E|Il faudrait la pousser plus fort. Beaucoup plus fort.
@|sinon
*|Angel met l'épaule. Le bois cède avec un bruit de dent.
@|son claque
E|Je ne connais pas cette pièce.
@|cam angel
~|1
A|Moi non plus.
@|marque vid_ouv
@|fsi""")

p=Piece("o_ob","L'observatoire",6.5,6.5,h=3.6,papier=(.16,.20,.34),tapis=(2,1.5,5,(.16,.18,.34)),amb=(.21,.22,.30),lam=(.80,.66,.44),son="s_vent")
p.porte("s","F",-2,"<","Ressortir",col=PC2); p.lustre(-.5,2.6,.5,5.5); p.lune("A",1.4); p.lune("A",-1.0)
o=p.mur("telescope","A",1.4,rec=.5); p.mur("fenetre","A",1.4,rec=.01,w=1.5,h=2.0,y=.9)
p.obj(o,"Regarder dans le télescope","o_tele","""
*|Le télescope ne vise pas le ciel. Il vise l'aile d'en face.
*|Une vitre embuée, celle de la salle de bain. Quelqu'un y a écrit du doigt.
*|Vu d'ici, on lit : « 3 0 2 7 ».
E|C'est écrit de l'intérieur. Pour quelqu'un qui serait dedans.
A|Alors, d'ici, c'est à l'envers.
@|marque tele
@|son crayon""")
o=p.mur("carte_ciel","D",3.4,rec=.01)
p.obj(o,"Lire la carte du ciel","o_carte","""
*|Une carte du ciel, corrigée au crayon. Angel a renommé les constellations.
*|« Première nuit : la Rose. Puis l'Œil. Puis la Clé. »
*|« L'Œil encore, parce qu'il revient toujours. Et le Chat, à l'aube. »
E|Et la Lune ?
A|Barrée. Elle ne tenait pas en place.
@|marque carte
@|son crayon""",oeil=True)
o=p.mur("table","G",3.0,quoi="papiers")
p.obj(o,"Fouiller les papiers","o_papiers","""
@|si pa_l
*|Des calculs d'étoiles. L'encre a bavé.
@|sinon
*|Des calculs d'étoiles. Et un petit papier qui n'a rien à faire là.
*|« ne bougez pas je vais voir ».
E|Tu as dit ça dans le noir. Il y a une heure.
A|Oui.
E|Personne n'a eu le temps de l'écrire, Angel.
A|… Non.
@|marque pa_l
@|son crayon
@|fsi""")
o=p.mur("fauteuil_m","F",1.6)
p.obj(o,"S'asseoir un instant","o_fauteuil","""
*|Le fauteuil est face au télescope. L'assise est creusée des deux côtés.
E|On y tenait à deux, avant.
A|On y tient toujours. Seulement, tu ronfles.""")
o=p.mur("livres_m","G",5.3); 
p.obj(o,"Regarder les livres","o_livres","""
*|Des atlas, des almanachs. « Parler aux murs, tome 2 ».
E|C'est quoi, celui-là ?
*|Angel le remet en place avant qu'il lise la quatrième de couverture.
A|Un livre de bricolage.""")
o=p.mur("rideau","D",5.4,c=(.16,.20,.40)); p.cache(o,"Se cacher derrière le rideau")

p=Piece("o_vi","La pièce vide",5,5,papier=(.30,.28,.28),bas=("bois",(.26,.20,.17)),sol=("bois",(.34,.27,.22)),amb=(.17,.165,.20),lam=(.60,.44,.28),son="s_souffle")
p.porte("s","F",0,"o_c2:vide","Ressortir",col=(.20,.18,.18)); p.lampe("D",1.2,.8,4.4)
p.pose("chaise_m",.6,3.4,0,cond="!remont"); p.decor("chaise2",(lambda m:(m.add(chaise_(),mat(0,0,.26)),m)[1])(M()).contour(.010),.2,0,1.9,math.pi,"remont"); 
p.obj(dict(x=.6,z=2.75,lx=.6,ly=.7,lz=3.6),"Regarder la chaise","o_chaise","""
@|si remont
*|La chaise n'est plus face au mur. Elle est face à la porte.
E|On l'a bougée ?
A|Non.
@|sinon
*|Une chaise seule, face au mur. Le siège est usé.
E|Il y a la même à la cave.
@|cam angel
~|1
A|Il y en a une par étage.
@|fsi""")
o=dict(x=-1.6,z=3.9,lx=-2.1,ly=.6,lz=4.9)
q=M(); q.quad((-2.35,0,4.985),(-2.35,1.1,4.985),(-1.95,1.0,4.985),(-1.85,0,4.985),"blanc",(.01,.01,.015)); met(p.S,q,lum=0)
p.obj(o,"Se glisser dans la fissure","o_fissure","""
@|si remont
*|La fissure est vide. Un petit courant d'air en sort, régulier. Presque un souffle.
@|stop
@|fsi
@|si !femme
*|Une fissure, dans l'angle. L'œil voit briller du métal, tout au fond.
E|Tu ne passeras jamais, avec ces épaules.
@|sinon
*|Angel se glisse dans le noir, un bras, une épaule. Elior tient l'autre main.
~|1
@|son souffle
~|1.2
*|Au fond, une clé à remonter les horloges.
E|Ça va ?
A|Il y a des traits de crayon, sur le mur. Des centaines.
E|Sors de là.
@|marque remont
@|marque i_rem_o
@|son cles
@|fsi""",oeil=True)

# ---------------------------------------------------------------- scènes communes
dit("nuit_e","""
@|regarde niko blue
@|regarde blue niko
@|vue 0 2.0 0.7 0 1.0 8
~|1.6
*|Le couloir est revenu. Ce n'est plus le même.
@|cam niko
N|Chaque serrure garde le bruit de la pièce où elle mène. La vraie.
@|cam blue
B|Alors écoute. On cherche la bibliothèque, elle touche les deux ailes.
@|cam niko
N|Et si une porte ment ?
@|cam blue
B|Une porte, oui. Pas une serrure.
@|marque est_vu""")
dit("nuit_o","""
@|regarde elior angel
@|regarde angel elior
@|cam elior
E|Notre chambre était la première à gauche.
@|cam angel
A|Était.
@|son focus
~|.6
A|Il y a des traces, sur les portes. Quelqu'un les a toutes ouvertes.
@|cam elior
E|Blue ?
@|cam angel
~|.8
A|Non.
@|marque ouest_vu""")
dit("boucle_l","""
@|si boucle1
*|Le même couloir. Encore.
@|sinon
*|Derrière la porte, il y a le même couloir. Le même tapis. Les mêmes tableaux.
@|marque boucle1
@|fsi""")
dit("change_l","""
*|Quelque chose a changé de place, derrière les portes. On l'entend dans le bois.""")
dit("horl_e","""
@|si E12+
@|stop
@|fsi
@|si i_rem
*|L'horloge du second couloir est arrêtée. La clé entre dans le cadran.
@|son tic
@|son tac
N|Un tour. Deux tours. Elle repart.
@|efface i_rem
@|marque h_e
@|saute aligne
@|fsi
@|si h_e
*|L'horloge marche. Elle attend quelque chose.
B|L'autre aile, peut-être.
@|stop
@|fsi
*|L'horloge est arrêtée. Le ressort est à plat.
N|Il lui faut une clé à remonter. Carrée. Et un peu de gentillesse.
@|marque hor_e""")
dit("horl_o","""
@|si i_bal_o
*|Le balancier retrouve son crochet. Elior le lance du bout du doigt.
@|son tic
@|son tac
E|Voilà. Elle respire.
@|efface i_bal_o
@|marque h_o
@|saute aligne
@|fsi
@|si h_o
*|L'horloge marche. Elle attend quelque chose.
A|Elles vont par deux. Il manque l'autre.
@|stop
@|fsi
*|L'horloge est ouverte. Il n'y a plus de balancier.
A|Elles marchent par deux. Une ici, une à l'est. Si elles s'accordent, les couloirs aussi.
@|marque hor_o""")
dit("aligne","""
@|si h_e
@|si h_o
~|.6
@|son cloche
~|1
@|son cloche
*|Les deux horloges sonnent ensemble, d'une aile à l'autre.
@|son chaise
*|Toute la maison craque, comme un dos qu'on redresse.
@|marque nuit_ok
@|stop
@|fsi
@|fsi
*|Elle marche seule. De l'autre côté, rien ne répond.""")
# --- ce que Niko entend, ce que l'œil d'Angel voit
for id,e in {"e_ch":"Un ressort de lit qui grince. Quelqu'un qui se retourne, sans dormir.","e_li":"Du linge mouillé qui goutte sur du carrelage.","e_bn":"Une baignoire. L'eau bouge un peu, comme si on y était assis.","e_c1":"Des pas. Deux personnes. Ce sont les vôtres.","e_c2":"Des pas. Deux personnes. Ce sont les vôtres.","e_at":"Une machine à coudre. Trois points, puis plus rien."}.items(): dit("son_"+id,"@|son_piece\n*|"+e)
for id,e in {"o_ch":"L'œil voit un grand lit, et deux formes tièdes qui n'y sont plus.","o_ga":"L'œil voit des manteaux. L'un d'eux a des mains.","o_cu":"L'œil voit quatre horloges arrêtées et un verre épais.","o_c1":"L'œil voit deux silhouettes devant une porte. L'une d'elles a un œil qui brille.","o_c2":"L'œil voit deux silhouettes devant une porte. L'une d'elles a un œil qui brille.","o_ob":"L'œil voit une lunette de cuivre et beaucoup de ciel."}.items(): dit("son_"+id,"@|son focus\n*|"+e)
# --- Personne passe
dit("pris1","""
V|Rassure-moi.""")
dit("pris2","""
V|Tu as ta place, ici.""")
dit("pris3","""
@|si n17
V|On demande toujours qui est là.
@|sinon
V|Bonsoir.
@|fsi""")
dit("pris_e","""
@|cam niko
@|si pris_e
N|Encore. Elle nous a encore remis ici.
@|sinon
N|On était là-bas. On était là-bas, et maintenant on est là.
@|cam blue
B|Elle ne nous a pas fait de mal.
@|cam niko
N|Elle m'a parlé à l'oreille, Blue. J'aurais préféré qu'elle me morde.
@|marque pris_e
@|fsi""")
dit("pris_o","""
@|cam elior
@|si pris_o
E|Je déteste cette horloge.
@|sinon
E|Angel. On vient de se faire ranger.
@|cam angel
A|Oui.
@|cam elior
E|Comme des chaises.
@|marque pris_o
@|fsi""")
# --- demander à Blue, demander à Elior
dit("aide_e","""
@|regarde blue niko
@|cam blue
@|si h_e
B|On a fait notre part. L'horloge du premier couloir passe à l'ouest.
@|stop
@|fsi
@|si i_rem
B|La clé à remonter. L'horloge du second couloir.
@|stop
@|fsi
@|si i_bal
B|Le balancier, c'est pour l'aile ouest. Par le monte-plats.
@|stop
@|fsi
@|si i_poi_ee
B|Une poignée bleue, une porte bleue. Même moi, je suis.
@|stop
@|fsi
@|si i_poi_o
@|si mont_ok
B|La poignée blanche. Envoie-la par le monte-plats, à la lingerie.
@|sinon
B|Le O, c'est l'ouest. Mais le monte-plats est bloqué, là-bas. L'horloge y mène.
@|fsi
@|stop
@|fsi
@|si coffre
B|On attend l'aile ouest. L'horloge du couloir bleu.
@|stop
@|fsi
@|si deb_ouv
@|si tele
B|Le coffre du débarras. Quatre chiffres. Tu fais une tête à les connaître.
@|sinon
B|Un code écrit sur une vitre… D'ici, on ne voit rien. De l'ouest, peut-être.
@|fsi
@|stop
@|fsi
@|si i_cle_deb
B|La clé, c'est celle du débarras. Au second couloir.
@|stop
@|fsi
@|si e2_ouv
@|si carte
B|La commode, à l'atelier. Cinq symboles, dans l'ordre des nuits de papa.
@|sinon
B|Papa dessinait des étoiles à l'observatoire. C'est dans l'autre aile.
@|fsi
@|stop
@|fsi
@|si bain
B|On a envoyé la poignée blanche. La nôtre doit être à l'ouest, chez papa.
@|stop
@|fsi
@|si i_cintre
B|Ton cintre. La baignoire. Et moi, je regarde ailleurs.
@|stop
@|fsi
@|si e_bn_vu
B|Quelque chose de long, avec un crochet. À la lingerie, peut-être.
@|stop
@|fsi
B|Écoute les portes. Il y a au moins trois vraies pièces, derrière.""")
dit("aide_o","""
@|regarde elior angel
@|cam elior
@|si h_o
E|On a fait notre part. L'horloge du premier couloir passe à l'est.
@|stop
@|fsi
@|si i_bal_o
E|Le balancier. L'horloge de la galerie.
@|stop
@|fsi
@|si i_rem_o
E|Cette clé n'est pas pour nous. Envoie-la à l'est, par le monte-plats.
@|stop
@|fsi
@|si i_maniv
@|si arm_poussee
E|Ta très bonne manivelle. Le monte-plats, dans la garde-robe.
@|stop
@|fsi
E|La manivelle, c'est pour le monte-plats. Il est derrière la grosse armoire.
E|Dans la garde-robe, avec les manteaux.
E|Pour la pousser, il te faudra tes grandes épaules. (X)
@|stop
@|fsi
@|si i_poi_e
@|si mont_ok
E|La poignée bleue. Pose-la sur le monte-plats, on verra bien qui la prend.
@|stop
@|fsi
@|fsi
@|si i_poi_oo
E|Une poignée blanche. On a une porte blanche.
@|stop
@|fsi
@|si o2_ouv
@|si remont
E|On attend l'est. L'horloge du couloir rouge y mène.
@|stop
@|fsi
@|si vid_ouv
E|La fissure, dans la pièce vide. Il faut quelqu'un de plus mince.
@|stop
@|fsi
E|La porte coincée, dans la galerie. Et l'observatoire, tu n'y vas jamais.
@|stop
@|fsi
@|si mont_ok
@|si !oreil
E|Il y avait quelque chose sous ton oreiller. Je l'ai senti en faisant le lit.
@|stop
@|fsi
E|On attend un envoi de l'est. L'horloge du couloir y mène.
@|stop
@|fsi
@|si vit_vu
@|si journal
E|Chambre, cuisine, salon, entrée. Lis les heures sur les pendules.
@|sinon
E|L'ordre des pendules, je l'ai noté dans mon journal. Derrière notre lit.
@|fsi
@|stop
@|fsi
@|si !arm_poussee
E|La grosse armoire de la garde-robe. Elle cache quelque chose, derrière.
E|Pousse-la. Avec tes grandes épaules. (X)
@|stop
@|fsi
E|La manivelle, tu l'as mise sous clé. Dans ton cabinet de curiosités.""")
# --- objectifs, indices, poches (« condition|texte », le premier vrai pour les objectifs)
dit("buts1","""
E2|Trouve la clé : écoute les serrures.
E3|Suis le tic-tac.
E4|Ouvre le coffre de l'horloge.
!cad|Descends à la cave, par le couloir.
cad_ok|Descends à la cave.
!cad_a,!cad_e|Deux cadenas : fouille la maison.
!cad_a|Le cadenas d'Angel : le piano.
-|Le cadenas d'Elior : une date.""")
dit("buts_e","""
b_poi_e|Va voir le monte-plats, à la lingerie.
b_rem|Va voir le monte-plats, à la lingerie.
h_e|Passe à l'ouest, par l'horloge.
i_rem|Remonte la seconde horloge.
i_bal|Envoie le balancier à l'ouest.
i_poi_ee|Ouvre la porte bleue.
i_poi_o,mont_ok|Envoie la poignée blanche.
i_poi_o|Passe à l'ouest, par l'horloge.
coffre|Passe à l'ouest, par l'horloge.
deb_ouv|Ouvre le coffre du débarras.
i_cle_deb|Ouvre le débarras.
e2_ouv|Ouvre la commode de l'atelier.
bain|Passe à l'ouest, par l'horloge.
i_cintre|Vide la baignoire.
-|Ouvre la porte bleue.""")
dit("buts_o","""
b_poi_o|Va voir le monte-plats, garde-robe.
b_bal|Va voir le monte-plats, garde-robe.
h_o|Passe à l'est, par l'horloge.
i_bal_o|Répare l'horloge de la galerie.
i_rem_o|Envoie la clé à l'est.
i_maniv,!arm_poussee|Garde-robe : pousse l'armoire.
i_maniv|Mets la manivelle au monte-plats.
i_poi_e,mont_ok|Envoie la poignée bleue.
i_poi_oo|Ouvre la porte blanche.
o2_ouv,remont|Passe à l'est, par l'horloge.
o2_ouv|Fouille la galerie rouge.
mont_ok,oreil|Passe à l'est, par l'horloge.
mont_ok|Fouille votre chambre.
vit_vu|Ouvre la vitrine : quatre heures.
-|Ouvre la porte blanche.""")
dit("indices","""
cad,!cad_e|Cadenas d'Elior : « Le soir où tu as ri. »
cad,!cad_a|Cadenas d'Angel : « Demande au piano. »
part_a,!piano_ok|Partition : mi, sol, la…
part_b,!piano_ok|Suite de la partition : … sol, do
lettre,!cad_e|Lettre : il pleuvait, deuxième morceau.
prog,!cad_e|14 mars : deux morceaux. 2 juin : un seul.
prog,!cad_e|21 novembre : deux morceaux.
meteo,!cad_e|14 mars et 2 juin : pluie. 21 nov. : gel.
journal,!vitri|Pendules : chambre, cuisine, salon, entrée.
carte,!commode|Nuits : rose, œil, clé, œil, chat.
tele,!coffre|Vitre, vue de dehors : 3 0 2 7 (à l'envers).
e_bl,!e2_ouv|Est : porte bleue, sans poignée.
o_bl,!o2_ouv|Ouest : porte blanche, sans poignée.
hor_e,!h_e|Horloge de l'est : il manque une clé.
hor_o,!h_o|Horloge de l'ouest : plus de balancier.""")
dit("poches","""
petite,!cad_a|Niko : une clé minuscule
i_cintre|Niko : un cintre
i_poi_o|Niko : une poignée blanche, avec un O
i_poi_oo|Angel : une poignée blanche, avec un O
i_poi_e|Angel : une poignée bleue, avec un E
i_poi_ee|Niko : une poignée bleue, avec un E
i_cle_deb|Niko : la clé du débarras
i_bal|Niko : un balancier d'horloge
i_rem|Niko : une clé d'horloge
i_maniv|Angel : une manivelle
i_rem_o|Angel : une clé d'horloge
i_bal_o|Angel : un balancier d'horloge""")
exec(open(os.path.join(R,"outils/pieces3.py")).read())
