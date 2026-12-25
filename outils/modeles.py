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
LIEUX={"m_perron.bin":["dehors","ciel"],"m_entree.bin":["dedans","battant","balancier"]}      # un fichier par lieu, pour de petites mises à jour
ecrit("m_personnages.bin",[k for k in MOD if not any(k in v for v in LIEUX.values())])
for f_,v in LIEUX.items(): ecrit(f_,v)
open(R+"/source/genere.h","w").write("// Généré par outils/modeles.py — ne pas modifier\n#pragma once\nstatic const float TUV[][2]={"+",".join("{%.5ff,%.5ff}"%uv(t,0,0) for t in T)+"};\nenum{"+",".join("T_"+t.upper() for t in T)+"};\n#define TUVL %.5ff\n"%(30.8/256))
