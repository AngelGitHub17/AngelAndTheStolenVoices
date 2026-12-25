#!/usr/bin/env python3
"""Outils de modélisation repris de « Angel and the Freezing Memory » : atlas, maillages, Angel et Elior."""
import math, random, struct, os
import numpy as np
from PIL import Image, ImageDraw
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rnd=random.Random(1983)
# ---------------------------------------------------------------- atlas 256x256, cases de 32
T={}
atlas=Image.new("RGBA",(256,256),(255,255,255,255))
def case(nom,img):
    i=len(T); x,y=(i%8)*32,(i//8)*32; atlas.paste(img,(x,y)); T[nom]=(x,y)
def bruit(base,amp,g=1,seed=0):
    r=random.Random(seed); im=Image.new("RGBA",(32,32)); p=im.load()
    for y in range(0,32,g):
        for x in range(0,32,g):
            v=max(0,min(255,base+r.randint(-amp,amp)))
            for a in range(g):
                for b in range(g): p[x+a,y+b]=(v,v,v,255)
    return im
case("blanc",Image.new("RGBA",(32,32),(255,255,255,255)))
im=bruit(244,9,2,1); d=ImageDraw.Draw(im)
for _ in range(9): x,y=rnd.randint(1,28),rnd.randint(1,29); d.line((x,y,x+2,y),fill=(214,216,232,255)); 
case("neige",im)
im=bruit(225,20,2,2); d=ImageDraw.Draw(im)
for _ in range(12): x,y=rnd.randint(1,26),rnd.randint(1,28); d.rectangle((x,y,x+3,y+1),fill=(176,168,176,255))
case("piste",im)
im=bruit(215,18,1,3); d=ImageDraw.Draw(im)
for x in range(2,32,5):
    d.line((x,0,x+rnd.randint(-2,2),31),fill=(130,130,130,255))
case("ecorce",im)
im=bruit(205,16,2,4); d=ImageDraw.Draw(im)
for y in range(3,32,7):
    for x in range(0,32,4): d.line((x,y,x+2,y+3),fill=(135,135,135,255))
case("sapin",im)
im=bruit(215,15,1,5); d=ImageDraw.Draw(im)
for j,y in enumerate(range(0,32,8)):
    d.line((0,y,31,y),fill=(110,105,105,255))
    for x in range((j%2)*8,40,16): d.line((x,y,x,y+7),fill=(110,105,105,255))
case("brique",im)
im=bruit(220,8,1,6); d=ImageDraw.Draw(im)
for x in range(0,32,8): d.line((x,0,x,31),fill=(120,120,120,255))
for x,y in((3,5),(12,24),(20,9),(27,27)): d.point((x,y),fill=(70,70,70,255))
case("bois",im)
im=bruit(210,10,2,7); d=ImageDraw.Draw(im); d.rectangle((0,0,31,31),outline=(110,110,115,255))
for x in(3,28):
    for y in(3,28): d.point((x,y),fill=(255,255,255,255))
d.line((8,20,13,25),fill=(150,140,140,255)); d.line((20,8,24,10),fill=(150,140,140,255))
case("metal",im)
im=bruit(228,9,1,8); d=ImageDraw.Draw(im)
for i in range(-32,32,6): d.line((i,31,i+31,0),fill=(205,205,205,255))
case("tissu",im)
# visage d'Angel (forme démon) : peau claire, yeux rouges, lunettes
def visage():
    S=(255,222,204,255); im=Image.new("RGBA",(32,32),S); d=ImageDraw.Draw(im)
    d.rectangle((0,0,31,4),fill=(196,30,48,255))
    for x0,s in((5,1),(19,-1)):
        d.rectangle((x0,13,x0+8,20),fill=(255,250,250,255))
        d.rectangle((x0+2+ (1 if s>0 else 0),13,x0+5+(1 if s>0 else 0),20),fill=(210,24,34,255))
        d.rectangle((x0+3+(1 if s>0 else 0),15,x0+4+(1 if s>0 else 0),18),fill=(70,4,14,255))
        d.point((x0+3+(1 if s>0 else 0),14),fill=(255,255,255,255))
        d.line((x0,12,x0+8,12),fill=(30,10,20,255))
        d.rectangle((x0-1,11,x0+9,21),outline=(58,52,66,255))
        d.line((x0+(0 if s>0 else 2),8,x0+(6 if s>0 else 8),9 if s>0 else 8),fill=(130,16,40,255))
    # œil gauche électronique, dissimulé : fin anneau et point de lumière
    for X,Y in((21,14),(21,19),(24,14),(24,19)): d.point((X,Y),fill=(255,150,146,255))
    d.point((22,16),fill=(236,250,255,255)); d.point((23,16),fill=(236,250,255,255))
    d.line((15,15,17,15),fill=(58,52,66,255)); d.point((16,22),fill=(226,170,152,255))
    d.line((13,26,19,26),fill=(150,70,70,255)); d.point((12,25),fill=(150,70,70,255))
    d.rectangle((3,22,5,23),fill=(250,196,184,255)); d.rectangle((27,22,29,23),fill=(250,196,184,255))
    return im
case("visage",visage())
def masque(oeil):
    im=bruit(66,6,2,9); d=ImageDraw.Draw(im)
    d.rectangle((0,0,31,5),fill=(48,46,50,255))
    for x in(4,18):
        d.ellipse((x,9,x+9,18),fill=(20,18,22,255)); d.ellipse((x+1,10,x+8,17),fill=oeil)
        d.rectangle((x+2,11,x+4,12),fill=(255,220,210,255))
    d.rectangle((11,20,20,29),fill=(38,36,40,255)); 
    for y in(22,24,26): d.line((13,y,18,y),fill=(104,100,106,255))
    return im
case("masque",masque((226,30,34,255))); case("masque2",masque((255,150,40,255)))
def symb(k):
    im=bruit(205,14,2,20+k); d=ImageDraw.Draw(im); c=(190,16,26,255)
    if k==0: d.ellipse((7,3,24,20),outline=c,width=4)
    if k==1: d.line((16,3,6,20,25,20,16,3),fill=c,width=4)
    if k==2: d.rectangle((7,4,24,20),outline=c,width=4)
    return im
for k,n in enumerate(("cercle","triangle","carre")):
    case("s_"+n,symb(k))
def symb2(k):
    im=symb(k); d=ImageDraw.Draw(im)
    for i in range(k+1): x=16-k*3+i*6; d.rectangle((x-1,24,x,30),fill=(190,16,26,255))
    return im
for k,n in enumerate(("cercle","triangle","carre")): case("i_"+n,symb2(k))
im=Image.new("RGBA",(32,32),(0,0,0,0)); d=ImageDraw.Draw(im)
for i in range(0,32,8): d.line((i,10,i+8,22),fill=(150,140,145,255)); d.line((i,22,i+8,10),fill=(150,140,145,255)); d.line((i+3,13,i+5,19),fill=(220,214,220,255))
case("barbele",im)
im=Image.new("RGBA",(32,32)); p=im.load()
for y in range(32):
    for x in range(32):
        r=math.hypot(x-15.5,y-15.5)/15.5; p[x,y]=(255,255,255,int(255*max(0,1-r)**1.2))
case("halo",im)
im=Image.new("RGBA",(32,32),(255,255,255,0)); d=ImageDraw.Draw(im); d.ellipse((6,6,25,25),fill=(255,255,255,255)); case("rond",im)
im=bruit(235,10,1,11); d=ImageDraw.Draw(im)
for a,b in(((0,24),(20,0)),((12,31),(31,8)),((4,0),(31,28))): d.line((a,b),fill=(255,255,255,255)); d.line((a[0]+1,a[1],b[0]+1,b[1]),fill=(180,180,190,255))
case("glace",im)
im=bruit(200,20,2,12); d=ImageDraw.Draw(im); d.rectangle((6,5,25,31),fill=(16,10,14,255)); d.line((15,5,15,31),fill=(120,112,112,255)); d.line((6,17,25,17),fill=(120,112,112,255)); d.rectangle((6,5,25,31),outline=(120,112,112,255)); case("fenetre",im)
im=bruit(238,6,2,13); d=ImageDraw.Draw(im)
for x in range(1,32,4): d.line((x,0,x+rnd.randint(-1,1),31),fill=(196,196,200,255))
case("cheveux",im)
def visage2(yeux,pup,chev,sourc,froid=False):
    S=(252,220,204,255); im=Image.new("RGBA",(32,32),S); d=ImageDraw.Draw(im); d.rectangle((0,0,31,4),fill=chev)
    for x0,s in((5,1),(19,-1)):
        k=1 if s>0 else 0; h=14 if froid else 13
        d.rectangle((x0,h,x0+8,20),fill=(255,250,250,255)); d.rectangle((x0+2+k,h,x0+5+k,20),fill=yeux[0 if s>0 else 1]); d.rectangle((x0+3+k,15,x0+4+k,18),fill=pup)
        d.point((x0+3+k,14),fill=(255,255,255,255)); d.line((x0,h-1,x0+8,h-1),fill=(30,16,24,255)); d.line((x0+1,21,x0+7,21),fill=(214,164,150,255))
        d.line((x0+(0 if s>0 else 1),9,x0+(7 if s>0 else 8),9),fill=sourc)
    d.point((16,22),fill=(226,170,152,255)); d.line((13,26,18,26),fill=(150,74,74,255))
    if not froid: d.point((19,25),fill=(150,74,74,255))
    return im
case("v_elior",visage2(((244,206,40,255),(48,190,92,255)),(40,36,14,255),(132,146,136,255),(92,106,96,255)))
case("v_ghost",visage2(((250,196,30,255),)*2,(66,36,8,255),(224,226,236,255),(150,152,166,255),True))
im=bruit(205,14,2,31); d=ImageDraw.Draw(im); c_=(190,16,26,255); d.line((8,4,23,19),fill=c_,width=4); d.line((23,4,8,19),fill=c_,width=4); case("s_croix",im)
im=bruit(200,14,1,32); d=ImageDraw.Draw(im); d.rectangle((6,6,25,27),fill=(255,186,84,255)); d.rectangle((9,9,22,24),fill=(255,214,130,255)); d.line((15,6,15,27),fill=(110,70,50,255)); d.line((6,16,25,16),fill=(110,70,50,255)); d.rectangle((6,6,25,27),outline=(110,70,50,255)); case("f_lum",im)
im=bruit(190,14,1,33); d=ImageDraw.Draw(im); d.rectangle((3,0,28,31),fill=(120,92,84,255))
for x in range(3,29,6): d.line((x,0,x,31),fill=(66,44,44,255))
d.rectangle((3,6,28,8),fill=(70,66,72,255)); d.rectangle((3,23,28,25),fill=(70,66,72,255)); d.rectangle((23,14,25,17),fill=(230,190,90,255)); case("porte",im)
im=visage2(((120,150,176,255),)*2,(40,50,66,255),(150,40,52,255),(170,166,170,255),True); d=ImageDraw.Draw(im)
for a_ in((4,22,8,24),(23,24,27,22),(6,7,12,6),(19,6,25,7)): d.line(a_,fill=(222,176,160,255))
case("v_vera",im)
im=visage2(((168,206,232,255),)*2,(36,52,70,255),(38,34,44,255),(120,122,132,255),True); d=ImageDraw.Draw(im)
d.line((8,8,7,24),fill=(186,104,94,255)); d.line((9,9,8,23),fill=(222,160,146,255)); d.rectangle((0,22,31,31),fill=(134,134,144,255)); d.rectangle((9,21,22,22),fill=(134,134,144,255)); d.rectangle((0,18,2,24),fill=(134,134,144,255)); d.rectangle((29,18,31,24),fill=(134,134,144,255))
d.rectangle((11,24,20,27),fill=(236,204,188,255)); d.line((12,26,19,26),fill=(120,60,62,255))
case("v_moro",im)
im=visage2(((158,122,226,255),)*2,(52,30,92,255),(34,38,72,255),(60,62,104,255)); d=ImageDraw.Draw(im)      # silhouette du souvenir
for x0,s in((5,1),(19,-1)): d.line((x0-(1 if s>0 else 0),12,x0-(1 if s>0 else 0),13) if s>0 else (x0+9,12,x0+9,13),fill=(30,16,24,255))
for x in(4,26): d.rectangle((x,22,x+2,23),fill=(246,184,176,255))
d.line((14,26,18,26),fill=(190,70,84,255)); d.point((16,27),fill=(190,70,84,255)); case("v_n",im)
atlas.save(R+"/gfx/atlas.png")
# ---------------------------------------------------------------- maillages
SK=(1,.87,.8); ROUGE=(.72,.09,.16); VIOLET=(.50,.20,.72); BORD=(.40,.05,.13); OR=(.90,.68,.25); NOIR=(.13,.10,.14)
class M:
    def __init__(s): s.t=[]            # triangles : [(p,uv)*3, normale, couleur]
    def tri(s,a,b,c,ua,ub,uc,col,n=None):
        a,b,c=map(np.array,(a,b,c))
        if n is None:
            n=np.cross(b-a,c-a); l=np.linalg.norm(n)
            if l<1e-9: return
            n=n/l
        s.t.append([(a,ua),(b,ub),(c,uc),n,col])
    def quad(s,a,b,c,d,tex="blanc",col=(1,1,1),r=(0,0,1,1)):   # a bas-g, b bas-d, c haut-d, d haut-g
        U=lambda u,v:uv(tex,u,v)
        x0,y0,x1,y1=r
        ua,ub,uc,ud=U(x0,y0),U(x1,y0),U(x1,y1),U(x0,y1)
        s.tri(a,b,c,ua,ub,uc,col); s.tri(a,c,d,ua,uc,ud,col)
    def add(s,o,m=None,teinte=None):
        for a,b,c,n,col in o.t:
            if teinte: col=tuple(col[i]*teinte[i] for i in range(3))
            if m is None: s.t.append([a,b,c,n,col])
            else:
                f=lambda p:(m[:3,:3]@p[0]+m[:3,3],p[1]); A,B,C=f(a),f(b),f(c)
                s.tri(A[0],B[0],C[0],a[1],b[1],c[1],col)
        return s
    def contour(s,e=.018,col=(.03,.01,.03)):
        acc={}
        for a,b,c,n,_ in s.t:
            for p,_u in(a,b,c):
                k=tuple(np.round(p,4)); L=acc.setdefault(k,[])
                if not any(np.dot(n,q)>.98 for q in L): L.append(n)
        def dep(p):
            v=sum(acc[tuple(np.round(p,4))]); l=np.linalg.norm(v); return p+(v/l*e if l>1e-6 else 0)
        u=uv("blanc",.5,.5)
        for a,b,c,n,_ in list(s.t): s.t.append([(dep(a[0]),u),(dep(c[0]),u),(dep(b[0]),u),np.array([0.,1,0]),col])
        return s
def uv(t,u,v):
    x,y=T[t]; return ((x+.6+u*30.8)/256, 1-(y+.6+(1-v)*30.8)/256)
def loft(anneaux,ch=.3,tex="blanc",col=(1,1,1),face=None,bas=True,haut=True,m=None):
    """anneaux : (y, demi-largeur, demi-profondeur, cx, cz[, couleur]) — section carrée aux coins coupés"""
    m=m or M(); P=[]
    for a in anneaux:
        y,w,d,cx,cz=a[:5]; k=min(w,d)*ch
        P.append([(cx-w+k,y,cz+d),(cx+w-k,y,cz+d),(cx+w,y,cz+d-k),(cx+w,y,cz-d+k),(cx+w-k,y,cz-d),(cx-w+k,y,cz-d),(cx-w,y,cz-d+k),(cx-w,y,cz+d-k)])
    for i in range(len(P)-1):
        c=anneaux[i][5] if len(anneaux[i])>5 else col
        v0=i/(len(P)-1); v1=(i+1)/(len(P)-1)
        for j in range(8):
            a,b=P[i][j],P[i][(j+1)%8]; c2,d2=P[i+1][(j+1)%8],P[i+1][j]
            if face and j in(7,0,1):
                H=anneaux[-1][0]-anneaux[0][0]; mw=max(q[1] for q in anneaux); U=lambda p:uv(face,.5+(p[0]-anneaux[0][3])/(2*mw)*.98,min(1,max(0,(p[1]-anneaux[0][0])/H)))
                m.tri(a,b,c2,U(a),U(b),U(c2),(1,1,1)); m.tri(a,c2,d2,U(a),U(c2),U(d2),(1,1,1)); continue
            large=j%2==0; m.quad(a,b,c2,d2,tex,c,(0,v0,1 if large else .3,v1))
    cb=anneaux[0][5] if len(anneaux[0])>5 else col; ct=anneaux[-1][5] if len(anneaux[-1])>5 else col; z=uv("blanc",.5,.5)
    if bas:
        for j in range(1,7): m.tri(P[0][0],P[0][j+1],P[0][j],z,z,z,cb)
    if haut:
        for j in range(1,7): m.tri(P[-1][0],P[-1][j],P[-1][j+1],z,z,z,ct)
    return m
def cone(n,r,y0,y1,tex,col,cx=0,cz=0,rot=0,r1=0,m=None,base=True):
    m=m or M(); p=[(cx+r*math.sin(rot+2*math.pi*i/n),y0,cz+r*math.cos(rot+2*math.pi*i/n)) for i in range(n)]
    q=[(cx+r1*math.sin(rot+2*math.pi*i/n),y1,cz+r1*math.cos(rot+2*math.pi*i/n)) for i in range(n)]
    for i in range(n):
        k=(i+1)%n
        if r1>0: m.quad(p[i],p[k],q[k],q[i],tex,col)
        else: m.tri(p[i],p[k],(cx,y1,cz),uv(tex,0,0),uv(tex,1,0),uv(tex,.5,1),col)
    if base:
        for i in range(1,n-1): m.tri(p[0],p[i+1],p[i],*[uv("blanc",.5,.5)]*3,col)
    return m
def pointe(m,base,dirv,larg,col,tex="cheveux"):
    b=np.array(base,float); d=np.array(dirv,float); u=np.cross(d,(0,1,0)); 
    if np.linalg.norm(u)<1e-3: u=np.array([1.,0,0])
    u=u/np.linalg.norm(u)*larg; v=np.cross(u,d); v=v/np.linalg.norm(v)*larg*.7; t=b+d
    P=[b+u,b+v,b-u,b-v]
    for i in range(4):
        A,B=P[i],P[(i+1)%4]; n=np.cross(B-A,t-A)
        if np.dot(n,(A+B)/2-b)<0: A,B=B,A
        m.tri(A,B,t,uv(tex,0,0),uv(tex,1,0),uv(tex,.5,1),col)
def boite(x0,y0,z0,x1,y1,z1,tex="blanc",col=(1,1,1),m=None,rep=0,texs=None):
    m=m or M(); tx=lambda k:(texs or {}).get(k,tex)
    def face(o,ux,vy,L,H,t):
        nx=max(1,round(L/rep)) if rep else 1; ny=max(1,round(H/rep)) if rep else 1
        o,ux,vy=map(np.array,(o,ux,vy))
        for i in range(nx):
            for j in range(ny):
                a=o+ux*(i/nx)+vy*(j/ny); m.quad(a,a+ux/nx,a+ux/nx+vy/ny,a+vy/ny,t,col)
    X,Y,Z=x1-x0,y1-y0,z1-z0
    face((x0,y0,z1),(X,0,0),(0,Y,0.),X,Y,tx("av")); face((x1,y0,z0),(-X,0,0),(0,Y,0.),X,Y,tx("ar"))
    face((x1,y0,z1),(0,0,-Z),(0,Y,0.),Z,Y,tx("d")); face((x0,y0,z0),(0,0,Z),(0,Y,0.),Z,Y,tx("g"))
    face((x0,y1,z1),(X,0,0),(0,0,-Z),X,Z,tx("h"))
    return m
def mat(x=0,y=0,z=0,ry=0,s=1,rx=0,rz=0):
    c,k=math.cos(ry),math.sin(ry); A=np.eye(4); A[:3,:3]=np.array([[c,0,k],[0,1,0],[-k,0,c]])
    c,k=math.cos(rx),math.sin(rx); A[:3,:3]=A[:3,:3]@np.array([[1,0,0],[0,c,-k],[0,k,c]])
    c,k=math.cos(rz),math.sin(rz); A[:3,:3]=A[:3,:3]@np.array([[c,-k,0],[k,c,0],[0,0,1]])*s
    A[:3,3]=(x,y,z); return A
MOD={}
ST=1.16
def perso(p,peau,haut_,manche,main,pant,botte,garde,tete,larg=1.,e=.018):
    MOD[p+"torse"]=haut_.contour(e); MOD[p+"tete"]=(M().add(tete,mat(s=ST))).contour(e)
    MOD[p+"bras"]=loft([(-.29,.062*larg,.068*larg,0,0),(0,.085*larg,.09*larg,0,0),(.05,.06*larg,.07*larg,0,0)],.5,"tissu",manche).contour(e)
    a=loft([(-.24,.072*larg,.078*larg,0,0,garde),(-.19,.075*larg,.08*larg,0,0,manche),(.02,.062*larg,.066*larg,0,0)],.5,"tissu",manche)
    loft([(-.37,.035,.045,0,.01),(-.31,.052,.058,0,.01),(-.23,.042,.05,0,0)],.5,"blanc",main,m=a); MOD[p+"avant"]=a.contour(e)
    MOD[p+"cuisse"]=loft([(-.45,.078*larg,.085*larg,0,0),(0,.105*larg,.115*larg,0,0),(.05,.08*larg,.09*larg,0,0)],.45,"tissu",pant).contour(e)
    a=loft([(-.40,.075*larg,.08*larg,0,0),(-.12,.088*larg,.092*larg,0,0),(.03,.075*larg,.082*larg,0,0,pant)],.45,"tissu",botte)
    loft([(-.47,.078*larg,.15*larg,0,.05),(-.40,.074*larg,.125*larg,0,.035),(-.34,.07*larg,.08*larg,0,0)],.4,"blanc",botte,m=a); MOD[p+"tibia"]=a.contour(e)
# --- Angel
t=loft([(-.04,.17,.115,0,0),(.14,.155,.105,0,0),(.38,.215,.13,0,0),(.52,.20,.11,0,0),(.58,.08,.07,0,0)],.45,"tissu",BORD)
boite(-.055,-.02,.10,.055,.50,.138,"tissu",NOIR,t)                              # chemise noire
for s in(-1,1): boite(min(s*.055,s*.082),-.03,.10,max(s*.055,s*.082),.52,.146,"blanc",OR,t)
loft([(-.035,.18,.122,0,0),(.025,.176,.12,0,0)],.45,"blanc",(.10,.07,.10),m=t); boite(-.035,-.035,.12,.035,.03,.155,"blanc",OR,t)
for s in(-1,1):                                                              # grand col + épaulettes
    loft([(.46,.075,.10,s*.225,0),(.55,.05,.075,s*.215,0)],.5,"blanc",OR,m=t)
    t.quad((s*.03,.50,-.10),(s*.17,.50,.05),(s*.20,.70,.03),(s*.05,.72,-.15),"tissu",ROUGE); t.quad((s*.17,.50,.05),(s*.03,.50,-.10),(s*.05,.72,-.15),(s*.20,.70,.03),"tissu",BORD)
h=loft([(0,.115,.105,0,.0),(.06,.165,.15,0,.01),(.24,.19,.175,0,0),(.40,.185,.17,0,0)],.5,"blanc",SK,face="visage")
loft([(-.06,.055,.055,0,-.01),(.03,.055,.055,0,-.01)],.5,"blanc",SK,m=h,bas=False,haut=False)
loft([(.08,.186,.10,0,-.09),(.17,.208,.135,0,-.062),(.27,.216,.165,0,-.036),(.36,.218,.20,0,-.012),(.44,.18,.17,0,-.01),(.49,.09,.09,0,-.01)],.55,"cheveux",ROUGE,m=h)
r2=random.Random(5)
for i in range(30):
    a=r2.uniform(0,2*math.pi); el=r2.uniform(.02,.98); y=.30+.17*el; rr=.20*(1-.45*el)
    if math.cos(a)>.35 and y<.40: continue
    b=(rr*math.sin(a),y,rr*.9*math.cos(a)-.01); d=(math.sin(a)*.10,.03+.09*el,math.cos(a)*.09-.03)
    pointe(h,b,d,.055,VIOLET if math.sin(a)>.25 and r2.random()<.8 else ROUGE)
for i in range(6):                                                           # mèches de la frange
    x=-.15+i*.06; pointe(h,(x,.42,.155),(r2.uniform(-.03,.03),-.115-(i%2)*.035,.04),.04,VIOLET if i>=4 else ROUGE)
for q_ in(-1,1):
    for z_,l_ in((.09,.20),(.03,.17),(-.05,.15)): pointe(h,(q_*.195,.31,z_),(q_*.012,-l_,.015),.05,VIOLET if q_>0 and z_>0 else ROUGE)
for i in range(7): x=-.16+i*.053; pointe(h,(x,.17,-.16),(x*.2,-.13,-.02),.045,VIOLET if i>=5 else (.66,.09,.16))
perso("a_",SK,t,BORD,SK,(.17,.14,.20),(.09,.07,.09),OR,h)
c=M()                                                                        # pans du manteau (pivot à la taille)
def pan(m,x0,x1,y,z,l0,l1,col,bord):
    for dz,fl in((0,0),(-.02,1)):
        A=(x0,y,z+dz);B=(x1,y,z+dz);C=(x1*1.35,y-l0,z+dz-.10);D=(x0*1.35,y-l1,z+dz-.10); H=.07
        q=[D,C,B,A] if not fl else [C,D,A,B]
        m.quad(*q,"tissu",col)
    A=(x0*1.35,y-l1,z+.004-.10);B=(x1*1.35,y-l0,z+.004-.10); m.quad((A[0],A[1]-.0,A[2]),(B[0],B[1],B[2]),(B[0]*.985,B[1]+H,B[2]+.012),(A[0]*.985,A[1]+H,A[2]+.012),"blanc",bord)
c1=M(); loft([(-.70,.25,.02,0,-.10),(-.62,.245,.022,0,-.085),(0,.172,.045,0,.0)],.2,"tissu",BORD,m=c1); 
loft([(-.71,.253,.024,0,-.101),(-.655,.250,.026,0,-.092)],.2,"blanc",OR,m=c1); boite(-.012,-.66,-.13,.012,-.05,-.045,"blanc",(.25,.02,.08),c1); MOD["a_pan"]=c1.contour(.014)
c2=M(); loft([(-.64,.075,.10,.03,0),(0,.05,.10,0,0)],.2,"tissu",BORD,m=c2); loft([(-.65,.078,.103,.031,0),(-.60,.076,.103,.028,0)],.2,"blanc",OR,m=c2); MOD["a_cote"]=c2.contour(.014)
s=M(); loft([(-.10,.022,.022,0,0),(.05,.022,.022,0,0)],.4,"tissu",(.2,.05,.1),m=s); loft([(.05,.10,.028,0,0),(.085,.08,.026,0,0)],.3,"blanc",OR,m=s)
loft([(.085,.036,.012,0,0),(.75,.03,.010,0,0),(.92,.002,.002,0,0)],.6,"blanc",(.84,.78,.90),m=s); boite(-.006,.09,-.0135,.006,.72,.0135,"blanc",(.85,.10,.20),s); e=M(); e.add(s,mat(rx=math.pi/2)); e.contour(.012); MOD["epee"]=e
p=M(); boite(-.022,-.30,-.03,.022,.0,.035,"metal",(.35,.32,.38),p); boite(-.02,-.06,-.11,.02,.02,-.03,"bois",(.35,.12,.14),p); boite(-.024,-.31,-.012,.024,-.27,.03,"blanc",OR,p); p.quad((-.022,-.3,.035),(-.022,-.3,-.03),(.022,-.3,-.03),(.022,-.3,.035),"blanc",(.05,.05,.05)); MOD["pistolet"]=p.contour(.01)
# --- Elior (fiche DS : cheveux gris-vert assez longs, yeux jaunes, boucles d'oreilles, pierre verte) et ses deux tenues
def tete_base(face,cb,cd,graine,n,longue):
    h=loft([(0,.115,.105,0,.0),(.06,.165,.15,0,.01),(.24,.19,.175,0,0),(.40,.185,.17,0,0)],.5,"blanc",SK,face=face); r=random.Random(graine)
    loft([(-.06,.055,.055,0,-.01),(.03,.055,.055,0,-.01)],.5,"blanc",SK,m=h,bas=False,haut=False)
    loft([(.08,.186,.10,0,-.09),(.17,.208,.135,0,-.062),(.27,.216,.165,0,-.036),(.36,.218,.20,0,-.012),(.44,.18,.17,0,-.01),(.49,.09,.09,0,-.01)],.55,"cheveux",cb,m=h)
    for i in range(n):
        a=r.uniform(0,2*math.pi); el=r.uniform(.3,.98); y=.30+.17*el; rr=.20*(1-.45*el)
        if math.cos(a)>.35 and y<.42: continue
        k=.35 if longue else 1; pointe(h,(rr*math.sin(a),y,rr*.9*math.cos(a)-.01),(math.sin(a)*.09*k+.02,(.02+.07*el)*k,math.cos(a)*.08*k-.04),.05,cd if r.random()<.35 else cb)
    for i in range(6): x=-.15+i*.06; pointe(h,(x,.42,.155),(r.uniform(-.05,.05),-.13-(i%2)*.04,.04),.042,cd if i in(1,4) else cb)
    return h
GV,GV2=(.56,.62,.57),(.44,.62,.48)
def tete_elior(calot):
    h=tete_base("v_elior",GV,GV2,12,16,True)
    loft([(-.10,.17,.030,0,-.150),(-.02,.195,.05,0,-.140),(.20,.205,.09,0,-.10)],.5,"cheveux",GV,m=h)          # longueur dans le dos
    for i in range(7): x=-.165+i*.055; pointe(h,(x,-.07,-.150),(x*.12,-.15-.05*((i*3)%4)/3,-.012),.045,GV2 if i in(1,4) else GV)
    for i in range(5): x=-.14+i*.07; pointe(h,(x,.16,-.175),(x*.1,-.20,-.022),.045,GV2 if i==2 else (.50,.56,.52))
    for s in(-1,1):
        loft([(-.17,.020,.045,s*.198,.05),(.05,.030,.065,s*.206,.05),(.32,.034,.075,s*.196,.05)],.4,"cheveux",GV2 if s>0 else GV,m=h)
        pointe(h,(s*.198,-.16,.05),(0,-.09,0),.035,GV); boite(s*.205-.010,.055,.118,s*.205+.010,.105,.135,"blanc",(.85,.87,.92),h)   # boucles
    if calot:
        loft([(.415,.145,.135,.03,0),(.53,.15,.14,.03,0)],.6,"tissu",(.07,.27,.38),m=h); loft([(.42,.151,.141,.03,0),(.45,.151,.141,.03,0)],.6,"blanc",(.13,.56,.40),m=h); boite(.01,.455,.13,.05,.51,.148,"blanc",OR,h)
    return h
def pierre(t,z):
    boite(-.075,.50,z-.012,.075,.512,z+.004,"blanc",(.80,.82,.86),t); boite(-.022,.43,z-.01,.022,.495,z+.018,"glace",(.15,.86,.42),t)
VS=(.15,.15,.18)
t=loft([(-.06,.17,.115,0,0),(.14,.16,.108,0,0),(.38,.212,.13,0,0),(.52,.195,.11,0,0),(.58,.08,.07,0,0)],.45,"tissu",VS)
boite(-.07,-.03,.10,.07,.52,.136,"tissu",(.46,.46,.48),t); boite(-.035,-.02,.12,.035,.44,.142,"tissu",(.30,.31,.33),t)      # vêtements superposés
for s in(-1,1): boite(min(s*.07,s*.115),.28,.10,max(s*.07,s*.115),.54,.146,"tissu",(.23,.23,.27),t)
loft([(.50,.115,.10,0,-.01),(.60,.12,.11,0,-.015)],.5,"tissu",(.23,.23,.27),m=t,haut=False); pierre(t,.148)
perso("e_",SK,t,VS,SK,(.27,.27,.30),(.08,.07,.08),(.23,.23,.27),tete_elior(False))
c=M(); loft([(-.17,.205,.150,0,0),(0,.178,.125,0,0)],.45,"tissu",VS,bas=False,m=c); MOD["e_pan"]=c.contour(.016)
BL,VE=(.08,.33,.47),(.12,.52,.38)
t=loft([(-.06,.172,.118,0,0),(.12,.158,.108,0,0),(.38,.214,.132,0,0),(.52,.198,.112,0,0),(.58,.09,.08,0,0)],.45,"tissu",BL)
boite(-.10,.02,.10,.10,.50,.140,"tissu",VE,t)
for s in(-1,1):
    for k in range(4): boite(s*.075-.014,.08+k*.115,.13,s*.075+.014,.112+k*.115,.152,"blanc",OR,t)
    loft([(.49,.075,.10,s*.225,0),(.545,.05,.075,s*.215,0)],.5,"blanc",OR,m=t)
loft([(-.05,.180,.124,0,0),(.0,.176,.121,0,0)],.45,"blanc",OR,m=t); loft([(.54,.095,.09,0,-.005),(.615,.09,.085,0,-.005)],.5,"tissu",VE,m=t); pierre(t,.150)
perso("h_",SK,t,BL,(.92,.92,.95),(.10,.16,.24),(.07,.07,.09),OR,tete_elior(True))
c=M(); loft([(-.13,.205,.148,0,0),(0,.18,.128,0,0)],.45,"tissu",BL,bas=False,m=c); loft([(-.135,.208,.151,0,0),(-.10,.204,.148,0,0)],.45,"blanc",VE,bas=False,m=c); MOD["h_pan"]=c.contour(.016)
