# ================================================================ CHAPITRE 3, suite : le labyrinthe des conduits (Niko), puis l'aile murée (Blue et Niko ensemble)
@meuble_(2.6,1.4,.95)
def billard():
    m=M(); boite(-1.3,.62,0,1.3,.84,1.4,"bois",BOI2,m,.8); boite(-1.16,.835,.14,1.16,.85,1.26,"tissu",(.12,.36,.22),m)
    for x in(-1.12,1.12):
        for z in(.18,1.22): boite(x-.08,0,z-.08,x+.08,.62,z+.08,"bois",BOI,m)
    for x in(-1.16,0,1.16):
        for z in(.12,1.28): boite(x-.07,.838,z-.07,x+.07,.856,z+.07,"blanc",NOI,m)
    return m
@meuble_(1.1,.1,1.3)
def ardoise(): m=M(); m.add(cadre_(1.0,.7,"blanc",(.13,.15,.15),.07,NOY),mat(0,1.15,0)); boite(-.3,1.08,0,.3,1.12,.10,"bois",BOI,m); [boite(-.40,1.68-i*.13,.035,.40-.13*(i%3),1.70-i*.13,.038,"blanc",(.30,.33,.33),m) for i in range(4)]; return m
def bille(c): m=M(); cone(8,.035,.85,.90,"blanc",c,r1=.055,m=m); cone(8,.055,.90,.95,"blanc",coul(c,1.2),r1=.02,m=m); return m
@meuble_(.8,.6,1.4)
def phono(haut=.72):
    m=M(); pieds(m,.6,.08,.5,haut); boite(-.32,haut,.06,.32,haut+.04,.52,"bois",BOI,m); boite(-.2,haut+.04,.12,.2,haut+.24,.46,"bois",BOI2,m); q=M(); cone(9,.03,0,.34,"metal",(.80,.60,.28),r1=.22,m=q,base=False); m.add(q,mat(0,haut+.34,.24,0,1,rx=.95)); boite(.2,haut+.12,.27,.30,haut+.14,.29,"metal",(.6,.6,.6),m); return m
@meuble_(.7,.6,1.3)
def pupitre():
    m=M(); boite(-.05,0,.2,.05,.95,.3,"bois",BOI,m); boite(-.22,0,.08,.22,.06,.46,"bois",BOI2,m); q=M(); boite(-.32,0,-.22,.32,.05,.22,"bois",BOI,q); boite(-.28,.05,-.18,.28,.10,.18,"tissu",(.42,.12,.14),q); boite(-.26,.10,-.17,.26,.115,.17,"blanc",(.90,.86,.74),q); m.add(q,mat(0,.98,.27,0,1,rx=.45)); return m
@meuble_(1.8,.3,2.0)
def tubes():
    m=M(); boite(-.85,.85,0,.85,1.95,.08,"boiserie",coul(BOI,1.1),m)
    for i in range(4):
        x=-.6+i*.4; boite(x-.03,1.35,.08,x+.03,1.95,.13,"metal",(.62,.46,.22),m); q=M(); cone(9,.04,0,.15,"metal",(.80,.60,.28),r1=.11,m=q,base=False); m.add(q,mat(x,1.30,.10,0,1,rx=1.2)); boite(x-.08,1.02,.08,x+.08,1.14,.10,"metal",OR2,m)
    boite(-.85,.80,0,.85,.86,.28,"bois",BOI2,m); return m
@meuble_(.4,.2,1.6)
def vanne(k=0,c=(.70,.20,.18)):
    m=M(); boite(-.05,.4,0,.05,1.9,.08,"metal",(.40,.36,.32),m); q=M(); cone(10,.15,0,.04,"metal",c,r1=.15,m=q); boite(-.025,.04,-.15,.025,.07,.10,"blanc",(.95,.92,.82),q); q.tri((-.07,.071,-.09),(.07,.071,-.09),(0,.071,-.19),*[uv("blanc",.5,.5)]*3,(.95,.92,.82)); q.tri((.07,.071,-.09),(-.07,.071,-.09),(0,.071,-.19),*[uv("blanc",.5,.5)]*3,(.95,.92,.82))
    r=M(); r.add(q,mat(0,0,0,-k*math.pi/2)); m.add(r,mat(0,1.25,.09,0,1,rx=math.pi/2)); return m
@meuble_(1.1,1.0,2.2)
def oranger(gr=1):
    g=random.Random(gr); m=M(); boite(-.36,0,.14,.36,.52,.86,"bois",BOI2,m); boite(-.04,.5,.46,.04,1.25,.54,"bois",BOI,m); loft([(1.05,.12,.12,0,.5),(1.25,.42,.40,0,.5),(1.60,.50,.46,0,.5),(1.95,.34,.32,0,.5),(2.10,.08,.08,0,.5)],.45,"blanc",(.16,.34,.18),m=m)
    for i in range(6): a=i*1.05+gr; y=g.uniform(1.3,1.8); boite(.47*math.cos(a)-.05,y,.5+.44*math.sin(a)-.05,.47*math.cos(a)+.05,y+.10,.5+.44*math.sin(a)+.05,"blanc",(.90,.50,.14),m)
    return m
# ---------------------------------------------------------------- Niko : le labyrinthe
def noeud(n,vrai,phr,ph,suite):
    p=Piece("n_l%d"%n,"Le nœud des conduits",4,4,h=1.2,papier=("metal",(.30,.30,.34)),bas=("metal",(.26,.26,.30)),sol=("metal",(.30,.30,.33)),amb=(.17,.17,.22),son="s_vent")
    p.lum.append(((0,.8,2),(.50,.60,.86),3.4)); petite(p,"re","F",0,ph,"Revenir en arrière")
    for c,u,nom,x,z in(("G",2.0,"à droite",-.62,1.9),("A",0,"en face",0,2.7),("D",2.0,"à gauche",.62,1.9)):
        k="GAD".index(c); petite(p,"d"+c.lower(),c,u,suite if c==vrai else "n_l1:re","Passer "+nom,cond="-" if c==vrai else "jamais",refus="lab_faux")
        lx,_,lz=p.pos(c,u)[0],0,p.pos(c,u)[1]
        p.obj(dict(x=x,z=z,lx=lx,ly=.4,lz=lz,ry=0),"Écouter "+nom,"n_e%d%s"%(n,c.lower()),"@|son voix\nY|%s\n*|%s"%(phr[k],"Le chat tend une oreille. Puis l'autre."),r=.55)
    return p
p=noeud(1,"G",("Je me suis assis dans une fougère. Elle est trempée.","Je suis là ! Tu es où ?","Tout le temps. Tu t'y feras."),"n_co2:jar","n_l2:re")
p.dit("ent_n_l1","""
*|Le conduit s'ouvre sur un carrefour. Trois passages, et trois fois la voix de Blue.
~|.8
*|Il ne peut pas être à trois endroits. Deux de ces voix ont déjà servi.
@|marque lab_vu""")
noeud(2,"A",("C'est bon signe.","Il y a trois grenouilles dans ce jardin. L'une d'elles me juge.","Ça cache des lits."),"n_l1:dg","n_l3:re")
noeud(3,"D",("On ne va pas se perdre. C'est un couloir.","Quel genre de seau ?","Quand on sort, c'est moi qui fais le café. Le tien est affreux."),"n_l2:da","n_cel:l3")
dit("lab_faux","""
*|Le chat avance d'une patte dans le noir.
@|son voix
Y|Tu t'y feras. Tu t'y feras. Tu t'y feras.
@|peur niko 3
*|Quelque chose de froid remplit tout le passage. Le chat repart en courant, sans regarder où.
@|retour n_l1:re""")
p=Piece("n_cel","Le cellier du jardin",5.5,5.5,papier=("brique",(.34,.30,.28)),bas=("brique",(.28,.25,.24)),sol=("dalle_",(.40,.42,.42)) if False else ("pierre",(.40,.42,.42)),amb=AMB3,lam=(.80,.62,.40),son="s_eau")
petite(p,"l3","F",1.4,"n_l3:dd","Le conduit",cond="chat",refus="n_trop"); petite(p,"co4","A",-1.4,"n_co4:cel","Le conduit du fond",cond="van_ok,chat",refus="n_eauf"); p.lampe("G",1.2,.9); p.lampe("D",4.2,.7)
VAN=(("rouge",(.70,.20,.18),1.4,0,2),("bleue",(.22,.36,.70),2.6,1,3),("jaune",(.80,.66,.22),3.8,1,3)); SENS4=("en haut","à droite","en bas","à gauche")
for i,(nom,c,u,dep,bon) in enumerate(VAN):
    x,z,ry=p.pos("G",u)
    for j in range(4): p.decor("van%d_%d"%(i,j),MEU["vanne"][0](j,c).contour(.006),x,0,z,ry,"va%d_%d"%(i,j))
    oh(p,dict(x=x+.6,z=z,lx=x,ly=1.3,lz=z,ry=ry),"Tourner la vanne "+nom,"n_van%d"%i,"@|si van_ok\n*|La vanne %s ne tourne plus. L'eau est partie.\n@|stop\n@|fsi\n@|cycle va%d 4\n@|son monte\n%s@|saute n_van_fin"%(nom,i,"".join("@|si va%d_%d\n*|Vanne %s : la flèche est %s.\n@|fsi\n"%(i,j,nom,SENS4[j]) for j in range(4))),r=.6)
p.dit("n_van_fin","""
@|si va0_2,va1_3,va2_3
~|.5
@|son eau
*|Un grand gargouillis passe sous le sol. Le conduit du fond se vide d'un coup.
@|marque van_ok
N|Voilà. Personne n'aura besoin de nager. Surtout pas moi.
~|1
@|son pas
@|peur niko 4
N|… J'ai dit un mot de trop ?
@|vient 10
@|fsi""")
p.dit("ent_n_cel","""
@|marque va0_0
@|marque va1_1
@|marque va2_1
*|Un cellier, sous le jardin. Des pots, des bulbes, trois grosses vannes contre le mur.""")
p.dit("n_eauf","""
@|si !van_ok
*|Le conduit est plein d'eau noire, à ras bord. C'est l'eau de la fontaine.
@|si chat
*|Le chat regarde l'eau. L'eau regarde le chat. Non.
@|sinon
N|Je sais nager. Le chat aussi, sûrement. Il ne me l'a jamais pardonné.
@|fsi
@|marque eau_vu
@|stop
@|fsi
N|Trop étroit. Pour moi comme ça. (X)""")
o=p.mur("carte_ciel","D",2.2)
oh(p,o,"Lire le plan des vannes","n_plan","""
*|Un plan des tuyaux. « Fontaine pleine : rouge en haut, bleue à droite, jaune à droite. »
*|« Pour tout vider : chacune à l'opposé. »
N|À l'opposé. Donc pas en haut, pas à droite, pas à droite.
@|marque plan3
@|son crayon""")
o=p.mur("etagere","A",.6,quoi="bocaux")
oh(p,o,"Fouiller l'étagère","n_bulb","""
@|si pa_s
*|Des bulbes, rangés par couleur. Aucun n'a jamais été planté.
@|sinon
*|Entre deux bocaux de bulbes, un petit papier : « je n'ai pas connu pire ».
N|C'est moi. Tout à l'heure. J'étais tout seul dans la pièce.
@|marque pa_s
@|son crayon
@|fsi""")
o=p.mur("rideau","D",4.7-1.6 if False else 3.6,c=(.28,.30,.26)); p.cache(o,"Se cacher derrière la bâche")
p=conduit("n_co4","Le conduit humide",9); [p.lum.append(((0,.8,z),(.36,.66,.56),3.0)) for z in(1,4,7.4)]
petite(p,"cel","F",0,"n_cel:co4","Revenir au cellier"); petite(p,"jar","A",0,"b_jar:.","La lumière verte")
p.dit("ent_n_co4","""
*|Le conduit est encore mouillé. Le chat marche en levant très haut chaque patte.""")
p.obj(dict(x=.3,z=5.4,lx=.75,ly=.4,lz=5.4,ry=0),"Regarder par la fente","n_fente2","""
*|Le jardin d'hiver. Blue est assis au bord du bassin. Il attend. Il fredonne tout bas.
@|son comptine
~|2
*|Derrière la verrière, dehors, sous la pluie, quelqu'un est debout et l'écoute.
@|peur niko 3
~|1.2
*|Le chat ne lève plus les pattes. Il court.""",r=.6)
# ---------------------------------------------------------------- l'aile murée : Blue et Niko
def od(p,o,label,id,t,**k): oh(p,o,label,id,t,**k)
def bouche_tel(p,cote,u,signe,id):
    o=p.mur("tuyau",cote,u); od(p,o,"Regarder le tuyau","d_tuy_"+id,"*|Un tuyau de cuivre sort du mur, avec un petit pavillon. Un signe est gravé : %s.\n@|marque tu_%s\n@|si !tu_dit\nN|On parle dedans ?\nB|On parlait dedans. Pour appeler d'une pièce à l'autre.\n@|marque tu_dit\n@|fsi"%(signe,id),r=.7)
p=Piece("d_ser","L'orangerie",7,7.5,h=3.4,papier=("vitre",(.56,.68,.66)),bas=("pierre",(.40,.44,.42)),sol=("pierre",(.42,.46,.43)),amb=(.18,.22,.23),lam=(.86,.74,.48),son="s_eau")
p.porte("jar","F",0,"b_jar:.","La porte du jardin d'hiver",cond="jamais",refus="d_jarf",col=(.22,.36,.26)); p.porte("cou","A",0,"d_cou:ser","La porte du fond",cond="ser_ouv",refus="d_serf",col=(.34,.26,.20))
p.lampe("G",1.4); p.lampe("D",6.0); p.lustre(0,3.6,.6,6)
for i,(x,z,ry) in enumerate(((-2.9,2.6,math.pi/2),(2.9,2.6,-math.pi/2),(-2.9,5.2,math.pi/2))): p.pose("oranger",x-.3*(1 if x<0 else -1),z,ry,gr=i+1)
p.dit("d_jarf","""
*|La porte du jardin s'est refermée toute seule. De l'autre côté, on entend respirer.
N|On n'y retourne pas. C'est décidé. C'est même la meilleure décision de la soirée.""")
p.dit("d_serf","""
@|si cha_vu
*|Une porte au loquet, fermée de l'autre côté. En bas, une petite trappe.
N|Une chatière. J'ai compris. Je n'ai rien dit, mais j'ai compris. (X)
@|marque cha_dit
@|stop
@|fsi
*|La porte est fermée au loquet, de l'autre côté. Pas de serrure. Rien à crocheter.
N|Une porte sans serrure. Je me sens personnellement visé.
B|La caisse, là, cache quelque chose en bas.""")
p.decor("caisse",(lambda m:(boite(-.42,0,-.02,.42,.62,.52,"bois",(.46,.34,.22),m),boite(-.44,.60,-.04,.44,.68,.54,"bois",(.52,.40,.26),m),m)[2])(M()).contour(.010),1.15,0,6.7,0,"!cha_vu")
p.decor("trappe",(lambda m:(boite(-.20,.04,0,.20,.42,.05,"bois",(.20,.14,.10),m),boite(-.16,.08,.05,.16,.38,.07,"metal",(.50,.44,.36),m),m)[2])(M()).contour(.006),.85,0,7.47,math.pi,"cha_vu")
p.obstc=[((.55,6.4,1.75,7.5,.8),"!cha_vu",0)]
od(p,dict(x=1.2,z=6.1,lx=1.15,ly=.5,lz=7.0,ry=0),"Pousser la caisse","d_caisse","""
@|son chaise
*|À deux, ils poussent la caisse. Derrière, au ras du sol, il y a une petite trappe.
@|marque cha_vu
B|Une chatière.
N|Vous avez eu un chat ?
B|Jamais. Papa disait qu'il n'y avait pas la place.
@|cam niko
N|Il y a au moins quarante chambres.""",cond="!cha_vu",r=.7)
p.obj(dict(x=1.0,z=6.9,lx=.85,ly=.25,lz=7.4,ry=0),"Passer par la chatière","d_chat","""
@|si !chat
N|À quatre pattes, oui. Mais pas avec ces quatre-là. (X)
@|stop
@|fsi
*|Le chat pousse la trappe du front. Elle est exactement à sa taille.
~|.8
@|son accroche
*|De l'autre côté, un petit bond. Le loquet se lève.
@|son ouvre
@|marque ser_ouv
B|Merci.
*|Le chat revient, l'air de n'avoir rien fait.""",cond="cha_vu,!ser_ouv",r=.75)
bouche_tel(p,"D",4.6,"un œil","oe")
o=p.mur("fauteuil_m","F",2.3)
od(p,o,"Regarder le fauteuil d'osier","d_osier","""
@|si avant
*|Avant, il y avait un plaid et un livre ouvert. Un seul fauteuil, un seul livre.
B|Papa lisait ici. Bien avant moi.
@|stop
@|fsi
@|si pa_t
*|Un fauteuil d'osier, creusé par quelqu'un qui restait longtemps.
@|sinon
*|Coincé dans l'osier, un papier : « c'est un couloir ».
B|Encore moi. Je ne savais pas que je parlais autant.
N|Tu dis onze mots par jour. Elle les a tous gardés.
@|marque pa_t
@|son crayon
@|fsi""")
p.dit("ent_d_ser","""
@|la niko -0.4 2.6
@|la blue 0.5 2.4
@|regarde niko blue
@|regarde blue niko
@|vue 1.9 1.6 5.2 -0.1 1.2 2.2
~|1.4
@|son claque
*|Ils ont couru sans choisir. La porte claque derrière eux.
@|cam niko
N|Ne me lâche plus. Je le dis calmement. Ne me lâche plus jamais.
@|cam blue
B|Je ne t'ai pas lâché. C'est le mur.
@|cam niko
N|Alors tiens-moi mieux que le mur.
~|1
@|vue 1.9 1.6 5.2 -0.1 1.2 2.2
*|Blue lui prend la main. La sienne tremble aussi. Il ne le dit pas.
~|.8
@|cam blue
B|Cette aile n'était pas là. Tu as ouvert tout ça avec quatre leviers ?
@|cam niko
N|Dans l'ordre, s'il te plaît. C'était la partie difficile.
*|(X : choisir un pouvoir. Niko devient un chat, Blue voit la pièce comme avant.)""")
# le couloir : elle est au bout
p=Piece("d_cou","Le couloir muré",2.5,14.5,papier=(.36,.30,.36),tapis=(.5,.5,14,(.28,.16,.24)),amb=AMB3,lam=(.80,.60,.42),couloir=True,son="s_murmure")
p.porte("ser","F",0,"d_ser:cou","L'orangerie",col=(.34,.26,.20)); p.porte("fum","G",2.6,"d_fum:s","Le fumoir",col=(.30,.17,.12)); p.porte("bil","D",3.6,"d_bil:s","Le billard",col=(.18,.32,.24)); p.porte("arg","D",6.0,"d_arg:s","L'argenterie",cond="arg_ouv",refus="d_argf",col=(.38,.38,.42)); p.porte("tel","G",5.2,"d_tel:s","Le standard",col=(.34,.28,.20)); p.porte("pho","G",7.4,"d_pho:cou","Une porte barrée",cond="pho_ouv",refus="d_phof",col=(.26,.22,.30)); p.porte("hot","D",9.0,"d_hot:s","Le salon des hôtes",col=(.40,.14,.14))
p.porte("esc","A",0,"d_esc:s","La porte du palier",cond="esc_ouv",refus="d_escf",col=(.44,.34,.20)); p.lampe("D",2.4); p.lampe("G",6.4); p.lampe("D",10.4,.8); p.lampe("G",12.6,.6); p.mur("tableau_","G",10.0,k=4); p.mur("tableau_","D",7.6,k=5)
p.dit("ent_d_cou","""
@|la niko 0.62 2.3
@|la blue -0.62 2.2
@|creux 0 13.2 0
@|vue 0 1.7 0.8 0 1.35 13
~|1.8
*|Un long couloir. Des housses sur les lampes. Au bout, la porte du palier.
~|.8
*|Et devant la porte, quelqu'un, le nez contre le bois. Qui attend qu'on lui ouvre.
@|peur niko 4
@|cam niko
N|(tout bas) Elle est de dos. Dis-moi qu'elle est de dos.
@|cam blue
B|(tout bas) Elle n'a pas de dos. Mais elle n'écoute pas par ici.
~|.8
B|(tout bas) Pas de course. Pas de bruit. On ne s'approche pas.
@|cam niko
N|(tout bas) Et on fait comment, pour passer ?
@|cam blue
B|(tout bas) On trouve quelque chose qui l'intéresse plus que cette porte.
@|marque guette""")
p.dit("d_argf","""
@|si i_arg
@|son cles
*|La clé du fumoir tourne deux fois. À l'intérieur, tout brille.
@|efface i_arg
@|marque arg_ouv
@|stop
@|fsi
*|Une porte grise, et une serrure en argent. Elle est fermée.
N|(tout bas) Je pourrais. Mais elle grince, celle-là. Je le vois à sa tête.
B|(tout bas) Il y a forcément une clé. Papa range les clés en hauteur.
@|marque arg_vu""")
p.dit("d_phof","""
*|La porte est barrée de l'intérieur. Derrière, un petit craquement régulier.
N|(tout bas) Un disque. Ou un rouleau. Quelque chose qui tourne pour rien.
@|marque pho_vu""")
p.dit("d_escf","""
@|si leurre
*|La serrure du palier. Quatre goupilles, et toute la maison qui écoute.
N|(tout bas) Pas de pression. Surtout, pas de pression.
@|crochete d_esc_ok
@|stop
@|fsi
*|Elle est juste là.""")
p.dit("d_esc_ok","""
@|son ouvre
@|marque esc_ouv
N|(tout bas) Ouverte. On y va. On y va, on y va, on y va.""")
p=Piece("d_fum","Le fumoir",6,5.5,papier=(.30,.20,.17),tapis=(1.4,1.4,4,(.32,.12,.12)),amb=AMB3,lam=(.94,.60,.32),son="s_souffle")
p.porte("s","F",-1.8,"d_cou:fum","Ressortir",col=(.30,.17,.12)); p.lampe("F",.4,1.2); p.lampe("A",.6,1.1); p.lustre(-.6,3.0,.6,6)
p.mur("livres_m","A",-1.4); o=dict(x=-1.4,z=4.45,lx=-1.4,ly=1.9,lz=5.3,ry=math.pi)
p.decor("faut0",MEU["fauteuil_m"][0]().contour(.010),1.6,0,2.4,-math.pi/2,"!fum_fau"); p.decor("faut1",MEU["fauteuil_m"][0]().contour(.010),-2.55,0,3.5,math.pi/2,"fum_fau")
p.obstc=[((.5,1.7,1.85,3.1,1.0),"!fum_fau",1),((-3,2.85,-1.95,4.15,1.0),"fum_fau",1)]; o1=p.mur("rideau","D",4.3,c=(.34,.14,.12)); p.cache(o1,"Se cacher derrière le rideau")
od(p,dict(x=.25,z=2.4,lx=1.1,ly=.6,lz=2.4,ry=0),"Pousser le fauteuil","d_fau","""
@|si fum_fau
*|La trace du fauteuil est restée dans le tapis.
@|stop
@|fsi
@|si !cle_haut
*|Un gros fauteuil de cuir. Il sent le tabac froid, dans une maison où personne ne fume.
@|stop
@|fsi
@|son chaise
*|Blue pousse, Niko tire. Puis ils échangent. Le fauteuil arrive contre la bibliothèque.
@|marque fum_fau
N|Pour toi, ce n'est pas assez haut. Pour quelqu'un qui saute, si. (X)""")
p.obj(o,"Regarder en haut du meuble","d_haut","""
@|si i_arg
*|Il n'y a plus que de la poussière, et quatre petites traces rondes.
@|stop
@|fsi
@|si arg_ouv
*|Il n'y a plus que de la poussière, et quatre petites traces rondes.
@|stop
@|fsi
@|si !fum_fau
*|Tout en haut de la bibliothèque, quelque chose brille. Une clé, posée à plat.
@|si chat
*|Le chat mesure le saut. Il fait semblant d'avoir changé d'avis.
@|sinon
B|C'est là que papa rangeait ce qu'on ne devait pas toucher.
N|Il faudrait une marche. Quelque chose de lourd, qui ne grince pas.
@|fsi
@|marque cle_haut
@|stop
@|fsi
@|si !chat
B|Je suis grand. Pas à ce point.
N|Donne-moi une seconde. Et ne dis pas « minou ». (X)
@|stop
@|fsi
@|son bois
*|Fauteuil, dossier, étagère, sommet. Le chat s'assoit à côté de la clé et la regarde.
~|1.2
*|Puis, d'une patte, très lentement, il la pousse dans le vide.
@|son cles
B|Tu aurais pu la descendre.
*|Le chat aurait pu.
@|marque i_arg""")
bouche_tel(p,"F",2.4,"une rose","ro")
o=p.mur("cheminee","G",1.9)
od(p,o,"Regarder la cheminée","d_chem","""
@|si avant
*|Avant, le feu était allumé. Deux verres étaient posés devant. Un plein, un vide.
B|Il servait deux verres. Il n'en buvait qu'un.
@|stop
@|fsi
@|si pa_u
*|Des cendres froides. Quelqu'un y a tracé un petit rond, du bout du doigt.
@|sinon
*|Dans les cendres, un papier à peine roussi : « ne cours pas ».
N|C'est moi qui te l'ai dit. À travers la cloison.
B|J'ai couru quand même.
@|marque pa_u
@|son crayon
@|fsi""")
p=Piece("d_bil","La salle de billard",6.5,6,papier=(.18,.30,.25),tapis=(2.0,1.2,4.8,(.16,.24,.20)),amb=AMB3,lam=(.86,.74,.46),son="s_tic")
p.porte("s","F",-2.2,"d_cou:bil","Ressortir",col=(.18,.32,.24)); p.lustre(0,3.0,1.,6); p.lampe("A",2.2,.6); p.pose("billard",0,2.3,0)
BIL=(("rouge",(.80,.14,.14),1,-1.9,3.0,-.75,.55),("bleue",(.20,.34,.80),2,-.7,1.7,-.4,.35),("jaune",(.92,.76,.20),3,.7,1.7,.45,.4),("verte",(.20,.62,.30),4,1.9,3.0,.8,.8),("noire",(.06,.06,.08),5,0,4.3,.05,1.0))
for i,(nom,c,k,x,z,bx,bz) in enumerate(BIL):
    p.decor("bil%d"%i,bille(c).contour(.005),bx,0,2.3+bz,0,"!bl%d"%i)
    od(p,dict(x=x,z=z,lx=bx,ly=.95,lz=2.3+bz,ry=0),"Pousser la bille "+nom,"d_b%d"%i,"@|si bil_ok\n*|Le tapis est vide. La partie est finie.\n@|stop\n@|fsi\n@|si bl%d\n*|La bille %s est déjà tombée.\n@|stop\n@|fsi\n@|son verre\n*|La bille %s roule jusqu'au trou, sans un bruit de trop.\n@|marque bl%d\n@|suite bil %d 12345 d_bil_ok d_bil_ko"%(i,nom,nom,i,k),r=.6)
p.dit("d_bil_ko","""
~|.4
@|son bois
*|Un déclic sous la table. Toutes les billes remontent, l'une après l'autre.
"""+"\n".join("@|efface bl%d"%i for i in range(5))+"""
@|si !bil_aid
N|Il y a un ordre. Et la table triche.
B|Il devait être écrit quelque part. Sur l'ardoise, peut-être. Avant.
@|marque bil_aid
@|fsi""")
p.dit("d_bil_ok","""
~|.5
@|son ouvre
*|Un tiroir s'ouvre sous le tapis. Dedans, un gros cornet de laiton, comme un pavillon.
N|Ça va au bout d'un tuyau. J'en ai vu dans les vieux hôtels.
B|Pour appeler d'une chambre à l'autre.
@|marque bil_ok
@|marque i_cor
@|son cles
~|.8
@|son pas
@|peur niko 4
N|(tout bas) Et là, c'est elle qu'on appelle.
@|vient 10""")
o=p.mur("ardoise","G",3.6)
od(p,o,"Lire l'ardoise","d_ardoise","""
@|si avant
*|Avant, l'ardoise portait une règle, de la main d'Angel :
*|« La rouge ouvre la partie. La noire la ferme. »
*|« La jaune tombe juste après la bleue. La verte ne suit jamais la rouge. »
B|Il jouait tout seul. Il lui fallait bien des règles.
@|marque ard_vu
@|son crayon
@|stop
@|fsi
*|Une ardoise, effacée à la manche. On devine encore quatre phrases.
@|si !ard_vu
B|Avant, on pouvait la lire. (X)
@|fsi""")
bouche_tel(p,"D",4.8,"une lune","lu")
o=p.mur("rideau","A",-1.8,c=(.16,.30,.22)); p.cache(o,"Se cacher derrière le rideau")
o=p.mur("fauteuil_m","D",1.5)
od(p,o,"Soulever le coussin","d_cous","""
@|si pa_v
*|Un bout de craie bleue. Il a servi.
@|sinon
*|Sous le coussin, un papier : « d'accord, c'est toi ».
N|Ça, je l'ai dit au vrai. Derrière la cloison.
B|Elle écoutait aussi.
@|marque pa_v
@|son crayon
@|fsi""")
p=Piece("d_arg","L'argenterie",5.5,5.5,papier=(.36,.38,.44),tapis=(1.1,1.2,4,(.26,.28,.36)),amb=AMB3,lam=(.84,.82,.76),son="s_tic")
p.porte("s","F",-1.6,"d_cou:arg","Ressortir",col=(.38,.38,.42)); p.lampe("F",.3); p.lampe("A",-2.0,.7)
petite(p,"g","A",1.7,"d_k1:arg","La bouche d'air",cond="chat",refus="d_ventf")
p.dit("d_ventf","""
N|Une bouche d'air. Je commence à les reconnaître au bruit. (X)""")
o=p.mur("coffre_m","G",3.4,c=(.30,.31,.35))
od(p,o,"Ouvrir le coffre","d_coffre","""
@|si coff4
*|Le coffre est vide. Il est presque joli, ouvert.
@|stop
@|fsi
*|Un petit coffre gris, trois cadrans. Pas d'indice, pas de mot, rien.
@|cam niko
N|Chut. Lui, il parle. Il faut juste compter.
~|.6
*|Niko colle l'oreille au métal. Compte bien.
~|.9
"""+"~|1.1\n".join("@|son tic\n~|.42\n"*n for n in(3,5,2))+"""~|.9
@|cam niko
N|Trois paquets. J'ai compté. Toi aussi ?
@|code 3 352 d_cof_ok d_cof_ko""")
p.dit("d_cof_ko","""
@|son accroche
N|Non. Il a fait un petit bruit déçu. On réécoute.
@|marque cof_aid""")
p.dit("d_cof_ok","""
@|son ouvre
*|Dans le coffre, trois fiches de laiton, enroulées dans du velours.
B|Ça se branche. Au standard, il y a un tableau.
@|marque coff4
@|marque i_fil
@|son cles""")
o=p.mur("vitrine","D",3.4,quoi="papillons")
od(p,o,"Regarder l'argenterie","d_vitr","""
@|si avant
*|Avant, il ne manquait rien. Vingt-quatre couverts. Un seul jeu était usé.
B|Vingt-quatre, pour lui tout seul.
@|stop
@|fsi
*|Des couverts pour vingt-quatre personnes. Deux fourchettes sont plus usées que les autres.
N|Deux ?
B|Une pour lui.
~|1
N|Et l'autre ?""")
o=p.mur("armoire","F",1.5,c=(.32,.33,.38)); p.cache(o,"Se cacher dans l'armoire")
bouche_tel(p,"G",1.6,"une clé","cl")
p=conduit("d_k1","Un conduit étroit",7); [p.lum.append(((0,.8,z),(.56,.56,.80),3.0)) for z in(1,3.6,6)]
petite(p,"arg","F",0,"d_arg:g","L'argenterie"); petite(p,"pho","A",0,"d_pho:g","Continuer dans le conduit")
p.dit("ent_d_k1","""
*|Blue est resté derrière. Le chat s'arrête, se retourne, repart quand même.""")
p=Piece("d_pho","La salle d'écoute",5.5,5.5,papier=(.26,.24,.36),tapis=(1.4,1.2,4.2,(.20,.18,.32)),amb=AMB3,lam=(.70,.60,.86),son="s_boite")
petite(p,"g","A",1.6,"d_k1:pho","La bouche d'air",cond="chat",refus="n_trop"); p.porte("cou","F",0,"d_cou:pho","La porte du couloir",cond="pho_ouv",refus="d_barre",col=(.26,.22,.30)); p.lampe("G",1.4,.8); p.lampe("D",4.4,.7)
p.dit("ent_d_pho","""
*|Une pièce tapissée de tissu. Les murs avalent le bruit des pas.""")
p.dit("d_barre",PATTES+"""
*|Une barre de bois en travers de la porte. Niko la soulève comme si elle dormait.
@|son bois
@|marque pho_ouv
N|Voilà. Blue ! Je veux dire : (tout bas) Blue.""")
o=p.pose("phono",0,3.0,math.pi)
od(p,dict(o,x=0,z=2.0),"Toucher le phonographe","d_phono","""
@|si i_rou
*|Le phonographe tourne à vide. Il attend quelqu'un d'autre.
@|stop
@|fsi
@|si leur_1
*|Le phonographe tourne à vide. Il attend quelqu'un d'autre.
@|stop
@|fsi
@|si !pho_ouv
*|Un phonographe à rouleaux. Il tourne tout seul, sur un rouleau vierge.
N|(tout bas) Il enregistre. Il enregistre le silence depuis combien de temps ?
N|(tout bas) Je préférerais que Blue soit là pour la suite. La porte est barrée.
@|marque pho_t
@|stop
@|fsi
@|si !sait_nom
*|Un phonographe à rouleaux. Il peut enregistrer une voix, et la répéter longtemps.
B|Si on parle dedans, ça parlera à notre place. Loin de nous.
N|D'accord. Et on lui dit quoi, pour qu'elle vienne ?
B|Je ne sais pas encore. Quelque chose à quoi elle répond.
@|marque pho_t
@|stop
@|fsi
*|Le rouleau est vierge. Le pavillon est tourné vers toi.
B|(tout bas) Un mot. Son mot.
N|(tout bas) Pas avec ma voix. Elle l'a déjà, ma voix.
B|(tout bas) Ni avec la mienne.
~|1
*|Ils se tournent tous les deux vers toi.
~|1.2
@|enregistre d_rec_ok""")
p.dit("d_rec_ok","""
~|.6
*|L'aiguille se lève. Le rouleau revient au début, tout seul.
~|.8
@|rejoue
~|2.4
@|peur niko 3
N|(tout bas) Ce n'est pas exactement ta voix. Elle est un peu plus basse.
B|(tout bas) Elle l'écoute déjà.
@|marque i_rou
@|son cles""")
o=p.mur("etagere","D",2.4,quoi="caisses")
od(p,o,"Lire les étiquettes des rouleaux","d_roul","""
*|Des rouleaux, étiquetés par Angel. « Bonsoir, 1 ». « Bonsoir, 2 ». « Bonsoir, 3 ».
*|Le dernier porte le numéro 214.
@|si !pho_ouv
N|(tout bas) Deux cent quatorze fois bonsoir. À qui ?
@|sinon
B|Je ne savais pas qu'il enregistrait.
~|.8
N|Deux cent quatorze fois bonsoir. À qui ?
@|fsi
@|marque roul_vu""")
o=p.mur("canape","G",3.6); 
p=Piece("d_hot","Le salon des hôtes",7,6.5,papier=(.40,.18,.20),tapis=(2.0,1.2,5,(.36,.12,.16)),amb=AMB3,lam=(.95,.66,.38),son="s_horloge" if False else "s_tic")
p.porte("s","F",-2.2,"d_cou:hot","Ressortir",col=(.40,.14,.14)); p.lampe("G",1.6); p.lampe("D",5.2,.8); p.lustre(0,3.2,.6,6)
SIG=(("Rose",6),("Chat",3),("Main",2),("Lune",1))
for i,(x,z,ry) in enumerate(((-2.35,3.0,math.pi/2),(-1.2,5.0,math.pi),(1.2,5.0,math.pi),(2.35,3.0,-math.pi/2))):
    if i in(0,3): p.pose("fauteuil_m",x+(-.45 if i==0 else .45),z,ry)
    else: p.pose("fauteuil_m",x,z+.9,ry)
od(p,dict(x=-.1,z=4.35,lx=0,ly=.7,lz=5.4,ry=0),"Regarder les fauteuils","d_faut","""
@|si avant
*|Avant, chaque dossier portait un signe brodé. De gauche à droite, en regardant le mur :
*|Rose, Chat, Main, Lune.
B|Ils n'ont jamais servi. Le tissu était encore neuf.
@|marque sig_vu
@|son crayon
@|stop
@|fsi
*|Quatre fauteuils pour quatre invités. Les broderies ont été décousues, une par une.
@|si !sig_vu
B|Avant, il y avait quelque chose, là. (X)
@|fsi""")
o=p.pose("pupitre",0,2.2,0)
od(p,dict(x=0,z=1.55,lx=0,ly=1.1,lz=2.5,ry=0),"Ouvrir le livre d'or","d_livre","""
@|si sait_nom
*|« J'ai dîné avec Personne. » La majuscule est toujours là.
@|stop
@|fsi
*|Le livre d'or de la maison. Un fermoir le tient, à quatre petits signes.
@|si !sig_vu
N|Quatre signes. Il y a quatre fauteuils.
@|fsi
@|marque liv_vu
@|code 4 symb 6321 d_liv_ok d_liv_ko""")
p.dit("d_liv_ko","""
@|son accroche
N|Non. Il s'est refermé un peu plus fort, même.""")
p.dit("d_liv_ok","""
@|son ouvre
*|Le livre s'ouvre. C'est l'écriture d'Angel, plus jeune, plus appliquée.
*|« Qui est venu ce soir ? Personne. » « Qui est venu ce soir ? Personne. »
~|.8
B|Il notait que personne ne venait. Tous les soirs.
@|cam niko
N|Continue.
*|« J'ai dîné avec Personne. Nous avons parlé tard. »
~|1.4
@|cam niko
N|Blue. Il a mis une majuscule.
@|cam blue
~|1.6
*|Les pages se suivent, des centaines. Puis, un soir, une seule ligne :
*|« Qui est venu ce soir ? Elior. »
~|1
*|Après, le livre est vide.
@|cam blue
B|(tout bas) Ce n'est pas un mot. C'est un nom.
B|(tout bas) Personne.
~|1.4
@|son voix
V|Personne ?
@|peur niko 4
@|peur blue 2
@|marque sait_nom
@|note 29
N|(tout bas) Elle a répondu. Elle arrive. Elle est très contente et elle arrive.
@|vient 11""")
o=p.mur("paravent","D",1.7); p.cache(o,"Se cacher derrière le paravent")
o=p.mur("console","G",5.2)
od(p,o,"Regarder le vase","d_vase","""
@|si pa_w
*|Des fleurs séchées. Elles étaient déjà coupées quand on les a posées.
@|sinon
*|Dans le vase, un papier roulé : « tiens-moi mieux ».
@|cam niko
N|J'ai dit ça tout à l'heure. Tout à l'heure, Blue. On était seuls.
@|cam blue
B|On n'est jamais seuls, ici.
@|marque pa_w
@|son crayon
@|fsi""")
p=Piece("d_tel","Le standard",5.5,5,papier=(.40,.34,.26),amb=AMB3,lam=(.90,.70,.42),tapis=(1.0,1,3.6,(.30,.22,.16)),son="s_murmure")
p.porte("s","F",-1.6,"d_cou:tel","Ressortir",col=(.34,.28,.20)); p.lampe("F",.6); p.lampe("G",3.6,.7)
o=p.mur("tubes","A",0)
od(p,dict(o,z=4.0),"Regarder le standard","d_stand","""
@|si leur_1
*|Le rouleau est encore en place. Il suffit de remonter la manivelle.
>d_choix|Remonter la manivelle
>-|Attendre
@|fsi
*|Un tableau de bois, quatre tuyaux, quatre signes : une clé, une rose, un œil, une lune.
@|marque std_vu
@|si !i_cor
N|Il manque le cornet. On ne peut pas parler dans un trou. Enfin, si. Mais ça ne va pas loin.
@|fsi
@|si !i_fil
B|Il manque aussi les fiches, pour choisir la pièce.
@|fsi
@|si !i_rou
B|Et il faut quelque chose qui parle longtemps, loin de nous. Pendant qu'on ouvre la porte.
@|stop
@|fsi
@|si !i_cor
@|stop
@|fsi
@|si !i_fil
@|stop
@|fsi
*|Le cornet se visse. Les fiches s'enfoncent. Le rouleau se met à tourner.
B|(tout bas) Chaque tuyau va dans une pièce. Il faut la plus loin du palier.
>d_choix|Choisir un tuyau
>-|Attendre""")
p.dit("d_choix","""
B|(tout bas) Lequel ?
>d_tu_non|Le tuyau à la clé
>d_tu_non|Le tuyau à la rose
>d_tu_oui|Le tuyau à l'œil
>d_tu_non|Le tuyau à la lune""")
p.dit("d_tu_non","""
@|marque leur_1
@|son accroche
~|.6
@|rejoue
~|2.2
*|Des pas passent devant la porte. Ils s'arrêtent. Ils reviennent déjà.
B|(tout bas) Trop près. Il faut la pièce la plus éloignée du palier.
@|marque tu_aid
@|vient 8""")
p.dit("d_tu_oui","""
@|marque leur_1
@|son accroche
~|.6
@|rejoue
~|2.4
*|Très loin, dans l'orangerie, une voix appelle. Presque la tienne.
~|.8
@|son pas
~|.9
@|son pas
~|.9
@|son pas
*|Des pas traversent le couloir, de plus en plus vite. Comme quelqu'un qu'on attend.
@|cam niko
N|(tout bas) Elle court. Elle est heureuse. C'est affreux.
@|cam blue
B|(tout bas) Le rouleau dure une minute. La porte du palier. Maintenant.
@|leurre""")
o=p.mur("armoire","D",2.6,c=(.36,.28,.20)); p.cache(o,"Se cacher dans l'armoire")
o=p.mur("bureau_m","G",2.3)
od(p,o,"Lire le registre des appels","d_reg","""
@|si pa_x
*|« Appels reçus ce mois-ci : 0. » Tous les mois.
@|sinon
*|« Appels passés ce mois-ci : 31. Appels reçus : 0. » Un papier marque la page.
*|« je suis là ».
B|Je l'ai dit combien de fois, ce soir ?
N|Pas assez. Continue.
@|marque pa_x
@|son crayon
@|fsi""")
p=Piece("d_esc","Le palier",6,7,h=3.4,papier=(.34,.30,.40),tapis=(.8,.6,6.4,(.40,.12,.16)),amb=(.17,.17,.23),lam=(.95,.70,.42),son="s_souffle")
p.porte("s","F",0,"d_cou:esc","Le couloir muré",col=(.44,.34,.20)); p.lampe("G",1.2); p.lampe("D",1.2); p.lune("A",0); p.mur("fenetre","A",0,rec=.01); p.mur("fenetre","A",-1.9,rec=.01); p.mur("fenetre","A",1.9,rec=.01); p.mur("pendule","G",4.4,h=(10,30)); p.mur("tableau_","D",4.0,k=3)
p.dit("fin3","""
@|la niko -0.4 2.2
@|la blue 0.5 2.4
@|regarde niko blue
@|regarde blue niko
@|vue -2.0 1.6 4.6 0 1.2 2.0
@|son claque
~|1.4
*|Le palier. L'escalier est revenu à sa place, comme s'il n'avait jamais bougé.
@|cam niko
N|On est passés. On est passés ! J'ai crocheté en courant. Tu as vu ? En courant !
@|cam blue
B|J'ai vu.
@|vue -2.0 1.6 4.6 0 1.2 2.0
~|.8
*|Loin derrière la porte, le rouleau tourne encore.
@|rejoue
~|2.4
@|cam blue
B|Elle ne nous suivait pas. Depuis le début. Elle répondait.
@|cam niko
N|À son nom.
~|1
@|cam blue
B|On le dit tout le temps. Partout. « Il n'y a personne. » « Ce n'est personne. »
@|cam niko
N|D'accord. D'accord. Alors on arrête. On fait très attention. Et l'histoire du chat…
~|.6
N|… on n'en parle à personne.
@|vue -2.0 1.6 4.6 0 1.2 2.0
~|2
*|Derrière la porte, le rouleau s'arrête.
~|1.4
@|cam blue
B|Niko.
@|cam niko
N|Je sais. J'ai entendu aussi.
@|vue 1.5 1.8 0.9 -0.3 1.3 6
~|1.2
@|son souffle
@|creux -0.4 6.2 3.14
~|.8
@|eclair
@|son tonnerre
~|1
@|son voix
V|Personne ?
@|penche 1
~|1.2
@|eclair
~|1
@|noir 1
@|son coupure
~|2""")
dit("pris_d","""
@|si pris_d
@|cam niko
N|(tout bas) Encore l'orangerie. Je commence à détester les oranges.
@|sinon
@|cam blue
B|(tout bas) Elle nous a remis au début.
@|cam niko
N|(tout bas) Ensemble. C'est déjà ça. Elle aurait pu trier.
@|marque pris_d
@|fsi""")
dit("aide_d","""
@|si chat
*|Le chat regarde Blue. Blue réfléchit pour deux.
@|fsi
@|cam blue
@|si leurre
B|(tout bas) Le palier. Tout de suite. Le rouleau ne durera pas.
@|stop
@|fsi
@|si !cha_vu
B|La porte est fermée de l'autre côté. Et cette caisse n'a rien à faire là.
@|stop
@|fsi
@|si !ser_ouv
B|Une chatière. Il nous faudrait un chat. (X, puis A devant la trappe.)
@|stop
@|fsi
@|si !std_vu
B|(tout bas) Le standard. La deuxième porte, à droite. On pourrait l'appeler ailleurs.
@|stop
@|fsi
@|si !bil_ok
@|si ard_vu
B|(tout bas) Le billard. Rouge d'abord, noire à la fin. La jaune suit la bleue.
B|(tout bas) Et la verte ne vient jamais juste après la rouge.
@|sinon
B|(tout bas) Le billard. L'ardoise a été effacée, mais je peux la lire. (X)
@|fsi
@|stop
@|fsi
@|si !arg_ouv
@|si i_arg
B|(tout bas) On a la clé en argent. L'argenterie est dans le couloir, à gauche.
@|stop
@|fsi
@|si cle_haut
B|(tout bas) La clé est en haut de la bibliothèque du fumoir. On pousse le fauteuil…
B|(tout bas) … et c'est toi qui sautes. En chat.
@|sinon
B|(tout bas) Papa cachait ses clés en hauteur. On devrait regarder dans le fumoir.
@|fsi
@|stop
@|fsi
@|si !coff4
B|(tout bas) Le coffre de l'argenterie. Il fait trois, cinq, puis deux cliquetis.
@|stop
@|fsi
@|si !pho_ouv
B|(tout bas) Il y a une bouche d'air dans l'argenterie. Elle mène derrière la porte barrée.
@|stop
@|fsi
@|si !sait_nom
@|si sig_vu
B|(tout bas) Le livre d'or du salon des hôtes. Rose, Chat, Main, Lune.
@|sinon
B|(tout bas) Le salon des hôtes, près d'elle. En marchant. Le livre a un fermoir à signes.
B|(tout bas) Et je peux voir les fauteuils comme ils étaient. (X)
@|fsi
@|stop
@|fsi
@|si !i_rou,!leur_1
B|(tout bas) Le phonographe. Il faut enregistrer son nom.
@|stop
@|fsi
B|(tout bas) Le standard. On l'envoie le plus loin possible : dans l'orangerie.
@|si tu_oe
B|(tout bas) Le tuyau de l'orangerie porte un œil.
@|sinon
B|(tout bas) Chaque tuyau a un signe. Il faut aller voir celui de l'orangerie.
@|fsi""")
dit("buts_d","""
leurre,esc_ouv|Passe la porte du palier.
leurre|Cours au palier, au bout !
!cha_vu|Pousse la caisse.
!ser_ouv|En chat (X), passe la chatière.
!std_vu|Va voir le standard, à droite.
!bil_ok,!ard_vu|Billard : lis l'ardoise d'avant (X).
!bil_ok|Billard : pousse les 5 billes.
!arg_ouv,i_arg|Ouvre l'argenterie, à gauche.
!arg_ouv,cle_haut,!fum_fau|Fumoir : pousse le fauteuil.
!arg_ouv,cle_haut|Fumoir : en chat (X), saute.
!arg_ouv|Cherche une clé dans le fumoir.
!coff4|Argenterie : écoute le coffre.
!pho_ouv,ent_d_pho|Enlève la barre de la porte.
!pho_ouv|Argenterie : la bouche d'air, en chat.
!sait_nom,!sig_vu|Salon des hôtes, sans courir.
!sait_nom|Ouvre le livre d'or : 4 signes.
!i_rou,!leur_1|Enregistre son nom (phonographe).
!tu_oe|Trouve le signe de l'orangerie.
-|Standard : le tuyau à l'œil.""")
plus("indices","""
plan3|Vannes : l'opposé de haut, droite, droite.
ard_vu|Billes : rouge d'abord, noire à la fin.
ard_vu|La jaune suit la bleue. Verte jamais après rouge.
sig_vu|Fauteuils : Rose, Chat, Main, Lune.
tu_oe|Tuyau de l'orangerie : un œil.
tu_ro|Tuyau du fumoir : une rose.
tu_lu|Tuyau du billard : une lune.
tu_cl|Tuyau de l'argenterie : une clé.""")
plus("poches","""
i_arg|Une clé en argent
i_cor|Un cornet de laiton
i_fil|Trois fiches de laiton
i_rou|Un rouleau, avec ta voix""")
