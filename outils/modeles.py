#!/usr/bin/env python3
"""Personnages et décors de « Personne » (jeu et univers : DidiKaria). Tout est créé de zéro.
Produit gfx/atlas.png, romfs/m_*.bin et source/genere.h"""
from base import *
import base
# ---------------------------------------------------------------- textures
def T32(n,seed,amp=8,g=1): im=bruit(n,amp,g,seed); return im,ImageDraw.Draw(im)
im,d=T32(214,101,12)
for y in(0,8,16,24):
    d.line((0,y,31,y),fill=(96,90,90,255)); o=(y*7)%32
    for x in(o,(o+16)%32): d.line((x,y,x,y+7),fill=(104,98,98,255))
case("parquet",im)
im,d=T32(216,102,5)
for cx_,cy_ in((8,8),(24,24)):
    d.ellipse((cx_-4,cy_-6,cx_+4,cy_+6),outline=(158,158,166,255)); d.line((cx_,cy_-8,cx_,cy_+8),fill=(158,158,166,255)); d.point((cx_-6,cy_),fill=(170,170,176,255)); d.point((cx_+6,cy_),fill=(170,170,176,255))
case("papier",im)
im,d=T32(212,103,9); d.rectangle((3,3,28,28),outline=(120,114,112,255)); d.rectangle((5,5,26,26),outline=(244,240,236,255)); d.line((0,0,31,0),fill=(90,84,84,255)); case("boiserie",im)
im,d=T32(226,104,10)
for k in range(0,32,4): d.line((k,0,k,31),fill=(196,192,196,255))
case("tapis",im)
im,d=T32(206,105,26,2); case("gravier",im)
im,d=T32(196,106,24); r_=random.Random(4)
for _ in range(26): x,y=r_.randint(0,31),r_.randint(3,31); d.line((x,y,x+r_.randint(-1,1),y-3),fill=(240,240,236,255))
case("herbe",im)
im,d=T32(210,107,14)
for y in(0,16):
    d.line((0,y,31,y),fill=(120,118,124,255)); d.line(((y//2+6)%32,y,(y//2+6)%32,y+15),fill=(120,118,124,255)); d.line(((y//2+22)%32,y,(y//2+22)%32,y+15),fill=(120,118,124,255))
case("pierre",im)
im=Image.new("RGBA",(32,32),(60,36,24,255)); d=ImageDraw.Draw(im); d.ellipse((0,0,31,31),fill=(226,208,168,255),outline=(150,106,44,255),width=2)
for k in range(12): a=k*math.pi/6; d.line((15.5+11*math.sin(a),15.5-11*math.cos(a),15.5+(9 if k%3 else 7.5)*math.sin(a),15.5-(9 if k%3 else 7.5)*math.cos(a)),fill=(40,24,20,255))
case("cadran",im)
def tableau(k):
    r=random.Random(k); f=[(58,48,40),(40,50,56),(56,40,46)][k%3]; im=Image.new("RGBA",(32,32),f+(255,)); d=ImageDraw.Draw(im)
    d.ellipse((6,6,25,30),fill=tuple(int(c*1.4) for c in f)+(255,)); d.rectangle((8,21,23,31),fill=(24+k*8,20,26,255)); d.ellipse((11,8,20,20),fill=(150,126,108,255)); d.rectangle((11,7,20,11),fill=(40+30*(k%2),30,28,255))
    d.point((13,14),fill=(20,14,14,255)); d.point((18,14),fill=(20,14,14,255)); d.line((14,17,17,17),fill=(96,60,54,255)); d.rectangle((0,0,31,31),outline=(24,16,14,255)); return im
for k in range(3): case("tableau%d"%k,tableau(k))
im,d=T32(70,110,8); d.rectangle((3,2,28,30),fill=(24,30,44,255))
for _ in range(24): x,y=r_.randint(4,27),r_.randint(3,24); d.line((x,y,x,y+r_.randint(1,5)),fill=(70,86,112,255))
d.line((15,2,15,30),fill=(90,84,84,255)); d.line((3,13,28,13),fill=(90,84,84,255)); case("vitre",im)
PEAU=(255,222,204,255); PEAU2=(252,220,204,255)
def fermes(im,p):
    im=im.copy(); d=ImageDraw.Draw(im)
    if p==PN:
        d.rectangle((3,10,28,21),fill=p); [d.line((x0,17,x0+8,17),fill=(96,54,38,255)) for x0 in(4,19)]; [d.point(q,fill=(96,54,38,255)) for q in((3,16),(28,16))]; return im
    for x0 in(5,19): d.rectangle((x0,13,x0+8,20),fill=p); d.line((x0,17,x0+8,17),fill=(40,20,28,255)); d.point((x0,16),fill=(40,20,28,255)); d.point((x0+8,16),fill=(40,20,28,255))
    return im
def sourit(im,p):
    im=im.copy(); d=ImageDraw.Draw(im); d.rectangle((11,24,21,28),fill=p); d.line((12,26,19,26),fill=(150,70,70,255)); d.point((11,25),fill=(150,70,70,255)); d.point((20,25),fill=(150,70,70,255)); d.line((14,27,17,27),fill=(214,164,150,255)); return im
PN=(255,218,192,255)
def v_niko(peur=False,joie=False):                                             # adulte, doux et inquiet : grands yeux brillants, sourcils relevés au milieu
    im=Image.new("RGBA",(32,32),PN); d=ImageDraw.Draw(im); IR,IR2,NO,BR,CI=(116,66,40,255),(186,116,72,255),(52,26,18,255),(158,102,62,255),(96,54,38,255); BL=(255,253,250,255)
    P=lambda *q:[d.point(z,fill=c) for z,c in q]
    for x0,s in((4,1),(19,-1)):                                                 # yeux de 9 x 11, coins arrondis
        X=lambda i:x0+i if s>0 else x0+8-i                                       # i : 0 dehors, 8 vers le nez
        R=lambda i0,y0,i1,y1,c:d.rectangle((min(X(i0),X(i1)),y0,max(X(i0),X(i1)),y1),fill=c)
        if joie:
            for i,y in enumerate((17,16,15,14,14,14,15,16,17)): d.point((X(i),y),fill=CI); d.point((X(i),y+1),fill=CI)
        elif peur:
            R(1,11,7,21,BL); R(0,13,8,19,BL); R(2,10,6,10,(196,140,112,255)); R(4,14,6,18,IR); R(5,15,5,17,NO); d.point((X(4),14),fill=BL)
        else:
            R(1,11,7,21,BL); R(0,13,8,19,BL); R(1,10,7,10,CI); P(((X(0),11),CI),((X(0),12),CI),((X(8),11),CI),((X(-1),13),CI))
            R(2,11,7,21,IR); R(3,18,6,20,IR2); R(4,13,6,17,NO); d.rectangle((x0+(3 if s>0 else 2),12,x0+(5 if s>0 else 4),14),fill=BL); d.rectangle((x0+(6 if s>0 else 5),18,x0+(6 if s>0 else 5),19),fill=(255,240,220,255))
        h=(9,8,7,6,5,5) if peur else (8,7,7,6,6,6)
        for i,y in enumerate(h): d.point((X(1+i),y),fill=BR)
    c=(255,150,142,255) if joie else (255,180,164,255)
    for x in(1,26): d.rectangle((x,22,x+4,23),fill=c); d.line((x+1,24,x+3,24),fill=c)
    for x,y in((9,22),(11,23),(13,22),(19,22),(21,23),(23,22)): d.point((x,y),fill=(232,164,132,255))
    d.point((16,21),fill=(236,176,150,255)); L=(150,72,66,255)
    if peur:
        for x,y in((13,26),(14,25),(15,26),(16,25),(17,26),(18,25),(19,26)): d.point((x,y),fill=L)
        d.rectangle((29,9,30,12),fill=(150,210,250,255)); d.point((29,8),fill=(150,210,250,255))
    else: d.line((13,25,19,25),fill=L); d.point((12,24),fill=L); d.point((20,24),fill=L); d.rectangle((14,26,18,26),fill=(255,250,246,255)); d.rectangle((14,27,18,27),fill=(226,108,104,255)); d.line((15,28,17,28),fill=L)
    return im
vb=visage2(((150,206,250,255),)*2,(28,60,110,255),(112,16,26,255),(92,14,24,255))
VI={"niko":(v_niko(),PN),"blue":(vb,PEAU2),"elior":(visage2(((244,206,40,255),(48,190,92,255)),(40,36,14,255),(132,146,136,255),(92,106,96,255)),PEAU2),"angel":(visage(),PEAU)}
for n,(im,p) in VI.items():
    if n in("niko","blue"): case("v_"+n,im)
    case("vf_"+n,fermes(im,p)); case("vs_"+n,sourit(im,p) if n!="niko" else v_niko(True))     # Niko sourit déjà : sa troisième tête a peur
case("vj_niko",v_niko(False,True))
im,d=T32(228,120,7)
for k in(0,16): d.line((0,k,31,k),fill=(150,146,146,255)); d.line((k,0,k,31),fill=(150,146,146,255))
d.rectangle((1,1,15,15),fill=(196,190,188,255)); d.rectangle((17,17,31,31),fill=(196,190,188,255)); case("carrelage",im)
im,d=T32(238,121,5)
for y in(0,8,16,24):
    d.line((0,y,31,y),fill=(196,200,204,255)); [d.line((x,y,x,y+7),fill=(196,200,204,255)) for x in((y//8%2)*8,(y//2%8)*2+16)]
case("faience",im)
def v_angelf():                                                                # Angel, forme féminine : traits du jeu DS (lunettes, yeux orange), œil gauche électronique gardé
    im=Image.new("RGBA",(32,32),PEAU); d=ImageDraw.Draw(im); d.rectangle((0,0,31,4),fill=(196,30,48,255)); IR,IR2,NO,CI=(238,122,24,255),(255,186,84,255),(84,30,8,255),(52,16,30,255)
    for x0,s in((4,1),(20,-1)):
        X=lambda i:x0+i if s>0 else x0+7-i                                       # i : 0 dehors, 7 vers le nez
        R=lambda i0,y0,i1,y1,c:d.rectangle((min(X(i0),X(i1)),y0,max(X(i0),X(i1)),y1),fill=c)
        R(0,13,7,20,(255,251,250,255)); R(2,12,6,20,IR); R(3,18,5,20,IR2); R(3,14,5,17,NO); d.rectangle((x0+(3 if s>0 else 2),13,x0+(4 if s>0 else 3),14),fill=(255,255,255,255))
        R(0,11,7,11,CI); R(-1,12,0,12,CI); d.point((X(-2),10),fill=CI); d.point((X(-1),10),fill=CI); d.point((X(-2),12),fill=CI)
        d.rectangle((x0-2,9,x0+9,22),outline=(70,60,80,255)); [d.point(q,fill=PEAU) for q in((x0-2,9),(x0+9,9),(x0-2,22),(x0+9,22))]
        for i,y in enumerate((8,7,7,7,8)): d.point((X(1+i),y),fill=(150,24,44,255))
    for q in((21,13),(21,19),(25,13),(25,19)): d.point(q,fill=(255,226,180,255))
    d.point((23,16),fill=(240,253,255,255)); d.line((14,14,17,14),fill=(70,60,80,255)); d.point((16,22),fill=(228,170,152,255))
    for x in(2,26): d.rectangle((x,23,x+3,24),fill=(252,190,180,255))
    d.line((13,26,18,26),fill=(172,62,70,255)); d.point((12,25),fill=(172,62,70,255)); d.point((19,25),fill=(172,62,70,255)); d.line((14,27,17,27),fill=(226,140,134,255)); return im
def ferme_af(im):
    im=im.copy(); d=ImageDraw.Draw(im)
    for x0 in(4,20): d.rectangle((x0-1,10,x0+8,20),fill=PEAU); d.line((x0,17,x0+7,17),fill=(52,16,30,255)); d.point((x0-1,16),fill=(52,16,30,255)); d.point((x0+8,16),fill=(52,16,30,255))
    return im
def rit_af(im):
    im=im.copy(); d=ImageDraw.Draw(im); d.rectangle((11,24,21,28),fill=PEAU); d.line((12,25,19,25),fill=(172,62,70,255)); d.rectangle((13,26,18,26),fill=(255,250,246,255)); d.line((14,27,17,27),fill=(212,96,96,255)); d.point((11,24),fill=(172,62,70,255)); d.point((20,24),fill=(172,62,70,255)); return im
case("v_angelf",v_angelf()); case("vf_angelf",ferme_af(v_angelf())); case("vs_angelf",rit_af(v_angelf()))
im,d=T32(60,130,6); rl_=random.Random(77)                                       # deux rangées de livres
for y0 in(0,16):
    d.rectangle((0,y0,31,y0+15),fill=(30,20,16,255)); x=0
    while x<32:
        w=rl_.randint(2,4); h=rl_.randint(9,13); c=rl_.choice(((132,46,48),(52,74,108),(70,96,66),(140,108,60),(96,60,96),(90,72,60),(150,140,120))); d.rectangle((x,y0+14-h,min(31,x+w-1),y0+13),fill=c+(255,)); d.line((x,y0+14-h,x,y0+13),fill=tuple(int(v*.6) for v in c)+(255,)); d.line((x+1,y0+17-h,min(31,x+w-1),y0+17-h),fill=(206,176,110,255)); x+=w+(rl_.random()<.12)*2
    d.rectangle((0,y0+14,31,y0+15),fill=(116,74,46,255))
case("livres",im)
print("cases d'atlas",len(T)); assert len(T)<=64
atlas.save(R+"/gfx/atlas.png")
# ---------------------------------------------------------------- Niko : 26 ans, serrurier, souriant et peureux (2e version, PROPOSITION)
PK=(1.,.855,.753); CAM,CAM2,CRE=(.90,.81,.66),(.66,.46,.29),(.98,.95,.88); CH,CH2=(.60,.375,.205),(.76,.53,.31); LAI=(.86,.68,.32)
def coul(c,k): return tuple(v*k for v in c)
def tete_niko(face):                                                           # visage rond, mèches posées sans trait noir autour
    h=loft([(.004,.108,.100,0,.0),(.05,.172,.156,0,.01),(.13,.198,.180,0,.004),(.25,.200,.180,0,0),(.40,.188,.172,0,0)],.56,"blanc",PK,face=face); r=random.Random(26)
    loft([(-.06,.050,.050,0,-.01),(.03,.050,.050,0,-.01)],.5,"blanc",PK,m=h,bas=False,haut=False)
    loft([(.05,.160,.07,0,-.116),(.13,.212,.118,0,-.080),(.25,.232,.166,0,-.044),(.36,.236,.212,0,-.012),(.46,.208,.196,0,-.008),(.525,.120,.120,0,-.01)],.62,"cheveux",CH,m=h)
    for i in range(12): a=i*.5236+.2; pointe(h,(.155*math.sin(a),.462,.148*math.cos(a)-.01),(.075*math.sin(a+.7),-.012+.02*(i%2),.075*math.cos(a+.7)),.060,CH2 if i%3==0 else CH)
    for s in(-1,1):
        for z_,y_,l_ in((.10,.30,.15),(.030,.27,.16),(-.05,.23,.16)): pointe(h,(s*.206,y_,z_),(s*.034,-l_,.018),.060,CH2 if z_==.030 else CH)
    for i in range(7): x=-.16+i*.053; pointe(h,(x,.12,-.166),(x*.25,-.11-.02*(i%2),-.034),.056,CH2 if i%3==1 else CH)
    pointe(h,(.02,.505,-.04),(.060,.080,-.050),.034,CH2)                          # l'épi qui ne se laisse pas coiffer
    h=M().add(h,mat(s=1.19)).contour(.017); f=M(); CH3=coul(CH,.86)
    for i,(x,dx,l_) in enumerate(((-.168,-.030,.105),(-.118,-.050,.082),(-.066,-.055,.064),(-.012,-.050,.048),(.040,.040,.050),(.092,.050,.068),(.140,.040,.088),(.174,.022,.110))): pointe(f,(x,.430,.166),(dx,-l_,.030),.052,(CH,CH2,CH3)[(i*2)%3])
    return h.add(f,mat(s=1.19))
t=loft([(-.08,.192,.142,0,0),(.0,.186,.138,0,0),(.16,.176,.128,0,0),(.38,.208,.140,0,0),(.52,.190,.116,0,0),(.58,.085,.075,0,0)],.52,"tissu",CAM)
boite(-.008,-.07,.11,.010,.50,.154,"blanc",CAM2,t)
for k in range(3):                                                             # boutons en bois du duffle-coat
    y=.08+k*.135; boite(-.055,y+.004,.12,.055,y+.014,.158,"blanc",CRE,t); boite(-.030,y-.006,.13,.030,y+.024,.170,"bois",(.44,.26,.15),t)
loft([(.485,.150,.128,0,-.006),(.56,.145,.128,0,-.010),(.60,.110,.10,0,-.012)],.55,"tissu",CAM2,m=t,haut=False); loft([(.52,.112,.104,0,.004),(.625,.104,.096,0,.002)],.55,"tissu",CRE,m=t,haut=False)
loft([(.40,.135,.05,0,-.150),(.50,.150,.07,0,-.135),(.57,.105,.05,0,-.120)],.5,"tissu",CAM2,m=t)      # capuche dans le dos
A_,B_,w_=np.array((-.165,.515,.128)),np.array((.165,.0,.150)),np.array((.022,.016,0))      # sangle de la sacoche à outils
for z_,n_ in((.012,1),(-.012,1)): t.quad(tuple(A_-w_+(0,0,z_)),tuple(B_-w_+(0,0,z_)),tuple(B_+w_+(0,0,z_)),tuple(A_+w_+(0,0,z_)),"blanc",(.42,.27,.17))
perso("k_",PK,t,CAM,PK,(.30,.31,.27),(.38,.24,.15),CAM2,tete_niko("v_niko"),1.); MOD["k_tete"]=tete_niko("v_niko")
for v,f_ in(("k_tetef","vf_niko"),("k_tetes","vs_niko"),("k_tetej","vj_niko")): MOD[v]=tete_niko(f_)
a=loft([(-.135,.076,.080,0,0,CRE),(-.10,.076,.080,0,0,CRE),(-.095,.078,.082,0,0,CAM),(.02,.064,.068,0,0)],.5,"tissu",CAM)                # manche gauche remontée : petite brûlure
loft([(-.25,.039,.043,0,0),(-.12,.049,.053,0,0)],.5,"blanc",PK,m=a); boite(.004,-.215,.020,.048,-.150,.054,"blanc",(.90,.60,.52),a)
loft([(-.345,.030,.036,0,.01),(-.30,.045,.050,0,.01),(-.235,.040,.046,0,0)],.55,"blanc",PK,m=a); MOD["k_avantg"]=a.contour(.016)
a=loft([(-.285,.074,.078,0,0,CRE),(-.245,.076,.080,0,0,CRE),(-.24,.076,.080,0,0,CAM),(.02,.064,.068,0,0)],.5,"tissu",CAM); loft([(-.345,.030,.036,0,.01),(-.30,.045,.050,0,.01),(-.25,.040,.046,0,0)],.55,"blanc",PK,m=a); boite(-.075,-.05,-.03,-.062,.01,.03,"tissu",CAM2,a); MOD["k_avant"]=a.contour(.016)
c=M(); loft([(-.34,.232,.182,0,-.008),(-.28,.230,.180,0,-.006),(0,.188,.140,0,0)],.5,"tissu",CAM,bas=False,m=c); loft([(-.345,.235,.185,0,-.008),(-.315,.234,.184,0,-.007)],.5,"blanc",CAM2,bas=False,m=c)
for s in(-1,1): boite(min(s*.07,s*.17),-.19,.13,max(s*.07,s*.17),-.07,.186,"tissu",CAM2,c)
boite(.185,-.20,-.09,.285,.01,.09,"tissu",(.46,.30,.19),c); boite(.188,-.09,-.095,.292,.02,.095,"blanc",(.38,.24,.15),c); boite(.288,-.11,-.015,.300,-.06,.015,"blanc",LAI,c)
MOD["k_pan"]=c.contour(.016)
c=M()                                                                                                                                 # trousseau de clés
cone(8,.055,-.01,.01,"blanc",LAI,r1=.055,m=c)
q=M(); q.add(c,mat(rx=math.pi/2)); c=q
for i,(dx,l) in enumerate(((-.035,.12),(-.012,.15),(.012,.13),(.035,.11))): boite(dx-.007,-.05-l,-.006+.006*i,dx+.007,-.045,.004+.006*i,"blanc",(LAI,(.70,.72,.76))[i%2],c); boite(dx-.007,-.05-l,-.006+.006*i,dx+.022,-.03-l,.004+.006*i,"blanc",(LAI,(.70,.72,.76))[i%2],c)
MOD["cles"]=c.contour(.007)
# ---------------------------------------------------------------- Blue : 24 ans, fils d'Angel (fiche validée par DidiKaria)
RS,RS2,BM=(.50,.065,.105),(.36,.04,.08),(.16,.42,.92); PULL,PULL2=(.105,.135,.31),(.075,.095,.23)
def tete_blue(face):
    h=loft([(0,.112,.102,0,.0),(.06,.162,.147,0,.01),(.24,.188,.173,0,0),(.40,.183,.168,0,0)],.5,"blanc",SK,face=face); r=random.Random(8)
    loft([(-.06,.052,.052,0,-.01),(.03,.052,.052,0,-.01)],.5,"blanc",SK,m=h,bas=False,haut=False)
    loft([(-.02,.150,.05,0,-.125),(.08,.190,.10,0,-.09),(.17,.210,.135,0,-.062),(.27,.216,.165,0,-.036),(.36,.216,.198,0,-.012),(.44,.182,.172,0,-.01),(.485,.095,.095,0,-.01)],.55,"cheveux",RS,m=h)
    for i in range(7): x=-.15+i*.05; pointe(h,(x,.02,-.155),(x*.18,-.12-.04*((i*3)%4)/3,-.012),.045,RS2 if i%3==1 else RS)
    for i in range(6): x=-.15+i*.06; pointe(h,(x,.42,.155),(r.uniform(-.01,.05),-.135-(i%2)*.04,.04),.044,BM if i>=4 else RS2 if i==2 else RS)
    for s in(-1,1):
        loft([(-.03,.020,.040,s*.190,.045),(.10,.030,.065,s*.204,.045),(.33,.034,.075,s*.196,.045)],.4,"cheveux",BM if s>0 else RS,m=h); pointe(h,(s*.190,-.02,.045),(-s*.02,-.09,.01),.036,BM if s>0 else RS)
    for i in range(9):
        a=r.uniform(0,2*math.pi); pointe(h,(.15*math.sin(a),.44,.14*math.cos(a)-.01),(math.sin(a)*.05+.01,.035,math.cos(a)*.05-.03),.05,RS2 if i%3==0 else RS)
    return h
t=loft([(-.10,.205,.150,0,0),(.0,.200,.148,0,0),(.16,.186,.132,0,0),(.38,.205,.136,0,0),(.52,.185,.112,0,0),(.58,.085,.075,0,0)],.5,"tissu",PULL)
loft([(-.115,.198,.143,0,0),(-.06,.206,.152,0,0)],.5,"tissu",PULL2,m=t); loft([(.52,.105,.095,0,-.004),(.60,.098,.088,0,-.006)],.5,"tissu",PULL2,m=t,haut=False)
for s in(-1,1): t.quad((s*.004,.355,.142),(s*.004+.012,.355,.142),(s*.075+.012,.55,.10),(s*.075,.55,.10),"blanc",(.80,.83,.88)); t.quad((s*.004+.012,.355,.142),(s*.004,.355,.142),(s*.075,.55,.10),(s*.075+.012,.55,.10),"blanc",(.80,.83,.88))
for dx,dy in((-.022,.335),(.010,.335),(-.006,.352),(-.006,.318)): boite(dx,dy,.132,dx+.013,dy+.013,.156,"blanc",(.92,.94,.98),t)                 # bague en argent
perso("b_",SK,t,PULL,SK,(.20,.20,.235),(.13,.12,.14),PULL2,tete_blue("v_blue"),.96)
for v,f_ in(("b_tetef","vf_blue"),("b_tetes","vs_blue")): MOD[v]=M().add(tete_blue(f_),mat(s=ST)).contour(.018)
a=loft([(-.335,.080,.084,0,0,PULL2),(-.28,.082,.086,0,0,PULL),(-.12,.072,.076,0,0),(.02,.062,.066,0,0)],.5,"tissu",PULL)                   # manches trop longues
loft([(-.385,.030,.038,0,.01),(-.32,.046,.050,0,.01)],.5,"blanc",SK,m=a); MOD["b_avant"]=a.contour(.018)
c=M(); loft([(-.13,.208,.152,0,0),(0,.200,.146,0,0)],.5,"tissu",PULL2,bas=False,m=c); MOD["b_pan"]=c.contour(.016)
# ---------------------------------------------------------------- Elior et Angel : modèles de Freezing Memory, accessoires en plus
def tete_e(face):
    s=base.tete_base; base.tete_base=lambda f,*a: s(face,*a); h=base.tete_elior(False); base.tete_base=s; return h
for v,f_ in(("e_tetef","vf_elior"),("e_tetes","vs_elior")): MOD[v]=M().add(tete_e(f_),mat(s=ST)).contour(.018)
def change(m,av,ap):
    dx,dy=(T[ap][0]-T[av][0])/256,-(T[ap][1]-T[av][1])/256; x0,y0=T[av]; o=M()
    f=lambda u:(u[0]+dx,u[1]+dy) if x0/256<=u[0]<=(x0+32)/256 and 1-(y0+32)/256<=u[1]<=1-y0/256 else u
    for a,b,c,n,col in m.t: o.t.append([(a[0],f(a[1])),(b[0],f(b[1])),(c[0],f(c[1])),n,col])
    return o
MOD["a_tetef"]=change(MOD["a_tete"],"visage","vf_angel"); MOD["a_tetes"]=change(MOD["a_tete"],"visage","vs_angel")
m=M(); loft([(-.235,.064,.070,0,0),(-.205,.064,.070,0,0)],.5,"blanc",(.30,.19,.12),m=m); boite(-.02,-.24,.058,.02,-.20,.084,"blanc",(.92,.88,.72),m); MOD["montre"]=m.contour(.008)
m=M(); boite(.10,.30,.10,.21,.60,.170,"tissu",(.86,.84,.78),m); boite(.10,.57,-.14,.21,.61,.170,"tissu",(.92,.90,.84),m); boite(.10,.26,-.165,.21,.60,-.12,"tissu",(.86,.84,.78),m); boite(.10,.34,.168,.21,.37,.176,"blanc",(.62,.20,.22),m); MOD["torchon"]=m.contour(.012)
for k in("h_torse","h_tete","h_bras","h_avant","h_cuisse","h_tibia","h_pan","epee","pistolet"): MOD.pop(k,None)
# ---------------------------------------------------------------- décor : lumière calculée ici, sommet par sommet
def lot(): return []
def surf(S,o,ux,vy,L_,H_,tex,col,rep=1.,sub=2,trou=None):
    """rectangle pavé : o coin bas-gauche, ux et vy directions unitaires ; trou(u,v) -> vrai pour percer"""
    o,ux,vy=(np.array(q,float) for q in(o,ux,vy)); st=rep/sub; nx,ny=round(L_/st),round(H_/st); sx,sy=L_/nx,H_/ny; m=M()
    for i in range(nx):
        for j in range(ny):
            if trou and trou((i+.5)*sx,(j+.5)*sy): continue
            a=o+ux*i*sx+vy*j*sy; r=((i%sub)/sub,(j%sub)/sub,(i%sub+1)/sub,(j%sub+1)/sub); m.quad(a,a+ux*sx,a+ux*sx+vy*sy,a+vy*sy,tex,col,r)
    S.append((m,1,0))
def met(S,m,x=0,y=0,z=0,ry=0,cont=0.,lum=1): # lum 0 : objet lumineux, non éclairé
    q=M().add(m,mat(x,y,z,ry)); n=len(q.t)
    if cont: q.contour(cont)
    S.append((q,lum,n if cont else 0))
def cuit(S,amb,lampes,occ=None):
    out=[]
    for m,lum,nc in S:
        for i,(a,b,c,n,col) in enumerate(m.t):
            if not lum or(nc and i>=nc): out.append([a,b,c,n,col]); continue
            cs=[]
            for p,_ in(a,b,c):
                v=np.array(amb(p,n),float)
                for lp,lc,lr in lampes:
                    dv=np.array(lp)-p; ds=np.linalg.norm(dv)+1e-6; f=max(0,1-(ds/lr)**2)**2; v+=np.array(lc)*f*(.25+.75*max(0,float(np.dot(n,dv/ds))))
                k=occ(p,n) if occ else 1; cs.append(tuple(min(1.,col[j]*v[j]*k) for j in range(3)))
            out.append(["sol",[a[0],b[0],c[0]],[a[1],b[1],c[1]],[n]*3,cs])
    m=M(); m.t=out; return m
X1,Z1,H1=6.,11.,6.
# --- l'entrée
S=lot(); BO,PAP,NOY=(.42,.26,.17),(.36,.40,.42),(.33,.19,.12)
surf(S,(-X1,0,Z1),(1,0,0),(0,0,-1),12,11,"parquet",(.62,.42,.28))
surf(S,(-X1,H1,0),(1,0,0),(0,0,1),12,11,"boiserie",(.34,.27,.24),2,2)
def paroi(o,ux,L_,trou=None):
    t=trou or(lambda u,v:False)
    surf(S,o,ux,(0,1,0),L_,1,"boiserie",BO,1,2,lambda u,v:t(u,v)); surf(S,(o[0],o[1]+1,o[2]),ux,(0,1,0),L_,H1-1,"papier",PAP,1,2,lambda u,v:t(u,v+1))
MZ0,MZ1,MY0,MY1=3.5,5.5,.5,3.5
paroi((-X1,0,0),(1,0,0),12,lambda u,v:5<u<7 and v<2.5)                          # mur de la porte d'entrée
paroi((X1,0,0),(0,0,1),11,lambda u,v:MZ0<u<MZ1 and MY0<v<MY1)                 # x=+6 : le miroir
paroi((-X1,0,Z1),(0,0,-1),11)                                                 # x=-6 : l'horloge
paroi((X1,0,Z1),(-1,0,0),12,lambda u,v:(v<2.5 and(2<u<4 or 8<u<10))or(3<v<5.5 and 5<u<7))     # fond : deux couloirs, passage à l'étage
for m,_,_ in S[2:]:                                                           # normales vers l'intérieur
    for i,(a,b,c,n,col) in enumerate(m.t):
        g=(a[0]+b[0]+c[0])/3; 
        if np.dot(np.array([0,g[1],5.5])-g,n)<0: m.t[i]=[a,c,b,-n,col]
def couloir(x,y,h,l,col,fond):
    for s in(-1,1):
        o=(x+s*1,y,Z1) if s<0 else (x+s*1,y,Z1+l); surf(S,o,(0,0,-s) if s>0 else (0,0,1),(0,1,0),l,h,"papier",col,1,2); m=S[-1][0]
        for i,(a,b,c,n,cc) in enumerate(m.t):
            if n[0]*s>0: m.t[i]=[a,c,b,-n,cc]
    surf(S,(x-1,y,Z1+l),(1,0,0),(0,0,-1),2,l,"parquet",(.55,.36,.24),1,2); surf(S,(x-1,y+h,Z1),(1,0,0),(0,0,1),2,l,"bois",(.25,.18,.15),1,1)
    surf(S,(x+1,y,Z1+l),(-1,0,0),(0,1,0),2,h,"blanc",fond,1,1)
couloir(-3,0,2.5,5,(.40,.36,.32),(.9,.62,.34)); couloir(3,0,2.5,4,(.22,.22,.24),(.02,.02,.03)); couloir(0,3,2.5,4,(.24,.24,.27),(.02,.02,.03))
for z0,z1_,x0,x1_,yy in((.6,6,-1,1,.012),): 
    for i in range(11): S.append((M(),1,0)); S[-1][0].quad((x0,yy,z0+(i+1)*.49),(x1_,yy,z0+(i+1)*.49),(x1_,yy,z0+i*.49),(x0,yy,z0+i*.49),"tapis",(.52,.09,.12))
    for s in(-1,1): m=M(); m.quad((s*1-.06,yy+.006,z1_),(s*1+.06,yy+.006,z1_),(s*1+.06,yy+.006,z0),(s*1-.06,yy+.006,z0),"blanc",(.72,.55,.24)); S.append((m,1,0))
m=M()                                                                          # escalier : 12 marches, puis la galerie
for i in range(12):
    y,z=(i+1)*.25,6+i*.3
    for x0,x1_,tx,cl in((-1.6,-1,"bois",NOY),(-1,1,"tapis",(.52,.09,.12)),(1,1.6,"bois",NOY)):
        m.quad((x0,y-.25,z),(x0,y,z),(x1_,y,z),(x1_,y-.25,z),tx,coul(cl,.8)); m.quad((x0,y,z+.3),(x1_,y,z+.3),(x1_,y,z),(x0,y,z),tx,cl)
    for s in(-1,1):
        q=[(s*1.6,0,z+.3),(s*1.6,0,z),(s*1.6,y,z),(s*1.6,y,z+.3)]; q=q if s<0 else q[::-1]; m.quad(*(q if s>0 else q[::-1]) ,"boiserie",BO)
for i,(a,b,c,n,col) in enumerate(m.t):                                         # orientation : vers l'avant, le haut ou l'extérieur
    w=np.array([math.copysign(1,a[0][0]) if abs(n[0])>.5 else 0,abs(n[1]),-abs(n[2])])
    if np.dot(n,w)<0: m.t[i]=[a,c,b,-n,col]
S.append((m,1,0))
for x0,x1_ in((-6,-1.6),(1.6,6)): surf(S,(x0,3,Z1),(1,0,0),(0,0,-1),x1_-x0,1.4,"parquet",(.55,.36,.24),.7,1); surf(S,(x0,2.72,9.6),(1,0,0),(0,0,1),x1_-x0,1.4,"bois",(.30,.20,.16),.7,1); q=boite(x0,2.70,9.52,x1_,3.04,9.62,"bois",NOY,None,1); met(S,q)
surf(S,(-1.6,3,Z1),(1,0,0),(0,0,-1),3.2,1.4,"tapis",(.52,.09,.12),.8,1)
q=M()
for x in list(np.arange(-5.8,-1.6,.42))+list(np.arange(1.75,6,.42)): loft([(3.04,.05,.05,x,9.58),(3.35,.03,.03,x,9.58),(3.5,.055,.055,x,9.58),(3.85,.03,.03,x,9.58)],.4,"bois",NOY,m=q)
for x0,x1_ in((-6,-1.6),(1.6,6)): boite(x0,3.85,9.50,x1_,3.95,9.66,"bois",BO,q)
for s in(-1,1):
    for i in range(0,12): z=6.15+i*.3; y=(i+1)*.25; boite(s*1.5-.03,y,z-.03,s*1.5+.03,y+.85,z+.03,"bois",NOY,q)
    a=(s*1.5,1.10,6.05); b=(s*1.5,4.0,9.55); w=.06
    for (u0,v0),(u1,v1) in(((-w,0),(w,0)),((w,0),(w,.09)),((w,.09),(-w,.09)),((-w,.09),(-w,0))): q.quad((a[0]+u0,a[1]+v0,a[2]),(b[0]+u0,b[1]+v0,b[2]),(b[0]+u1,b[1]+v1,b[2]),(a[0]+u1,a[1]+v1,a[2]),"bois",BO)
    loft([(0,.13,.13,s*1.5,6.0),(1.15,.11,.11,s*1.5,6.0),(1.2,.16,.16,s*1.5,6.0),(1.36,.13,.13,s*1.5,6.0),(1.45,.04,.04,s*1.5,6.0)],.4,"bois",BO,m=q)
met(S,q,cont=.010)
def cadre_(w,h,tex,col=(1,1,1),b=.10,cb=(.70,.52,.22)):
    m=M(); m.quad((-w/2,0,.03),(w/2,0,.03),(w/2,h,.03),(-w/2,h,.03),tex,col)
    for x0,y0,x1_,y1 in((-w/2-b,-b,w/2+b,0),(-w/2-b,h,w/2+b,h+b),(-w/2-b,0,-w/2,h),(w/2,0,w/2+b,h)): boite(x0,y0,0,x1_,y1,.08,"bois",cb,m)
    return m
for x in(-3,3): met(S,cadre_(1.2,2.0,"vitre",(1,1,1),.12,NOY),x,1.7,.0,0,.012)
for x,y,z,ry,k,w in((-5.98,2.1,7.6,math.pi/2,0,1.0),(-5.98,2.2,1.6,math.pi/2,1,1.1),(5.98,2.2,1.7,-math.pi/2,2,1.0),(5.98,2.3,8.2,-math.pi/2,1,1.0),(4.6,3.9,10.98,math.pi,0,.8),(-4.6,3.9,10.98,math.pi,2,.8)): met(S,cadre_(w,w*1.25,"tableau%d"%k),x,y,z,ry,.012)
q=M()                                                                          # le cadre du miroir
for y0,y1,z0,z1_ in((MY0-.18,MY0,MZ0-.18,MZ1+.18),(MY1,MY1+.18,MZ0-.18,MZ1+.18),(MY0,MY1,MZ0-.18,MZ0),(MY0,MY1,MZ1,MZ1+.18)): boite(X1-.10,y0,z0,X1+.001,y1,z1_,"bois",(.78,.58,.24),q,.5)
loft([(MY1+.16,.05,.55,X1-.05,4.5),(MY1+.34,.05,.32,X1-.05,4.5),(MY1+.5,.04,.08,X1-.05,4.5)],.3,"blanc",(.86,.66,.28),m=q); met(S,q,cont=.012)
q=M(); boite(-.45,0,-.30,.45,.55,.30,"boiserie",(.40,.23,.14),q); boite(-.33,.55,-.24,.33,1.75,.24,"bois",(.36,.20,.12),q); boite(-.43,1.75,-.29,.43,2.45,.29,"bois",(.40,.23,.14),q); loft([(2.45,.48,.33,0,0),(2.55,.48,.33,0,0),(2.75,.20,.2,0,0),(2.82,.04,.04,0,0)],.3,"bois",(.46,.28,.16),m=q)
q.quad((-.22,.62,.245),(.22,.62,.245),(.22,1.68,.245),(-.22,1.68,.245),"blanc",(.06,.045,.04)); q.quad((-.29,1.81,.295),(.29,1.81,.295),(.29,2.39,.295),(-.29,2.39,.295),"cadran",(1,1,1))
def aig(m,ang,l,w): 
    e=np.array([-math.sin(ang)*-1,math.cos(ang),0]); n_=np.array([e[1],-e[0],0]); o=np.array([0,2.10,.302]); m.quad(o-n_*w,o+n_*w,o+n_*w*.4+e*l,o-n_*w*.4+e*l,"blanc",(.10,.05,.05))
aig(q,7*math.pi/6,.15,.018); aig(q,0,.22,.012); met(S,q,-X1+.32,0,4.5,math.pi/2,.014)
q=M(); boite(-.85,1.75,0,.85,1.95,.05,"bois",(.44,.27,.17),q)                    # portemanteau : cinq crochets, un vide
r=random.Random(3)
for i in range(5):
    x=-.68+i*.34; boite(x-.015,1.80,.05,x+.015,1.84,.16,"metal",(.72,.62,.40),q); boite(x-.015,1.84,.14,x+.015,1.89,.16,"metal",(.72,.62,.40),q)
    if i!=3: cl=((.30,.32,.36),(.42,.10,.16),(.20,.28,.24),None,(.45,.38,.30))[i]; loft([(.72+.1*(i%2),.17,.09,x,.12),(1.2,.13,.09,x,.12),(1.72,.09,.07,x,.12),(1.82,.03,.03,x,.12)],.4,"tissu",cl,m=q)
met(S,q,4.7,0,.01,0,.012)
q=M(); boite(-.7,.80,-.24,.7,.88,.24,"bois",(.44,.27,.17),q)
for x in(-.6,.6):
    for z in(-.16,.16): loft([(0,.03,.03,x,z),(.80,.045,.045,x,z)],.3,"bois",NOY,m=q)
loft([(.88,.07,.07,.1,0),(1.0,.12,.12,.1,0),(1.15,.05,.05,.1,0),(1.2,.08,.08,.1,0)],.5,"blanc",(.30,.42,.52),m=q)
for i in range(6): a=i*1.05; pointe(q,(.1,1.18,0),(.16*math.sin(a),.24+.04*(i%2),.16*math.cos(a)),.022,(.34,.30,.20),"tissu")
met(S,q,5.6,0,7.6,-math.pi/2,.012)
q=M(); boite(-.02,4.3,-.02,.02,6,.02,"metal",(.5,.4,.2),q); loft([(4.05,.10,.10,0,0),(4.2,.16,.16,0,0),(4.32,.05,.05,0,0)],.5,"metal",(.78,.60,.28),m=q); cone(10,.82,4.12,4.17,"metal",(.78,.60,.28),r1=.82,m=q)
for i in range(8): a=i*math.pi/4; x,z=.78*math.sin(a),.78*math.cos(a); boite(x-.03,4.17,z-.03,x+.03,4.36,z+.03,"blanc",(.92,.88,.76),q)
met(S,q,0,0,4.5,0,.012); q=M()
for i in range(8): a=i*math.pi/4; cone(4,.03,4.36,4.48,"blanc",(1,.86,.52),.78*math.sin(a),.78*math.cos(a),m=q)
met(S,q,0,0,4.5,lum=0)
LU=[((0,4.0,4.5),(1.05,.74,.44),10.5),((-3,1.7,14.6),(1.3,.80,.40),5.2),((-3,3.2,1.2),(.14,.20,.34),3.6),((3,3.2,1.2),(.14,.20,.34),3.6),((0,4.6,9.2),(.10,.10,.18),4)]
def occ(p,n):
    k=1.
    if p[2]<=Z1+.01:
        for dd,a in((X1-abs(p[0]),abs(n[0])),(p[2],n[2]),(Z1-p[2],-n[2]),(p[1],n[1])):
            if a<.5: k*=.62+.38*min(1,max(0,dd)/1.1)
        if p[2]>9.55 and p[1]<2.9: k*=.62
    else: k*=max(.12,1-(p[2]-Z1)/4.2) if p[0]>-1.5 else 1
    return k
MOD["dedans"]=cuit(S,lambda p,n:(.235,.225,.265),LU,occ)
# --- le perron, sous la pluie
S=lot(); PI_=(.40,.41,.48)
def chemin(x,z): return abs(x)<1.7+.35*math.sin(z*1.7)
m={k:M() for k in(0,1)}
for i in range(-13,13):
    for j in range(-16,0):
        c_=chemin(i+.5,j+.5) and j>-15; z=j-.3; tx,cl=("gravier",(.52,.49,.50)) if c_ else ("herbe",(.20,.30,.22))
        if j==-16 or abs(i+.5)>11: cl=coul(cl,.7)
        for a in(0,.5):
            for b in(0,.5): m[0].quad((i+a,-.75,z+b+.5),(i+a+.5,-.75,z+b+.5),(i+a+.5,-.75,z+b),(i+a,-.75,z+b),tx,cl,(a,.5-b,a+.5,1-b))
S.append((m[0],1,0))
def fac(u,v): return 12<u<14 and .75<v<3.25
surf(S,(13,-.75,-.3),(-1,0,0),(0,1,0),26,10.5,"pierre",PI_,1,2,fac)
q=M()                                                                          # embrasure, colonnes, auvent
for s in(-1,1): boite(s*1.0-(.0 if s>0 else .0),0,-.3,s*1.0+s*.001,2.5,0,"pierre",PI_,q)
for x,nx in((1,-1),(-1,1)): a=[(x,0,-.3),(x,0,0),(x,2.5,0),(x,2.5,-.3)]; q.quad(*(a if nx<0 else a[::-1]),"pierre",PI_); q.quad(*(a[::-1] if nx<0 else a),"pierre",PI_)
q.quad((-1,2.5,-.3),(1,2.5,-.3),(1,2.5,0),(-1,2.5,0),"pierre",PI_); q.quad((-1,0,0),(1,0,0),(1,0,-.3),(-1,0,-.3),"pierre",PI_)
boite(-2.1,-.76,-2.2,2.1,0,-.3,"pierre",(.46,.47,.53),q,1)
for i in range(2): boite(-2.1,-.76,-2.5-i*.3,2.1,-.25*(i+1),-2.2-i*.3,"pierre",(.46,.47,.53),q,1)
for s in(-1,1):
    boite(min(s*1.7,s*2.1),0,-2.2,max(s*1.7,s*2.1),.25,-1.8,"pierre",PI_,q); cone(8,.17,.25,3.0,"pierre",(.52,.53,.60),s*1.9,-2.0,r1=.14,m=q,base=False); boite(s*1.9-.24,3.0,-2.24,s*1.9+.24,3.15,-1.76,"pierre",PI_,q)
    boite(min(s*1.75,s*2.05),0,-1.8,max(s*1.75,s*2.05),.62,-.3,"pierre",PI_,q); boite(min(s*1.70,s*2.10),.62,-1.8,max(s*1.70,s*2.10),.72,-.3,"pierre",(.52,.53,.60),q)
boite(-2.4,3.15,-2.5,2.4,3.4,-.3,"pierre",(.44,.45,.52),q,1); met(S,q,cont=.014)
for x,y in((-9,1),(-5.5,1),(5.5,1),(9,1),(-9,5),(-5.5,5),(-1.8,5.2),(1.8,5.2),(5.5,5),(9,5)): met(S,cadre_(1.3,2.2,"vitre",(.9,.95,1),.14,(.36,.37,.43)),x,y,-.3,math.pi,.014)
q=M(); boite(-.13,2.62,-.95,.13,2.68,-.69,"metal",(.2,.2,.22),q); boite(-.13,3.0,-.95,.13,3.15,-.69,"metal",(.2,.2,.22),q)
for x in(-.11,.11):
    for z in(-.93,-.71): boite(x-.012,2.66,z-.012,x+.012,3.02,z+.012,"metal",(.2,.2,.22),q)
met(S,q,cont=.008); q=M(); boite(-.07,2.70,-.89,.07,2.96,-.75,"blanc",(1,.80,.46),q); q.quad((-.07,2.70,-.75),(-.07,2.70,-.89),(.07,2.70,-.89),(.07,2.70,-.75),"blanc",(1,.8,.46)); met(S,q,lum=0)
q=M()                                                                          # grille du portail
for x in np.arange(-12,12.01,.3):
    g=abs(x)<1.62; h_=1.9+(.35*(1-abs(x)/1.6) if g else 0); boite(x-.022,-.75,-14.02,x+.022,-.75+h_,-13.98,"metal",(.16,.16,.19),q); pointe(q,(x,-.75+h_,-14),(0,.16,0),.035,(.16,.16,.19),"metal")
for y in(-.45,.85): boite(-12,y,-14.03,12,y+.06,-13.97,"metal",(.16,.16,.19),q)
for s in(-1,1): boite(s*1.95-.28,-.8,-14.28,s*1.95+.28,1.6,-13.72,"pierre",PI_,q); boite(s*1.95-.36,1.6,-14.36,s*1.95+.36,1.75,-13.64,"pierre",(.52,.53,.60),q); cone(8,.2,1.75,2.1,"pierre",(.52,.53,.60),s*1.95,-14,r1=.08,m=q)
boite(-.09,.2,-14.06,.09,.42,-13.94,"metal",(.62,.48,.24),q); met(S,q,cont=.010)
r=random.Random(12)
def haie(l):
    m=M(); n=round(l/.8)
    for i in range(n): h_=1.05+r.uniform(-.08,.12); loft([(-.1,.46,.42,i*.8,0),(h_*.6,.48,.45,i*.8,0),(h_,.38,.34,i*.8,0)],.5,"sapin",(.16,.25,.19),m=m)
    return m
for s in(-1,1): met(S,haie(9.6),s*7.4,-.75,-3,math.pi/2,.02); met(S,haie(3.2),s*4.2+(-1.2),-.75,-1.0,0,.02)
def arbre(sd):
    rr=random.Random(sd); m=M()
    def br(p,dv,w,k):
        p=np.array(p,float); dv=np.array(dv,float); e=p+dv; u=np.cross(dv,(0,0,1.)); u=u/(np.linalg.norm(u)+1e-6); v=np.cross(u,dv); v/=np.linalg.norm(v)+1e-6
        A=[p+u*w,p+v*w,p-u*w,p-v*w]; w2=w*.62; B=[e+u*w2,e+v*w2,e-u*w2,e-v*w2]
        for i in range(4):
            j=(i+1)%4; n=np.cross(A[j]-A[i],B[i]-A[i]); q_=(A[i],A[j],B[j],B[i]) if np.dot(n,(A[i]+A[j])/2-p)>0 else (A[j],A[i],B[i],B[j]); m.quad(*q_,"ecorce",(.26,.24,.27))
        if k: 
            for _ in range(3 if k>1 else 2): br(e,dv*.68+np.array([rr.uniform(-.6,.6),rr.uniform(-.1,.3),rr.uniform(-.6,.6)])*np.linalg.norm(dv)*.62,w2,k-1)
    br((0,-.2,0),(rr.uniform(-.2,.2),2.0,rr.uniform(-.2,.2)),.2,3); return m
for x,z,s_ in((-9.6,-8,1),(9.8,-6,2),(5.9,-12,3),(-5.6,-12.2,4),(-10.5,-13,5),(10.6,-12,6)): met(S,arbre(s_),x,-.75,z,s_)
q=M()
for x,z,a,b in((.9,-6.2,.7,.35),(-1.1,-9.5,.55,.3),(.2,-11.8,.8,.3),(-3.6,-5.5,.6,.35)):
    n=9; P=[(x+a*math.sin(2*math.pi*i/n),-.738,z+b*math.cos(2*math.pi*i/n)) for i in range(n)]
    for i in range(n): q.tri((x,-.738,z),P[i],P[(i+1)%n],*[uv("blanc",.5,.5)]*3,(.50,.56,.70))
S.append((q,1,0))
LE=[((0,2.55,-1.35),(1.25,.84,.46),8.5),((0,2.6,-.82),(.5,.34,.18),2.6)]
def occ2(p,n): return .62+.38*min(1,max(0,-.3-p[2])/1.0) if n[1]>.5 and abs(p[0])>2.1 else 1.
MOD["dehors"]=cuit(S,lambda p,n:np.array((.20,.235,.36))*(.7+.45*max(0,n[1])),LE,occ2)
m=M(); boite(0,0,-.05,.985,2.48,.05,"boiserie",(.36,.17,.12),m); 
for y0,y1 in((.15,1.05),(1.2,2.3)):
    for z in(-.065,.05): boite(.14,y0,z,.84,y1,z+.015,"bois",(.42,.21,.14),m)
for z in(-.12,.05): boite(.86,1.05,z,.92,1.20,z+.07,"metal",(.82,.64,.30),m)
MOD["battant"]=m.contour(.010)
m=M(); boite(-.012,-.62,-.012,.012,0,.012,"metal",(.80,.62,.30),m); q=M(); cone(10,.085,-.012,.012,"metal",(.92,.72,.34),r1=.085,m=q); m.add(q,mat(0,-.66,0,0,1,rx=math.pi/2)); MOD["balancier"]=m.contour(.006)
sk=[]                                                                          # ciel de nuit
for i in range(12):
    a0,a1=i*math.pi/6,(i+1)*math.pi/6
    for (h0,c0),(h1,c1) in zip(((-6,(.07,.085,.14)),(4,(.085,.10,.17)),(16,(.05,.06,.115))),((4,(.085,.10,.17)),(16,(.05,.06,.115)),(34,(.02,.025,.06)))):
        r0,r1=(40,40) if h1<30 else (40,2); A=(r0*math.sin(a0),h0,r0*math.cos(a0)); B=(r0*math.sin(a1),h0,r0*math.cos(a1)); C=(r1*math.sin(a1),h1,r1*math.cos(a1)); D=(r1*math.sin(a0),h1,r1*math.cos(a0)); sk+= [((A,B,C),(c0,c0,c1)),((A,C,D),(c0,c1,c1))]
MOD["ciel"]=("ciel",sk)
# ---------------------------------------------------------------- couloir, cuisine, salle à manger (z > 0 partout)
def mur(S,x0,z0,L_,n,H_,bas=("boiserie",BO),haut=("papier",PAP),trous=(),y0=0.,hb=1.):
    """mur vu du côté de la normale n ; u part de (x0,z0) ; trous : (u0,u1,v0,v1), au demi-mètre"""
    ux={(0,1):(1,0,0),(0,-1):(-1,0,0),(1,0):(0,0,-1),(-1,0):(0,0,1)}[n]; t=lambda dv:(lambda u,v:any(a<u<b_ and c_<v+dv<d_ for a,b_,c_,d_ in trous))
    if hb: surf(S,(x0,y0,z0),ux,(0,1,0),L_,hb,bas[0],bas[1],1,2,t(0))
    surf(S,(x0,y0+hb,z0),ux,(0,1,0),L_,H_-hb,haut[0],haut[1],1,2,t(hb))
def sol_(S,x0,z0,L_,P_,tex,col): surf(S,(x0,0,z0+P_),(1,0,0),(0,0,-1),L_,P_,tex,col)
def plaf(S,x0,z0,L_,P_,y,tex,col,rep=1): surf(S,(x0,y,z0),(1,0,0),(0,0,1),L_,P_,tex,col,rep,1)
def porte_(w,h,col,poignee=.86):
    m=boite(-w/2,0,0,w/2,h,.05,"bois",col)
    for y0,y1 in((.12,h*.42),(h*.48,h-.14)): boite(-w/2+.13,y0,.05,w/2-.13,y1,.075,"boiserie",coul(col,1.18),m)
    for x0,x1_,y0,y1 in((-w/2-.12,-w/2,0,h+.12),(w/2,w/2+.12,0,h+.12),(-w/2,w/2,h,h+.12)): boite(x0,y0,0,x1_,y1,.11,"bois",NOY,m)
    boite(w/2-.13,1.0,.05,w/2-.07,1.16,.13,"metal",(.82,.64,.30),m); return m
def assiette(m=None,y=0.,col=(.95,.94,.90)):
    m=m or M(); cone(10,.075,y,y+.012,"blanc",coul(col,.8),r1=.135,m=m); cone(10,.135,y+.012,y+.016,"blanc",col,r1=.085,m=m,base=False)
    P=[(.085*math.sin(2*math.pi*i/10),y+.014,.085*math.cos(2*math.pi*i/10)) for i in range(10)]
    for i in range(1,9): m.tri(P[0],P[i],P[i+1],*[uv("blanc",.5,.5)]*3,coul(col,.9))
    return m
def casserole(r_,h,col,m,x,y,z,man=0):
    cone(10,r_,y,y+h,"metal",col,x,z,r1=r_,m=m); P=[(x+r_*.93*math.sin(2*math.pi*i/10),y+h-.02,z+r_*.93*math.cos(2*math.pi*i/10)) for i in range(10)]
    for i in range(1,9): m.tri(P[0],P[i],P[i+1],*[uv("blanc",.5,.5)]*3,(.62,.26,.14))
    if man: boite(x+r_-.01,y+h-.05,z-.015,x+r_+man,y+h-.02,z+.015,"bois",(.25,.15,.10),m)
def bouteille(m,x,y,z,col=(.10,.24,.15)):
    cone(8,.042,y,y+.20,"blanc",col,x,z,r1=.042,m=m); cone(8,.042,y+.20,y+.25,"blanc",col,x,z,r1=.015,m=m,base=False); cone(6,.015,y+.25,y+.32,"blanc",(.45,.10,.12),x,z,r1=.015,m=m,base=False); boite(x-.03,y+.06,z+.030,x+.03,y+.15,z+.046,"blanc",(.90,.86,.72),m)
def chaise_():
    m=M(); boite(-.22,.43,-.21,.22,.48,.21,"bois",(.44,.27,.17),m)
    for x in(-.19,.19):
        boite(x-.022,0,.165,x+.022,.43,.21,"bois",NOY,m); boite(x-.022,0,-.21,x+.022,1.02,-.165,"bois",NOY,m)
    boite(-.19,.90,-.205,.19,1.0,-.17,"bois",(.44,.27,.17),m); boite(-.19,.68,-.20,.19,.74,-.175,"bois",(.44,.27,.17),m); boite(-.19,.18,-.02,.19,.21,.02,"bois",NOY,m); return m
CR,CARR=(.78,.70,.55),(.74,.70,.66)
def piece(S,bx,LUM,amb):
    x0,z0,x1_,z1_=bx
    def oc(p,n):
        k=1.
        for dd,a in((p[0]-x0,n[0]),(x1_-p[0],-n[0]),(p[2]-z0,n[2]),(z1_-p[2],-n[2]),(p[1],n[1])):
            if a<.5: k*=.62+.38*min(1,max(0,dd)/.9)
        return k
    return cuit(S,lambda p,n:amb,LUM,oc)
out=M()
S=lot()                                                                        # couloir : de l'entrée à la cuisine
sol_(S,-1,.3,2,4.7,"parquet",(.55,.36,.24)); plaf(S,-1,.3,2,4.7,2.5,"bois",(.26,.19,.16))
mur(S,-1,5,4.7,(1,0),2.5); mur(S,1,.3,4.7,(-1,0),2.5); mur(S,-1,.3,2,(0,1),2.5)
met(S,porte_(1.3,2.1,(.36,.17,.12)),0,0,.31,0,.012); met(S,porte_(.95,2.0,(.24,.20,.19)),.99,0,2.6,-math.pi/2,.012)
met(S,cadre_(.6,.8,"tableau2"),-.98,1.35,1.6,math.pi/2,.010); met(S,cadre_(.5,.65,"tableau0"),-.98,1.45,4.2,math.pi/2,.010)
q=M(); boite(-.03,1.75,-.0,.03,1.95,.10,"metal",(.62,.48,.24),q); met(S,q,-.99,0,2.7,math.pi/2,.008); q=M(); cone(6,.05,1.95,2.10,"blanc",(1,.86,.55),r1=.07,m=q); met(S,q,-.89,0,2.7,lum=0)
out.t+=piece(S,(-1,.3,1,7),[((-.6,2.0,2.7),(1.0,.68,.38),4.2),((0,2.2,6.5),(.65,.5,.34),4)],(.22,.21,.24)).t
S=lot()                                                                        # cuisine
sol_(S,-4.5,5,9,6,"carrelage",CARR); plaf(S,-4.5,5.2,9,5.8,3.2,"bois",(.36,.28,.23))
FA=("faience",(.66,.72,.70)); HK=("papier",(.62,.52,.38))
mur(S,-4.5,5.2,9,(0,1),3.2,FA,HK,[(3.5,5.5,0,2.5)],hb=1.5); mur(S,4.5,11,9,(0,-1),3.2,FA,HK,[(3,6,0,2.5)],hb=1.5); mur(S,-4.5,11,5.8,(1,0),3.2,FA,HK,hb=1.5); mur(S,4.5,5.2,5.8,(-1,0),3.2,FA,HK,hb=1.5)
q=M()                                                                          # encadrements des deux passages
for x in(-1.08,1.0): boite(x,0,4.98,x+.08,2.5,5.26,"bois",NOY,q)
boite(-1.08,2.5,4.98,1.08,2.62,5.26,"bois",NOY,q); q.quad((-1,2.499,5.2),(-1,2.499,5.0),(1,2.499,5.0),(1,2.499,5.2),"bois",NOY)
for x in(-1.6,1.5): boite(x,0,10.94,x+.10,2.5,11.26,"bois",NOY,q)
boite(-1.6,2.5,10.94,1.6,2.64,11.26,"bois",NOY,q); q.quad((-1.5,2.499,10.94),(1.5,2.499,10.94),(1.5,2.499,11.26),(-1.5,2.499,11.26),"bois",NOY); met(S,q,cont=.010)
VT,PLN=(.27,.40,.36),(.60,.42,.27); q=M()
def meuble(m,x0,x1_,z0,z1_,sens,n):                                              # meuble bas ; sens : côté des portes
    boite(x0,.06,z0,x1_,.86,z1_,"blanc",VT,m); boite(x0-.03,.86,z0-.0,x1_+.03,.92,z1_+.0,"bois",PLN,m,.8); l=(z1_-z0)/n; x=x1_ if sens>0 else x0
    for i in range(n):
        a,b_=z0+i*l+.04,z0+(i+1)*l-.04
        for y0,y1 in((.12,.60),(.65,.81)): boite(x-.012,y0,a,x+.012,y1,b_,"boiserie",coul(VT,1.25),m); boite(x-.035,(y0+y1)/2-.012,(a+b_)/2-.05,x+.035,(y0+y1)/2+.012,(a+b_)/2+.05,"metal",(.80,.62,.30),m)
meuble(q,-4.5,-3.88,5.25,7.2,1,3); meuble(q,-4.5,-3.88,8.7,10.95,1,3); meuble(q,3.88,4.5,5.25,10.95,-1,7)
boite(-4.5,0,7.2,-3.80,.92,8.7,"metal",(.20,.20,.24),q); boite(-3.80,.18,7.35,-3.775,.62,7.9,"metal",(.34,.33,.36),q); boite(-3.80,.18,8.0,-3.775,.62,8.55,"metal",(.34,.33,.36),q); boite(-3.80,.72,7.3,-3.74,.75,8.6,"metal",(.82,.64,.30),q)
boite(-4.5,2.05,7.1,-3.75,2.25,8.8,"bois",NOY,q); boite(-4.5,2.25,7.4,-4.0,3.2,8.5,"faience",(.70,.62,.50),q)
casserole(.17,.20,(.72,.42,.24),q,-4.08,.93,8.25,.24); casserole(.13,.14,(.66,.67,.72),q,-4.12,.93,7.6,.20)
for i,(z,r_) in enumerate(((7.35,.12),(7.7,.10),(8.05,.13),(8.4,.09))):          # cuivres pendus à la hotte
    m=M(); cone(10,r_,0,.05,"metal",(.80,.46,.26),r1=r_,m=m); boite(-.012,.0,r_,.012,.02,r_+.2,"metal",(.6,.34,.2),m); q.add(m,mat(-3.74,1.72-r_*.4,z,math.pi/2,1,rx=-math.pi/2))
for z0,z1_ in((5.3,6.9),(7.7,10.9)):                                          # placards hauts ; celui des verres est ouvert
    boite(4.16,1.60,z0,4.5,2.45,z1_,"blanc",VT,q); n=round((z1_-z0)/.8)
    for i in range(n): a,b_=z0+i*(z1_-z0)/n+.04,z0+(i+1)*(z1_-z0)/n-.04; boite(4.145,1.65,a,4.17,2.40,b_,"boiserie",coul(VT,1.25),q); boite(4.12,1.70,b_-.09,4.16,1.80,b_-.06,"metal",(.80,.62,.30),q)
for y in(1.60,2.0,2.42): boite(4.18,y,6.9,4.5,y+.03,7.7,"bois",PLN,q)
q.quad((4.49,1.6,6.9),(4.49,1.6,7.7),(4.49,2.45,7.7),(4.49,2.45,6.9),"blanc",coul(VT,.5))
boite(3.82,1.62,6.86,4.17,2.43,6.90,"boiserie",coul(VT,1.25),q); boite(3.82,1.62,7.70,4.17,2.43,7.74,"boiserie",coul(VT,1.25),q)
for y in(1.63,2.03):
    for i in range(4): cone(6,.030,y,y+.13,"blanc",(.74,.86,.92),4.32,7.03+i*.18,r1=.040,m=q)
boite(-.80,.0,8.02,.80,.84,8.88,"blanc",(.42,.27,.19),q); boite(-.90,.84,7.94,.90,.92,8.96,"bois",PLN,q,.8)          # îlot
for x in(-.55,0,.55): boite(x-.22,.14,8.00,x+.22,.74,8.03,"boiserie",(.52,.34,.24),q); boite(x-.22,.14,8.87,x+.22,.74,8.90,"boiserie",(.52,.34,.24),q)
boite(.35,.92,8.2,.72,.945,8.7,"bois",(.74,.54,.34),q); [loft([(.945,.03,.03,.42+i*.08,8.35+.1*(i%2)),(.975,.045,.045,.42+i*.08,8.35+.1*(i%2)),(1.01,.02,.02,.42+i*.08,8.35+.1*(i%2))],.5,"blanc",(.80,.22,.16),m=q) for i in range(4)]
boite(.60,.95,8.25,.625,.96,8.62,"metal",(.8,.82,.86),q)
for i in range(4): cone(8,.055,.92,1.10-.02*i,"blanc",((.62,.30,.22),(.66,.58,.40),(.36,.46,.40),(.70,.66,.60))[i],4.28,5.6+i*.17,r1=.05,m=q)
boite(-4.40,.92,9.3,-4.0,.95,10.1,"faience",(.8,.8,.8),q); loft([(.95,.02,.02,-4.35,9.7),(1.25,.02,.02,-4.35,9.7)],.5,"metal",(.8,.8,.85),m=q); boite(-4.36,1.23,9.68,-4.14,1.26,9.72,"metal",(.8,.8,.85),q)
met(S,q,cont=.010); met(S,cadre_(1.2,1.1,"vitre",(1,1,1),.10,VT),-4.49,1.45,9.7,math.pi/2,.010)
def lampe_(x,z,y,col=(.27,.40,.36)):
    m=M(); boite(-.012,y+.22,-.012,.012,3.2,.012,"metal",(.2,.2,.2),m); cone(12,.34,y,y+.22,"blanc",col,r1=.06,m=m,base=False); cone(12,.33,y+.004,y+.21,"blanc",(1,.9,.68),r1=.05,m=m,base=False)
    for i in range(len(m.t)-24,len(m.t)): a_,b_,c_,n_,k_=m.t[i]; m.t[i]=[a_,c_,b_,-n_,k_]
    met(S,m,x,0,z,lum=0); m=M(); cone(8,.07,y+.02,y+.14,"blanc",(1,.92,.70),r1=.05,m=m); met(S,m,x,0,z,lum=0)
lampe_(0,8.4,2.15)
out.t+=piece(S,(-4.5,5,4.5,11),[((0,2.25,8.4),(1.25,.98,.66),7.6),((-3.6,1.5,8.0),(.75,.34,.12),2.6),((-4.2,1.9,9.7),(.10,.16,.28),2.5)],(.27,.255,.26)).t
S=lot()                                                                        # salle à manger
sol_(S,-4.5,11,9,7,"parquet",(.58,.38,.26)); plaf(S,-4.5,11.2,9,6.8,3.2,"boiserie",(.34,.27,.24)); PS=("papier",(.46,.24,.25))
mur(S,-4.5,11.2,9,(0,1),3.2,haut=PS,trous=[(3,6,0,2.5)]); mur(S,4.5,18,9,(0,-1),3.2,haut=PS); mur(S,-4.5,18,6.8,(1,0),3.2,haut=PS); mur(S,4.5,11.2,6.8,(-1,0),3.2,haut=PS)
for i in range(9): m=M(); m.quad((-2.4,.012,12.3+(i+1)*.5),(2.4,.012,12.3+(i+1)*.5),(2.4,.012,12.3+i*.5),(-2.4,.012,12.3+i*.5),"tapis",(.20,.26,.36)); S.append((m,1,0))
q=M(); boite(-.72,.72,13.0,.72,.78,15.5,"bois",(.44,.27,.17),q,.8); boite(-.62,.60,13.1,.62,.72,15.4,"bois",NOY,q)
for x in(-.60,.60):
    for z in(13.15,15.35): loft([(0,.05,.05,x,z),(.35,.035,.035,x,z),(.62,.06,.06,x,z)],.4,"bois",NOY,m=q)
boite(-.30,.781,12.96,.30,.787,15.54,"tissu",(.86,.82,.74),q)                     # chemin de table
for x,z,a in((-1.02,13.75,math.pi/2),(-1.02,14.8,math.pi/2),(1.02,13.75,-math.pi/2),(1.02,14.8,-math.pi/2),(0,15.88,math.pi)): q.add(chaise_(),mat(x,0,z,a))
met(S,q,cont=.010)
q=M(); boite(-1.15,0,17.45,1.15,.95,18,"bois",(.40,.23,.14),q,.9); boite(-1.20,.95,17.40,1.20,1.0,18,"bois",(.48,.30,.18),q,.9); boite(-1.05,1.0,17.72,1.05,2.35,18,"bois",(.34,.20,.12),q,.9); boite(-1.15,2.35,17.64,1.15,2.48,18,"bois",(.48,.30,.18),q)
for s_ in(-1,1): boite(min(s_*.03,s_*1.06),.10,17.42,max(s_*.03,s_*1.06),.86,17.45,"boiserie",(.52,.32,.20),q)
boite(-.045,.50,17.395,.045,.64,17.425,"metal",(.86,.68,.32),q); boite(-.012,.53,17.385,.012,.60,17.396,"blanc",(.05,.03,.03),q)
for y in(1.42,1.86): boite(-1.05,y,17.62,1.05,y+.03,17.75,"bois",(.48,.30,.18),q)
for y in(1.03,1.45,1.89):
    for i in range(6): m=assiette(); q.add(m,mat(-.85+i*.34,y+.15,17.685,0,1.05,rx=math.pi/2-.18))
met(S,q,cont=.010)
for x in(-4.49,4.49): met(S,cadre_(1.3,1.9,"vitre",(1,1,1),.12,NOY),x,.95,14.3,math.pi/2 if x<0 else -math.pi/2,.012)
for x,y,z,ry,k,w in((-4.48,1.5,12.2,math.pi/2,1,.8),(4.48,1.5,16.6,-math.pi/2,0,.9),(-3,1.5,17.98,math.pi,2,.9),(3,1.5,17.98,math.pi,0,.8)): met(S,cadre_(w,w*1.25,"tableau%d"%k),x,y,z,ry,.012)
q=M(); boite(-.015,2.4,-.015,.015,3.2,.015,"metal",(.5,.4,.2),q); loft([(2.22,.06,.06,0,0),(2.32,.11,.11,0,0),(2.42,.04,.04,0,0)],.5,"metal",(.78,.60,.28),m=q); cone(10,.52,2.26,2.30,"metal",(.78,.60,.28),r1=.52,m=q)
for i in range(6): a=i*math.pi/3; boite(.48*math.sin(a)-.022,2.30,.48*math.cos(a)-.022,.48*math.sin(a)+.022,2.44,.48*math.cos(a)+.022,"blanc",(.92,.88,.76),q)
met(S,q,0,0,14.2,0,.010); q=M(); [cone(4,.022,2.44,2.53,"blanc",(1,.86,.52),.48*math.sin(i*math.pi/3),.48*math.cos(i*math.pi/3),m=q) for i in range(6)]; met(S,q,0,0,14.2,lum=0)
out.t+=piece(S,(-4.5,11,4.5,18),[((0,2.3,14.2),(1.15,.80,.46),7.4),((-3.9,1.9,14.3),(.12,.18,.32),2.8),((3.9,1.9,14.3),(.12,.18,.32),2.8),((0,2.2,10.6),(.3,.24,.16),3)],(.215,.20,.235)).t
MOD["cuisine"]=out
MOD["assiette"]=assiette().contour(.006); q=M(); [assiette(q,i*.016) for i in range(4)]; MOD["pile"]=q.contour(.006)
q=M(); cone(8,.028,0,.008,"blanc",(.70,.82,.90),r1=.028,m=q); cone(6,.006,.008,.07,"blanc",(.78,.88,.94),r1=.006,m=q,base=False); cone(8,.012,.07,.10,"blanc",(.74,.86,.94),r1=.036,m=q,base=False); cone(8,.036,.10,.16,"blanc",(.82,.92,.97),r1=.032,m=q,base=False); MOD["verre"]=q.contour(.005)
q=M(); boite(-.175,0,-.09,-.160,.006,.09,"metal",(.82,.84,.88),q); boite(.160,0,-.09,.175,.006,.09,"metal",(.82,.84,.88),q); boite(-.182,0,-.09,-.153,.006,-.04,"metal",(.9,.92,.95),q); MOD["couvert"]=q.contour(.004)
q=M(); bouteille(q,0,0,0); MOD["bouteille"]=q.contour(.007)
q=M(); loft([(0,.07,.07,0,0),(.03,.07,.07,0,0)],.5,"metal",(.36,.30,.24),m=q); loft([(.17,.07,.07,0,0),(.22,.03,.03,0,0)],.5,"metal",(.36,.30,.24),m=q)
for x in(-.055,.055):
    for z in(-.055,.055): boite(x-.006,.03,z-.006,x+.006,.17,z+.006,"metal",(.36,.30,.24),q)
boite(-.004,.22,-.05,.004,.30,.05,"metal",(.36,.30,.24),q); q.contour(.007); boite(-.035,.035,-.035,.035,.15,.035,"blanc",(1,.86,.52),q); MOD["lampe"]=q
q=chaise_(); MOD["chaise"]=q.contour(.010)
# ---------------------------------------------------------------- la cave : presque pas de lumière cuite, c'est la lampe de Niko qui éclaire
S=lot(); PC,BRQ=("pierre",(.62,.60,.62)),("brique",(.60,.50,.46))
sol_(S,-4,3.5,8,8.5,"pierre",(.50,.48,.48)); plaf(S,-4,3.5,8,8.5,2.6,"bois",(.40,.31,.25))
mur(S,-4,3.5,8,(0,1),2.6,PC,PC,[(3,5,0,2.5)],hb=1.); mur(S,4,12,8,(0,-1),2.6,PC,PC,hb=1.); mur(S,-4,12,8.5,(1,0),2.6,PC,PC,hb=1.); mur(S,4,3.5,8.5,(-1,0),2.6,PC,PC,hb=1.)
mur(S,-1,3.5,3.5,(1,0),5,BRQ,BRQ); mur(S,1,0,3.5,(-1,0),5,BRQ,BRQ); mur(S,-1,0,2,(0,1),5,BRQ,BRQ); mur(S,1,3.5,2,(0,-1),2.5,BRQ,BRQ,y0=2.5); plaf(S,-1,0,2,3.5,5,"bois",(.3,.24,.2))
q=M()
for i in range(10): boite(-1,0,3.5-(i+1)*.35,1,(i+1)*.25,3.5-i*.35,"bois",(.42,.31,.23),q,.7)
q.quad((-1,2.499,3.36),(1,2.499,3.36),(1,2.499,3.5),(-1,2.499,3.5),"bois",NOY); met(S,q,cont=.010); met(S,porte_(.95,2.0,(.24,.20,.19)),0,2.5,.02,0,.012)
for z in(5.2,7.2,9.2,11.2): q=boite(-4,2.42,z-.09,4,2.6,z+.09,"bois",(.30,.22,.17),None,1); met(S,q)
rv=random.Random(31)
def casier():
    m=M()
    for x in(-.9,-.3,.3,.9): boite(x-.025,0,0,x+.025,2.0,.42,"bois",(.36,.24,.16),m)
    for j in range(6): boite(-.9,.08+j*.38,0,.9,.115+j*.38,.42,"bois",(.36,.24,.16),m)
    m.contour(.010)
    for j in range(5):
        for i in range(6):
            if rv.random()<.24: continue
            x=-.75+i*.30; y=.16+j*.38; c_=((.12,.30,.18),(.32,.10,.12),(.30,.26,.14))[rv.randrange(3)]; b=M(); cone(7,.05,0,.30,"blanc",c_,r1=.05,m=b); cone(6,.05,.30,.42,"blanc",c_,r1=.018,m=b,base=False); cone(5,.02,.42,.47,"blanc",(.60,.16,.16),r1=.02,m=b); b.quad((-.02,.47,.02),(.02,.47,.02),(.02,.47,-.02),(-.02,.47,-.02),"blanc",(.72,.24,.22)); m.add(b,mat(x,y,.02,0,1,rx=math.pi/2))
    return m
CAS=[casier(),casier()]
for i,(x,z,a) in enumerate(((-3.99,5.4,math.pi/2),(-3.99,7.4,math.pi/2),(-3.99,9.3,math.pi/2),(3.99,5.4,-math.pi/2),(3.99,7.4,-math.pi/2),(2.95,10.15,math.pi),(-1.6,11.98,math.pi))): met(S,CAS[i%2],x,0,z,a)
q=boite(2.0,0,10.15,3.9,2.0,10.18,"bois",(.34,.23,.16),None,.8); met(S,q)                # dos du casier isolé
q=M()                                                                          # tonneaux, caisses
for x,y,z in((-3.45,.42,11.35),(-2.9,.42,10.6)):
    b=M()
    for (r0,h0),(r1_,h1) in zip(((.32,-.42),(.40,-.15),(.40,.15)),((.40,-.15),(.40,.15),(.32,.42))): cone(12,r0,h0,h1,"bois",(.44,.29,.18),r1=r1_,m=b,base=h0<-.4)
    for h0 in(-.30,.24): cone(12,.385,h0,h0+.06,"metal",(.30,.28,.28),r1=.392,m=b,base=False)
    P=[(.32*math.sin(2*math.pi*i/12),.42,.32*math.cos(2*math.pi*i/12)) for i in range(12)]; [b.tri(P[0],P[i],P[i+1],*[uv("bois",.5,.5)]*3,(.36,.24,.15)) for i in range(1,11)]; q.add(b,mat(x,y,z))
boite(1.35,0,4.0,2.0,.45,4.5,"bois",(.50,.36,.23),q); boite(1.45,.45,4.05,1.95,.8,4.45,"bois",(.44,.31,.20),q); met(S,q,cont=.010)
q=M(); rt=random.Random(55); y=.42                                              # traits de crayon, groupés par cinq
while y<2.25:
    x=1.15+rt.uniform(0,.06)
    while x<3.85:
        h_=rt.uniform(.075,.10)
        for k in range(4): a=x+k*.024; w=.0035; j=rt.uniform(-.006,.006); q.quad((a+w,y,11.982),(a-w,y,11.982),(a-w+j,y+h_,11.982),(a+w+j,y+h_,11.982),"blanc",(.13,.12,.14))
        q.quad((x+.088,y+.012,11.980),(x+.088,y+.004,11.980),(x-.016,y+h_-.012,11.980),(x-.016,y+h_-.004,11.980),"blanc",(.13,.12,.14)); x+=rt.uniform(.135,.165)
    y+=rt.uniform(.135,.16)
met(S,q,lum=0)
def occ3(p,n):
    k=(.80+.20*n[1]+.08*n[0]) if abs(n[1])<.99 else (1. if n[1]>0 else .7)
    if p[2]>3.51:
        for dd,a in((4-abs(p[0]),abs(n[0])),(12-p[2],abs(n[2])),(p[1],n[1])):
            if a<.5: k*=.55+.45*min(1,max(0,dd)/.8)
    return k
MOD["cave"]=cuit(S,lambda p,n:(1,1,1),[],occ3)
# ---------------------------------------------------------------- le salon
S=lot(); PSA=("papier",(.30,.40,.36)); VEL,VEL2=(.40,.12,.15),(.30,.08,.11)
sol_(S,-4,.3,8,7,"parquet",(.56,.37,.25)); plaf(S,-4,.3,8,7,3.,"boiserie",(.33,.26,.23))
mur(S,-4,.3,8,(0,1),3.,haut=PSA); mur(S,4,7.3,8,(0,-1),3.,haut=PSA); mur(S,-4,7.3,7,(1,0),3.,haut=PSA); mur(S,4,.3,7,(-1,0),3.,haut=PSA)
for i in range(8): m=M(); m.quad((-1.9,.012,2.0+(i+1)*.5),(1.9,.012,2.0+(i+1)*.5),(1.9,.012,2.0+i*.5),(-1.9,.012,2.0+i*.5),"tapis",(.42,.12,.14)); S.append((m,1,0))
met(S,porte_(1.1,2.1,(.36,.17,.12)),0,0,.31,0,.012)
q=M()                                                                          # la cheminée
for x0,x1_ in((-1.05,-.60),(.60,1.05)): boite(x0,0,6.45,x1_,1.12,7.3,"pierre",(.62,.60,.60),q,.6)
boite(-1.05,.86,6.45,1.05,1.12,7.3,"pierre",(.62,.60,.60),q,.6); boite(-.92,1.24,6.70,.92,3.0,7.3,"brique",(.52,.34,.30),q,.8); boite(-1.22,1.12,6.28,1.22,1.24,7.3,"bois",(.46,.28,.16),q,.9); boite(-1.2,0,6.05,1.2,.06,6.45,"pierre",(.46,.45,.47),q,.6)
q.quad((.6,.0,7.2),(-.6,.0,7.2),(-.6,.86,7.2),(.6,.86,7.2),"brique",(.10,.07,.07))
for s_ in(-1,1): a_=[(s_*.6,0,6.45),(s_*.6,0,7.2),(s_*.6,.86,7.2),(s_*.6,.86,6.45)]; q.quad(*(a_ if s_>0 else a_[::-1]),"brique",(.24,.15,.13))
for x,y,a in((-.16,.10,.3),(.16,.10,-.25),(.0,.20,.1)): m=M(); cone(7,.065,-.30,.30,"ecorce",(.34,.20,.13),r1=.065,m=m); q.add(m,mat(x,y,6.85,a,1,rz=math.pi/2))
met(S,q,cont=.012); q=M(); rf=random.Random(9)
for i in range(9): cone(5,.055+.03*rf.random(),.12,.38+.26*rf.random(),"blanc",((1,.62,.20),(1,.44,.12),(1,.82,.40))[i%3],-.24+i*.06,6.84+.05*(i%2),m=q)
met(S,q,0,0,0,lum=0)
q=M(); boite(-.27,1.242,6.42,.27,1.275,6.56,"bois",(.70,.52,.22),q)                 # cadre doré vide : la photo du joueur vient dedans
for x0,x1_,y0,y1 in((-.27,-.22,1.275,1.70),(.22,.27,1.275,1.70),(-.27,.27,1.66,1.71)): boite(x0,y0,6.47,x1_,y1,6.51,"bois",(.78,.58,.24),q)
q.quad((.22,1.275,6.50),(-.22,1.275,6.50),(-.22,1.66,6.50),(.22,1.66,6.50),"blanc",(.10,.08,.08)); met(S,q,cont=.008)
for x,k in((-.72,0),(.70,2)): met(S,cadre_(.26,.32,"tableau%d"%k,(1,1,1),.035),x,1.27,6.52,math.pi,.008)
q=M(); boite(.42,1.24,6.36,.56,1.34,6.46,"blanc",(.16,.15,.17),q); m=M(); cone(8,.035,0,.05,"metal",(.5,.5,.54),r1=.03,m=m); q.add(m,mat(.49,1.29,6.36,0,1,rx=-math.pi/2)); boite(.44,1.34,6.39,.48,1.36,6.43,"blanc",(.75,.2,.2),q); met(S,q,cont=.006)      # l'appareil de Blue
def fauteuil(l):
    m=M(); boite(-l/2,.12,-.40,l/2,.44,.42,"tissu",VEL,m,.5); boite(-l/2,.44,-.42,l/2,1.0,-.20,"tissu",VEL,m,.5)
    for s_ in(-1,1): boite(min(s_*l/2,s_*(l/2+.16)),.08,-.42,max(s_*l/2,s_*(l/2+.16)),.66,.44,"tissu",VEL2,m,.5)
    n=max(1,round(l/.75)); [boite(-l/2+i*l/n+.02,.44,-.18,-l/2+(i+1)*l/n-.02,.55,.40,"tissu",coul(VEL,1.2),m) for i in range(n)]; return m
met(S,fauteuil(1.7),-3.15,0,3.6,math.pi/2,.012); met(S,fauteuil(.8),2.95,0,4.9,-math.pi/2-.35,.012)
q=M(); boite(-.45,.40,-.30,.45,.45,.30,"bois",(.46,.28,.17),q)
for x in(-.4,.4):
    for z in(-.25,.25): boite(x-.025,0,z-.025,x+.025,.40,z+.025,"bois",NOY,q)
for i in range(3): boite(-.32+i*.012,.45+i*.035,-.12,-.02-i*.01,.482+i*.035,.12,"blanc",((.42,.14,.16),(.16,.26,.36),(.44,.36,.18))[i],q)
met(S,q,-1.95,0,3.6,math.pi/2,.010)
rl=random.Random(17)
def biblio():
    m=M(); boite(-.85,0,0,.85,2.3,.05,"bois",(.26,.16,.10),m)
    for x in(-.85,.80): boite(x,0,.05,x+.05,2.3,.34,"bois",(.36,.21,.13),m)
    for j in range(6):
        y=.05+j*.44; boite(-.80,y,.05,.80,y+.035,.34,"bois",(.36,.21,.13),m)
        if j==5: break
        x=-.77
        while x<.72:
            w=rl.uniform(.03,.065); h_=rl.uniform(.24,.36)
            if rl.random()<.09: x+=.10; continue
            boite(x,y+.035,.10,x+w-.004,y+.035+h_,.28,"tissu",rl.choice(((.42,.14,.15),(.16,.25,.36),(.22,.32,.22),(.46,.36,.20),(.32,.20,.32),(.24,.20,.18))),m); x+=w
    return m
met(S,biblio(),3.96,0,2.1,-math.pi/2); met(S,biblio(),-2.6,0,7.27,math.pi); met(S,biblio(),2.6,0,7.27,math.pi)
met(S,cadre_(1.2,1.8,"vitre",(1,1,1),.12,NOY),-3.99,1.0,1.7,math.pi/2,.012); met(S,cadre_(1.2,1.8,"vitre",(1,1,1),.12,NOY),-3.99,1.0,5.6,math.pi/2,.012)
met(S,cadre_(.95,1.15,"tableau1"),0,1.85,6.69,math.pi,.012); met(S,cadre_(.7,.9,"tableau0"),3.98,1.5,3.7,-math.pi/2,.012)
q=M(); loft([(0,.16,.16,0,0),(.04,.16,.16,0,0),(.06,.03,.03,0,0),(1.45,.02,.02,0,0)],.4,"metal",(.62,.48,.24),m=q); met(S,q,3.4,0,6.1,0,.010); q=M(); cone(10,.24,1.42,1.72,"tissu",(1,.84,.56),r1=.13,m=q,base=False); met(S,q,3.4,0,6.1,lum=0)
MOD["salon"]=piece(S,(-4,.3,4,7.3),[((0,.75,6.0),(1.55,.80,.30),5.2),((3.2,1.6,5.8),(.80,.58,.34),4.2),((0,2.7,3.0),(.52,.42,.30),6),((-3.6,1.8,1.8),(.10,.16,.28),2.6)],(.20,.19,.225))
# le repas : plat, pain, bougies ; les restes dans la cinquième assiette ; la tarte
q=M(); boite(-.20,.0,-.13,.20,.07,.13,"blanc",(.80,.40,.24),q); boite(-.18,.07,-.11,.18,.085,.11,"tissu",(.88,.66,.30),q); boite(-.24,.035,-.04,.24,.055,.04,"blanc",(.70,.34,.20),q)
m=M(); loft([(-.17,.03,.03,0,0),(-.10,.05,.045,0,0),(.10,.05,.045,0,0),(.17,.03,.03,0,0)],.5,"tissu",(.74,.48,.24),m=m); q.add(m,mat(0,.05,-.62,.4,1,rz=math.pi/2))
for z in(-.34,.36): cone(8,.05,0,.02,"metal",(.82,.64,.30),0,z,r1=.05,m=q); boite(-.014,.02,z-.014,.014,.20,z+.014,"blanc",(.94,.90,.80),q)
q.contour(.006); [cone(4,.012,.20,.26,"blanc",(1,.86,.5),0,z,m=q) for z in(-.34,.36)]; MOD["repas"]=q
q=M(); cone(12,.16,0,.045,"blanc",(.78,.52,.28),r1=.18,m=q); P=[(.165*math.sin(2*math.pi*i/12),.047,.165*math.cos(2*math.pi*i/12)) for i in range(12)]
for i in range(1,11): q.tri(P[0],P[i],P[i+1],*[uv("blanc",.5,.5)]*3,(.66,.18,.20))
MOD["tarte"]=q.contour(.006)
q=M(); rr=random.Random(3)
for i in range(9): x,z,w=rr.uniform(-.06,.06),rr.uniform(-.06,.06),rr.uniform(.008,.02); boite(x-w,.016,z-w,x+w,.022+w*.5,z+w,"blanc",rr.choice(((.70,.42,.20),(.62,.20,.18),(.40,.24,.14))),q)
boite(-.012,.018,-.11,-.004,.024,.10,"metal",(.86,.88,.92),q); MOD["restes"]=q.contour(.004)
# ---------------------------------------------------------------- Angel, forme féminine : 1,64 m, tenue d'intérieur (traits du jeu DS, modèle d'Echoes of Oblivion)
R_F,R_F2,V_F,BL_F,CE_F=(.78,.12,.19),(.64,.08,.16),(.56,.25,.76),(.94,.91,.95),(.54,.25,.72)
def tete_af(face):
    h=loft([(0,.110,.102,0,.0),(.06,.163,.148,0,.01),(.24,.188,.173,0,0),(.40,.184,.169,0,0)],.5,"blanc",SK,face=face); r=random.Random(9)
    loft([(-.06,.048,.048,0,-.01),(.03,.048,.048,0,-.01)],.5,"blanc",SK,m=h,bas=False,haut=False)
    loft([(.08,.186,.10,0,-.09),(.17,.208,.135,0,-.062),(.27,.216,.165,0,-.036),(.36,.218,.20,0,-.012),(.44,.18,.17,0,-.01),(.49,.09,.09,0,-.01)],.55,"cheveux",R_F,m=h)
    loft([(-.74,.11,.030,0,-.185),(-.55,.185,.045,0,-.185),(-.28,.215,.055,0,-.172),(-.02,.215,.06,0,-.150),(.20,.210,.09,0,-.10)],.5,"cheveux",R_F,m=h)
    for i in range(8): x=-.17+i*.049; pointe(h,(x,-.62+.02*(i%2),-.19),(x*.15,-.19-.06*((i*3)%4)/3,-.012),.045,V_F if i>=6 else R_F2 if i%3==1 else R_F)
    for i in range(6): x=-.15+i*.06; pointe(h,(x,.42,.155),(r.uniform(-.03,.03),-.115-(i%2)*.030,.04),.043,V_F if i==5 else R_F)
    for s in(-1,1):
        c=V_F if s>0 else R_F; loft([(-.42,.020,.040,s*.188,.075),(-.14,.030,.060,s*.206,.06),(.32,.036,.078,s*.196,.05)],.4,"cheveux",c,m=h); pointe(h,(s*.188,-.41,.075),(0,-.15,0),.034,c)
    for i in range(7): a=r.uniform(-2.6,2.6)+math.pi; pointe(h,(.15*math.sin(a),.43,.14*math.cos(a)),(.03*math.sin(a),.035,.03*math.cos(a)-.03),.045,R_F)
    return h
t=loft([(-.08,.158,.112,0,0),(.12,.130,.096,0,0),(.31,.168,.130,0,.012),(.41,.180,.126,0,.006),(.52,.166,.10,0,0),(.58,.075,.07,0,0)],.5,"tissu",BL_F)
loft([(.07,.142,.106,0,0),(.13,.139,.104,0,0)],.5,"blanc",CE_F,m=t); loft([(.545,.115,.088,0,0),(.585,.085,.078,0,0)],.5,"blanc",CE_F,m=t); boite(-.028,.075,.09,.028,.125,.118,"blanc",OR,t)
_st=base.ST; base.ST=1.24; perso("f_",SK,t,BL_F,SK,(.60,.48,.76),(.36,.28,.44),CE_F,tete_af("v_angelf"),.84,.016)
for v,f_ in(("f_tetef","vf_angelf"),("f_tetes","vs_angelf")): MOD[v]=M().add(tete_af(f_),mat(s=1.24)).contour(.016)
base.ST=_st; c=loft([(-.16,.205,.158,0,0),(0,.160,.118,0,0)],.45,"tissu",BL_F,bas=False); loft([(-.165,.208,.161,0,0),(-.135,.202,.155,0,0)],.45,"blanc",CE_F,bas=False,m=c); MOD["f_pan"]=c.contour(.014)
# ---------------------------------------------------------------- chapitre 2 : les ailes et leurs portes menteuses
PORTES=((1,3.5),(-1,5.5),(1,7.5),(-1,9.5))                                       # côté, z ; mêmes valeurs dans main.c
def aile(papier,tapis,lam):
    S=lot(); sol_(S,-1.25,.3,2.5,12.5,"parquet",(.52,.34,.23)); plaf(S,-1.25,.3,2.5,12.5,2.8,"bois",(.25,.19,.17)); HT=("papier",papier)
    mur(S,-1.25,12.8,12.5,(1,0),2.8,haut=HT); mur(S,1.25,.3,12.5,(-1,0),2.8,haut=HT); mur(S,-1.25,.3,2.5,(0,1),2.8,haut=HT); mur(S,1.25,12.8,2.5,(0,-1),2.8,haut=HT)
    for i in range(23): m=M(); m.quad((-.55,.012,.8+(i+1)*.5),(.55,.012,.8+(i+1)*.5),(.55,.012,.8+i*.5),(-.55,.012,.8+i*.5),"tapis",tapis); S.append((m,1,0))
    for sd,z in PORTES:
        q=M(); q.quad((-.47,0,.006),(.47,0,.006),(.47,2.05,.006),(-.47,2.05,.006),"blanc",(.012,.010,.016)); met(S,q,sd*1.25,0,z,-sd*math.pi/2,lum=0)
        q=M()
        for x0,x1_,y0,y1 in((-.60,-.47,0,2.18),(.47,.60,0,2.18),(-.47,.47,2.05,2.18)): boite(x0,y0,0,x1_,y1,.10,"bois",NOY,q)
        met(S,q,sd*1.25,0,z,-sd*math.pi/2,.012)
    for i,z in enumerate((2.0,4.5,6.5,8.5,11.0)):
        sd=1 if i%2 else -1; met(S,cadre_(.55,.72,"tableau%d"%(i%3)),sd*1.23,1.42,z,-sd*math.pi/2,.010)
    for sd,z in((1,5.5),(-1,7.5),(1,10.2),(-1,3.2)):
        q=M(); boite(-.03,1.80,0,.03,2.0,.10,"metal",(.62,.48,.24),q); met(S,q,sd*1.24,0,z,-sd*math.pi/2,.008); q=M(); cone(6,.05,2.0,2.15,"blanc",(1,.86,.55),r1=.07,m=q); met(S,q,sd*1.14,0,z,lum=0)
    q=M(); boite(-.32,0,12.42,.32,.34,12.8,"bois",(.36,.21,.13),q); boite(-.25,.34,12.48,.25,1.55,12.8,"bois",(.42,.25,.15),q); boite(-.33,1.55,12.40,.33,2.20,12.8,"bois",(.36,.21,.13),q); boite(-.36,2.20,12.36,.36,2.30,12.8,"bois",(.46,.28,.17),q)
    boite(-.13,.55,12.47,.13,1.35,12.485,"blanc",(.06,.05,.06),q); boite(-.008,.72,12.455,.008,1.32,12.47,"metal",(.82,.64,.30),q); m=M(); cone(10,.07,0,.012,"metal",(.92,.72,.34),r1=.07,m=m); q.add(m,mat(0,.74,12.465,0,1,rx=-math.pi/2)); met(S,q,cont=.012)
    q=M(); q.quad((.24,1.63,12.39),(-.24,1.63,12.39),(-.24,2.11,12.39),(.24,2.11,12.39),"cadran",(1,1,1)); met(S,q)
    return piece(S,(-1.25,.3,1.25,12.8),[((sd*.95,2.05,z),lam,3.6) for sd,z in((1,5.5),(-1,7.5),(1,10.2),(-1,3.2))]+[((0,2.0,11.8),(.42,.32,.2),2.2)],(.165,.160,.205))
MOD["aile_e"]=aile((.30,.36,.50),(.20,.24,.40),(.95,.66,.38)); MOD["aile_o"]=aile((.46,.22,.25),(.42,.12,.15),(1.0,.62,.34))
q=boite(0,.01,.012,.94,2.04,.06,"bois",(.36,.20,.13))
for y0,y1 in((.14,.86),(.98,1.90)): boite(.13,y0,.06,.81,y1,.08,"boiserie",(.44,.26,.17),q)
boite(.80,1.0,.06,.88,1.18,.10,"metal",(.80,.62,.30),q); boite(.825,1.03,.10,.855,1.075,.104,"blanc",(.05,.03,.03),q); boite(.76,1.11,.10,.87,1.135,.13,"metal",(.86,.68,.34),q); MOD["vantail"]=q.contour(.010)
S=lot(); mur(S,-1.5,5.29,3,(0,1),3.,("faience",(.40,.43,.42)),("papier",(.36,.30,.24)),hb=1.5); MOD["cloison"]=cuit(S,lambda p,n:(1,1,1),[])
# ---------------------------------------------------------------- la bibliothèque, coupée en deux par ses rayonnages
S=lot(); BIB=("papier",(.24,.30,.28)); sol_(S,-5,0,10,7,"parquet",(.46,.30,.21)); plaf(S,-5,0,10,7,4,"boiserie",(.24,.19,.17))
mur(S,-5,0,10,(0,1),4,haut=BIB); mur(S,5,7,10,(0,-1),4,haut=BIB); mur(S,-5,7,7,(1,0),4,haut=BIB); mur(S,5,0,7,(-1,0),4,haut=BIB)
def rayon(w,h,dos=False):                                                        # livres dessinés, montants en relief
    m=M(); boite(-w/2,0,0,w/2,.10,.40,"bois",(.34,.20,.12),m); boite(-w/2,h,0,w/2,h+.10,.42,"bois",(.40,.24,.15),m); n=round(w/.8); k=round((h-.1)/.8)
    for i in range(n):
        x0,x1_=-w/2+i*w/n,-w/2+(i+1)*w/n
        for j in range(k):
            y0,y1=.1+j*(h-.1)/k,.1+(j+1)*(h-.1)/k; m.quad((x0,y0,.34),(x1_,y0,.34),(x1_,y1,.34),(x0,y1,.34),"livres",(.92,.88,.84))
            if dos: m.quad((x1_,y0,.06),(x0,y0,.06),(x0,y1,.06),(x1_,y1,.06),"livres",(.92,.88,.84))
    for i in range(n+1): x=-w/2+i*w/n; boite(x-.03,.1,.0,x+.03,h,.41,"bois",(.36,.21,.13),m)
    return m
for x,z,a,w in((-4.98,1.7,math.pi/2,2.4),(-4.98,5.3,math.pi/2,2.4),(4.98,1.7,-math.pi/2,2.4),(4.98,5.3,-math.pi/2,2.4),(-3.1,6.98,math.pi,2.4),(3.1,6.98,math.pi,2.4),(-1.8,.02,0,2.4),(1.8,.02,0,2.4)): met(S,rayon(w,3.3),x,0,z,a)
for z in(1.2,5.8): met(S,rayon(2.4,3.3,True),.20,0,z,-math.pi/2)
q=M()                                                                          # la grille entre les deux moitiés
for i in range(13): z=2.5+i*.166; boite(-.014,0,z-.014,.014,2.9,z+.014,"metal",(.30,.29,.33),q)
for y in(.12,1.45,2.86): boite(-.02,y,2.4,.02,y+.05,4.6,"metal",(.34,.32,.36),q)
met(S,q,cont=.007); q=boite(-.21,2.95,2.35,.21,3.4,4.65,"bois",(.36,.21,.13)); met(S,q,cont=.010)
for x in(-.95,.95): met(S,cadre_(.9,2.2,"vitre",(1,1,1),.12,NOY),x,.9,6.98,math.pi,.012)
for x in(-3.,3.):
    q=M(); boite(-.55,.70,-.35,.55,.76,.35,"bois",(.44,.27,.17),q)
    for a in(-.48,.48):
        for b_ in(-.28,.28): boite(a-.03,0,b_-.03,a+.03,.70,b_+.03,"bois",NOY,q)
    boite(-.25,.76,-.12,.05,.80,.14,"blanc",(.86,.80,.68),q); boite(.20,.76,-.05,.42,.86,.12,"blanc",(.20,.28,.40),q); met(S,q,x,0,4.2,0,.010)
    q=M(); boite(-.02,.76,-.02,.02,1.05,.02,"metal",(.7,.54,.26),q); met(S,q,x-.38,0,4.05,0,.006); q=M(); cone(8,.13,1.03,1.18,"tissu",(.40,.86,.60),r1=.07,m=q); met(S,q,x-.38,0,4.05,lum=0)
MOD["biblio"]=piece(S,(-5,0,5,7),[((-3.3,1.3,4.0),(1.0,.78,.46),4.6),((2.7,1.3,4.0),(1.0,.78,.46),4.6),((0,3.4,3.2),(.38,.34,.36),6),((0,1.8,6.4),(.10,.16,.30),2.6)],(.175,.172,.20))
q=rayon(2.4,2.9,True); boite(-1.2,0,.0,1.2,2.9,.05,"bois",(.3,.18,.11),q); MOD["rayon_m"]=q.contour(.012)
# ---------------------------------------------------------------- écriture
def ecrit(fichier,noms):
    buf=bytearray(); tab=[]; n=0
    def sv(p,u,no,c): buf.extend(struct.pack("<8f4B",*map(float,p),*map(float,u),*map(float,no),*[max(0,min(255,int(x*255))) for x in c],255))
    for nom in noms:
        m=MOD[nom]; d0=n
        if isinstance(m,tuple):
            for tr,cs in m[1]:
                for p,c in zip(tr,cs): sv(p,uv("blanc",.5,.5),(0,1,0),c); n+=1
        else:
            for t_ in m.t:
                n+=3
                if isinstance(t_[0],str):
                    for k in range(3): sv(t_[1][k],t_[2][k],t_[3][k],t_[4][k])
                else:
                    for p,u in t_[:3]: sv(p,u,t_[3],t_[4])
        tab.append((nom,d0,n-d0))
    with open(R+"/romfs/"+fichier,"wb") as f:
        f.write(struct.pack("<II",len(tab),n))
        for nom,a,k in tab: f.write(struct.pack("<16sII",nom.encode(),a,k))
        f.write(buf)
    print(fichier,n//3,"triangles")
LIEUX={"m_perron.bin":["dehors","ciel"],"m_entree.bin":["dedans","battant","balancier"],
"m_cuisine.bin":["cuisine","assiette","pile","verre","couvert"],"m_cave.bin":["cave","chaise","lampe","bouteille"],
"m_salon.bin":["salon","repas","tarte","restes"],
"m_ailes.bin":["f_"+k for k in("torse","tete","tetef","tetes","bras","avant","cuisse","tibia","pan")]+["aile_e","aile_o","vantail","cloison","biblio","rayon_m"]}      # un fichier par lieu, pour de petites mises à jour
ecrit("m_personnages.bin",[k for k in MOD if not any(k in v for v in LIEUX.values())])
for f_,v in LIEUX.items(): ecrit(f_,v)
open(R+"/source/genere.h","w").write("// Généré par outils/modeles.py — ne pas modifier\n#pragma once\nstatic const float TUV[][2]={"+",".join("{%.5ff,%.5ff}"%uv(t,0,0) for t in T)+"};\nenum{"+",".join("T_"+t.upper() for t in T)+"};\n#define TUVL %.5ff\n"%(30.8/256))
