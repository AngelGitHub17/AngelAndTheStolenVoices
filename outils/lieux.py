#!/usr/bin/env python3
"""Pièces pilotées par des données : décor (romfs/l_*.bin), plan, portes et objets (romfs/lieux.txt), textes (romfs/textes2.txt).
Jeu et univers : DidiKaria. Une pièce se décrit dans outils/pieces.py ; rien à changer dans main.c pour en ajouter une."""
from modeles import *
import modeles as _m, collections
OR2,NOI,BL=(.80,.62,.30),(.06,.05,.06),(.92,.90,.86); BOI,BOI2=(.44,.27,.17),(.36,.21,.13)
# ---------------------------------------------------------------- meubles : le dos est en z=0, la face regarde z positif
MEU={}
def meuble_(larg,prof,haut):
    def deco(f): MEU[f.__name__]=(f,larg,prof,haut); return f
    return deco
def pieds(m,w,d0,d1,h,c=NOY,e=.03):
    for x in(-w/2+e*1.6,w/2-e*1.6):
        for z in(d0+e*1.6,d1-e*1.6): boite(x-e,0,z-e,x+e,h,z+e,"bois",c,m)
@meuble_(1.5,2.1,.6)
def lit(c=(.24,.30,.46)):
    m=M(); boite(-.78,0,0,.78,1.15,.08,"bois",BOI2,m,.8); boite(-.78,.12,.08,.78,.36,2.1,"bois",BOI,m,.8); boite(-.74,.36,.08,.74,.52,2.06,"tissu",BL,m,.7); boite(-.76,.40,.75,.76,.56,2.09,"tissu",c,m,.7); boite(-.76,.56,.75,.76,.58,1.0,"tissu",BL,m)
    for s in(-1,1): boite(s*.36-.28,.52,.12,s*.36+.28,.66,.48,"tissu",(.96,.94,.90),m)
    boite(-.78,0,2.06,.78,.62,2.14,"bois",BOI2,m,.8); return m
@meuble_(1.3,.62,2.2)
def armoire(ouverte=False,c=BOI):
    m=M(); boite(-.65,.08,0,.65,2.1,.56,"bois",c,m,.8); boite(-.70,2.1,0,.70,2.22,.62,"bois",BOI2,m); boite(-.68,0,0,.68,.1,.60,"bois",BOI2,m)
    if ouverte: m.quad((-.58,.14,.565),(.58,.14,.565),(.58,2.04,.565),(-.58,2.04,.565),"blanc",NOI)
    for s in(-1,1):
        q=M(); boite(-.31,.14,0,.31,2.04,.04,"bois",coul(c,1.1),q); boite(-.22,.24,.04,.22,.98,.055,"boiserie",coul(c,1.25),q); boite(-.22,1.10,.04,.22,1.94,.055,"boiserie",coul(c,1.25),q); boite(-s*.27-.02,1.0,.04,-s*.27+.02,1.12,.09,"metal",OR2,q)
        m.add(q,mat(s*.31,0,.56) if not ouverte else mat(s*.80,0,.80,s*1.1))
    return m
@meuble_(1.1,.5,.95)
def commode(n=3,c=BOI):
    m=M(); boite(-.55,.08,0,.55,.90,.46,"bois",c,m,.8); boite(-.58,.90,0,.58,.95,.50,"bois",BOI2,m); boite(-.53,0,.02,.53,.08,.44,"bois",NOY,m)
    for i in range(n):
        y0=.12+i*.77/n; y1=y0+.77/n-.04; boite(-.50,y0,.46,.50,y1,.485,"boiserie",coul(c,1.25),m)
        for x in(-.24,.24): boite(x-.05,(y0+y1)/2-.015,.485,x+.05,(y0+y1)/2+.015,.51,"metal",OR2,m)
    return m
@meuble_(.5,.42,.6)
def chevet():
    m=M(); boite(-.23,.24,0,.23,.58,.38,"bois",BOI,m); boite(-.26,.58,0,.26,.62,.42,"bois",BOI2,m); pieds(m,.46,0,.38,.24); boite(-.19,.32,.38,.19,.52,.395,"boiserie",coul(BOI,1.25),m); boite(-.04,.40,.395,.04,.43,.42,"metal",OR2,m); return m
@meuble_(1.7,.8,.8)
def bureau_m():
    m=M(); boite(-.85,.74,0,.85,.79,.8,"bois",BOI,m,.8); boite(-.80,.62,.05,.80,.74,.74,"bois",BOI2,m)
    for s in(-1,1):
        boite(min(s*.42,s*.80),0,.05,max(s*.42,s*.80),.62,.74,"bois",BOI2,m)
        for j in range(3): boite(min(s*.46,s*.76),.06+j*.19,.74,max(s*.46,s*.76),.22+j*.19,.76,"boiserie",coul(BOI,1.2),m); boite(s*.61-.04,.13+j*.19,.76,s*.61+.04,.15+j*.19,.785,"metal",OR2,m)
    boite(-.32,.79,.30,.06,.80,.62,"blanc",(.88,.82,.70),m); boite(.12,.79,.36,.32,.80,.62,"blanc",(.92,.88,.78),m); boite(-.70,.79,.22,-.44,.86,.42,"tissu",(.40,.14,.16),m); cone(8,.035,.79,.86,"blanc",(.10,.12,.20),.42,.30,r1=.03,m=m)
    return m
@meuble_(1.7,.36,2.3)
def livres_m(): return biblio()
@meuble_(.56,.56,1.0)
def chaise_m(): m=M(); m.add(chaise_(),mat(0,0,.26)); return m
@meuble_(.9,.9,1.0)
def fauteuil_m(c=1.7): m=M(); m.add(fauteuil(.62),mat(0,0,.44)); return m
@meuble_(1.9,.9,1.0)
def canape(): m=M(); m.add(fauteuil(1.5),mat(0,0,.44)); return m
@meuble_(1.55,1.35,1.35)
def piano_m():
    m=M(); N=(.10,.075,.085); boite(-.74,0,0,.74,1.28,.40,"bois",N,m,.8); boite(-.78,1.28,-.0,.78,1.33,.46,"bois",coul(N,1.6),m); boite(-.74,.62,.40,.74,.72,.72,"bois",N,m); boite(-.74,.72,.40,-.68,.84,.72,"bois",N,m); boite(.68,.72,.40,.74,.84,.72,"bois",N,m)
    boite(-.68,.72,.46,.68,.745,.70,"blanc",(.95,.93,.86),m)
    for i in range(28):
        if i%7 in(2,6): continue
        x=-.68+(i+1)*1.36/28; boite(x-.012,.745,.46,x+.012,.765,.61,"blanc",(.05,.05,.06),m)
    for s in(-1,1): boite(s*.66-.04,0,.62,s*.66+.04,.62,.70,"bois",N,m); boite(s*.48-.02,.98,.40,s*.48+.02,1.0,.52,"metal",OR2,m); cone(6,.02,1.0,1.10,"blanc",BL,s*.48,.50,r1=.02,m=m)
    boite(-.26,.86,.41,.26,1.18,.43,"blanc",(.88,.84,.74),m); boite(-.32,.42,.98,.32,.50,1.32,"tissu",VEL,m); pieds(m,.60,1.0,1.30,.42); return m
@meuble_(.9,.6,1.7)
def harpe(drap=True):
    m=M()
    if drap: loft([(0,.42,.30,0,.30),(.5,.36,.24,0,.30),(1.25,.26,.16,.04,.30),(1.62,.10,.08,.12,.30),(1.70,.03,.03,.14,.30)],.5,"tissu",(.80,.79,.76),m=m); return m
    loft([(0,.20,.16,0,.30),(.12,.16,.13,0,.30)],.5,"bois",OR2,m=m); loft([(.12,.05,.05,.34,.30),(1.62,.035,.035,.34,.30)],.4,"bois",(.86,.66,.28),m=m); loft([(.12,.09,.09,-.06,.30),(1.30,.05,.05,-.36,.30)],.4,"bois",(.60,.40,.20),m=m); boite(-.40,1.30,.26,.38,1.40,.34,"bois",(.86,.66,.28),m)
    for i in range(9): x=-.26+i*.065; boite(x-.003,.28+.0*i,.297,x+.003,1.32,.303,"blanc",(.92,.88,.70),m)
    return m
@meuble_(1.7,.8,.7)
def baignoire(eau=(.03,.03,.05)):
    m=M(); C=(.90,.89,.87); boite(-.82,.10,0,.82,.62,.10,"blanc",C,m); boite(-.82,.10,.64,.82,.62,.74,"blanc",C,m)
    for s in(-1,1): boite(min(s*.72,s*.82),.10,0,max(s*.72,s*.82),.62,.74,"blanc",C,m); boite(s*.66-.04,0,.10,s*.66+.04,.10,.18,"metal",OR2,m); boite(s*.66-.04,0,.56,s*.66+.04,.10,.64,"metal",OR2,m)
    m.quad((-.72,.14,.64),(.72,.14,.64),(.72,.14,.10),(-.72,.14,.10),"blanc",(.72,.70,.68))
    if eau: m.quad((-.72,.50,.64),(.72,.50,.64),(.72,.50,.10),(-.72,.50,.10),"blanc",eau)
    boite(.74,.62,.33,.80,.92,.39,"metal",OR2,m); boite(.56,.88,.34,.80,.92,.38,"metal",OR2,m); return m
@meuble_(.7,.5,1.0)
def lavabo():
    m=M(); C=(.92,.91,.89); loft([(0,.12,.10,0,.22),(.70,.09,.08,0,.20)],.5,"blanc",C,m=m); boite(-.32,.70,0,.32,.86,.46,"blanc",C,m); m.quad((-.24,.865,.40),(.24,.865,.40),(.24,.865,.10),(-.24,.865,.10),"blanc",(.70,.70,.70)); boite(-.02,.86,.03,.02,1.0,.07,"metal",OR2,m); boite(-.02,.98,.03,.02,1.0,.16,"metal",OR2,m); return m
@meuble_(.6,.7,1.0)
def cuvette():
    m=M(); C=(.92,.91,.89); loft([(0,.13,.16,0,.36),(.38,.20,.24,0,.38),(.42,.21,.26,0,.38)],.5,"blanc",C,m=m); boite(-.20,.42,.14,.20,.45,.62,"bois",BOI,m); boite(-.22,.44,0,.22,.86,.16,"blanc",C,m); return m
@meuble_(.7,.16,.9)
def pharmacie(y=1.25): m=M(); boite(-.32,y,0,.32,y+.70,.14,"blanc",(.84,.82,.76),m); m.quad((-.27,y+.05,.142),(.27,y+.05,.142),(.27,y+.65,.142),(-.27,y+.65,.142),"blanc",(.42,.48,.54)); boite(.28,y+.3,.14,.30,y+.4,.17,"metal",OR2,m); return m
@meuble_(1.0,.08,.9)
def glace(w=.7,h=1.0,y=1.05,c=(.40,.46,.52)): m=cadre_(w,h,"blanc",c,.08); q=M(); q.add(m,mat(0,y,0)); q.quad((-w*.3,y+h*.2,.034),(-w*.2,y+h*.2,.034),(w*.2,y+h*.85,.034),(w*.1,y+h*.85,.034),"blanc",coul(c,1.35)); return q
@meuble_(1.5,.45,2.0)
def etagere(quoi="bocaux",n=4):
    m=M(); r=random.Random(len(quoi)*7+n)
    for x in(-.72,.69): boite(x,0,0,x+.03,2.0,.40,"bois",BOI2,m)
    boite(-.72,0,0,.72,2.0,.02,"bois",coul(BOI2,.7),m)
    for j in range(n):
        y=.12+j*1.85/n; boite(-.72,y,0,.72,y+.03,.40,"bois",BOI,m); x=-.60
        while x<.60:
            if quoi=="bocaux": c=r.choice(((.62,.30,.22),(.66,.58,.40),(.36,.46,.40),(.70,.66,.60),(.44,.20,.30))); h=r.uniform(.16,.26); cone(7,.055,y+.03,y+.03+h,"blanc",c,x,.20,r1=.055,m=m,base=False); cone(7,.05,y+.03+h,y+.07+h,"tissu",(.86,.80,.70),x,.20,r1=.02,m=m,base=False); x+=r.uniform(.14,.20)
            elif quoi=="linge": h=r.choice((.10,.16,.22)); boite(x-.13,y+.03,.05,x+.13,y+.03+h,.36,"tissu",r.choice((BL,(.84,.86,.92),(.92,.84,.80))),m); x+=.30
            elif quoi=="tissus": c=r.choice(((.60,.18,.22),(.20,.34,.56),(.72,.58,.28),(.34,.50,.36),(.52,.34,.58),BL)); q=M(); cone(7,.07,0,.36,"tissu",c,r1=.07,m=q); q.quad((-.05,.361,.05),(.05,.361,.05),(.05,.361,-.05),(-.05,.361,-.05),"tissu",coul(c,.7)); m.add(q,mat(x,y+.10,.02,0,1,rx=math.pi/2)); x+=.16
            else: w=r.uniform(.10,.22); h=r.uniform(.10,.28); boite(x-w/2,y+.03,.06,x+w/2,y+.03+h,.34,"bois",r.choice(((.50,.36,.23),(.42,.44,.40),(.56,.46,.30))),m); x+=w+.06
    return m
@meuble_(1.5,.8,.85)
def table(c=BOI,quoi=None):
    m=M(); boite(-.75,.72,0,.75,.77,.8,"bois",c,m,.8); pieds(m,1.46,.04,.76,.72)
    if quoi=="fer": boite(-.6,.77,.1,.5,.80,.7,"tissu",BL,m); boite(.10,.80,.30,.34,.88,.42,"metal",(.30,.30,.34),m); boite(.14,.88,.34,.30,.93,.38,"bois",(.2,.12,.08),m)
    if quoi=="couture":
        boite(-.30,.77,.25,.28,.83,.45,"metal",(.12,.11,.13),m); boite(.14,.83,.28,.26,1.12,.42,"metal",(.12,.11,.13),m); boite(-.28,1.02,.30,.20,1.12,.40,"metal",(.12,.11,.13),m); boite(-.27,.83,.33,-.24,1.02,.36,"metal",(.8,.8,.85),m); boite(-.62,.77,.15,-.34,.79,.65,"tissu",(.60,.18,.22),m)
    if quoi=="papiers":
        for i in range(5): boite(-.6+i*.25,.77,.12+.1*(i%3),-.42+i*.25,.775+.01*(i%2),.40+.1*(i%3),"blanc",(.90-.03*i,.85-.03*i,.72),m)
    if quoi=="cuisine": boite(-.5,.77,.2,-.1,.80,.6,"bois",(.74,.54,.34),m); cone(8,.14,.77,.90,"blanc",(.70,.66,.60),.35,.4,r1=.18,m=m)
    return m
@meuble_(.9,.55,1.6)
def monteplats(ouvert=True):
    m=M(); boite(-.45,.55,0,-.36,1.55,.12,"bois",BOI2,m); boite(.36,.55,0,.45,1.55,.12,"bois",BOI2,m); boite(-.45,1.50,0,.45,1.62,.12,"bois",BOI2,m); boite(-.45,.50,0,.45,.60,.16,"bois",BOI,m); m.quad((-.36,.60,.02),(.36,.60,.02),(.36,1.5,.02),(-.36,1.5,.02),"blanc",NOI)
    if ouvert: boite(-.32,.62,.03,.32,.66,.10,"bois",(.52,.38,.25),m); boite(-.32,1.36,.03,.32,1.40,.10,"bois",(.52,.38,.25),m); boite(-.012,1.40,.05,.012,1.5,.07,"tissu",(.66,.56,.38),m)
    boite(.48,.98,0,.56,1.10,.06,"metal",(.34,.32,.36),m); return m
@meuble_(.4,.3,1.5)
def tuyau(): m=M(); loft([(.0,.035,.035,0,.05),(1.22,.035,.035,0,.05)],.5,"metal",(.62,.46,.22),m=m); q=M(); cone(9,.04,0,.16,"metal",(.80,.60,.28),r1=.11,m=q,base=False); cone(9,.10,.155,.157,"blanc",NOI,r1=.02,m=q); m.add(q,mat(0,1.26,.05,0,1,rx=math.pi/2)); return m
@meuble_(.5,.5,.55)
def panier(c=(.62,.48,.30),plein=True): m=M(); cone(9,.17,0,.40,"bois",c,0,.24,r1=.23,m=m); (cone(9,.21,.36,.48,"tissu",BL,0,.24,r1=.08,m=m,base=False) if plein else None); return m
@meuble_(.9,.55,.6)
def coffre_m(c=(.38,.24,.15)):
    m=M(); boite(-.44,0,0,.44,.40,.52,"bois",c,m,.7); boite(-.46,.40,-.0,.46,.56,.54,"bois",coul(c,1.15),m,.7)
    for x in(-.32,.32): boite(x-.03,0,.0,x+.03,.57,.55,"metal",(.30,.28,.30),m)
    boite(-.07,.30,.52,.07,.46,.57,"metal",OR2,m); return m
@meuble_(1.2,.3,2.3)
def rideau(c=(.40,.10,.14)):
    m=M(); boite(-.66,2.18,.0,.66,2.22,.06,"metal",OR2,m)
    for i in range(9): x=-.60+i*.15; boite(x-.08,.03,.02+.05*(i%2),x+.08,2.18,.14+.05*(i%2),"tissu",coul(c,1-.18*(i%2)),m)
    return m
@meuble_(1.5,.35,1.8)
def paravent(c=(.62,.56,.42)):
    m=M()
    for i in range(3): q=M(); boite(-.25,.06,-.02,.25,1.75,.02,"tissu",c,q); boite(-.27,1.70,-.03,.27,1.78,.03,"bois",BOI2,q); boite(-.27,.02,-.03,.27,.08,.03,"bois",BOI2,q); m.add(q,mat(-.48+i*.48,0,.18,(.35,-.35,.35)[i]))
    return m
@meuble_(.5,.5,1.7)
def mannequin(c=(.80,.72,.58),robe=None):
    m=M(); loft([(0,.16,.16,0,.25),(.04,.16,.16,0,.25),(.06,.025,.025,0,.25),(.86,.025,.025,0,.25)],.5,"bois",NOY,m=m); loft([(.80,.15,.12,0,.25),(.92,.17,.13,0,.25),(1.10,.12,.10,0,.25),(1.30,.17,.13,0,.26),(1.42,.19,.10,0,.25),(1.50,.06,.06,0,.25),(1.58,.05,.05,0,.25)],.5,"tissu",c,m=m)
    if robe: loft([(.30,.30,.26,0,.25),(.90,.19,.15,0,.25),(1.10,.14,.12,0,.25),(1.38,.20,.13,0,.25)],.5,"tissu",robe,m=m,haut=False)
    return m
@meuble_(1.8,.45,1.9)
def penderie(r=5):
    m=M(); boite(-.88,1.70,.20,.88,1.74,.24,"metal",OR2,m)
    for s in(-1,1): boite(s*.88-.03,0,.18,s*.88+.03,1.76,.26,"bois",BOI2,m)
    g=random.Random(r)
    for i in range(9): x=-.74+i*.185; c=g.choice(((.42,.10,.16),(.30,.32,.36),(.20,.28,.24),(.45,.38,.30),(.18,.18,.28),(.55,.42,.24))); h=g.uniform(.35,.75); loft([(h,.085,.17,x,.22),(1.30,.075,.14,x,.22),(1.60,.05,.11,x,.22),(1.68,.015,.02,x,.22)],.4,"tissu",c,m=m)
    return m
@meuble_(1.3,.55,1.5)
def vitrine(quoi="papillons"):
    m=M(); boite(-.62,0,0,.62,.70,.50,"bois",BOI2,m,.8); boite(-.62,.70,0,.62,1.45,.04,"bois",(.72,.68,.56),m)
    for x in(-.62,.58): boite(x,.70,0,x+.04,1.45,.50,"bois",BOI2,m)
    boite(-.64,1.45,0,.64,1.52,.52,"bois",BOI,m); boite(-.62,.70,.46,.62,.74,.50,"bois",BOI,m); g=random.Random(3)
    if quoi=="papillons":
        for i in range(12):
            x,y=-.48+(i%4)*.32,.86+(i//4)*.20; c=((.84,.42,.16),(.28,.44,.80),(.86,.78,.40),(.52,.24,.56))[i%4]
            for s in(-1,1): m.tri((x,y-.05,.05),(x+s*.09,y+.05,.05),(x+s*.08,y-.05,.05),*[uv("blanc",.5,.5)]*3,c); m.tri((x,y-.05,.05),(x+s*.08,y-.05,.05),(x+s*.09,y+.05,.05),*[uv("blanc",.5,.5)]*3,c)
    elif quoi=="os":
        loft([(.74,.10,.12,-.25,.24),(.88,.11,.13,-.25,.24),(.98,.06,.07,-.25,.24)],.5,"blanc",(.90,.87,.76),m=m)
        for s in(-1,1): boite(-.25+s*.05-.02,.84,.36,-.25+s*.05+.02,.89,.375,"blanc",NOI,m)
        boite(.10,.74,.12,.42,.80,.36,"tissu",(.40,.10,.14),m); cone(6,.03,.80,.84,"metal",OR2,.26,.24,r1=.03,m=m)
    else: boite(-.18,.74,.16,.18,.78,.34,"tissu",(.40,.10,.14),m); boite(-.03,.78,.20,.03,.81,.30,"metal",(.62,.60,.62),m); boite(-.03,.78,.28,.12,.81,.32,"metal",(.62,.60,.62),m)
    return m
@meuble_(.7,.32,2.3)
def pendule(h=(3,0),c=BOI):
    m=M(); boite(-.26,0,0,.26,.34,.30,"bois",coul(c,.85),m); boite(-.20,.34,.02,.20,1.50,.26,"bois",c,m); boite(-.28,1.50,0,.28,2.10,.31,"bois",coul(c,.85),m); boite(-.31,2.10,0,.31,2.20,.34,"bois",coul(c,1.1),m); boite(-.12,.52,.26,.12,1.34,.272,"blanc",NOI,m); m.quad((-.23,1.57,.315),(.23,1.57,.315),(.23,2.03,.315),(-.23,2.03,.315),"cadran",(1,1,1))
    for a,l,w in((-(h[0]%12+h[1]/60)*math.pi/6,.12,.014),(-h[1]*math.pi/30,.18,.009)): q=M(); boite(-w,0,0,w,l,.004,"blanc",(.10,.05,.05),q); m.add(q,mat(0,1.80,.318,0,1,rz=a))
    return m
@meuble_(.8,.8,1.6)
def telescope():
    m=M()
    for i in range(3): a=i*2.094; q=M(); boite(-.02,0,-.02,.02,1.15,.02,"bois",BOI2,q); m.add(q,mat(.32*math.sin(a),0,.4+.32*math.cos(a),a,1,rx=-.28))
    q=M(); cone(10,.07,-.55,.55,"metal",(.74,.56,.26),r1=.10,m=q); cone(10,.11,.55,.62,"metal",(.86,.66,.30),r1=.11,m=q); m.add(q,mat(0,1.28,.4,math.pi,1,rx=1.15)); return m
@meuble_(.7,.7,1.1)
def globe(): m=M(); loft([(0,.20,.20,0,.35),(.05,.20,.20,0,.35),(.08,.04,.04,0,.35),(.55,.04,.04,0,.35)],.5,"bois",BOI,m=m); loft([(.55,.08,.08,0,.35),(.62,.20,.20,0,.35),(.80,.27,.27,0,.35),(.98,.20,.20,0,.35),(1.05,.08,.08,0,.35)],.55,"blanc",(.42,.52,.50),m=m); boite(-.29,.79,.32,.29,.81,.38,"metal",OR2,m); return m
@meuble_(1.6,.55,1.3)
def cheminee():
    m=M(); 
    for s in(-1,1): boite(min(s*.48,s*.80),0,0,max(s*.48,s*.80),1.10,.42,"pierre",(.56,.54,.56),m,.6)
    boite(-.80,.80,0,.80,1.10,.42,"pierre",(.56,.54,.56),m,.6); boite(-.92,1.10,0,.92,1.20,.52,"bois",(.42,.25,.15),m,.9); m.quad((-.48,0,.06),(.48,0,.06),(.48,.80,.06),(-.48,.80,.06),"brique",(.10,.08,.08)); cone(6,.06,.02,.14,"ecorce",(.20,.14,.11),-.1,.22,r1=.05,m=m); return m
@meuble_(.6,.5,.9)
def valise(): m=M(); boite(-.34,0,.05,.34,.50,.26,"tissu",(.52,.34,.20),m); boite(-.06,.50,.12,.06,.55,.19,"bois",(.3,.18,.1),m); boite(-.36,.10,.04,.36,.14,.27,"bois",(.3,.18,.1),m); boite(-.36,.36,.04,.36,.40,.27,"bois",(.3,.18,.1),m); boite(.10,.20,.26,.24,.32,.268,"blanc",BL,m); return m
@meuble_(.8,.4,1.1)
def cheval(): 
    m=M(); C=(.80,.76,.66)
    for s in(-1,1): boite(-.45,0,.20+s*.14-.02,.45,.06,.20+s*.14+.02,"bois",(.60,.20,.18),m); [boite(x-.03,.06,.20+s*.12-.025,x+.03,.50,.20+s*.12+.025,"blanc",C,m) for x in(-.25,.25)]
    boite(-.36,.50,.05,.34,.76,.35,"blanc",C,m); boite(.24,.70,.12,.42,1.04,.28,"blanc",C,m); boite(.34,.90,.13,.62,1.06,.27,"blanc",C,m); boite(.20,.80,.17,.26,1.10,.23,"tissu",(.28,.16,.10),m); boite(-.44,.40,.17,-.36,.74,.23,"tissu",(.28,.16,.10),m); boite(-.14,.76,.03,.12,.80,.37,"tissu",(.60,.16,.18),m); return m
@meuble_(1.2,.3,.8)
def console(vase=True): m=M(); boite(-.55,.76,0,.55,.81,.28,"bois",BOI,m); pieds(m,1.06,0,.28,.76); (loft([(.81,.05,.05,.25,.14),(.92,.09,.09,.25,.14),(1.05,.04,.04,.25,.14),(1.10,.06,.06,.25,.14)],.5,"blanc",(.30,.42,.52),m=m) if vase else None); boite(-.32,.81,.06,-.08,.84,.22,"metal",OR2,m); return m
@meuble_(2.2,.5,2.0)
def etendoir():
    m=M(); 
    for s in(-1,1): boite(s*1.06-.03,0,.20,s*1.06+.03,1.95,.26,"bois",BOI2,m)
    boite(-1.06,1.90,.21,1.06,1.94,.25,"tissu",(.7,.62,.45),m)
    for i in range(3): x=-.70+i*.70; boite(x-.32,.35+.12*(i%2),.215,x+.32,1.92,.245,"tissu",((.92,.90,.86),(.84,.86,.92),(.90,.86,.80))[i],m)
    return m
@meuble_(1.1,.1,1.2)
def sonnettes():
    m=M(); boite(-.55,1.40,0,.55,1.95,.05,"bois",BOI2,m)
    for i in range(6): x=-.42+(i%3)*.42; y=1.76-(i//3)*.27; cone(7,.045,y-.05,y+.03,"metal",OR2,x,.10,r1=.015,m=m); boite(x-.10,y-.12,.05,x+.10,y-.08,.055,"blanc",BL,m)
    return m
@meuble_(1.2,.1,1.3)
def tableau_(k=0,w=.6,y=1.35,retourne=False):
    m=M(); q=cadre_(w,w*1.25,"tableau%d"%(k%3)) if not retourne else cadre_(w,w*1.25,"bois",(.50,.38,.26)); m.add(q,mat(0,y,0)); return m
@meuble_(1.0,.1,1.8)
def fenetre(w=1.0,h=1.5,y=.95): m=M(); m.add(cadre_(w,h,"vitre",(1,1,1),.11,NOY),mat(0,y,0)); return m
@meuble_(1.5,.1,1.4)
def carte_ciel(): 
    m=M(); boite(-.72,1.0,0,.72,2.05,.03,"blanc",(.12,.16,.30),m); g=random.Random(5)
    for i in range(34): x,y,s=g.uniform(-.66,.66),g.uniform(1.06,2.0),g.choice((.008,.008,.014)); m.quad((x-s,y-s,.033),(x+s,y-s,.033),(x+s,y+s,.033),(x-s,y+s,.033),"blanc",(.96,.92,.72))
    return m
@meuble_(.4,.2,.4)
def lampe_m(c=(1,.84,.56)): m=M(); boite(-.03,1.78,0,.03,2.0,.10,"metal",(.62,.48,.24),m); cone(6,.05,1.98,2.13,"blanc",c,0,.12,r1=.07,m=m); return m
# ---------------------------------------------------------------- description d'une pièce
SENS={"F":0,"A":math.pi,"G":math.pi/2,"D":-math.pi/2}
class Piece:
    tout=collections.OrderedDict()
    def __init__(s,id,nom,w,d,h=2.8,papier=(.34,.38,.42),sol=("parquet",(.54,.35,.24)),amb=(.17,.165,.205),lam=(.95,.68,.40),tapis=None,bas=("boiserie",BO),couloir=False,son="s_bois"):
        assert w*2==int(w*2) and d*2==int(d*2); s.id,s.nom,s.w,s.d,s.h,s.lam,s.amb=id,nom,w,d,h,lam,amb; s.couloir=couloir; s.son=son
        s.S=lot(); s.lum=[]; s.l=[]; s.dec=[]; s.models={}; s.texte=[]; s.portes=[]; s.fronts=[]; s.obst=[]; s.obstc=[]; X=w/2; HT=papier if isinstance(papier[0],str) else("papier",papier)
        sol_(s.S,-X,0,w,d,*sol); plaf(s.S,-X,0,w,d,h,"bois" if h<3.4 else "boiserie",(.27,.21,.18))
        if h<1.6:
            for o,u,l in(((-X,0,0),(1,0,0),w),((X,0,d),(-1,0,0),w),((-X,0,d),(0,0,-1),d),((X,0,0),(0,0,1),d)): surf(s.S,o,u,(0,1,0),l,h,HT[0],HT[1],1,2)
        else: mur(s.S,-X,0,w,(0,1),h,bas,HT); mur(s.S,X,d,w,(0,-1),h,bas,HT); mur(s.S,-X,d,d,(1,0),h,bas,HT); mur(s.S,X,0,d,(-1,0),h,bas,HT)
        if tapis:
            tx,tz0,tz1,tc=tapis; n=max(1,round((tz1-tz0)/.5)); p=(tz1-tz0)/n; q=M(); nx=max(1,round(tx*2/1.0)); l=tx*2/nx
            for i in range(n):
                for j in range(nx): q.quad((-tx+j*l,.012,tz0+(i+1)*p),(-tx+(j+1)*l,.012,tz0+(i+1)*p),(-tx+(j+1)*l,.012,tz0+i*p),(-tx+j*l,.012,tz0+i*p),"tapis",tc)
            s.S.append((q,1,0))
        Piece.tout[id]=s
    def pos(s,cote,u,rec=0.):
        X=s.w/2; return {"F":(u,rec),"A":(u,s.d-rec),"G":(-X+rec,u),"D":(X-rec,u)}[cote]+(SENS[cote],)
    def _place(s,nom,x,z,ry,cond,y,obst,kw,cle=None):
        f,w,p,h=MEU[nom]; m=f(**kw); c,k=math.cos(ry),math.sin(ry); W=lambda lx,lz:(x+lx*c+lz*k,z-lx*k+lz*c)
        if cond is None: met(s.S,m,x,y,z,ry,.010)
        else: s.decor(cle or nom+str(len(s.dec)),m.contour(.010),x,y,z,ry,cond)
        if obst and y<1.0 and nom not in("tableau_","glace","fenetre","lampe_m","pharmacie","sonnettes","carte_ciel","monteplats","tuyau"):
            P=[W(-w/2,0),W(w/2,0),W(-w/2,p),W(w/2,p)]; s.obst.append((min(a for a,_ in P)-.24,min(b for _,b in P)-.24,max(a for a,_ in P)+.24,max(b for _,b in P)+.24,h))
        ly={"tableau_":1.7,"glace":1.5,"fenetre":1.6,"pharmacie":1.5,"sonnettes":1.65,"carte_ciel":1.5,"monteplats":1.0,"tuyau":1.25,"armoire":1.1,"livres_m":1.3,"etagere":1.2,"pendule":1.6,"rideau":1.2}.get(nom,min(h*.75,1.1))
        fr=W(0,max(p,.1)+.42); lk=W(0,p*.5); return dict(x=fr[0],z=fr[1],lx=lk[0],ly=ly,lz=lk[1],ry=ry)
    def mur(s,nom,cote,u,cond=None,rec=0.,**kw): x,z,ry=s.pos(cote,u,rec); return s._place(nom,x,z,ry,cond,0,True,kw)
    def pose(s,nom,x,z,ry=0,cond=None,**kw): return s._place(nom,x,z,ry,cond,0,True,kw)
    def decor(s,nom,m,x,y,z,ry,cond): s.models[nom[:15]]=m; s.dec.append((nom[:15],x,y,z,ry,cond))
    def lampe(s,cote,u,force=1.,ray=4.2): x,z,ry=s.pos(cote,u); q=M(); q.add(lampe_m()); met(s.S,q,x,0,z,ry,lum=0); X,Z=x+.14*math.sin(ry),z+.14*math.cos(ry); s.lum.append(((x+.35*math.sin(ry),2.05,z+.35*math.cos(ry)),tuple(c*force for c in s.lam),ray)); s.l.append("h %.2f 2.08 %.2f .5 255 190 96 70"%(X,Z))
    def lustre(s,x,z,force=1.,ray=6.5):
        m=M(); y=s.h-.75; boite(-.012,y+.22,-.012,.012,s.h,.012,"metal",(.3,.26,.2),m); cone(10,.30,y,y+.22,"tissu",(1,.84,.58),r1=.12,m=m,base=False); met(s.S,m,x,0,z,lum=0); s.lum.append(((x,y-.15,z),tuple(c*force for c in s.lam),ray)); s.l.append("h %.2f %.2f %.2f .9 255 200 120 70"%(x,y+.05,z))
    def bougie(s,x,y,z,ray=2.4): m=M(); cone(6,.03,y,y+.12,"blanc",(.95,.92,.82),r1=.03,m=m); cone(4,.012,y+.12,y+.19,"blanc",(1,.86,.5),m=m); met(s.S,m,x,0,z,lum=0); s.lum.append(((x,y+.3,z),(1.0,.62,.30),ray)); s.l.append("h %.2f %.2f %.2f .35 255 180 90 90"%(x,y+.16,z))
    def lune(s,cote,u): x,z,ry=s.pos(cote,u); s.lum.append(((x+.5*math.sin(ry),1.7,z+.5*math.cos(ry)),(.12,.19,.34),3.))
    def porte(s,id,cote,u,vers,label="Ouvrir la porte",groupe="-",cond="-",refus="-",col=(.36,.19,.12),plaque=None):
        """vers : « piece:porte », « < » (d'où on vient), « @1 » (scène du moteur) ; groupe : liste de pièces que les portes du couloir s'échangent"""
        x,z,ry=s.pos(cote,u); m=porte_(.95,2.05,col)
        if plaque: boite(-.16,1.55,.05,.16,1.68,.09,"metal",OR2,m)
        met(s.S,m,x,0,z,ry,.010); sx,sz=math.sin(ry),math.cos(ry); s.portes.append(id); s.fronts.append((x+sx*.62,z+sz*.62,id)); k=.8 if s.couloir and cote in "GD" else 1.4; s.spawn=getattr(s,"spawn",[])+[(x+sx*k,z+sz*k,id)]; s.l.append("p %s %.2f %.2f %.3f %.2f %.2f %s %s %s %s|%s"%(id,x,z,ry,x+sx*k,z+sz*k,vers,groupe,cond,refus,label))
    def obj(s,o,label,id,texte,cond="-",r=.95,oeil=False):
        s.fronts.append((o["x"],o["z"],id)); s.l.append("o %s %.2f %.2f %.2f %.2f %.2f %.2f %d %s|%s"%(id,o["x"],o["z"],r,o["lx"],o["ly"],o["lz"],oeil,cond,label)); s.dit(id,texte)
    def cache(s,o,label="Se cacher",cond="-"): s.fronts.append((o["x"],o["z"],"cache")); s.l.append("c %.2f %.2f %.2f %.2f %.2f %s|%s"%(o["x"],o["z"],o["lx"],o["lz"],o["ry"],cond,label))
    def horloge(s,cote,u,h=(10,0),cond="-"): o=s.mur("pendule",cote,u,h=h); s.l.append("k %.2f %.2f %.2f %.2f %.2f"%(o["x"],o["z"],o["lx"],o["ly"],o["lz"])); s.fronts.append((o["x"],o["z"],"horloge")); return o
    def dit(s,id,texte): TEXTES.append((id,texte))
TEXTES=[]
def dit(id,texte): TEXTES.append((id,texte))
QUI={"N":"Niko","B":"Blue","E":"Elior","A":"Angel","V":"Une voix"}
exec(open(os.path.join(R,"outils/pieces.py")).read())
# ---------------------------------------------------------------- contrôle : tout doit être accessible
def atteint(p):
    X=p.w/2; st=.1; lib=lambda x,z:abs(x)<X-.33 and .33<z<p.d-.33 and not any(a<x<c and b<z<d for a,b,c,d,_ in p.obst+[o for o,_,k in p.obstc if k]); f=None
    dep=[(x,z) for x,z,i in p.fronts if i in p.portes]; vus=set(); pile=[]
    for x,z in dep[:1]:
        c=(round(x/st),round(z/st)); assert lib(c[0]*st,c[1]*st),(p.id,"porte bouchée",dep[0]); pile.append(c); vus.add(c)
    while pile:
        a,b=pile.pop()
        for q in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if q not in vus and lib(q[0]*st,q[1]*st): vus.add(q); pile.append(q)
    for x,z,i in p.fronts:
        if not any(math.hypot(a*st-x,b*st-z)<.34 for a,b in vus): print("INACCESSIBLE",p.id,i,round(x,2),round(z,2)); f=1
    for x,z,i in p.spawn:
        if not lib(x,z) or not any(math.hypot(a*st-x,b*st-z)<.12 for a,b in vus): print('ARRIVÉE BOUCHÉE',p.id,i,x,z); f=1
    return not f
ok=all([atteint(p) for p in Piece.tout.values()])
with open(R+"/romfs/lieux.txt","w") as f:
    for p in Piece.tout.values():
        X=p.w/2; f.write("[%s]\nn %s\nb %.2f %.2f %.2f %.2f %.2f %d %s\n"%(p.id,p.nom,-X,0,X,p.d,p.h,p.couloir,p.son))
        for o in p.obst: f.write("x %.2f %.2f %.2f %.2f %.1f\n"%o)
        for o,c,_ in p.obstc: f.write("x %.2f %.2f %.2f %.2f %.1f %s\n"%(o+(c,)))
        for x in p.l: f.write(x+"\n")
        for n,x,y,z,ry,c in p.dec: f.write("d %s %.2f %.2f %.2f %.3f %s\n"%(n,x,y,z,ry,c))
        MOD["piece"]=_m.piece(p.S,(-X,0,X,p.d),p.lum,p.amb); [MOD.__setitem__(k,v) for k,v in p.models.items()]; ecrit("l_%s.bin"%p.id,["piece"]+list(p.models)); [MOD.pop(k) for k in ["piece"]+list(p.models)]
for i,t in TEXTES:
    for l in t.split('\n'):
        l=l.strip()
        if l[:1] in 'NBEAVWY*' and '|' in l[:2] and len(l)>94: print('LONG',i,len(l),l); ok=False
ids=[i for i,_ in TEXTES]; dbl=[i for i,n in collections.Counter(ids).items() if n>1]; assert not dbl,dbl
with open(R+"/romfs/textes2.txt","w") as f:
    f.write("# Généré par outils/lieux.py : textes des pièces (à modifier dans outils/pieces.py)\n")
    for i,t in TEXTES:
        f.write("[%s]\n"%i)
        for l in t.strip().split("\n"):
            l=l.strip(); q=l.split("|",1); 
            if not l: continue
            f.write((QUI[q[0]]+"|"+q[1] if len(q)>1 and q[0] in QUI else l)+"\n")
import re as _r
T1=open(R+"/romfs/textes.txt").read()+open(R+"/romfs/textes2.txt").read(); SEC=set(_r.findall(r"^\[(\w+)\]",T1,_r.M))
for v in _r.findall(r"^>(\w+)",T1,_r.M)+[x for l in _r.findall(r"^@\|(?:code \d \w+ \S+|piano \S+|crochete|suite \w+ \d \d+|souffle|enregistre) (.+)$",T1,_r.M) for x in l.split()]+_r.findall(r"^@\|saute (\w+)",T1,_r.M):
    if v not in SEC and v!="-": print("SECTION ABSENTE",v); ok=False
print(len(Piece.tout),"pièces,",sum(1 for p in Piece.tout.values() for l in p.l if l[0]=="o"),"objets,",sum(len(p.portes) for p in Piece.tout.values()),"portes,",len(TEXTES),"textes,",sum(len(t.split()) for _,t in TEXTES),"mots"); assert ok
