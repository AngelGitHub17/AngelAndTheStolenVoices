# ================================================================ CHAPITRE 3 : la voix dans le couloir. Blue seul, puis Niko seul, puis les deux.
# « avant » : Blue touche les murs et voit la pièce telle qu'elle était. « chat » : Niko est un chat.
QUI["W"]="Voix de Niko"; QUI["Y"]="Voix de Blue"
AMB3=(.17,.175,.225)
@meuble_(.8,.8,2.0)
def statue(c=(.62,.64,.66)):
    m=M(); boite(-.34,0,.06,.34,.62,.74,"pierre",coul(c,.8),m,.6); boite(-.38,.62,.02,.38,.70,.78,"pierre",c,m,.6)
    loft([(.70,.20,.18,0,.40),(1.10,.16,.14,0,.40),(1.45,.19,.13,0,.40),(1.60,.07,.07,0,.40),(1.68,.10,.11,0,.41),(1.86,.10,.11,0,.41),(1.94,.03,.04,0,.40)],.5,"blanc",c,m=m)
    boite(-.24,1.36,.34,-.14,1.46,1.05,"blanc",c,m); boite(-.23,1.37,1.05,-.15,1.43,1.18,"blanc",coul(c,1.1),m); boite(.14,.98,.36,.24,1.46,.46,"blanc",c,m); return m
@meuble_(2.4,2.4,1.2)
def fontaine(eau=(.16,.30,.36)):
    m=M(); C=(.50,.52,.54); r=[(1.15*math.cos(a*math.pi/4+.39),1.2+1.15*math.sin(a*math.pi/4+.39)) for a in range(8)]
    for i in range(8):
        (a,b),(c,d)=r[i],r[(i+1)%8]; f=.84; A,B_=(a*f,1.2+(b-1.2)*f),(c*f,1.2+(d-1.2)*f)
        m.quad((c,0,d),(a,0,b),(a,.5,b),(c,.5,d),"pierre",C); m.quad((A[0],0,A[1]),(B_[0],0,B_[1]),(B_[0],.5,B_[1]),(A[0],.5,A[1]),"pierre",coul(C,.7)); m.quad((a,.5,b),(A[0],.5,A[1]),(B_[0],.5,B_[1]),(c,.5,d),"pierre",coul(C,1.15))
        if eau: m.tri((A[0],.40,A[1]),(0,.40,1.2),(B_[0],.40,B_[1]),*[uv("blanc",.5,.5)]*3,eau)
        else: m.tri((A[0],.04,A[1]),(0,.04,1.2),(B_[0],.04,B_[1]),*[uv("blanc",.5,.5)]*3,(.20,.22,.20))
    loft([(0,.16,.16,0,1.2),(.9,.10,.10,0,1.2),(1.0,.34,.34,0,1.2),(1.08,.36,.36,0,1.2)],.5,"pierre",C,m=m); return m
@meuble_(1.3,.8,1.7)
def plante(gr=1):
    g=random.Random(gr); m=M(); cone(8,.24,0,.42,"brique",(.56,.32,.22),0,.4,r1=.32,m=m)
    for i in range(13):
        a=g.uniform(0,6.28); l=g.uniform(.45,.75); h=g.uniform(.9,1.65); c=coul((.20,.42,.22),g.uniform(.7,1.4)); x,z=math.cos(a),math.sin(a); X=lambda k,w:(x*l*k-z*w,.4+(h-.4)*(k**.6),.4+z*l*k*.62+x*w)
        for k0,k1,w0,w1 in((0,.5,.03,.12),(.5,1,.12,.0)): m.quad(X(k0,w0),X(k0,-w0),X(k1,-w1),X(k1,w1),"blanc",c); m.quad(X(k0,-w0),X(k0,w0),X(k1,w1),X(k1,-w1),"blanc",coul(c,.7))
    return m
@meuble_(1.8,1.0,1.6)
def buisson(): 
    m=M()
    for i,(x,z,s) in enumerate(((-.5,.4,3),(.05,.55,8),(.5,.4,5))): m.add(plante(s),mat(x,0,z-.4,i*1.3,.95))
    return m
@meuble_(1.6,.6,2.0)
def rouages(c=(.46,.36,.24)):
    m=M(); boite(-.8,0,0,.8,.3,.5,"bois",BOI2,m)
    for x,y,r,n in((-.36,.95,.44,12),(.34,1.25,.34,10),(.18,.58,.24,8),(-.30,1.66,.22,8)):
        q=M(); cone(n,r,0,.10,"metal",c,r1=r,m=q); cone(6,r*.25,.10,.16,"metal",coul(c,1.5),r1=r*.2,m=q)
        for i in range(n): a=i*6.283/n; t=M(); boite(-.03,0,-.03,.03,.10,.07,"metal",coul(c,.85),t); q.add(t,mat(r*math.sin(a),0,r*math.cos(a),a))
        m.add(q,mat(x,y,.08,0,1,rx=math.pi/2))
    return m
@meuble_(.4,.35,1.2)
def levier(haut=True,c=(.70,.20,.18)): m=M(); boite(-.12,0,0,.12,.55,.24,"metal",(.26,.25,.28),m); q=M(); boite(-.02,0,-.02,.02,.55,.02,"metal",(.6,.58,.56),q); boite(-.045,.50,-.045,.045,.62,.045,"bois",c,q); m.add(q,mat(0,.52,.12,0,1,rx=-.5 if haut else .7)); return m
@meuble_(1.6,.45,1.9)
def casiers():
    m=M(); boite(-.78,0,0,.78,1.9,.42,"bois",BOI2,m,.8)
    for i in range(4):
        for j in range(4): x=-.57+i*.38; y=.12+j*.44; boite(x-.17,y,.42,x+.17,y+.38,.435,"boiserie",coul(BOI,1.2),m); boite(x+.10,y+.16,.435,x+.13,y+.22,.46,"metal",OR2,m)
    return m
@meuble_(.75,.12,.8)
def bouche(ouverte=False):
    m=M(); boite(-.36,.04,0,.36,.12,.06,"metal",(.40,.38,.40),m); boite(-.36,.66,0,.36,.74,.06,"metal",(.40,.38,.40),m); boite(-.36,.04,0,-.28,.74,.06,"metal",(.40,.38,.40),m); boite(.28,.04,0,.36,.74,.06,"metal",(.40,.38,.40),m); m.quad((-.28,.12,.012),(.28,.12,.012),(.28,.66,.012),(-.28,.66,.012),"blanc",NOI)
    if not ouverte: [boite(-.28,y,.02,.28,y+.03,.05,"metal",(.50,.47,.48),m) for y in(.20,.31,.42,.53)]
    return m
def petite(p,id,cote,u,vers,label,cond="-",refus="-"):
    """une bouche d'air : on n'y passe qu'en chat"""
    x,z,ry=p.pos(cote,u); met(p.S,bouche(True),x,0,z,ry,.008); sx,sz=math.sin(ry),math.cos(ry); k=1.4 if p.h>1.6 else (.45 if cote in "GD" else 1.0); p.portes.append(id); p.fronts.append((x+sx*.55,z+sz*.55,id)) if p.h>1.6 else p.fronts.append((x+sx*.45,z+sz*.45,id)); p.spawn=getattr(p,"spawn",[])+[(x+sx*k,z+sz*k,id)]
    p.l.append("p %s %.2f %.2f %.3f %.2f %.2f %s - %s %s|%s"%(id,x,z,ry,x+sx*k,z+sz*k,vers,cond,refus,label))
PATTES="@|si chat\n*|Des pattes. Pas de pouces. Il faut redevenir Niko. (X)\n@|stop\n@|fsi\n"
def oh(p,o,label,id,t,**k): p.obj(o,label,id,PATTES+t.strip(),**k)
# ---------------------------------------------------------------- Blue
p=Piece("b_cou","Couloir des invités",2.5,13,papier=(.30,.38,.36),tapis=(.5,2.5,12.5,(.20,.30,.28)),amb=AMB3,lam=(.86,.64,.40),couloir=True,son="s_pas")
m=M(); boite(-1.25,0,-.08,1.25,2.8,.08,"papier",(.30,.38,.36),m); boite(-1.25,0,-.10,1.25,.9,.10,"boiserie",BO,m); p.decor("mobile",m,0,0,2.0,0,"c3_clois"); p.obst.append((-1.3,0,1.3,2.35,2.8))
p.porte("verte","D",3.6,"b_ver:s","La chambre verte",col=(.20,.34,.24)); p.porte("grise","G",5.2,"b_gri:s","La chambre grise",col=(.34,.34,.36)); p.porte("fond","D",7.2,"b_fon:s","La chambre du fond",col=(.30,.17,.12)); p.porte("bua","G",8.8,"b_bua:s","La buanderie",col=(.36,.30,.24))
p.porte("port","A",0,"b_por:s","La porte aux portraits",cond="por_ouv",refus="b_portef",col=(.40,.14,.14))
p.lampe("G",3.6); p.lampe("D",9.0); p.lampe("G",11.6,.7); p.mur("tableau_","D",5.2,k=1); p.mur("tableau_","G",7.0,k=2)
o=p.mur("rideau","D",10.6,c=(.16,.32,.28)); p.cache(o,"Se cacher derrière le rideau")
p.obj(dict(x=0,z=2.75,lx=0,ly=1.3,lz=2.1,ry=0),"Écouter la cloison","b_cloison","""
@|si !rode3
*|Du plâtre, du papier peint. Elle est là comme si elle y avait toujours été.
B|Niko ? Réponds-moi.
~|1
*|Rien. Seulement le bois qui travaille.
@|si !c3_piege
B|Sa voix venait de la chambre du fond.
@|fsi
@|stop
@|fsi
@|si appel3
*|Plus personne ne parle, derrière. On entend des pattes, ou des pas très légers.
@|stop
@|fsi
@|si appel2
@|son voix
W|Blue ? J'ai mis le pied dans un seau. Le seau a gagné.
@|marque c3_essai
>ap_vrai|Répondre
>ap_tait3|Se taire
@|fsi
@|si appel1
@|son voix
W|Et moi, je me mets où ?
>ap_faux|Répondre
>ap_tait2|Se taire
@|fsi
@|son voix
W|Rassure-moi.
>ap_faux|Répondre
>ap_tait1|Se taire""")
p.dit("ap_faux","""
@|regarde blue niko
B|Niko ! Je suis là. Ne bouge pas.
~|1.2
V|Je suis là. Ne bouge pas.
@|peur blue 2
B|(tout bas) Il l'a déjà dit, tout à l'heure. C'est dans le carnet.
B|(tout bas) Et elle, elle sait où je suis, maintenant.
@|vient 7""")
p.dit("ap_tait1","""
*|Blue ouvre la bouche, puis la referme.
B|(tout bas) Encore cette phrase. Il l'a dite dans la cuisine. Exactement comme ça.
*|Derrière la cloison, quelque chose attend un peu, puis s'en va.
@|marque appel1""")
p.dit("ap_tait2","""
B|(tout bas) Ça aussi, il l'a déjà dit. En arrivant à table.
B|(tout bas) Elle ne sait que répéter. Alors le vrai Niko, c'est celui qui dit du neuf.
@|marque appel2
@|note 26""")
p.dit("ap_tait3","""
B|(tout bas) Un seau ?
*|Silence. Puis quelqu'un pousse un petit soupir vexé, de l'autre côté.
B|(tout bas) Ça, il ne l'a jamais dit.""")
p.dit("ap_vrai","""
B|Quel genre de seau ?
N|Blue ! C'est toi ? Dis quelque chose que tu ne dis jamais !
B|… J'ai peur.
~|.8
N|D'accord. C'est toi.
N|Je suis dans une chambre sans porte. Sans fenêtre non plus. Je le vis très bien.
B|Tu souris ?
N|Énormément.
*|Quelque chose glisse sous la plinthe. Une petite clé de robinet, en laiton.
N|Trouvée dans le seau. Il y a « jardin » écrit dessus. Moi, je n'ai pas de jardin.
B|Je vais te chercher. Si tu m'entends dire quelque chose que j'ai déjà dit…
N|… je me tais. Compris. Fais vite. Mais ne cours pas. Mais fais vite.
@|marque appel3
@|marque i_robi
@|note 27
@|son cles""")
x,z,ry=p.pos("D",8.05); m=M(); boite(-.13,1.46,0,.13,1.60,.03,"metal",OR2,m); boite(-.10,1.49,.03,.10,1.57,.034,"metal",coul(OR2,.55),m); met(p.S,m,x,0,z,ry,.006); o=dict(x=x+.55*math.sin(ry),z=8.15,lx=x,ly=1.5,lz=z,ry=ry)
p.obj(o,"Lire la plaque de la porte","b_plaque","""
@|si avant
*|Avant, la plaque de laiton brillait : « Chambre six ».
@|marque num6
@|son crayon
@|stop
@|fsi
*|Une plaque de porte, limée jusqu'au métal. Il y avait un numéro.
@|si sait_av
B|Il y était encore, avant. (X)
@|fsi""")
p.dit("b_portef","""
*|Une porte rouge sombre. On entend des murmures derrière, plusieurs voix à la fois.
*|Elle est fermée à clé.
B|La clé des portraits. Papa la rangeait dans un coffret, avec le linge.
@|marque b_pf""")
p=Piece("b_ver","La chambre verte",5.5,5.5,papier=(.26,.40,.30),tapis=(1.2,1.5,4,(.18,.34,.24)),amb=AMB3,son="s_bois")
p.porte("s","F",-1.5,"b_cou:verte","Ressortir",col=(.20,.34,.24)); p.lampe("G",1.4,.8); p.lune("A",-1.7)
p.mur("lit","A",.9,c=(.20,.40,.28)); o=p.mur("armoire","D",2.2); p.cache(o,"Se cacher dans l'armoire")
o=p.mur("pendule","G",3.2,h=(10,0),cond="!avant"); p.mur("pendule","G",3.2,h=(4,0),cond="avant")
p.obj(o,"Regarder la pendule","b_pend","""
@|si avant
*|Avant, elle était arrêtée. Quatre heures, pile.
B|Je m'en souviens. Papa ne voulait pas qu'on la touche.
@|marque heure4
@|son crayon
@|stop
@|fsi
*|La pendule marche. Dix heures.
B|Elle n'a jamais marché, celle-là.
@|si sait_av
B|Il faudrait voir l'heure d'avant. (X)
@|fsi""")
o=p.mur("fenetre","A",-1.7,rec=.01)
p.obj(o,"Regarder par la fenêtre","b_fen","""
*|Le jardin d'hiver, en bas. Une verrière, des feuilles, une seule lumière verte.
B|C'est derrière les portraits. Il y a des bouches d'air partout, là-bas.
B|Si Niko est dans les murs, c'est là qu'il sortira.""")
o=p.mur("commode","F",1.2,n=3)
p.obj(o,"Ouvrir la commode","b_comm","""
@|si pa_m
*|Des draps verts, pliés trop bien.
@|sinon
*|Des draps verts. Dessous, un petit papier : « ça cache des lits ».
B|J'ai dit ça à Niko. Il y a un quart d'heure.
@|marque pa_m
@|son crayon
@|fsi""")
p=Piece("b_gri","La chambre grise",5.5,6,papier=(.38,.38,.42),tapis=(1.2,1.5,4.5,(.28,.28,.34)),amb=AMB3,son="s_bois")
p.porte("s","F",-1.5,"b_cou:grise","Ressortir",col=(.34,.34,.36)); p.lampe("D",1.4,.8)
o=p.mur("lit","A",-1.5,c=(.40,.40,.46)); q=p.pos("A",1.3); p.decor("lit2",MEU["lit"][0](c=(.40,.40,.46)).contour(.010),q[0],0,q[1],q[2],"avant")
p.obj(dict(x=.2,z=3.3,lx=.3,ly=.6,lz=5.2,ry=0),"Regarder les lits","b_lits","""
@|si avant
*|Avant, il y avait deux lits. L'autre était contre le mur, à gauche.
B|Il y a un trou dans l'image. De la taille d'un enfant. Assis sur le deuxième lit.
*|Blue ne se voit jamais lui-même. C'est la règle.
@|marque lits2
@|son crayon
@|stop
@|fsi
*|Un seul lit, au milieu d'une chambre trop grande.
B|Il manque quelque chose. Quatre marques, sur le parquet.
@|si sait_av
B|Avant, il y avait quoi ? (X)
@|fsi""")
o=p.mur("paravent","G",3.0); p.cache(o,"Se cacher derrière le paravent")
o=p.mur("glace","D",3.4,rec=.01); p.mur("console","D",3.4,vase=False); x,z,ry=p.pos("D",3.4); p.decor("voile",(lambda m:(boite(-.44,.92,.03,.44,2.16,.09,"tissu",(.74,.74,.72),m),m)[1])(M()).contour(.008),x,0,z,ry,"avant")
p.obj(o,"Se regarder dans la glace","b_glace","""
@|si avant
*|Avant, la glace était couverte d'un drap.
B|Toutes les glaces étaient couvertes, à une époque. Je croyais que c'était la poussière.
@|sinon
*|Blue se regarde. Derrière son épaule, la porte est ouverte.
~|.8
*|Il se retourne. Elle est fermée.
@|peur blue 1.5
@|fsi""")
p=Piece("b_fon","La chambre du fond",5.5,5.5,papier=(.34,.26,.26),tapis=(1.2,1.5,4,(.30,.14,.16)),amb=(.175,.17,.22),lam=(.92,.62,.36),son="s_souffle")
p.porte("s","F",0,"b_cou:fond","Ressortir",col=(.30,.17,.12)); p.lampe("G",1.4,.7)
o=p.mur("armoire","A",0,c=(.34,.20,.16)); p.cache(o,"Se cacher dans l'armoire",cond="rode3")
p.obj(o,"Ouvrir l'armoire","b_armoire","""
@|son voix
W|Rassure-moi.
@|regarde blue niko
B|Je suis là. J'ouvre. Recule-toi.
~|.7
@|son grince
*|L'armoire est vide. Un cintre se balance.
~|1.2
@|son voix
*|La voix vient maintenant du couloir.
W|Tu t'y feras.
@|peur blue 2
B|… Niko n'a jamais dit ça. C'est moi. À table.
@|marque c3_piege""",cond="!c3_piege")
o=p.mur("lit","D",3.4,c=(.42,.16,.18)); p.mur("chevet","G",3.6)
p.obj(dict(x=-1.75,z=3.6,lx=-2.5,ly=.6,lz=3.6,ry=0),"Regarder la table de nuit","b_nuit","""
*|Un verre d'eau, un livre, des lunettes. Tout est prêt pour un invité.
B|Papa a préparé cette chambre pour Niko. Il a mis un gâteau. Il a mis un mot.
*|« Bienvenue. Si tu entends parler la nuit, c'est la maison. Ne réponds pas. »
@|cam blue
~|1
B|Il aurait pu commencer par ça.
@|marque mot_ang""")
p=Piece("b_bua","La buanderie",5,5,papier=(.44,.46,.42),sol=("carrelage",(.54,.55,.54)),amb=AMB3,son="s_linge")
p.porte("s","F",-1,"b_cou:bua","Ressortir",col=(.36,.30,.24)); p.lustre(0,2.4,.6,5.)
o=p.pose("etendoir",.6,2.6,0); p.cache(dict(o,x=.6,z=3.55,lx=.6,lz=2.6,ry=math.pi),"Se cacher derrière les draps")
o=p.mur("etagere","A",-1.2,quoi="linge")
p.obj(o,"Ouvrir le coffret à linge","b_coffret","""
@|si coff3
*|Le coffret est vide. Il sent la lavande.
@|stop
@|fsi
*|Entre deux piles de draps, un coffret à trois cadrans. L'écriture d'Angel, dessus :
*|« L'heure de la verte. Les lits de la grise. Le numéro du fond. Comme avant. »
B|Comme avant.
@|si !sait_av
@|marque sait_av
*|Blue pose la main sur le mur. Ses yeux s'allument, très bleus.
B|Ça, je sais faire. Si je touche les murs, je vois la pièce comme elle était.
*|(X, ou l'écran du bas : voir la pièce comme avant.)
@|fsi
@|marque coff_vu
@|code 3 426 b_coff_ok b_coff_ko""")
p.dit("b_coff_ko","""
@|son accroche
B|Non. L'heure, les lits, le numéro. Comme avant, pas comme maintenant.""")
p.dit("b_coff_ok","""
@|son ouvre
*|Une grosse clé rouge, avec une étiquette : « Portraits. Ne pas les écouter ».
B|Ça commence bien.
@|marque coff3
@|marque por_ouv
@|son cles""")
o=p.mur("table","G",3.2,quoi="fer")
p.obj(o,"Regarder la planche à repasser","b_fer","""
@|si pa_n
*|Une chemise, repassée des deux côtés à la fois.
@|sinon
*|Une chemise de Niko, repassée. Dans la poche, un papier : « la bibliothèque est tout près ».
B|C'est moi, ça. Tout à l'heure, dans l'aile est.
@|marque pa_n
@|son crayon
@|fsi""")
p=Piece("b_por","Couloir aux portraits",2.5,13,papier=(.34,.16,.18),tapis=(.5,.5,12.5,(.34,.10,.13)),amb=AMB3,lam=(.90,.62,.36),couloir=True,son="s_murmure")
p.porte("s","F",0,"b_cou:port","Revenir au couloir",col=(.40,.14,.14)); p.porte("jar","A",0,"b_jar:s","La porte du jardin d'hiver",cond="port_ok",refus="b_jarf",col=(.22,.36,.26))
p.lampe("G",2.2); p.lampe("D",5.8); p.lampe("G",9.4); p.lampe("D",11.4,.6)
o=p.mur("rideau","G",10.9); p.cache(o,"Se cacher derrière le rideau")
PORT=(("G",1.4,4,"Tu t'y feras.","B"),("D",1.4,2,"Tu en mets toujours une de trop.","E"),("G",3.4,6,"Ne bougez pas. Je vais voir.","A"),("D",3.6,1,"On attend quelqu'un ?","N"),("G",5.4,0,"Entre, tu vas prendre froid.","E"),("D",7.0,5,"Tu as ta place, ici.","A"),("G",7.4,3,"Je t'aime quand même, toi qui les comptes.","A"))
for i,(c,u,k,ph,q) in enumerate(PORT):
    o=p.mur("tableau_",c,u,k=i,w=.62); p.obj(o,"Toucher le portrait","b_pt%d"%i,"""
@|si port_ok
*|Le portrait dort. Ses lèvres ne bougent plus.
@|stop
@|fsi
@|son voix
V|%s
%s"""%(ph,"@|suite port %d 123456 b_po_ok b_po_ko"%k if k else "*|Les autres portraits se taisent d'un coup.\nB|Ça, c'était à la porte d'entrée. Pas au dîner.\n@|suite port 0 123456 b_po_ok b_po_ko"),r=.8)
p.dit("b_po_ko","""
@|son accroche
*|Tous les portraits se remettent à parler en même temps. Il faut recommencer.
@|si !port_aid
B|Ils rejouent le dîner. Dans le désordre. Il faut le remettre à l'endroit.
@|marque port_aid
@|fsi""")
p.dit("b_po_ok","""
~|.6
*|Le sixième portrait se tait. Tout le couloir se tait.
@|son ouvre
*|Au bout, la porte verte s'ouvre d'un doigt.
B|Il en manque une. La dernière phrase du dîner.
~|.8
@|son souffle
V|Bonsoir.
@|marque port_ok""")
p.dit("b_jarf","""
*|Une porte verte. Pas de serrure, pas de poignée. Seulement six petits trous.
B|Six trous, sept portraits. Il y en a un de trop.
B|Ils répètent le dîner. Si je les touche dans l'ordre…""")
o=p.mur("console","D",9.0,vase=False)
p.obj(o,"Lire le menu du dîner","b_menu","""
*|Le menu, de la main d'Elior. Au dos, Blue a noté la soirée en six lignes.
*|« 1. Niko compte les assiettes. 2. Elior râle. 3. Papa se fait pardonner. »
*|« 4. Je préviens Niko. 5. On trinque à lui. 6. Le noir, papa se lève. »
B|C'est mon écriture. Je n'ai rien écrit ce soir.
@|marque menu
@|son crayon""")
o=p.mur("glace","D",10.3,rec=.01,w=.8,h=1.0,y=1.0); p.models["drap"]=(lambda m:(boite(-.46,.92,.03,.46,2.12,.09,"tissu",(.80,.79,.75),m),m)[1])(M()).contour(.008); x,z,ry=p.pos("D",10.3); p.dec.append(("drap",x,0,z,ry,"!photo3"))
p.obj(o,"Soulever le drap","b_drap","""
@|si !photo3
*|Un dernier cadre, caché sous un drap. Il est plus récent que les autres.
@|son bois
@|marque photo3
@|photo 0
~|1.6
*|C'est la photo de la cheminée. Celle de ce soir.
B|Qui c'est, déjà ?
~|1.2
B|… Quelqu'un était avec nous. Depuis le début.
@|stop
@|fsi
@|photo 1
~|1.8
@|si !photo3b
*|La même photo. Sauf qu'il y a quelqu'un, maintenant. Juste derrière.
@|peur blue 3
B|(à toi) Ne te retourne pas.
@|marque photo3b
@|sinon
*|L'ombre s'est un peu rapprochée.
@|fsi""")
# ---------------------------------------------------------------- le jardin d'hiver
p=Piece("b_jar","Le jardin d'hiver",9,9,h=4.5,papier=("vitre",(.60,.74,.70)),bas=("pierre",(.40,.46,.42)),sol=("pierre",(.42,.48,.44)),amb=(.19,.25,.25),lam=(.60,.80,.56),son="s_eau")
p.porte("s","F",0,"b_por:jar","Revenir aux portraits",col=(.22,.36,.26)); p.lampe("G",2.0); p.lampe("D",7.0); p.lustre(0,4.5,.5,7)
p.decor("font",MEU["fontaine"][0]().contour(.010),0,0,3.3,0,"!fond_vu"); p.decor("fontv",MEU["fontaine"][0](eau=None).contour(.010),0,0,3.3,0,"fond_vu"); p.obst.append((-1.4,3.1,1.4,5.9,.6))
ST=((-2.9,2.6,2,"la fontaine, dos à la porte",0),(2.9,2.6,1,"la statue d'en face",0),(2.9,6.6,3,"la verrière, à droite du chemin",0),(-2.9,6.6,0,"la porte d'entrée",1))
for i,(x,z,k,_,_) in enumerate(ST):
    p.models["statue"]=MEU["statue"][0]().contour(.010); p.obst.append((x-.62,z-.62,x+.62,z+.62,2.0))
    for j in range(4): a=j*math.pi/2; p.dec.append(("statue",x-.4*math.sin(a),0,z-.4*math.cos(a),a,"!avant,st%d_%d"%(i,j)))
    a=k*math.pi/2; p.dec.append(("statue",x-.4*math.sin(a),0,z-.4*math.cos(a),a,"avant"))
VERS={0:"vers le fond du jardin",1:"vers la gauche, en entrant",2:"vers la porte d'entrée",3:"vers la droite, en entrant"}
NOMS=("La statue au livre","La statue à l'oiseau","La statue au masque","La statue à la clé")
for i,(x,z,k,_,_) in enumerate(ST):
    p.obj(dict(x=x*.68,z=z,lx=x,ly=1.3,lz=z,ry=0),"Tourner la statue","b_st%d"%i,"""
@|si avant
*|%s. Avant, son bras montrait %s.
@|marque st_vu%d
@|stop
@|fsi
@|si grille3
*|%s ne bouge plus. Elle est à sa place.
@|stop
@|fsi
@|cycle st%d 4
@|son chaise
*|%s pivote d'un quart de tour.
%s@|saute b_st_fin"""%(NOMS[i],VERS[k].replace("vers ",""),i,NOMS[i],i,NOMS[i],"".join("@|si st%d_%d\n*|Son bras montre maintenant %s.\n@|fsi\n"%(i,j,VERS[j].replace("vers ","")) for j in range(4))))
p.dit("b_st_fin","""
@|si st0_%d,st1_%d,st2_%d,st3_%d
~|.5
@|son ouvre
*|Les quatre statues montrent leur place d'avant. Quelque chose se débloque sous l'eau.
@|marque stat_ok
@|si fond_vu
@|saute b_grille
@|fsi
@|fsi"""%tuple(s[2] for s in ST))
o=dict(x=0,z=2.55,lx=0,ly=.5,lz=4.4,ry=0)
p.obj(o,"Regarder la fontaine","b_font","""
@|si grille3
*|Au fond du bassin vide, une bouche d'air. La grille est ouverte.
B|Niko ? Par ici.
@|stop
@|fsi
@|si fond_vu
*|Le bassin est vide. Au fond, une grille, tenue par quatre crochets de pierre.
B|Un crochet par statue. Elles ont dû bouger.
@|si avant
B|Avant, elles ne regardaient pas du même côté.
@|fsi
@|stop
@|fsi
@|si i_robi
*|La clé de laiton va sur le robinet. Un quart de tour. L'eau descend.
@|son eau
@|efface i_robi
@|marque fond_vu
*|Au fond, il y a une grille d'aération.
@|si stat_ok
@|saute b_grille
@|fsi
B|Quatre crochets de pierre la tiennent. Un par statue.
@|stop
@|fsi
*|Une fontaine pleine d'eau verte. Le robinet n'a plus de clé.
B|Il y a quelque chose au fond. Il faudrait la vider.
@|si !appel3
B|Un robinet sans clé… Niko trouve toujours des clés.
@|fsi
@|marque font_vu""")
p.dit("b_grille","""
~|.6
@|son bois
*|Les quatre crochets s'écartent. La grille s'ouvre sur un conduit noir.
@|marque grille3
@|cam blue
B|C'est trop étroit pour moi. Pour lui aussi.
~|1
B|Niko ? Si tu m'entends, suis l'air. Suis le bruit de l'eau.
~|1.4
@|son miaule
@|peur blue 1.5
*|Très loin dans le mur, quelque chose répond. Ce n'est pas une voix.
@|marque c3_niko""")
for i,(x,z,ry) in enumerate(((-3.6,8.3,math.pi),(0,8.5,math.pi),(3.7,8.3,math.pi),(-4.2,4.6,math.pi/2),(4.2,4.6,-math.pi/2))): p.pose("plante",x,z,ry,gr=i+2)
o=p.mur("buisson","G",.95,rec=.15); p.cache(o,"Se cacher dans les plantes")
o=p.mur("fauteuil_m","D",1.0)
p.obj(o,"Regarder le petit banc","b_banc","""
@|si avant
*|Avant, il y avait deux tasses. Une grande, une toute petite.
B|Je venais ici tout seul.
~|.8
B|… Alors pourquoi il y a un trou dans l'image, et pas deux ?
@|marque pap2
@|sinon
@|si pa_o
*|Un banc de jardin. Quelqu'un a gravé un B, un tiret, et rien.
@|sinon
*|Un papier, plié dans la mousse : « dors bien ».
B|C'est ce que papa a dit à Niko, avant de monter.
@|marque pa_o
@|son crayon
@|fsi
@|fsi""")
# ---------------------------------------------------------------- Niko
p=Piece("n_mur","La chambre murée",5,5,papier=(.34,.30,.26),bas=("bois",(.26,.19,.15)),sol=("bois",(.36,.27,.21)),amb=(.135,.13,.165),lam=(.70,.48,.28),son="s_souffle")
petite(p,"g","A",1.4,"n_co1:mur","La bouche d'air",cond="chat",refus="n_grille")
o=p.mur("table","D",2.4); p.bougie(1.95,.79,2.4,ray=3.4)
p.decor("ferme",MEU["bouche"][0]().contour(.006),1.4,0,4.97,math.pi,"!grille_n"); oh(p,o,"Regarder la bougie","n_bougie","""
*|Une bougie, presque neuve. Quelqu'un l'a allumée avant que Niko arrive.
N|Une pièce sans porte. Une bougie allumée. Tout va bien. Je respire.
N|Je respire beaucoup, même.""")
q=M(); [boite(-.55+(i%3)*.38-(.19 if (i//3)%2 else 0),.9+(i//3)*.17,0,-.55+(i%3)*.38+.36-(.19 if (i//3)%2 else 0),1.05+(i//3)*.17,.05,"brique",coul((.52,.32,.25),.8+.1*(i%4)),q) for i in range(24)]; met(p.S,q,-2.5,0,1.8,math.pi/2,.006)
oh(p,dict(x=-1.9,z=1.8,lx=-2.5,ly=1.4,lz=1.8,ry=0),"Toucher les briques","n_briques","""
*|Une porte murée. Les briques sont vieilles, le mortier est frais.
N|Je ne supporte pas d'être enfermé. Je le dis au cas où ça intéresserait quelqu'un.
~|1
@|son souffle
N|Quelqu'un d'autre.""")
o=p.mur("coffre_m","F",1.7)
oh(p,o,"Crocheter la malle","n_malle","""
@|si malle
*|La malle est ouverte. Des vêtements d'enfant, des cubes, un seau de plage.
@|stop
@|fsi
*|Une malle d'enfant. Quatre goupilles, bien graissées.
N|Bonsoir, toi. On va faire ça doucement.
@|crochete n_malle_ok""")
p.dit("n_malle_ok","""
@|son ouvre
*|Des vêtements d'enfant, un seau de plage, et une grande cuillère tordue.
N|Une cuillère. J'ai ouvert des banques avec moins que ça.
N|Non. C'est faux. Mais ça me rassure de le dire.
@|marque malle
@|marque i_cuil""")
oh(p,dict(x=0,z=.62,lx=0,ly=1.2,lz=0,ry=0),"Écouter la cloison","n_cloison","""
@|si !n_ec1
@|marque n_ec1
@|son voix
Y|Je suis là ! Tu es où ?
N|Blue ! Je suis là aussi ! Enfin, de l'autre côté de là !
~|1.2
@|son voix
Y|Je suis là ! Tu es où ?
@|peur niko 2
N|… Tu l'as déjà dit. Exactement comme ça.
*|Niko recule d'un pas, très poliment.
N|Bonne soirée, alors.
@|stop
@|fsi
@|si malle,!n_ec3
@|marque n_ec3
N|Blue ? J'ai mis le pied dans un seau. Le seau a gagné.
~|1.4
@|son voix
Y|Quel genre de seau ?
N|(tout bas) Ça, il ne l'a jamais dit. Personne n'a jamais dit ça.
N|Blue ! C'est toi ? Dis quelque chose que tu ne dis jamais !
~|1
B|… J'ai peur.
@|face niko 0
~|1.2
N|D'accord. C'est toi.
*|Au fond du seau, il y avait une clé de laiton. Niko la glisse sous la plinthe.
@|son cles
@|stop
@|fsi
@|son voix
Y|Ça cache des lits.
N|Tu me l'as déjà faite, celle-là. Bonne soirée.""")
o=p.mur("lit","G",3.6,c=(.44,.36,.30)); 
oh(p,dict(o,x=-.35,z=3.6),"Regarder sous le lit","n_lit","""
@|si pa_p
*|De la poussière, et la trace d'un enfant qui s'y est caché.
@|sinon
*|Sous le lit, un dessin plié en quatre. Et un petit papier : « bonsoir madame ».
*|Le dessin montre deux bonshommes. Le deuxième n'a pas de visage.
N|Il n'est pas fini. Voilà. C'est un dessin pas fini. Et le papier, c'est moi.
@|marque pa_p
@|son crayon
@|fsi""")
p.dit("n_grille","""
@|si grille_n
*|Le conduit fait la largeur d'une épaule. D'une seule.
N|Je sais. Je sais ce que je dois faire. Laisse-moi trois secondes. (X)
@|stop
@|fsi
@|si !i_cuil
*|Une bouche d'air, vissée au mur. Un filet d'air froid, qui sent la mousse et l'eau.
N|Quatre vis. Il me faudrait quelque chose de plat. Je n'ai que des choses pointues.
@|marque n_gvu
@|stop
@|fsi
*|La cuillère entre dans la première vis. Puis la deuxième. La troisième grince.
@|son accroche
~|.6
@|son pas
~|1
@|son pas
@|peur niko 4
*|Des pas. Pas dans le couloir. Dans le mur.
N|(tout bas) Elle suit la lumière. La bougie. La bougie, la bougie, la bougie.
@|souffle n_noir""")
p.dit("n_noir","""
@|efface i_cuil
@|marque grille_n
@|marque n_nuit
@|son souffle
*|Le noir. Les pas s'arrêtent. Juste derrière les briques.
~|1.4
@|son voix
Y|Niko ?
*|Niko ne répond pas. Il se tient les mains, très fort.
~|1.2
@|son pas
~|1
*|Les pas repartent. La quatrième vis tombe toute seule.
@|cam niko
N|C'est trop étroit. C'est beaucoup trop étroit pour moi.
~|.8
N|Pour moi comme ça.
~|1
N|Personne ne regarde ? … Mauvais choix de mots.
@|chat 1
~|1.6
@|face niko 0
*|Il n'y a plus de Niko. Il y a un chat noir, avec une clé claire sur le poitrail.
@|son miaule
@|marque c3_chat""")
def conduit(id,nom,d): return Piece(id,nom,1.5,d,h=1.2,papier=("metal",(.30,.30,.34)),bas=("metal",(.26,.26,.30)),sol=("metal",(.30,.30,.33)),amb=(.17,.17,.22),lam=(.5,.6,.8),couloir=True,son="s_vent")
p=conduit("n_co1","Le conduit",8); [p.lum.append(((0,.8,z),(.50,.60,.86),3.0)) for z in(1,4.2,7)]
petite(p,"mur","F",0,"n_mur:g","La chambre murée"); petite(p,"ve","G",3.5,"n_ve:g","Une grille, à droite"); petite(p,"co2","A",0,"n_co2:co1","Continuer dans le conduit",cond="ve_vu",refus="n_co1f")
p.obj(dict(x=.3,z=5.6,lx=.75,ly=.4,lz=5.6,ry=0),"Regarder par la fente","n_fente","""
*|Une fente, sur le couloir des invités. Il y a quelqu'un, debout contre la cloison.
~|.8
*|Pas quelqu'un. Un creux dans l'ombre, à hauteur d'homme. Il parle au papier peint.
W|Blue ? Rassure-moi.
~|1
*|C'est la voix de Niko. Avec le tremblement au bon endroit.
@|peur niko 3
*|Le chat a les oreilles à plat. Il recule sans un bruit.
@|marque fente""",r=.6)
p.dit("n_co1f","""
*|L'air vient de là. Mais à droite, derrière la grille, ça sent la graisse.
*|Autant savoir ce qu'il y a, avant d'aller plus loin.""")
p.dit("ent_n_co1","""
*|Le conduit sent la rouille. Pour un chat, c'est presque un couloir.""")
p=Piece("n_ve","Le vestiaire",5.5,5,papier=(.36,.34,.42),tapis=(1.2,1,4,(.26,.22,.34)),amb=AMB3,son="s_linge")
petite(p,"g","F",1.6,"n_co1:ve","Le conduit",cond="chat",refus="n_trop"); p.lampe("F",-.6,.9); p.lampe("D",3.6,.6)
p.dit("n_trop","""
N|Trop étroit. Pour moi comme ça. (X)""")
p.dit("ent_n_ve","""
@|marque ve_vu
*|Le vestiaire des invités. La vraie porte est murée, elle aussi.""")
o=p.mur("penderie","G",2.6,r=9); p.cache(o,"Se cacher entre les manteaux")
o2=p.mur("armoire","A",-1.6,c=(.36,.28,.34))
oh(p,o2,"Fouiller le manteau oublié","n_manteau","""
*|Un seul manteau, trop petit pour un adulte. Dans la poche, un ticket déchiré : « 3 _ 7 ».
N|Il manque le milieu. Il manque toujours le milieu.
@|marque tick_a
@|son crayon""")
o=p.mur("casiers","A",1.0)
oh(p,o,"Ouvrir un casier","n_casier","""
@|si casier
*|Le casier 317 est ouvert et vide.
@|stop
@|fsi
*|Des dizaines de petits casiers. Un seul cadran, à trois chiffres.
@|si tick_a,tick_b
N|Trois, un, sept.
@|sinon
N|Il me faut le numéro complet. Il doit être sur un ticket.
@|fsi
@|marque cas_vu
@|code 3 317 n_cas_ok n_cas_ko""")
p.dit("n_cas_ko","""
@|son accroche
N|Vide. Celui-là était vide.""")
p.dit("n_cas_ok","""
@|son ouvre
*|Dans le casier 317, une roue dentée enveloppée dans un gant d'enfant.
N|Une roue. Ça vient d'une grosse machine. Ou d'une très grosse horloge.
@|marque casier
@|marque i_roue
@|son cles""")
o=p.mur("fauteuil_m","D",2.0)
oh(p,o,"Soulever le coussin","n_banc","""
*|Sous le coussin, l'autre moitié du ticket : « 1 ». Et le nom du client : « B. ».
N|B. comme Blue. Il avait quel âge, quand il laissait son manteau ici ?
@|si !pa_q
*|Et un petit papier : « c'est toujours moi ».
@|marque pa_q
@|fsi
@|marque tick_b
@|son crayon""")
p=conduit("n_co2","Le grand conduit",10); [p.lum.append(((0,.8,z),(.50,.60,.86),3.0)) for z in(1,4,7)]; p.lum.append(((0,.7,9.3),(.36,.62,.44),3.0))
petite(p,"co1","F",0,"n_co1:co2","Revenir en arrière"); petite(p,"ma","D",3.5,"n_ma:g","Une grille, à gauche"); petite(p,"jar","A",0,"n_l1:re","Le bout du conduit",cond="mach_ok",refus="n_jarf")
p.decor("ferme",MEU["bouche"][0]().contour(.006),0,0,9.96,math.pi,"!mach_ok")
p.dit("n_jarf","""
*|Au bout, une lumière verte et une odeur de mousse. Une plaque de fer barre le conduit.
*|Elle tient à une chaîne, qui part vers la grille de gauche.
@|marque plaque3""")
p.dit("ent_n_co2","""
*|Un courant d'air, plus fort. Quelque part devant, de l'eau coule.""")
p.dit("fuite3","""
@|si fuite_vu
@|sinon
*|Derrière, dans le conduit, quelque chose vient d'entrer. Quelque chose de trop grand.
*|(Cours !)
@|marque fuite_vu
@|fsi
@|vient 6.5""")
p=Piece("n_ma","La machinerie",7,6,h=3.4,papier=("brique",(.36,.28,.26)),bas=("brique",(.30,.24,.22)),sol=("bois",(.34,.26,.20)),amb=AMB3,lam=(.92,.62,.32),son="s_tic")
petite(p,"g","F",2.0,"n_co2:ma","Le conduit",cond="chat",refus="n_trop"); p.lustre(0,3,.7,6.5); p.lampe("G",4.6,.7)
p.dit("ent_n_ma","""
*|Des roues, des chaînes, des contrepoids. Toute la pièce respire.
*|C'est elle qui déplace les murs. Et quelqu'un la remonte, tous les jours.""")
o=p.mur("rouages","A",0,cond="!mach_ok",c=(.40,.32,.24)); p.mur("rouages","A",0,cond="mach_ok",c=(.60,.46,.26)); p.mur("rouages","G",2.8)
oh(p,o,"Regarder les roues","n_roues","""
@|si roue_ok
*|La roue tourne avec les autres. Les quatre leviers sont libres.
@|stop
@|fsi
@|si i_roue
*|La roue du casier va sur l'axe vide. Elle s'y met toute seule, presque contente.
@|son monte
N|Voilà. Tu étais en vacances, hein ?
@|efface i_roue
@|marque roue_ok
@|stop
@|fsi
*|Un axe vide, au milieu de la machine. Il manque une roue. Les leviers sont bloqués.
N|Elle a été enlevée proprement. Et rangée quelque part, à un numéro.
@|marque roue_vu""")
LEV=((-1.9,"rouge",(.70,.20,.18),3,"trois","son tic"),(-.65,"bleu",(.22,.36,.70),1,"un",""),(.65,"jaune",(.80,.66,.22),4,"quatre",""),(1.9,"vert",(.24,.56,.30),2,"deux",""))
for i,(x,nom,c,n,mot,_) in enumerate(LEV):
    p.decor("lev%d"%i,MEU["levier"][0](True,c).contour(.008),x,0,3.0,math.pi,"!lv%d"%i); p.decor("lvb%d"%i,MEU["levier"][0](False,c).contour(.008),x,0,3.0,math.pi,"lv%d"%i); p.obst.append((x-.36,2.42,x+.36,3.24,1.0))
    oh(p,dict(x=x,z=2.2,lx=x,ly=.8,lz=2.9,ry=0),"Le levier "+nom,"n_lev%d"%i,"""
@|si mach_ok
*|Le levier %s est baissé. Il est encore tiède.
@|stop
@|fsi
@|si !roue_ok
*|Le levier %s est bloqué. Il manque quelque chose à la machine.
@|stop
@|fsi
*|Un levier %s. Niko pose l'oreille dessus.
%s*|%s, puis le silence.
>n_tire%d|Tirer le levier
>-|Laisser"""%(nom,nom,nom,"@|son tic\n~|.35\n"*n,{1:"Un seul cliquetis",2:"Deux cliquetis",3:"Trois cliquetis",4:"Quatre cliquetis"}[n],i),r=.62)
    p.dit("n_tire%d"%i,"@|marque lv%d\n@|son accroche\n@|suite lev %d 1234 n_lev_ok n_lev_ko"%(i,n))
p.dit("n_lev_ko","""
@|son claque
@|efface lv0
@|efface lv1
@|efface lv2
@|efface lv3
*|Les leviers remontent tous d'un coup.
@|si !lev_aid
N|D'accord. Dans l'ordre. Mais quel ordre ? Ils ne font pas le même bruit.
@|marque lev_aid
@|fsi""")
p.dit("n_lev_ok","""
~|.4
@|son chaise
*|La machine se réveille. Partout dans la maison, des murs reculent.
@|son monte
*|Au loin, une plaque de fer tombe dans le conduit.
@|marque mach_ok
N|J'ai ouvert une maison. Une maison entière. Il faut que je le dise à Blue.
~|1
@|son pas
@|peur niko 4
N|… Et j'ai fait beaucoup de bruit.
@|vient 9""")
o=p.mur("etagere","D",4.4,quoi="caisses")
oh(p,o,"Lire le carnet d'entretien","n_carnet","""
*|Un carnet de graissage, tenu par Angel. « Un cliquetis d'abord, quatre à la fin. »
*|« Ne plus la laisser jouer avec les cloisons. »
N|« La » ? La laisser ? Qui, la ?
@|si !pa_r
*|Un petit papier sert de marque-page : « la maison ». Rien d'autre.
@|marque pa_r
@|fsi
@|marque ordre4
@|son crayon""")
o=p.mur("rideau","G",5.0,c=(.30,.26,.24)); p.cache(o,"Se cacher derrière la bâche")
# ---------------------------------------------------------------- scènes
dit("ent_b_cou","""
@|marque c3_deb
@|la niko 0.35 1.3
@|la blue -0.2 3.3
@|regarde niko blue
@|regarde blue niko
@|vue 0.7 1.75 5.6 -0.1 1.2 1.2
~|1.4
*|Le noir est retombé, puis la lumière est revenue. Ailleurs.
@|cam niko
N|Quatre portes. Un tapis propre. Une lampe qui marche. Ça cache quelque chose.
@|cam blue
B|Ça cache des lits. Ce sont les vraies chambres d'amis, cette fois.
@|cam niko
N|Blue. Si on se perd…
@|cam blue
B|On ne va pas se perdre. C'est un couloir.
@|vue 0.7 1.75 5.6 -0.1 1.2 1.2
@|son chaise
@|marque c3_clois
@|peur niko 4
N|Blue ?
~|2.2
@|efface_niko
@|cam blue
B|Niko !
@|tourne blue 0 2
@|vue 0.8 1.7 5.2 -0.1 1.2 2
*|Il frappe. Le mur sonne plein, comme s'il était là depuis toujours.
~|1.2
@|son voix
W|Blue ? Rassure-moi.
@|cam blue
B|Je suis là ! Tu es où ?
~|.8
@|son voix
W|Rassure-moi. Rassure-moi. Tu t'y feras.
~|1.4
*|Blue retire sa main du mur.
B|(tout bas) Ça, c'est moi qui l'ai dit. À table.""")
dit("rencontre","""
@|marque rode3
@|creux 0 11.4 3.14
@|tourne blue 0 11
@|vue -0.5 1.6 5.6 0.1 1.35 11.2
~|1.8
*|Au bout du couloir, il y a quelqu'un.
@|cam blue
B|Niko ?
@|vue 0.5 1.5 7.6 0 1.45 11.4
~|.8
*|Un creux dans l'ombre, à hauteur d'homme. Il n'a pas de visage. Il écoute.
@|penche 1
~|1.8
@|son voix
V|Niko ?
@|cam blue
@|peur blue 4
~|1
*|C'était la voix de Blue. Le même mot, le même souffle, juste après.
B|(tout bas) Ne parle plus. Ne parle plus.
@|vue -0.5 1.6 5.6 0.1 1.35 11.2
@|son coupure
@|creuxoff
~|1
*|La lampe cligne. Il n'y a plus personne. Mais les pas, eux, approchent.
@|vient 9""")
dit("ent_n_mur","""
@|la niko 0.5 2.2
@|tourne niko 1.4 5
@|vue 1.6 1.7 0.9 -0.4 1.1 3.4
~|1.6
*|De l'autre côté de la cloison. Une demi-heure plus tôt.
@|cam niko
N|Blue ?
~|.8
N|Blue. Rassure-moi. Enfin, reviens d'abord. Rassure-moi après.
@|vue 1.6 1.7 0.9 -0.4 1.1 3.4
*|Pas de porte. Pas de fenêtre. Quatre murs, et l'un d'eux sent la mousse.
@|cam niko
N|Bon. J'ai une bougie, un seau et mes deux mains. J'ai connu pire.
~|.6
N|Non. Je n'ai pas connu pire.""")
dit("ent_b_jar","""
@|marque st0_0
@|marque st1_0
@|marque st2_0
@|marque st3_1
@|vue 0 2.6 0.7 0 1.0 5
~|1.6
*|Une verrière, de la pluie, et des plantes que personne n'arrose. Elles vont très bien.
@|cam blue
B|Il y a une bouche d'air, quelque part. Je la sens.""")
dit("retrouve","""
@|la blue 0.5 1.7
@|tourne blue 0 3
@|vue -1.7 1.0 0.8 0.2 0.75 2.4
@|la niko -0.1 2.6
@|regarde niko blue
~|1.4
@|son miaule
*|Un chat noir sort du bassin, s'assoit, et fait comme si tout était prévu.
@|cam blue
B|… Niko ?
@|vue -0.38 0.50 1.42 0.0 0.40 2.6
*|Le chat a une clé claire sur le poitrail. L'anneau est en haut.
@|cam blue
B|Je peux te caresser ?
@|vue -0.38 0.50 1.42 0.0 0.40 2.6
~|2.6
*|Le chat le fixe. Longtemps.
~|1.6
*|Puis il baisse la tête.
@|vue -1.5 1.2 1.0 0.2 0.7 2.3
~|1.8
@|son ronron
~|2.4
@|chat 0
@|vue -1.6 1.5 0.9 0.2 1.15 2.3
~|1.6
@|cam niko
N|On n'en parle à personne.
@|cam blue
B|À personne.
@|note 28
@|vue 1.9 1.5 0.9 0.1 1.2 2.6
~|1.8
@|son voix
V|Personne ?
@|peur niko 4
@|peur blue 2
@|cam niko
~|1
N|(tout bas) C'était loin.
@|cam blue
B|(tout bas) Elle a répondu. On a dit un mot, et elle a répondu.
@|cam niko
N|(tout bas) Quel mot ?
@|cam blue
~|1.2
B|(tout bas) Je ne sais pas. On en a dit plusieurs.
@|vue -1.4 1.9 0.9 1.0 1.15 7
~|1.4
@|son souffle
@|creux 1.2 7.4 3.5
~|0.8
@|eclair
@|son tonnerre
~|0.9
@|penche 1
~|1.1
@|eclair
~|1.0
@|cam niko
N|Ce mur-là, derrière toi. Il n'y avait pas de porte, tout à l'heure.
@|cam blue
B|Cours.
@|noir 1
@|son coupure
~|1.2""")
dit("pris_b","""
@|cam blue
@|si pris_b
B|(tout bas) Encore. Elle me remet au début, comme un livre.
@|sinon
B|(tout bas) Elle ne m'a pas touché. Elle m'a… rangé.
B|(tout bas) Et elle a dit ça gentiment.
@|marque pris_b
@|fsi""")
dit("pris_n","""
@|si chat
*|Le chat se retrouve plus loin, le poil hérissé, très vexé.
@|sinon
N|D'accord. D'accord. On recommence. Tout va bien. Je souris.
@|fsi""")
dit("aide_b","""
@|cam blue
@|si grille3
B|La grille est ouverte. Il faut que Niko la trouve.
@|stop
@|fsi
@|si !c3_piege
B|Sa voix venait de la chambre du fond.
@|stop
@|fsi
@|si fond_vu
B|Quatre statues, quatre crochets. Je touche les murs, je regarde où elles pointaient avant…
B|… et je les tourne pareil. (X, puis A devant chaque statue.)
@|stop
@|fsi
@|si port_ok
@|si !appel3
B|Il me faut une clé pour ce robinet. Niko est toujours derrière la cloison des invités.
B|Je n'y réponds que si la phrase est nouvelle.
@|stop
@|fsi
B|J'ai la clé de laiton. La fontaine du jardin d'hiver.
@|stop
@|fsi
@|si por_ouv
@|si menu
B|Niko, Elior, papa, moi, le toast, le noir. Je touche les portraits dans cet ordre.
@|sinon
B|Les portraits rejouent le dîner. Il y a le menu, sur la console, un peu plus loin.
@|fsi
@|stop
@|fsi
@|si coff_vu
@|si !heure4
B|L'heure de la chambre verte. Celle d'avant : je touche les murs, puis je lis la pendule. (X)
@|stop
@|fsi
@|si !lits2
B|Les lits de la chambre grise. Combien il y en avait, avant ? (X)
@|stop
@|fsi
@|si !num6
B|Le numéro de la chambre du fond. La plaque, dans le couloir, à côté de sa porte. (X)
@|stop
@|fsi
B|Quatre heures, deux lits, chambre six. Le coffret est à la buanderie.
@|stop
@|fsi
@|si !b_pf
B|Au bout du couloir, il y a la porte aux portraits. Après, le jardin d'hiver.
@|stop
@|fsi
B|La clé des portraits est dans un coffret, avec le linge. À la buanderie.""")
dit("aide_n","""
@|si chat
*|Le chat réfléchit. Il regarde vers l'endroit d'où vient l'air.
@|sinon
@|cam niko
@|fsi
@|si van_ok
N|Le conduit du fond est vide. Mouillé, mais vide. En chat.
@|stop
@|fsi
@|si ent_n_cel
@|si plan3
N|Chaque vanne à l'opposé du plan : rouge en bas, bleue et jaune à gauche.
@|sinon
N|Le conduit du fond est plein d'eau. Il y a trois vannes, et un plan sur le mur d'en face.
@|fsi
@|stop
@|fsi
@|si lab_vu
N|Trois passages. Deux voix répètent. La vraie, c'est celle qui dit du neuf.
@|stop
@|fsi
@|si mach_ok
N|La plaque est tombée. Le bout du grand conduit. En chat, et vite.
@|stop
@|fsi
@|si roue_ok
@|si ordre4
N|Un cliquetis d'abord, quatre à la fin. Je les écoute, puis je tire dans l'ordre.
@|sinon
N|Quatre leviers, quatre bruits. Il y a un carnet, sur l'étagère de la machinerie.
@|fsi
@|stop
@|fsi
@|si i_roue
N|Une roue dentée. Il y a une odeur de graisse, dans le grand conduit, à gauche.
@|stop
@|fsi
@|si ve_vu
@|si !tick_a
N|Un casier, donc un ticket. Il est dans un manteau. Au vestiaire, dans l'armoire.
@|stop
@|fsi
@|si !tick_b
N|Il me manque la moitié du ticket. Quelqu'un s'est assis dessus. Le fauteuil.
@|stop
@|fsi
N|Trois, un, sept. Les casiers du vestiaire.
@|stop
@|fsi
@|si grille_n
N|Le conduit. En chat. Et la première grille à droite. (X)
@|stop
@|fsi
@|si i_cuil
N|La cuillère. Les vis de la bouche d'air.
@|stop
@|fsi
N|La bouche d'air est vissée. Il y a peut-être un outil dans la malle.""")
dit("buts_b","""
!c3_piege|Va voir la chambre du fond.
fond_vu|Tourne les statues comme avant (X).
port_ok,!appel3|Écoute la cloison des invités.
port_ok|Vide la fontaine.
por_ouv|Touche les portraits dans l'ordre.
coff_vu,!heure4|Chambre verte : l'heure d'avant (X).
coff_vu,!lits2|Chambre grise : les lits d'avant (X).
coff_vu,!num6|Couloir : la plaque d'avant (X).
coff_vu|Ouvre le coffret : 3 chiffres.
b_pf|Trouve le coffret, à la buanderie.
-|Va au bout du couloir.""")
dit("buts_n","""
van_ok|En chat (X), le conduit du fond.
ent_n_cel,eau_vu|Règle les trois vannes.
ent_n_cel|Trouve un autre conduit, au fond.
lab_vu|Suis la voix qui dit du neuf.
mach_ok|En chat (X), au bout du conduit.
roue_ok|Écoute, puis tire les 4 leviers.
i_roue|Pose la roue à la machinerie.
ve_vu,!tick_a|Vestiaire : trouve un ticket.
ve_vu,!tick_b|Vestiaire : l'autre moitié du ticket.
ve_vu|Ouvre le casier.
ent_n_co1,!ve_vu|Passe la grille, à droite.
c3_chat|En chat (X), entre dans le conduit.
i_cuil|Dévisse la bouche d'air.
-|Trouve comment sortir.""")

def plus(id,t): i=[k for k,(a,_) in enumerate(TEXTES) if a==id][0]; TEXTES[i]=(id,TEXTES[i][1].rstrip()+"\n"+t.strip())
plus("indices","""
sait_av|Blue touche les murs : la pièce d'avant (X).
coff_vu|Coffret : verte, grise, fond. Comme avant.
heure4|Chambre verte, avant : 4 heures.
lits2|Chambre grise, avant : 2 lits.
num6|Chambre du fond, avant : chambre six.
appel2|Elle répète. Le vrai Niko dit du neuf.
menu|Le dîner : Niko, Elior, papa, moi, toast, noir.
st_vu0|Le livre montrait la porte d'entrée.
st_vu1|L'oiseau montrait la gauche, en entrant.
st_vu2|Le masque montrait la droite, en entrant.
st_vu3|La clé montrait le fond du jardin.
tick_a|Ticket de vestiaire : 3 _ 7.
tick_b|Le bout qui manque : 1.
ordre4|Leviers : 1 cliquetis d'abord, 4 à la fin.
""")
plus("poches","""
i_robi|Blue : une clé de robinet, « jardin »
i_cuil|Niko : une cuillère tordue
i_roue|Niko : une roue dentée""")

exec(open(os.path.join(R,"outils/pieces4.py")).read())
# ---------------------------------------------------------------- Niko en chat, et Personne : un creux
def _chat():
    N,CT=(.135,.115,.165),(.34,.27,.40)
    q=M(); loft([(0,.07,.065,0,0),(.05,.112,.100,0,0),(.20,.104,.094,0,-.004),(.34,.104,.100,0,0),(.45,.086,.088,0,.012),(.50,.045,.05,0,.02)],.45,"blanc",N,m=q)
    c=M(); c.add(q,mat(0,.255,-.25,0,1,rx=math.pi/2)); loft([(.24,.060,.050,0,.17),(.36,.050,.045,0,.215)],.45,"blanc",N,m=c); c.contour(.007,CT)
    L=(.90,.86,.74); z=.268
    for a,b,d,e in((-.030,.262,.030,.274),(-.030,.310,.030,.322),(-.030,.262,-.018,.322),(.018,.262,.030,.322),(-.006,.185,.006,.262),(.006,.190,.028,.201),(.006,.214,.022,.225)): c.quad((a,b,z),(d,b,z),(d,e,z),(a,e,z),"blanc",L)
    t=M(); loft([(-.09,.05,.045,0,.03),(-.055,.105,.075,0,.01),(.02,.128,.085,0,0),(.09,.098,.068,0,-.005),(.115,.045,.035,0,-.01)],.45,"blanc",N,m=t)
    for k in(-1,1): cone(4,.050,.075,.195,"blanc",N,k*.080,-.01,r1=.004,m=t); cone(4,.028,.092,.170,"blanc",(.62,.36,.42),k*.080,.015,r1=.003,m=t)
    loft([(-.055,.034,.030,0,.075),(-.020,.030,.026,0,.080)],.45,"blanc",coul(N,1.35),m=t); t.contour(.007,CT)
    for k in(-1,1):
        x=k*.056; t.quad((x-.030,-.008,.090),(x+.030,-.008,.090),(x+.030,.050,.086),(x-.030,.050,.086),"blanc",(1.,.80,.30)); t.quad((x-.006,.002,.0925),(x+.006,.002,.0925),(x+.006,.040,.0885),(x-.006,.040,.0885),"blanc",(.05,.03,.06)); t.quad((x+k*.006,.026,.0935),(x+k*.006+.010,.026,.0935),(x+k*.006+.010,.036,.0925),(x+k*.006,.036,.0925),"blanc",(1,1,1))
    t.quad((-.011,-.022,.110),(.011,-.022,.110),(.011,-.012,.108),(-.011,-.012,.108),"blanc",(.86,.50,.54))
    p=M(); loft([(-.225,.030,.036,0,.008),(-.200,.030,.036,0,.008),(-.185,.022,.024,0,0),(0,.032,.034,0,0)],.45,"blanc",N,m=p); p.contour(.006,CT)
    k=M(); P=[(0,0),(.06,-.07),(.14,-.115),(.23,-.13),(.32,-.11),(.39,-.06)]; loft([(y,.022-.0016*i,.024-.0016*i,0,z) for i,(y,z) in enumerate(P)],.45,"blanc",N,m=k); k.contour(.006,CT)
    return c,t,p,k
def _creux():
    N,CT=(.004,.004,.010),(.17,.20,.31)
    c=M(); loft([(0,.20,.15,0,-.02),(.10,.17,.13,0,-.01),(.55,.15,.12,0,0),(.98,.17,.12,0,0),(1.30,.23,.13,0,0),(1.46,.24,.12,0,0),(1.54,.10,.08,0,0),(1.62,.06,.06,0,.01)],.45,"blanc",N,m=c)
    for k in(-1,1): q=M(); loft([(0,.035,.035,0,0),(.10,.045,.040,0,0),(.55,.040,.040,0,0),(.98,.055,.055,0,0)],.45,"blanc",N,m=q); c.add(q,mat(k*.27,.47,.03,0,1))
    c.contour(.010,CT)
    t=M(); loft([(0,.05,.06,0,.01),(.06,.10,.10,0,.01),(.17,.125,.12,0,0),(.27,.10,.10,0,-.01),(.33,.04,.05,0,-.01)],.45,"blanc",N,m=t); t.contour(.010,CT); return c,t
for n_,m_ in zip(("t_corps","t_tete","t_patte","t_queue","v_corps","v_tete"),_chat()+_creux()): MOD[n_]=m_
ecrit("m_ombre.bin",["t_corps","t_tete","t_patte","t_queue","v_corps","v_tete"])
