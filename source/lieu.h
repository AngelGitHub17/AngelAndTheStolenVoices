// lieu.h : les pièces décrites dans romfs/lieux.txt (produit par outils/lieux.py), les marques, les énigmes et Personne qui rôde.
// Première partie : données et géométrie. La seconde (LIEU_JEU) vient après les dialogues.
#ifndef LIEU_JEU
typedef struct{char id[10],vers[26],gr[28],ref[14],lab[48];float x,z,ry,sx,sz;short c[4];}LPorte;
typedef struct{char id[14],lab[48];float x,z,r,lx,ly,lz;int oeil;short c[4];}LObj;
typedef struct{float x,z,lx,lz,ry;short c[4];char lab[48];}LCache;
typedef struct{int m;float x,y,z,ry;short c[4];}LDec;
static struct{char id[10],nom[48],son[14];float x0,z0,x1,z1,h;int cou,np,no,nc,nx,nd,nh,mP;bool aK;LPorte p[8];LObj o[18];LCache c[3];LDec d[32];float x[24][5],l[8][8],k[5];short xc[24][4];}L;
static bool vrai(const short*c);
static bool lDans(float x,float z,bool cam){for(int i=0;i<L.nx;i++){float*o=L.x[i];if((cam&&o[4]<1.4f)||(L.xc[i][0]&&!vrai(L.xc[i])))continue;float m=cam?.10f:0;if(x>o[0]+m&&x<o[2]-m&&z>o[1]+m&&z<o[3]-m)return true;}return false;}
static bool lLibre(float x,float z){return x>L.x0+.33f&&x<L.x1-.33f&&z>L.z0+.33f&&z<L.z1-.33f&&!lDans(x,z,false);}
static bool lCam(float x,float z){return x>L.x0+.22f&&x<L.x1-.22f&&z>L.z0+.22f&&z<L.z1-.22f&&!lDans(x,z,true);}
#else
// ------------------------------------------------------------------ marques : des noms, gardés tels quels dans la sauvegarde
static char FN[700][14];static bool FV[700];static int nF,ouest,mel[2],nPris;static char cor[2][10]={"e_c1","o_c1"},retL[10],retP[10],destL[28];
static int marqueN(const char*n,int l){if(l>13)l=13;for(int i=0;i<nF;i++)if(!strncmp(FN[i],n,l)&&!FN[i][l])return i;if(nF>=700){J("trop de marques");return 699;}memcpy(FN[nF],n,l);FN[nF][l]=0;FV[nF]=false;return nF++;}
static bool mq(const char*n){return FV[marqueN(n,strlen(n))];}
static void pose_(const char*n,bool v){FV[marqueN(n,strlen(n))]=v;}
static bool avant(void){return avT>0;}
static bool aSec(const char*s){char k[32];snprintf(k,32,"\n[%s]",s);return textes&&strstr(textes,k);}
static bool duo3(void){return C3&&mq("c3_duo");}
static bool solo(void){return C3&&(!duo3()||L.h<1.6f||(!strcmp(L.id,"d_pho")&&!mq("pho_ouv")));}      // un seul personnage dans la pièce
static int papT(void){int n=0;char k[5]="pa_a";for(;k[3]<='x';k[3]++)n+=mq(k);return n;}
static int papiers(void){int n=0;char k[5]="pa_a";for(;k[3]<='l';k[3]++)n+=mq(k);return n;}
static void condL(const char*s,int n,short*c){memset(c,0,4*sizeof(short));int k=0;const char*e=s+n;if(n==1&&*s=='-')return;      // « a,!b,E3,n17,P12,femme » : tout doit être vrai
	while(s<e&&k<4){bool g=*s=='!';if(g)s++;const char*f=memchr(s,',',e-s);if(!f)f=e;int l=f-s,v;if(l>1&&strchr("EnP",*s)&&s[1]>='0'&&s[1]<='9')v=(*s=='E'?2000:*s=='n'?4000:6000)+atoi(s+1);else if(l==5&&!strncmp(s,"femme",5))v=5000;else if(l==5&&!strncmp(s,"avant",5))v=5001;else if(l==4&&!strncmp(s,"chat",4))v=5002;else v=marqueN(s,l)+1;c[k++]=g?-v:v;s=f+1;}}
static bool vrai(const short*c){for(int i=0;i<4&&c[i];i++){int v=abs(c[i]);bool b=v>=6000?papiers()>=v-6000:v==5002?chat:v==5001?avant():v==5000?femme:v>=4000?notes>>(v-4000)&1:v>=2000?etape==v-2000:FV[v-1];if(b!=(c[i]>0))return false;}return true;}
static bool vraiS(const char*s,int n){short c[4];condL(s,n,c);return vrai(c);}
static const char*section(const char*s){static char k[32];snprintf(k,32,"\n[%s]",s);const char*p=textes?strstr(textes,k):NULL;if(!p){J("section absente %s",s);return NULL;}p=strchr(p+1,'\n');return p?p+1:NULL;}
// ------------------------------------------------------------------ chargement
#define LMOD 24
#define LSOM 27000
static char*lieuxT;static int modB;static u32 vboB;
static void chargeL(const char*id){char k[24];snprintf(k,24,"\n[%s]\n",id);const char*p=lieuxT?strstr(lieuxT,k):NULL;memset(&L,0,sizeof L);snprintf(L.id,10,"%s",id);L.x0=-3;L.x1=3;L.z1=6;L.h=2.8f;
	snprintf(k,24,"l_%s.bin",id);FILE*f=majOuvrir(k);u32 h[2]={0,0};if(f){fread(h,4,2,f);if(h[0]>LMOD)h[0]=LMOD;if(h[1]>LSOM){J("trop de sommets %s",id);h[1]=LSOM;}fread(mods+modB,sizeof(Modele),h[0],f);for(u32 i=0;i<h[0];i++)mods[modB+i].d+=vboB;fread(vbo+vboB,sizeof(Som),h[1],f);fclose(f);GSPGPU_FlushDataCache(vbo+vboB,h[1]*sizeof(Som));}else J("absent %s",k);nmods=modB+h[0];
	if(!p){J("lieu absent %s",id);return;}p=strchr(p+1,'\n')+1;L.mP=M("piece");mMob=-1;for(u32 i=modB;i<nmods;i++)if(!strcmp(mods[i].nom,"mobile"))mMob=i;
	while(*p&&*p!='['){const char*e=strchr(p,'\n');int n=e?e-p:(int)strlen(p);char b[220],q[4][60]={"","","",""};snprintf(b,sizeof b,"%.*s",n,p);char*lab=strchr(b,'|');if(lab)*lab++=0;
		switch(*b){case 'n':snprintf(L.nom,48,"%s",b+2);break;case 'b':sscanf(b,"b %f %f %f %f %f %d %13s",&L.x0,&L.z0,&L.x1,&L.z1,&L.h,&L.cou,L.son);break;
		case 'x':if(L.nx<24){float*o=L.x[L.nx];q[0][0]=0;sscanf(b,"x %f %f %f %f %f %59s",o,o+1,o+2,o+3,o+4,q[0]);if(q[0][0])condL(q[0],strlen(q[0]),L.xc[L.nx]);L.nx++;}break;case 'h':if(L.nh<8){float*o=L.l[L.nh++];sscanf(b,"h %f %f %f %f %f %f %f %f",o,o+1,o+2,o+3,o+4,o+5,o+6,o+7);}break;
		case 'k':L.aK=true;sscanf(b,"k %f %f %f %f %f",L.k,L.k+1,L.k+2,L.k+3,L.k+4);break;
		case 'p':if(L.np<8){LPorte*o=&L.p[L.np++];sscanf(b,"p %9s %f %f %f %f %f %25s %27s %59s %13s",o->id,&o->x,&o->z,&o->ry,&o->sx,&o->sz,o->vers,o->gr,q[0],o->ref);condL(q[0],strlen(q[0]),o->c);snprintf(o->lab,48,"%s",lab?lab:"");}break;
		case 'o':if(L.no<18){LObj*o=&L.o[L.no++];sscanf(b,"o %13s %f %f %f %f %f %f %d %59s",o->id,&o->x,&o->z,&o->r,&o->lx,&o->ly,&o->lz,&o->oeil,q[0]);condL(q[0],strlen(q[0]),o->c);snprintf(o->lab,48,"%s",lab?lab:"");}break;
		case 'c':if(L.nc<3){LCache*o=&L.c[L.nc++];sscanf(b,"c %f %f %f %f %f %59s",&o->x,&o->z,&o->lx,&o->lz,&o->ry,q[0]);condL(q[0],strlen(q[0]),o->c);snprintf(o->lab,48,"%s",lab?lab:"");}break;
		case 'd':if(L.nd<32){LDec*o=&L.d[L.nd++];char m[16];sscanf(b,"d %15s %f %f %f %f %59s",m,&o->x,&o->y,&o->z,&o->ry,q[0]);o->m=M(m);condL(q[0],strlen(q[0]),o->c);}break;}
		p+=n+(e?1:0);}}
static void sonLieu(const char*id){char k[24],s[14]="";snprintf(k,24,"\n[%s]\n",id);const char*p=lieuxT?strstr(lieuxT,k):NULL;if(p)p=strstr(p,"\nb ");if(p)sscanf(p+3,"%*f %*f %*f %*f %*f %*d %13s",s);for(int j=0;j<NS;j++)if(!strcmp(s,SN[j]))son(j,.8f);}
// ------------------------------------------------------------------ Personne rôde : on l'entend venir, on se cache, on se tait
static struct{int ph,pas;float t,T,proch,cote,pen;}Ro;static int cacheI=-1;static bool vObj,prisM;static float capT;static char capS[64];static const char*sonDest="";
static void cap(const char*s,float t){snprintf(capS,64,"%s",s);capT=t;}
static bool rodeur(void){return (scene==LIEU&&etape==AILES&&!mq("nuit_ok"))||(C3&&scene==LIEU&&mq("rode3")&&!mq("d_fin"));}
static void vient(float T){Ro.ph=1;Ro.t=0;Ro.T=T;Ro.pas=0;Ro.cote=rand()&1?1:-1;}
static void repos(void){Ro.ph=0;Ro.proch=hasard(60,105);}
static void passeL(const char*v){snprintf(destL,28,"%s",v);dest=LIEU;va(PASSE);son(S_GRINCE,.35f);J("passe vers %s",v);}
static void finL(void);static void installeL(void);
static void finPrisT(void){noir=false;finL();}
static void finPris(void){noir=false;prisM=true;Cr.la=false;if(C3){snprintf(destL,28,"%s",duo3()?"d_ser:jar":moi==BLUE?"b_cou:verte":mq("ent_n_cel")?"n_cel:l3":mq("lab_vu")?"n_l1:re":"n_co1:mur");installeL();return;}snprintf(destL,28,"%s:*",cor[ouest]);installeL();}
static void pris(void){static const char*P[3]={"pris1","pris2","pris3"};J("pris %d",nPris);son(S_COUPURE,.9f);cacheI=-1;noir=true;avT=0;Cr.la=false;if(!C3)mel[ouest]++;repos();dlg(P[nPris++%3],finPris);}
static void sortCache(void){if(cacheI<0)return;ac[moi].la=true;if(!solo())ac[lui].la=true;cacheI=-1;son(S_BOIS,.4f);derriere();}
// la silhouette : une cachette donne sur elle. Elle entre, s'arrête, penche la tête, repart.
static void creuxRode(void){if(!C3)return;if(Ro.ph!=2&&Ro.ph!=3){Cr.la=false;return;}if(cacheI<0||!L.np){Cr.la=false;return;}LCache*c=&L.c[cacheI];LPorte*p=&L.p[0];float d=1e9;for(int i=0;i<L.np;i++){float q=hypotf(L.p[i].x-c->x,L.p[i].z-c->z);if(q<d&&q>1.2f){d=q;p=&L.p[i];}}
	float s=sinf(c->ry),q=cosf(c->ry),ax=p->x+sinf(p->ry)*.35f,az=p->z+cosf(p->ry)*.35f,D=2.3f;while(D>1.2f&&!(c->lx+s*D>L.x0+.4f&&c->lx+s*D<L.x1-.4f&&c->lz+q*D>L.z0+.4f&&c->lz+q*D<L.z1-.4f))D-=.1f;float bx=c->lx+s*D,bz=c->lz+q*D,t=Ro.ph==2?Ro.t:7.5f+Ro.t,k=clampf(t/2.6f,0,1)-clampf((t-5.6f)/2.4f,0,1);bool pas=t<2.6f||t>5.6f;
	Cr.la=t<8;Cr.x=lerp(ax,bx,k);Cr.z=lerp(az,bz,k);Cr.a=t<2.6f?atan2f(bx-ax,bz-az):t<5.6f?atan2f(-s,-q):atan2f(ax-bx,az-bz);Cr.pb=t>3.2f&&t<5.2f?.55f:0;Cr.pas=pas;}
static bool bruitMic(void){return micOK&&micNiv>fmaxf(.035f,micSeuil*4);}
static float gu;
static void guetteur(float dt,bool b){if(strcmp(L.id,"d_cou")||!mq("guette")||mq("leurre")||Ro.ph){return;}Acteur*n=&ac[moi];float d=hypotf(n->x,n->z-13.2f),v=hypotf(n->vx,n->vz);bool pres=d<2.7f,fort=(v>2.6f&&d<9.5f&&!chat)||(b&&d<10)||pres;
	if(fort){if(gu<=0)cap(pres?"Trop près.":"Trop vite. Elle a tourné la tête.",2.4f);gu+=dt*(pres?1.5f:1);}else gu=fmaxf(0,gu-dt*.45f);Cr.la=true;Cr.pas=false;Cr.x=0;Cr.z=13.2f;float k=clampf(gu/1.3f,0,1);Cr.a=PI*k*k*(3-2*k);Cr.pb=gu>.1f?.4f:0;if(gu>1.5f){gu=0;pris();}}
static s16*recB;static int recN;static ndspWaveBuf recW;
static void rejoue(float v){if(!recB||recN<800||!sonOK){sonT(S_VOIX,v,.8f);return;}ndspChnWaveBufClear(20);ndspChnReset(20);ndspChnSetInterp(20,NDSP_INTERP_LINEAR);ndspChnSetRate(20,8180*.84f);ndspChnSetFormat(20,NDSP_FORMAT_MONO_PCM16);volume(20,v,v);memset(&recW,0,sizeof recW);recW.data_vaddr=recB;recW.nsamples=recN;ndspChnWaveBufAdd(20,&recW);}
#define RECM 21000
static void recMaj(float dt){      // le nom, dit par la personne qui joue : gardé en mémoire vive, jamais écrit ni envoyé
	static u32 lu;static float att,niv;micLit();soufT+=dt;if(tEtat<dt*1.5f){recN=0;att=0;niv=0;lu=micOK?micGetLastSampleOffset()&~1u:0;if(!recB)recB=linearAlloc(RECM*2);}
	if(!micOK||!recB){if(tEtat>3.5f){recN=0;J("voix : pas de micro");sauteD(soufS);}return;}
#if defined(AUTOTEST)&&AUTOTEST==4
	{static float w;for(u32 i=0;i<micGetSampleDataSize();i+=2)*(s16*)(micBuf+i)=(s16)(6000*sinf(i*.11f)*(tEtat>1&&tEtat<2.2f?1:.001f));(void)w;}
#endif
	u32 t=micGetSampleDataSize(),p=micGetLastSampleOffset()&~1u;
#if defined(AUTOTEST)&&AUTOTEST==4
	p=(u32)(tEtat*8180)*2%t;micNiv=tEtat>1&&tEtat<2.2f?.2f:0;
#endif
	bool parle=micNiv>fmaxf(.03f,micSeuil*4);if(niv<=0){if(tEtat>.7f&&parle){niv=1;lu=(p+t-1600)%t;}else if(tEtat>14){recN=0;J("voix : rien entendu");sauteD(soufS);return;}else return;}
	while(lu!=p&&recN<RECM){recB[recN++]=*(s16*)(micBuf+lu);lu=(lu+2)%t;}att=parle?0:att+dt;if(recN>=RECM||(att>.7f&&recN>5000)||tEtat>19){if(recN<5000){recN=0;J("voix : micro fige");sauteD(soufS);return;}long m=0;int M=1;for(int i=0;i<recN;i++)m+=recB[i];m/=recN;for(int i=0;i<recN;i++){int v=abs(recB[i]-(int)m);if(v>M)M=v;}float g=fminf(9,24000.f/M);for(int i=0;i<recN;i++){float e=fminf(1,fminf(i,recN-i)/400.f);recB[i]=(s16)clampf((recB[i]-m)*g*e,-32000,32000);}DSP_FlushDataCache(recB,recN*2);J("voix : %d echantillons",recN);bruitT=0;sauteD(soufS);}}
static float leurT;
static void rode(float dt,u32 kd){
	if(!micOK&&!micBuf)micDebut();micLit();if(duo3()){guetteur(dt,bruitMic());if(D.on)return;if(mq("leurre")){static float r;if((r-=dt)<0){r=5;rejoue(strcmp(L.id,"d_ser")?.22f:.9f);}if((leurT-=dt)<=0){pose_("leurre",false);cap("Le rouleau s'est tu. Elle revient.",4);J("leurre fini");if(!strcmp(L.id,"d_cou"))vient(5);}else{Ro.proch=fmaxf(Ro.proch,30);if(!Ro.ph)return;}}}Ro.pen+=clampf((Ro.ph==1?.35f*Ro.t/Ro.T:Ro.ph==2?1:0)-Ro.pen,-dt*.5f,dt*.7f);if(!rodeur()||(!C3&&!mq("rode")))return;
#ifdef AUTOTEST
	if(AUTOTEST<5&&Ro.ph==0)return;
#endif
	bool b=bruitMic();bruitT=b?1.2f:fmaxf(0,bruitT-dt);
	if(Ro.ph==0){Ro.proch-=dt*(b?9:hypotf(ac[moi].vx,ac[moi].vz)>2.6f?1.7f:1);if(!L.nc&&Ro.proch<4)Ro.proch=4;if(Ro.proch<=0){vient(9.5f);cap(ouest&&!C3?"Des pas nus, quelque part.":"Des pas. Quelqu'un vient.",3.5f);ac[lui].peur=1.5f;if(!ouest||C3)ac[moi].peur=2;}return;}
	Ro.t+=dt;creuxRode();
	if(Ro.ph==1){if(b)Ro.t+=dt*1.5f;float k=clampf(Ro.t/Ro.T,0,1);if(Ro.t>Ro.pas*1.15f){Ro.pas=(int)(Ro.t/1.15f)+1;float v=.12f+.75f*k*k,g=.5f+.5f*Ro.cote*(1-k*.6f);sonP(S_PAS,v*g,v*(1-g));}
		if(k>.55f&&capT<=0&&cacheI<0)cap("Cache-toi.",1.2f);if(k>=1){Ro.ph=2;Ro.t=0;Ro.pas=0;J("dedans, cache %d",cacheI);if(cacheI>=0)cap("Ne bouge plus. Ne fais aucun bruit.",2.5f);son(S_GRINCE,.5f);}return;}
	if(Ro.ph==2){if(Ro.t>Ro.pas*1.5f+.4f){Ro.pas++;float g=.5f+.45f*Ro.cote*(1-Ro.t/3.6f);sonP(S_PAS,.9f*g,.9f*(1-g));if(Ro.pas==3){int c=sonP(S_SOUFFLE,.5f,.5f);if(c>=0)ndspChnSetRate(c,15000);}}
		if(cacheI<0){if(Ro.t>.8f)pris();return;}if(Ro.t>.7f&&(b||(kd&(KEY_A|KEY_B|KEY_X|KEY_Y|KEY_L|KEY_R|KEY_TOUCH)))){J("entendu");pris();return;}
		if(Ro.t>7.5f){Ro.ph=3;Ro.t=0;Ro.pas=0;cap("Les pas s'éloignent.",3);}return;}
	if(Ro.t>Ro.pas*1.1f){float v=.5f*(1-Ro.t/4.5f),g=.5f-.4f*Ro.cote;Ro.pas++;sonP(S_PAS,v*g,v*(1-g));}
	if(Ro.t>4.4f){static int n;mel[ouest]++;repos();if(!C3&&n++<4)cap("Derrière les portes, quelque chose a changé de place.",4);J("repartie");}}
// ------------------------------------------------------------------ entrer dans une pièce, agir
static void sauveCoin(void){if(L.aK&&etape==AILES){snprintf(cor[ouest],10,"%s",L.id);sauve(false);}}
static void finEntre(void){finL();sauveCoin();}
static void sauve3(void){snprintf(cor[0],10,"%s",L.id);sauve(false);toast=0;}
static void finEntre3(void){finL();if(etat==JEU&&!lLibre(ac[moi].x,ac[moi].z)&&L.np){J("BLOQUE recale %s",L.id);ac[moi].x=L.p[0].sx;ac[moi].z=L.p[0].sz;}if(etat==JEU&&!D.on)sauve3();}
static bool fini3;static void finC3(void){noir=true;fini3=true;repos();va(TITRE);}
static void finRetr(void){noir=false;chat=false;repos();Cr.la=false;pose_("c3_duo",true);snprintf(destL,28,"d_ser:jar");installeL();}
static void entreC3(const char*id,const char*po){char b[16];snprintf(b,16,"ent_%s",id);if(!strcmp(id,"b_jar")&&mq("c3_niko")){repos();chat=true;dlg("retrouve",finRetr);return;}if(!strcmp(id,"d_esc")){repos();pose_("d_fin",true);dlg("fin3",finC3);return;}
	if(prisM){prisM=false;dlg(duo3()?"pris_d":moi==NIKO?"pris_n":"pris_b",finEntre3);return;}if(!strcmp(id,"b_cou")&&mq("c3_piege")&&!mq("rode3")){dlg("rencontre",finEntre3);return;}
	if(aSec(b)&&!mq(b)){pose_(b,true);dlg(b,finEntre3);return;}if(!strcmp(id,"n_co2")&&mq("mach_ok")){dlg("fuite3",finEntre3);return;}if(!strcmp(id,"d_ser")&&mq("leurre"))vient(2.5f);sauve3();}
static void installeL(void){char id[10]="",po[10]="";const char*q=strchr(destL,':');snprintf(id,10,"%.*s",q?(int)(q-destL):9,destL);if(q)snprintf(po,10,"%s",q+1);bool c2=etape>=COUCHER;
	scene=LIEU;noir=false;chargeL(id);moi=c2&&ouest?ANGEL:NIKO;lui=c2&&ouest?ELIOR:BLUE;Cr.la=false;clT=0;phoV=-1;gu=0;if(C3){static bool mB;if(duo3())mB=moi==BLUE&&!solo();moi=duo3()?(mB?BLUE:NIKO):mq("c3_niko")?NIKO:BLUE;if(mq("leurre")&&leurT<=0)leurT=40;lui=moi==NIKO?BLUE:NIKO;chat=moi==NIKO&&(L.h<1.6f||(chat&&scene==LIEU));if(*po=='.'&&L.np)snprintf(po,10,"%s",L.p[0].id);}else chat=false;mueT=0;frappe=false;porteA=porteB=0;ecoute=ecouteB=0;cacheI=-1;vObj=false;memset(ac,0,sizeof ac);snprintf(plan,16,"auto");blueSuit=true;if(Ro.ph==1)Ro.t=fmaxf(0,Ro.t-4);else if(Ro.ph)repos();
	float x=0,z=2.6f,a=0;for(int i=0;i<L.np;i++)if(!strcmp(L.p[i].id,po)){x=L.p[i].sx;z=L.p[i].sz;a=L.p[i].ry;if(L.cou&&fabsf(sinf(a))>.5f)a=z<(L.z0+L.z1)*.5f?0:PI;}if(*po=='*'&&L.aK){x=L.k[0];z=L.k[1]-1.7f;a=PI;}
	met(moi,x,z,a);float bx=x,bz=z;for(int i=0;i<8;i++){float r=a+PI/2+i*PI/4,X=x+sinf(r)*.75f,Z=z+cosf(r)*.75f;if(lLibre(X,Z)){bx=X;bz=Z;break;}}if(!solo()){met(lui,bx,bz,a);ac[lui].cible=moi;}else blueSuit=false;derriere();noirF=1;va(JEU);J("lieu %s:%s etape %d duo %d",id,po,etape,ouest);
	if(C3){entreC3(id,po);return;}if(!strcmp(id,"c_srv"))dlg("srv_arrive",finL);else if(!strcmp(id,"e_c1")&&!mq("est_vu"))dlg("nuit_e",finEntre);else if(!strcmp(id,"o_c1")&&!mq("ouest_vu"))dlg("nuit_o",finEntre);else if(prisM)dlg(ouest?"pris_o":"pris_e",finEntre);else if(!strcmp(po,"-"))dlg("boucle_l",finEntre);else sauveCoin();prisM=false;}
static void finAccord(void){P2(C_EA);P2(C_WB);ouest=0;micFin();passe(AILE_E);}
static int porteS=-1;static char apresL[28];
static void finL(void){ac[moi].cible=-1;ac[moi].tourne=ac[lui].tourne=false;ac[lui].cible=moi;vObj=false;sonDest="";phoV=-1;if(*apresL){char v[28];strcpy(v,apresL);apresL[0]=0;porteS=-1;passeL(v);return;}if(C3&&scene==LIEU&&moi==BLUE&&mq("c3_niko")&&!duo3()){porteS=-1;avT=0;repos();chat=false;passeL("n_mur:.");return;}if(scene!=LIEU){derriere();return;}
	if(porteS>=0){int i=porteS;porteS=-1;if(vrai(L.p[i].c)){passeL(L.p[i].vers);return;}}if(etape==AILES&&mq("nuit_ok"))finAccord();}
static void regardeL(float lx,float ly,float lz){if(chat){Acteur*n=&ac[moi];n->cible=-1;n->tourne=true;n->ta=atan2f(lx-n->x,lz-n->z);float dx=sinf(n->ta),dz=cosf(n->ta),q=.2f;for(;q<1.3f&&lCam(n->x-dx*q,n->z-dz*q);q+=.1f);q-=.1f;snprintf(plan,16,"vue");vue[0]=n->x-dx*q;vue[1]=L.h<1.6f?.72f:.9f;vue[2]=n->z-dz*q;vue[3]=lx;vue[4]=lerp(ly,.5f,.5f);vue[5]=lz;glisT=0;return;}Acteur*n=&ac[moi];float dx=lx-n->x,dz=lz-n->z,d=hypotf(dx,dz)+.001f,q=.15f;dx/=d;dz/=d;n->cible=-1;n->tourne=true;n->ta=atan2f(dx,dz);for(;q<1.1f&&lCam(n->x-dx*q,n->z-dz*q);q+=.1f);q-=.1f;snprintf(plan,16,"vue");vue[0]=n->x-dx*q;vue[1]=1.55f;vue[2]=n->z-dz*q;vue[3]=lx;vue[4]=ly;vue[5]=lz;glisT=0;vObj=true;}
static const char*versP(int i){static char b[28];LPorte*p=&L.p[i];if(p->gr[0]=='-'){if(p->vers[0]=='<'&&*retL)snprintf(b,28,"%s:%s",retL,retP);else if(p->vers[0]=='<')snprintf(b,28,"%s:*",cor[ouest]);else snprintf(b,28,"%s",p->vers);return b;}
	int n=1,k;for(char*c=p->gr;*c;c++)n+=*c==',';k=(atoi(p->vers)+mel[ouest])%n;const char*c=p->gr;while(k--)c=strchr(c,',')+1;int l=strcspn(c,",");bool m=!strncmp(c,L.id,l)&&!L.id[l],co=strstr(c,"_c")&&strstr(c,"_c")<c+l&&!strstr(c,"_cu");snprintf(b,28,"%.*s:%s",l,c,m||co?"-":"s");return b;}
static char chG[5][48],chGs[5][16];static char*chGp[5];static int chPo=-1;
static void menuG(void){for(int i=0;i<5;i++)chGp[i]=chG[i];chT=(const char**)chGp;sel=0;va(CHOIX);}
static void ouvreP(int i){const char*v=versP(i);if(L.p[i].gr[0]!='-'){snprintf(retL,10,"%s",L.id);snprintf(retP,10,"%s",L.p[i].id);}if(*v=='@'){dest=v[1]-'0';va(PASSE);son(S_GRINCE,.35f);return;}passeL(v);}
static void porteL(int i){LPorte*p=&L.p[i];if(p->gr[0]=='-'){if(vrai(p->c))ouvreP(i);else{porteS=i;regardeL(p->x,1.25f,p->z);dlg(p->ref,finL);}return;}
	chPo=i;chN=2;snprintf(chG[0],48,ouest?"Regarder avec l'œil.":"Écouter la serrure.");snprintf(chG[1],48,"Ouvrir la porte.");strcpy(chGs[0],"#e");strcpy(chGs[1],"#o");regardeL(p->x,1.15f,p->z);menuG();}
static void versDuo(void){if(ouest)O2(C_OUEST);else P2(C_OUEST);ouest^=1;if(Ro.ph)repos();else Ro.proch=fmaxf(Ro.proch,22);Ro.pen=0;if(ouest&&!mq("ouest_vu")){femme=true;passe(ENTREE);}else{snprintf(destL,28,"%s:*",cor[ouest]);passeL(destL);}}
static void menuH(void);
static void finHor(void){finL();if(scene==LIEU&&etat==JEU&&!mq("nuit_ok")){regardeL(L.k[2],L.k[3],L.k[4]);menuH();}}      // la seconde horloge change aussi de duo
static void horlogeL(void){regardeL(L.k[2],L.k[3],L.k[4]);son(S_CLOCHE,.45f);if(strcmp(L.id+1,"_c1")&&(mq(ouest?"i_bal_o":"i_rem")||!mq(ouest?"hor_o":"hor_e"))){dlg(ouest?"horl_o":"horl_e",finHor);return;}menuH();}
static void menuH(void){
	chPo=-1;chN=3;snprintf(chG[0],48,ouest?"Passer à l'est (Niko et Blue).":"Passer à l'ouest (Angel et Elior).");strcpy(chGs[0],"#d");snprintf(chG[1],48,"Sauvegarder.");strcpy(chGs[1],"#s");snprintf(chG[2],48,"Laisser l'horloge.");strcpy(chGs[2],"-");menuG();}
static void sauteD(const char*s){va(JEU);D.p=section(s);D.on=true;D.pause=0;D.att=false;J("suite %s",s);if(!dlgLigne())dlgFin();}
static void choisitG(void){const char*s=chGs[sel];J("choix %s",s);son(S_BIP,.8f);va(JEU);if(!strcmp(s,"#n")||!strcmp(s,"#a")){D.on=false;finL();snprintf(plan,16,"auto");int q=s[1]=='n'?NIKO:BLUE;if(moi!=q){lui=moi;moi=q;ac[lui].cible=moi;ac[moi].cible=-1;derriere();}if(q==NIKO){chatB=!chat;mueQ=1;mueT=1.1f;son(S_MUE,.7f);}else{chat=false;avT=9;son(S_MUE,.45f);cap("Comme avant.",1.6f);}J("pouvoir %s",s);return;}if(*s=='#'){D.on=false;if(s[1]=='o'){ouvreP(chPo);vObj=false;}else if(s[1]=='e'){static char b[16];const char*v=versP(chPo);static char id[12];snprintf(id,12,"%.*s",(int)strcspn(v,":"),v);sonDest=id;snprintf(b,16,"son_%s",id);if(!ouest)ecouteB=1;dlg(b,finL);}
		else if(s[1]=='d')versDuo();else{sauveCoin();finL();snprintf(plan,16,"auto");}return;}
	if(*s=='-'){if(D.on)dlgFin();else{snprintf(plan,16,"auto");finL();}return;}sauteD(s);}
// inter : 1000 + porte, 1100 + objet, 1200 + cachette, 1300 horloge, 1400 sortir
static void interL(void){Acteur*n=&ac[moi];float m=9;if(cacheI>=0){inter=1401;return;}
	for(int i=0;i<L.no;i++)if(vrai(L.o[i].c)){float q=hypotf(n->x-L.o[i].x,n->z-L.o[i].z);if(q<L.o[i].r&&q<m){m=q;inter=1101+i;}}
	for(int i=0;i<L.np;i++){float q=hypotf(n->x-L.p[i].x-sinf(L.p[i].ry)*.5f,n->z-L.p[i].z-cosf(L.p[i].ry)*.5f);if(q<.85f&&q<m){m=q;inter=1001+i;}}
	for(int i=0;i<L.nc;i++)if(vrai(L.c[i].c)){float q=hypotf(n->x-L.c[i].x,n->z-L.c[i].z)*(Ro.ph==1?.3f:1);if(q<(Ro.ph==1?.36f:.9f)&&q<m){m=q;inter=1201+i;}}
	if(L.aK){float q=hypotf(n->x-L.k[0],n->z-L.k[1]);if(q<1&&q<m)inter=1301;}}
static const char*nomL(int k){return k>=1400?"Sortir":k>=1300?"Toucher l'horloge":k>=1200?L.c[k-1200].lab:k>=1100?L.o[k-1100].lab:L.p[k-1000].lab;}
static void agitL(int k){J("agitL %s %d %s",L.id,k,nomL(k));if(k>=1400){sortCache();return;}
	if(k>=1300){horlogeL();return;}if(k>=1200){cacheI=k-1200;ac[moi].la=false;if(!solo())ac[lui].la=false;avT=0;son(S_BOIS,.4f);if(Ro.ph==1)Ro.t=fmaxf(Ro.t,Ro.T-3.5f);return;}
	if(k>=1100){LObj*o=&L.o[k-1100];regardeL(o->lx,o->ly,o->lz);char b[16];snprintf(b,16,"v_%.11s",o->id);pose_(b,true);if(duo3()&&avT>0){const char*t=section(o->id),*e=t?strstr(t,"\n["):NULL,*a=t?strstr(t,"si avant"):NULL;if(!a||(e&&a>e))avT=0;}dlg(o->id,finL);return;}porteL(k-1000);}
static bool aideOK(void){return etat==JEU&&!D.on&&cacheI<0&&Ro.ph==0&&mueT<=0&&((etape>=BUFFET&&etape<=OUVRE&&blueSuit&&(scene==ENTREE||scene==CUISINE||scene==LIEU))||rodeur());}
static void aide(void){if(C3){ac[moi].vx=ac[moi].vz=0;parleur=moi;dlg(duo3()?"aide_d":moi==NIKO?"aide_n":"aide_b",finL);return;}ac[moi].cible=lui;ac[lui].cible=moi;ac[moi].vx=ac[moi].vz=0;parleur=lui;dlg(etape<COUCHER?"aide_1":ouest?"aide_o":"aide_e",finL);}
static bool camL(void){if(scene!=LIEU||cacheI<0)return false;LCache*c=&L.c[cacheI];float s=sinf(c->ry),q=cosf(c->ry);cam.x=c->lx+s*.42f;cam.z=c->lz+q*.42f;cam.y=1.32f;cam.lx=cam.x+s*3+q*sinf(temps*.5f)*.35f;cam.lz=cam.z+q*3-s*sinf(temps*.5f)*.35f;cam.ly=1.12f;return true;}
// ------------------------------------------------------------------ énigmes : cadrans et piano
static struct{int n,v[6],cur;bool symb;char rep[8],ok[16],ko[16];}Cd;static struct{char rep[10],ok[16],s[10];int cur;float ap[8];}Pi;
static const char*const SYMB[6]={"Lune","Main","Chat","Clé","Œil","Rose"};
static void cadranOuvre(const char*b){char m[8]="";memset(&Cd,0,sizeof Cd);if(sscanf(b,"%*s %d symb %7s %15s %15s",&Cd.n,Cd.rep,Cd.ok,Cd.ko)==4)Cd.symb=true;else sscanf(b,"%*s %d %7s %15s %15s",&Cd.n,Cd.rep,Cd.ok,Cd.ko);(void)m;va(CADRAN);}
static void tourneC(int i,int d){int m=Cd.symb?6:10;Cd.v[i]=(Cd.v[i]+d+m)%m;Cd.cur=i;sonT(S_TIC,.6f,1.1f);}
static void cadranFin(void){bool ok=true;for(int i=0;i<Cd.n;i++)ok&=Cd.v[i]==Cd.rep[i]-(Cd.symb?'1':'0');J("cadran %d",ok);sauteD(ok?Cd.ok:Cd.ko);}
static float cdX(int i){return 160+(i-(Cd.n-1)*.5f)*(Cd.n>4?60:64);}
static void cadranMaj(u32 kd,touchPosition t){if(tEtat<.25f)return;if(kd&KEY_TOUCH){for(int i=0;i<Cd.n;i++)if(fabsf(t.px-cdX(i))<29){if(t.py>34&&t.py<86)tourneC(i,1);else if(t.py>132&&t.py<184)tourneC(i,-1);}if(t.py>194){if(t.px>164)cadranFin();else{va(JEU);dlgFin();}}return;}
	if(kd&KEY_LEFT)Cd.cur=(Cd.cur+Cd.n-1)%Cd.n;if(kd&KEY_RIGHT)Cd.cur=(Cd.cur+1)%Cd.n;if(kd&KEY_UP)tourneC(Cd.cur,1);if(kd&KEY_DOWN)tourneC(Cd.cur,-1);if((kd&KEY_A)||E.ok)cadranFin();else if(kd&KEY_B){va(JEU);dlgFin();}}
static void joueP(int k){static const float R[8]={.397f,.4454f,.5f,.5297f,.5946f,.6674f,.7492f,.7937f};sonT(S_PIANO,.85f,R[k]);Pi.ap[k]=1;Pi.cur=k;int n=strlen(Pi.rep);memmove(Pi.s,Pi.s+1,8);Pi.s[n-1]=k==7?'1':'1'+k;Pi.s[n]=0;bool ok=true;for(int i=0;i<n;i++)ok&=Pi.s[i]==Pi.rep[i];if(ok){J("piano juste");Pi.ap[k]=1.01f;sauteD(Pi.ok);}}
static void pianoOuvre(const char*b){memset(&Pi,0,sizeof Pi);sscanf(b,"%*s %9s %15s",Pi.rep,Pi.ok);memset(Pi.s,' ',9);va(PIANO);}
static void pianoMaj(float dt,u32 kd,touchPosition t){for(int i=0;i<8;i++)Pi.ap[i]=fmaxf(0,Pi.ap[i]-dt*2);if(tEtat<.25f)return;if(kd&KEY_TOUCH){if(t.py>196){va(JEU);dlgFin();}else if(t.py>50&&t.px>=8&&t.px<312)joueP((t.px-8)/38);return;}
	if(kd&KEY_LEFT)Pi.cur=(Pi.cur+7)%8;if(kd&KEY_RIGHT)Pi.cur=(Pi.cur+1)%8;if(kd&KEY_A)joueP(Pi.cur);else if(kd&KEY_B){va(JEU);dlgFin();}}
// ------------------------------------------------------------------ ordres de texte propres aux pièces ; rend vrai si la ligne est prise
static const char*sauteBloc(const char*p,bool sinon){int n=0;while(*p&&*p!='['){const char*e=strchr(p,'\n');const char*d=p;p=e?e+1:p+strlen(p);if(!strncmp(d,"@|si ",5))n++;else if(!strncmp(d,"@|fsi",5)){if(!n--)return p;}else if(sinon&&!n&&!strncmp(d,"@|sinon",7))return p;}return p;}
static int ordreL(const char*t,int n){char b[90];snprintf(b,90,"%.*s",n,t);char a[24]="";sscanf(b,"%*s %23s",a);      // 0 : pas pour nous, 1 : fait, 2 : le dialogue attend, 3 : fini
	if(!strncmp(b,"si ",3)){if(!vraiS(b+3,strlen(b+3)))D.p=sauteBloc(D.p,true);return 1;}if(!strcmp(b,"sinon")){D.p=sauteBloc(D.p,false);return 1;}if(!strcmp(b,"fsi"))return 1;if(!strcmp(b,"stop"))return 3;
	if(!strncmp(b,"marque ",7)){pose_(a,true);J("marque %s",a);if(!strcmp(a,"c3_clois"))clT=1;if(!strncmp(a,"i_",2)||!strncmp(a,"pa_",3)||!strcmp(a,"petite"))noteT=5;return 1;}if(!strncmp(b,"efface ",7)){pose_(a,false);return 1;}
	if(!strncmp(b,"saute ",6)){D.p=section(a);return 1;}if(!strncmp(b,"code ",5)){cadranOuvre(b);return 2;}if(!strncmp(b,"piano ",6)){pianoOuvre(b);return 2;}if(!strncmp(b,"crochete ",9)){crochete();snprintf(G.sec,16,"%s",a);return 2;}
	if(!strncmp(b,"suite ",6)){char s[14]="",r[10]="",ok[16]="",ko[16]="";int k=0;sscanf(b,"%*s %13s %d %9s %15s %15s",s,&k,r,ok,ko);if(strcmp(s,Su.nom)){snprintf(Su.nom,14,"%s",s);Su.n=0;}k+='0';J("suite %s %c apres %d",s,k,Su.n);if(Su.n&&k==r[Su.n-1])return 1;if(k==r[Su.n]){if(!r[++Su.n]){Su.n=0;D.p=section(ok);}else sonT(S_GOUPILLE,.7f,.7f+.1f*Su.n);}else{Su.n=0;D.p=section(ko);}return 1;}
	if(!strncmp(b,"cycle ",6)){int n=4;sscanf(b,"%*s %*s %d",&n);char k[16];for(int i=0;i<n;i++){snprintf(k,16,"%s_%d",a,i);if(mq(k)){pose_(k,false);snprintf(k,16,"%s_%d",a,(i+1)%n);pose_(k,true);return 1;}}snprintf(k,16,"%s_1",a);pose_(k,true);return 1;}
	if(!strncmp(b,"creux ",6)){sscanf(b,"%*s %f %f %f",&Cr.x,&Cr.z,&Cr.a);Cr.la=true;Cr.pas=false;Cr.p=Cr.pb=0;return 1;}if(!strcmp(b,"creuxoff")){Cr.la=false;return 1;}if(!strncmp(b,"penche ",7)){Cr.pb=a[0]=='1'?.55f:0;return 1;}
	if(!strncmp(b,"photo ",6)){photoLit();if(!photoOK&&phBuf){photoVide();photoTex(phBuf);}phoV=atoi(a);return 1;}if(!strncmp(b,"chat ",5)){chatB=a[0]=='1';mueQ=1;mueT=1.1f;son(S_MUE,.7f);return 1;}if(!strcmp(b,"eclair")){eclL=1;return 1;}if(!strcmp(b,"efface_niko")){ac[NIKO].la=false;return 1;}
	if(!strncmp(b,"souffle ",8)){snprintf(soufS,16,"%s",a);soufT=0;va(SOUFFLE);return 2;}
	if(!strncmp(b,"enregistre ",11)){snprintf(soufS,16,"%s",a);soufT=0;va(ENREG);return 2;}if(!strcmp(b,"rejoue")){rejoue(.9f);return 1;}if(!strcmp(b,"leurre")){pose_("leurre",true);leurT=60;return 1;}if(!strncmp(b,"retour ",7)){snprintf(apresL,28,"%s",a);return 1;}
	if(!strncmp(b,"vient ",6)){vient(atof(a));return 1;}if(!strcmp(b,"son_piece")){sonLieu(sonDest);return 1;}return 0;}
static bool menuD(const char*l){chN=0;chPo=-1;const char*p=l;while(*p=='>'){const char*e=strchr(p,'\n');int n=e?e-p:(int)strlen(p);const char*q=memchr(p,'|',n);if(q&&chN<5){char s[16]="",c[60]="-";char b[90];snprintf(b,90,"%.*s",(int)(q-p-1),p+1);sscanf(b,"%15s %59s",s,c);if(vraiS(c,strlen(c))){snprintf(chG[chN],48,"%.*s",(int)(p+n-q-1),q+1);strcpy(chGs[chN++],s);}}p+=n+(e?1:0);}D.p=p;D.plein=false;menuG();return true;}
// ------------------------------------------------------------------ sauvegarde des marques, à la suite de la structure
static char*svT;
static void ecritL(FILE*f){fprintf(f,"D %d %d %d %d\nC %s %s\n",ouest,mel[0],mel[1],nPris,cor[0],cor[1]);for(int i=0;i<nF;i++)if(FV[i])fprintf(f,"M %s\n",FN[i]);}
static void videL(void){retL[0]=retP[0]=0;memset(FV,0,sizeof FV);ouest=mel[0]=mel[1]=nPris=0;strcpy(cor[0],"e_c1");strcpy(cor[1],"o_c1");repos();Ro.pen=0;cacheI=-1;chat=false;avT=0;Su.n=0;Cr.la=false;vObj=prisM=false;porteS=-1;capT=0;apresL[0]=0;leurT=0;gu=0;}
static void appliqueL(void){videL();if(!svT||!*svT){if(etape>=AILES)pose_("nuit_ok",true);if(etape>=OUVRE)pose_("cad_ok",true);return;}for(char*p=svT;p&&*p;){char*e=strchr(p,'\n');if(e)*e=0;if(*p=='D')sscanf(p,"D %d %d %d %d",&ouest,&mel[0],&mel[1],&nPris);else if(*p=='C')sscanf(p,"C %9s %9s",cor[0],cor[1]);else if(*p=='M')pose_(p+2,true);if(e)*e='\n';p=e?e+1:NULL;}}
#endif
