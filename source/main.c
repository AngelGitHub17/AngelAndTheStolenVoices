// Angel and the Stolen Voices — démo (Nintendo 3DS) : chapitres 1 à 3
// Jeu et univers : DidiKaria. Rendu et personnages articulés repris de « Angel and the Freezing Memory ».
#include <3ds.h>
#include <citro3d.h>
#include <citro2d.h>
#include <tex3ds.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>
#include <malloc.h>
#include <math.h>
#include <sys/stat.h>
#include "genere.h"
#include "maj.h"                                                   // lit d'abord les fichiers de la mise à jour installée
#ifndef VERSION
#define VERSION "?"
#endif

#define PI 3.14159265f
#define DTF (GX_TRANSFER_FLIP_VERT(0)|GX_TRANSFER_OUT_TILED(0)|GX_TRANSFER_RAW_COPY(0)|GX_TRANSFER_IN_FORMAT(GX_TRANSFER_FMT_RGBA8)|GX_TRANSFER_OUT_FORMAT(GX_TRANSFER_FMT_RGB8)|GX_TRANSFER_SCALING(GX_TRANSFER_SCALE_NO))
static inline float clampf(float v,float a,float b){return v<a?a:v>b?b:v;}
static inline float lerp(float a,float b,float t){return a+(b-a)*t;}
static float angd(float a,float b){float d=fmodf(b-a+PI,2*PI);if(d<0)d+=2*PI;return d-PI;}
static float hasard(float a,float b){return a+(b-a)*(rand()/(float)RAND_MAX);}
#ifdef AUTOTEST
#define AUTOTEST_ 1
static FILE*jl;static void J(const char*f,...){va_list a;va_start(a,f);if(jl){vfprintf(jl,f,a);fputc('\n',jl);fflush(jl);}va_end(a);}
#else
#define AUTOTEST_ 0
#define J(...) ((void)0)
#endif

// ------------------------------------------------------------------ ressources
typedef struct{float p[3],t[2],n[3];u8 c[4];}Som;
typedef struct{char nom[16];u32 d,n;}Modele;
static Modele*mods;static u32 nmods;static Som*vbo;static C3D_Tex atlas;static C2D_Font police,titreF;static C2D_TextBuf tbuf;
static int M(const char*n){for(u32 i=0;i<nmods;i++)if(!strncmp(mods[i].nom,n,16))return i;J("modele absent %s",n);return 0;}
static void*lire(const char*nom,u32*t,bool lin){FILE*f=majOuvrir(nom);if(!f){J("absent %s",nom);if(t)*t=0;return NULL;}
	fseek(f,0,SEEK_END);u32 n=ftell(f);rewind(f);void*b=lin?linearAlloc(n):malloc(n+1);if(b){fread(b,1,n,f);if(!lin)((char*)b)[n]=0;}else J("memoire %s",nom);fclose(f);if(t)*t=b?n:0;return b;}

// ------------------------------------------------------------------ le lieu : dehors z < 0, dedans z > 0
static int scene;                                                  // 0 perron, 1 entrée, 2 couloir + cuisine + salle à manger, 3 cave, 4 salon
enum{PERRON,ENTREE,CUISINE,CAVE,SALON,AILE_E,AILE_O,BIBLIO,LIEU};
#include "lieu.h"
#define AILE(s) ((s)==AILE_E||(s)==AILE_O)
static float porteA;                                              // angle de la porte d'entrée
static float sol(float x,float z){
	if(scene==CUISINE||scene>=SALON)return 0;if(scene==CAVE)return z<3.5f?((int)((3.5f-z)/.35f)+1)*.25f:0;
	if(z<-.3f){if(fabsf(x)<2.1f){if(z>-2.2f)return 0;if(z>-2.5f)return -.25f;if(z>-2.8f)return -.5f;}return -.75f;}
	if(fabsf(x)<1.6f&&z>6)return z<9.6f?((int)((z-6)/.3f)+1)*.25f:3;
	return 0;}
static bool dansR(float x,float z,float a,float b,float c,float d){return x>a&&x<c&&z>b&&z<d;}
static bool libreC(float x,float z){                               // couloir, cuisine, salle à manger
	if(z<5.5f)return z>.7f&&fabsf(x)<.72f;
	if(z<10.75f)return fabsf(x)<3.5f&&!dansR(x,z,-1.18f,7.65f,1.18f,9.25f);
	if(z<11.5f)return fabsf(x)<1.2f;
	return fabsf(x)<4.1f&&z<17.5f&&!dansR(x,z,-1.45f,12.7f,1.45f,16.25f)&&!(z>17.12f&&fabsf(x)<1.5f);}
static bool libreV(float x,float z){                               // cave
	if(z<3.8f)return z>1.2f&&fabsf(x)<.72f;
	return fabsf(x)<3.25f&&z<11.7f&&!dansR(x,z,1.05f,3.f,2.3f,4.8f)&&!dansR(x,z,1.7f,9.4f,5,10.5f)&&!dansR(x,z,-.45f,8.05f,.45f,8.95f)&&!dansR(x,z,-4,9.9f,-2.2f,12)&&!dansR(x,z,-2.8f,11.2f,-.4f,12);}
static bool libre(float x,float z){
	if(scene==LIEU)return lLibre(x,z);	if(scene==CUISINE)return libreC(x,z);if(scene==CAVE)return libreV(x,z);if(AILE(scene))return fabsf(x)<.92f&&z>.8f&&z<11.95f;if(scene==BIBLIO)return true;if(scene==SALON)return fabsf(x)<3.45f&&z>.75f&&z<5.75f&&!dansR(x,z,-3.9f,2.3f,-1.35f,4.95f)&&!dansR(x,z,2.2f,4.1f,4,7);
	if(z<-.15f){if(z>-.65f&&!(porteA>1&&fabsf(x)<.7f))return false;if(fabsf(x)>6.6f||z<-13.4f)return false;
		if(z>-1.5f&&fabsf(x)>2.f)return false;return !(z>-2.55f&&fabsf(x)>1.4f&&fabsf(x)<2.45f);}
	if(z<.45f)return porteA>1&&fabsf(x)<.7f;
	return fabsf(x)<5.6f&&z<10.5f&&!dansR(x,z,-2.05f,5.6f,2.05f,11)&&!dansR(x,z,-6,3.7f,-4.95f,5.3f)&&!dansR(x,z,5.f,6.5f,6,8.7f);}
static bool libreCam(float x,float z){
	if(scene==LIEU)return lCam(x,z);	if(scene==CUISINE)return z<5.4f?z>.5f&&fabsf(x)<.84f:z<10.85f?x>-3.65f&&x<3.75f:z<11.4f?fabsf(x)<1.35f:fabsf(x)<4.25f&&z<17.3f;
	if(AILE(scene))return fabsf(x)<1.02f&&z>.5f&&z<12.2f;if(scene==BIBLIO)return fabsf(x)>.45f&&fabsf(x)<4.4f&&z>.6f&&z<6.4f;
	if(scene==SALON)return fabsf(x)<3.5f&&z>.6f&&z<6.1f;
	if(scene==CAVE)return z<3.7f?z>.35f&&fabsf(x)<.84f:fabsf(x)<3.4f&&z<11.8f&&!dansR(x,z,1.9f,9.6f,5,10.3f);
	return z<0?(z<-.75f&&z>-13.2f&&fabsf(x)<9&&!(z>-3.f&&fabsf(x)>1.55f&&fabsf(x)<2.4f)):(fabsf(x)<5.65f&&z>.35f&&z<10.5f&&!dansR(x,z,-1.9f,5.8f,1.9f,11)&&!dansR(x,z,-6,3.8f,-5.f,5.2f));}

static float plafond(float z){return scene==LIEU?L.h:scene==CUISINE?z<5.4f?2.5f:3.2f:scene==CAVE?z<3.6f?5:2.42f:scene==SALON?3:scene==BIBLIO?4:AILE(scene)?2.8f:9;}

// ------------------------------------------------------------------ son
static bool sonOK;static ndspWaveBuf wb[24];
enum{S_CLES,S_GRINCE,S_CLAQUE,S_TONNERRE,S_TIC,S_TAC,S_PIERRE,S_BOIS,S_FOCUS,S_BIP,S_CLOCHE,S_COMPTINE,S_PORCELAINE,S_PREND,S_ACCROCHE,S_CHAISE,S_MURMURE,S_GOUPILLE,S_OUVRE,S_CRAYON,S_VAISSELLE,S_VERRE,S_SOUFFLE,S_VOIX,S_DECLIC,S_AMPOULE,S_COUPURE,S_PAGES,S_MUE,S_RASSURE,S_PAS,S_PIANO,S_EAU,S_TIROIR,S_LINGE,S_COUTURE,S_BOITE,S_VENT,S_MONTE,S_MIAULE,S_RONRON,NS};
static const char*SN[NS]={"s_cles","s_grince","s_claque","s_tonnerre","s_tic","s_tac","s_pierre","s_bois","s_focus","s_bip","s_cloche","s_comptine","s_porcelaine","s_prend","s_accroche","s_chaise","s_murmure","s_goupille","s_ouvre","s_crayon","s_vaisselle","s_verre","s_souffle","s_voix","s_declic","s_ampoule","s_coupure","s_pages","s_mue","s_rassure","s_pas","s_piano","s_eau","s_tiroir","s_linge","s_couture","s_boite","s_vent","s_monte","s_miaule","s_ronron"};
static s16*sd[NS];static u32 sn[NS];static float volM[2],volC[2];static int canC=-1;
static void volume(int c,float g,float d){float m[12]={0};m[0]=g;m[1]=d;ndspChnSetMix(c,m);}
static void sonInit(void){if(R_FAILED(ndspInit()))return;sonOK=true;ndspSetOutputMode(NDSP_OUTPUT_STEREO);
	const char*mu[2]={"pluie.raw","maison.raw"};
	for(int i=0;i<2;i++){u32 t;void*b=lire(mu[i],&t,true);if(!b)continue;ndspChnReset(i);ndspChnSetInterp(i,NDSP_INTERP_LINEAR);ndspChnSetRate(i,22050);ndspChnSetFormat(i,NDSP_FORMAT_STEREO_PCM16);volume(i,0,0);
		wb[i].data_vaddr=b;wb[i].nsamples=t/4;wb[i].looping=true;DSP_FlushDataCache(b,t);ndspChnWaveBufAdd(i,&wb[i]);}
	for(int i=0;i<NS;i++){char n[24];snprintf(n,24,"%s.raw",SN[i]);sd[i]=lire(n,&sn[i],true);if(sd[i])DSP_FlushDataCache(sd[i],sn[i]);}}
static int sonP(int s,float g,float d){static int c;if(!sonOK||!sd[s])return -1;int k=2+c;c=(c+1)%10;if(k==canC&&s!=S_COMPTINE){k=2+c;c=(c+1)%10;}
	ndspChnWaveBufClear(k);ndspChnReset(k);ndspChnSetInterp(k,NDSP_INTERP_LINEAR);ndspChnSetRate(k,22050*(s==S_PIERRE||s==S_BOIS?hasard(.9f,1.1f):1));ndspChnSetFormat(k,NDSP_FORMAT_MONO_PCM16);volume(k,g,d);
	memset(&wb[k],0,sizeof wb[k]);wb[k].data_vaddr=sd[s];wb[k].nsamples=sn[s]/2;ndspChnWaveBufAdd(k,&wb[k]);return k;}
static void son(int s,float v){sonP(s,v,v);}
static void sonT(int s,float v,float t){int k=sonP(s,v,v);if(k>=0)ndspChnSetRate(k,22050*t);}      // t : hauteur

// ------------------------------------------------------------------ micro : on mesure le bruit de la pièce, il n'y a pas d'option pour le couper
static u8*micBuf;static bool micOK;static float micNiv,micSeuil;
static void micDebut(void){micBuf=memalign(0x1000,0x10000);if(!micBuf)return;memset(micBuf,0,0x10000);if(R_FAILED(micInit(micBuf,0x10000)))return;
	micOK=R_SUCCEEDED(MICU_StartSampling(MICU_ENCODING_PCM16_SIGNED,MICU_SAMPLE_RATE_8180,0,micGetSampleDataSize(),true));J("micro %d",micOK);}
static void micFin(void){if(micOK)MICU_StopSampling();if(micBuf){micExit();free(micBuf);micBuf=NULL;}micOK=false;}
static void micLit(void){if(!micOK)return;u32 t=micGetSampleDataSize(),p=micGetLastSampleOffset()&~1u;float s=0,m=0;for(int i=0;i<256;i++){s16 v=*(s16*)(micBuf+(p+t-512+i*2)%t);m+=v;s+=(float)v*v;}m/=256;micNiv=lerp(micNiv,sqrtf(fmaxf(0,s/256-m*m))/32768,.3f);}

// ------------------------------------------------------------------ rendu 3D
static DVLB_s*dvlb;static shaderProgram_s prog;static int uVp,uMdl,uLdir,uAmb,uDif,uLpos,uLcol,uTei,uPlus,uFog;
static C3D_RenderTarget*tG,*tD,*tB;static C3D_Mtx VP;static Som*dyn[2];static int dynN,dynB;static bool mir;   // mir : on dessine le reflet
#define DYNMAX 2400
#define MIRX 6.f
static u32 brume=0xFF24170E;      // sombre dans la cave                                       // ABGR
static void cullN(void){C3D_CullFace(mir?GPU_CULL_FRONT_CCW:GPU_CULL_BACK_CCW);}
static void etat3D(void){C3D_BindProgram(&prog);
	C3D_AttrInfo*a=C3D_GetAttrInfo();AttrInfo_Init(a);AttrInfo_AddLoader(a,0,GPU_FLOAT,3);AttrInfo_AddLoader(a,1,GPU_FLOAT,2);AttrInfo_AddLoader(a,2,GPU_FLOAT,3);AttrInfo_AddLoader(a,3,GPU_UNSIGNED_BYTE,4);
	C3D_BufInfo*b=C3D_GetBufInfo();BufInfo_Init(b);BufInfo_Add(b,vbo,sizeof(Som),4,0x3210);C3D_TexBind(0,&atlas);
	for(int i=0;i<6;i++)C3D_TexEnvInit(C3D_GetTexEnv(i));
	C3D_TexEnv*e=C3D_GetTexEnv(0);C3D_TexEnvSrc(e,C3D_RGB,GPU_TEXTURE0,GPU_PRIMARY_COLOR,0);C3D_TexEnvFunc(e,C3D_RGB,GPU_MODULATE);C3D_TexEnvSrc(e,C3D_Alpha,GPU_TEXTURE0,GPU_PRIMARY_COLOR,0);C3D_TexEnvFunc(e,C3D_Alpha,GPU_REPLACE);
	e=C3D_GetTexEnv(1);C3D_TexEnvSrc(e,C3D_RGB,GPU_CONSTANT,GPU_PREVIOUS,GPU_PRIMARY_COLOR);C3D_TexEnvOpRgb(e,GPU_TEVOP_RGB_SRC_COLOR,GPU_TEVOP_RGB_SRC_COLOR,GPU_TEVOP_RGB_SRC_ALPHA);C3D_TexEnvFunc(e,C3D_RGB,GPU_INTERPOLATE);
	C3D_TexEnvSrc(e,C3D_Alpha,GPU_PREVIOUS,0,0);C3D_TexEnvFunc(e,C3D_Alpha,GPU_REPLACE);C3D_TexEnvColor(e,brume);
	C3D_DepthTest(true,GPU_GREATER,GPU_WRITE_ALL);cullN();C3D_AlphaTest(true,GPU_GREATER,100);C3D_AlphaBlend(GPU_BLEND_ADD,GPU_BLEND_ADD,GPU_ONE,GPU_ZERO,GPU_ONE,GPU_ZERO);}
static void etatAlpha(bool add){C3D_TexEnv*e=C3D_GetTexEnv(0);C3D_TexEnvFunc(e,C3D_Alpha,GPU_MODULATE);C3D_TexEnvInit(C3D_GetTexEnv(1));C3D_FVUnifSet(GPU_VERTEX_SHADER,uFog,0,0,0,1);
	C3D_DepthTest(true,GPU_GREATER,GPU_WRITE_COLOR);C3D_AlphaTest(true,GPU_GREATER,3);C3D_CullFace(GPU_CULL_NONE);C3D_AlphaBlend(GPU_BLEND_ADD,GPU_BLEND_ADD,GPU_SRC_ALPHA,add?GPU_ONE:GPU_ONE_MINUS_SRC_ALPHA,GPU_ONE,GPU_ONE);}
static void teinte(float r,float g,float b,float ar,float ag,float ab){C3D_FVUnifSet(GPU_VERTEX_SHADER,uTei,r,g,b,1);C3D_FVUnifSet(GPU_VERTEX_SHADER,uPlus,ar,ag,ab,0);}
static void lum(float a,float b,float c,float d){C3D_FVUnifSet(GPU_VERTEX_SHADER,uAmb,a,b,c,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uDif,d,d,d*1.05f,0);}
static C3D_Mtx at(float x,float y,float z,float ry,float s){C3D_Mtx m;Mtx_Identity(&m);if(mir){Mtx_Translate(&m,2*MIRX,0,0,true);Mtx_Scale(&m,-1,1,1);}Mtx_Translate(&m,x,y,z,true);Mtx_RotateY(&m,ry,true);Mtx_Scale(&m,s,s,s);return m;}
static void dess(int m,const C3D_Mtx*x){C3D_FVUnifMtx4x4(GPU_VERTEX_SHADER,uMdl,x);C3D_DrawArrays(GPU_TRIANGLES,mods[m].d,mods[m].n);}
static C3D_Mtx fils(const C3D_Mtx*p,float x,float y,float z,float rx,float ry,float rz){C3D_Mtx m=*p;Mtx_Translate(&m,x,y,z,true);if(ry)Mtx_RotateY(&m,ry,true);if(rx)Mtx_RotateX(&m,rx,true);if(rz)Mtx_RotateZ(&m,rz,true);return m;}

// ------------------------------------------------------------------ personnages
enum{NIKO,BLUE,ELIOR,ANGEL,OMBRE,NA};
static const char*NOM[4]={"Niko","Blue","Elior","Angel"},*CLE[NA]={"niko","blue","elior","angel","ombre"};
static const float TAILLE[NA]={.944f,.923f,.964f,1,.95f};           // 1,84 m, 1,80 m, 1,88 m, 1,95 m
typedef struct{float bas,tx,ty,hx,hy,hz,ap[2],ar[2],ae[2],lp[2],lk[2];}Pose;   // [0] gauche, [1] droite
typedef struct{int torse,tete[4],bras,avant,avantG,cuisse,tibia,pan,cote;}Corps;
static Corps co[5];static int moi=NIKO,lui=BLUE;static int mMob;static bool femme,mueB,chat,chatB;static int mueQ,phoV=-1;static float avT,clT,soufT,eclL;static char soufS[16];static struct{bool la,pas;float x,z,a,p,pb,ph;}Cr;static struct{char nom[14];int n;}Su;static float mueT;      // moi, lui : le duo qu'on dirige ; femme : forme d'Angel ; mueT : changement en cours
static float taille(int i){return i==ANGEL&&femme?.84f:TAILLE[i];}
static int mVant,mCloi,mBib,mRay,mAile[2];static int mCuisine,mCave,mAss,mPile,mVerre,mCouv,mBout,mLampe,mChaise,mSalon,mRepas,mTarte,mRestes;static int mCles,mMontre,mTorchon,mBatt,mBal,mCiel,mDehors,mDedans;
typedef struct{bool la;float x,z,a,vx,vz,ph,parle,clin,hoche,voile,va,peur;int n,face,cible;float dx[4],dz[4];bool tourne,assis;int leve;float ta;Pose p;}Acteur;
static Acteur ac[NA];static bool frappe;static int porte;static float lampe;/* porte : 1 assiettes, 2 verres, 3 couverts, 4 bouteille */ static float temps;static float temps_(void);
static Corps corps(const char*p){char b[20];Corps c;
#define X(f,n) snprintf(b,20,"%s_" n,p);c.f=M(b)
	X(torse,"torse");X(tete[0],"tete");X(tete[1],"tetef");X(tete[2],"tetes");c.tete[3]=c.tete[2];X(bras,"bras");X(avant,"avant");X(cuisse,"cuisse");X(tibia,"tibia");X(pan,"pan");
#undef X
	c.avantG=c.avant;c.cote=-1;if(*p=='a')c.cote=M("a_cote");if(*p=='k'){c.avantG=M("k_avantg");c.tete[3]=M("k_tetej");}return c;}
static void mele(Pose*a,const Pose*b,float k){float*x=(float*)a;const float*y=(const float*)b;for(u32 i=0;i<sizeof(Pose)/4;i++)x[i]+=(y[i]-x[i])*k;}
static float hTete(int i){if(i==NIKO&&chat)return .52f;return sol(ac[i].x,ac[i].z)+1.76f*taille(i)*(i==ANGEL&&femme?1.03f:1)-(ac[i].assis?.40f:0);}
static void dessPerso(int q,const C3D_Mtx*base,const Pose*p,float voile,int face){
	const Corps*c=&co[q==ANGEL&&femme?4:q];float ep=q==NIKO?.245f:q==BLUE?.235f:q==ANGEL&&femme?.205f:.25f;C3D_Mtx h=fils(base,0,.92f+p->bas,0,0,0,0),t=fils(&h,0,0,0,p->tx,p->ty,0),m;
	dess(c->torse,&t);if(q==ELIOR)dess(mTorchon,&t);m=fils(&t,0,.58f,0,p->hx,p->hy,p->hz);dess(c->tete[face],&m);
	float lm=fmaxf(p->lp[0],p->lp[1]),ln=fminf(p->lp[0],p->lp[1]);
	if(c->cote>=0){m=fils(&h,0,0,-.085f,fmaxf(.06f,-ln*.75f)+voile,p->ty*.5f,0);dess(c->pan,&m);for(int i=0;i<2;i++){m=fils(&h,i?-.135f:.115f,-.01f,.06f,-fmaxf(0,p->lp[i])*.75f+voile*.6f,p->ty*.5f,i?-.10f:.10f);dess(c->cote,&m);}}
	else{bool as=ac[q].assis;m=fils(&h,0,0,0,as?-.35f:(-(lm+ln)*.5f)+voile*.5f,0,0);Mtx_Scale(&m,1,as?.5f:1,1+.55f*(as?.6f:fmaxf(lm,-ln)));dess(c->pan,&m);}
	if(q==NIKO){m=fils(&h,-.215f,-.05f,.10f,-lm*.3f+voile,0,.05f*sinf(ac[q].ph));dess(mCles,&m);}
	for(int i=0;i<2;i++){float s=i?-1:1;m=fils(&h,s*.095f,0,0,-p->lp[i],0,0);dess(c->cuisse,&m);m=fils(&m,0,-.44f,0,p->lk[i],0,0);dess(c->tibia,&m);
		m=fils(&t,s*ep,.49f,0,-p->ap[i],0,s*p->ar[i]);dess(c->bras,&m);m=fils(&m,0,-.28f,0,-p->ae[i],0,0);dess(i?c->avant:c->avantG,&m);if(q==ELIOR&&!i)dess(mMontre,&m);
		if(i&&ac[q].leve==1&&!mir){C3D_Mtx o=fils(&m,0,-.33f,.04f,0,0,0);o=at(o.r[0].w,o.r[1].w-.02f,o.r[2].w,0,1);dess(mVerre,&o);}
		if(q==NIKO&&!mir){C3D_Mtx o=fils(&m,0,-.33f,.03f,0,0,0);float X=o.r[0].w,Y=o.r[1].w,Z=o.r[2].w;if(i&&scene==CAVE&&lampe>0){o=at(X,Y-.31f,Z,ac[q].a,1);teinte(1.5f,1.5f,1.5f,.25f*lampe,.20f*lampe,.10f*lampe);dess(mLampe,&o);teinte(1,1,1,0,0,0);}
			if(!i&&porte==4){o=at(X,Y-.12f,Z,ac[q].a,1);dess(mBout,&o);}}}
	if(q==NIKO&&!mir&&porte&&porte<4){float a=ac[q].a,X=ac[q].x+sinf(a)*.40f,Z=ac[q].z+cosf(a)*.40f;m=at(X,.98f+p->bas,Z,a,1);if(porte==1)dess(mPile,&m);else for(int i=0;i<4;i++){float u=(i&1)*.11f-.055f,w=(i>>1)*.11f-.055f;if(porte==3){u=0;w=0;}m=at(X+cosf(a)*u+sinf(a)*w,.98f+p->bas+(porte==3?i*.012f:0),Z-sinf(a)*u+cosf(a)*w,a,1);dess(porte==2?mVerre:mCouv,&m);}}}
static int mTc,mTt,mTp,mTq,mVc,mVt;
static void dessChat(const C3D_Mtx*b,const Acteur*a){float v=clampf(hypotf(a->vx,a->vz)/3,0,1),s=sinf(a->ph*1.7f)*(v>.05f?.35f+.45f*v:0),r=sinf(a->va);C3D_Mtx t=fils(b,0,.012f*fabsf(s),0,0,0,0),m;dess(mTc,&t);m=fils(&t,0,.40f+.004f*r,.235f,a->p.hx*.6f+(a->peur>0?.18f:0),a->p.hy*.8f,.05f*r);dess(mTt,&m);
	static const float P[4][3]={{.066f,.17f,1},{-.066f,.17f,-1},{.070f,-.19f,-1},{-.070f,-.19f,1}};for(int i=0;i<4;i++){m=fils(b,P[i][0],.232f,P[i][1],-s*P[i][2],0,0);dess(mTp,&m);}m=fils(&t,0,.30f,-.235f,-.25f*v+(a->peur>0?.5f:0),.35f*sinf(a->va*.8f),0);dess(mTq,&m);}
static void dessCreux(void){if(!Cr.la)return;float s=sinf(Cr.ph),k=Cr.pas?1:0;C3D_Mtx m=at(Cr.x+.02f*s*k,.02f*fabsf(s)*k,Cr.z,Cr.a,1.06f),t;teinte(1,1,1,0,0,0);lum(1,1,1,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,0,0,0,0);dess(mVc,&m);t=fils(&m,0,1.60f,.01f,.10f,0,Cr.p);dess(mVt,&t);}
static void vers(int i,float x,float z){Acteur*a=&ac[i];if(a->n<4){a->dx[a->n]=x;a->dz[a->n]=z;a->n++;}}
static void majActeur(int i,float dt){
	static const float MY[NA]={.06f,.05f,.05f,.05f,0};Acteur*a=&ac[i];if(!a->la)return;Pose c={0};
	if(a->n){float dx=a->dx[0]-a->x,dz=a->dz[0]-a->z,d=hypotf(dx,dz),v=i==ANGEL?1.25f:i==NIKO&&scene==CAVE?1.1f:1.75f;if(d<.06f){a->n--;for(int k=0;k<a->n;k++){a->dx[k]=a->dx[k+1];a->dz[k]=a->dz[k+1];}a->vx=a->vz=0;}
		else{a->vx=dx/d*v;a->vz=dz/d*v;float m=fminf(1,d/(v*dt));a->x+=a->vx*dt*m;a->z+=a->vz*dt*m;}a->tourne=false;}
	float v=hypotf(a->vx,a->vz),but=a->a;if(v>.1f)but=atan2f(a->vx,a->vz);else if(a->tourne)but=a->ta;else if(a->cible>=0)but=atan2f(ac[a->cible].x-a->x,ac[a->cible].z-a->z);
	float e=angd(a->a,but);if(v>.1f||a->tourne||fabsf(e)>.25f)a->a+=e*fminf(1,dt*(v>.1f?9:5));
	if(v>.15f){float ph=a->ph;a->ph+=dt*(3.1f+v*1.9f);if((int)(ph/PI)!=(int)(a->ph/PI)&&i!=OMBRE&&!(i==NIKO&&chat)){float d=hypotf(a->x-ac[moi].x,a->z-ac[moi].z);sonP(a->z<-.2f||(scene==CAVE&&a->z>3.5f)?S_PIERRE:S_BOIS,(i!=moi?.35f:.55f)/(1+d*.25f),(i!=moi?.35f:.55f)/(1+d*.25f));}
		float k=clampf(v/3.6f,0,1),s=sinf(a->ph),q=cosf(a->ph);c.bas=-.02f-.04f*k*fabsf(q);c.tx=.03f+.12f*k;c.ty=.07f*s;c.hx=-.05f*k;c.lp[0]=s*(.38f+.4f*k);c.lp[1]=-c.lp[0];c.lk[0]=.12f+(.35f+.8f*k)*fmaxf(0,q);c.lk[1]=.12f+(.35f+.8f*k)*fmaxf(0,-q);
		c.ap[0]=-s*(.28f+.35f*k);c.ap[1]=-c.ap[0];c.ae[0]=c.ae[1]=.28f+.5f*k;c.ar[0]=c.ar[1]=.13f;}
	else{float s=sinf(a->va+=dt*1.5f);c.bas=-.012f+.006f*s;c.lp[0]=.04f;c.lp[1]=-.03f;c.lk[0]=c.lk[1]=.04f;c.ar[0]=c.ar[1]=i==NIKO?.17f:.13f;c.ae[0]=c.ae[1]=.22f+.03f*s;c.tx=.012f*s;
		if(i==NIKO){c.ap[0]=c.ap[1]=.50f;c.ae[0]=c.ae[1]=1.42f+.03f*s;c.ar[0]=c.ar[1]=-.30f;c.hz=.05f*sinf(a->va*.45f);}   // il se tient les mains
		if(i==BLUE){c.ap[0]=c.ap[1]=.25f;c.ae[0]=c.ae[1]=.75f;c.ar[0]=c.ar[1]=-.12f;}                       // les mains dans ses manches
		if(i==ANGEL){if(femme){c.ap[0]=c.ap[1]=.26f;c.ae[0]=c.ae[1]=1.0f;c.ar[0]=c.ar[1]=-.24f;c.hz=.03f*sinf(a->va*.5f);}else{c.ap[0]=c.ap[1]=-.38f;c.ae[0]=c.ae[1]=.55f;c.ar[0]=c.ar[1]=.10f;}}}
	if(i==NIKO&&porte&&porte<4){c.ap[0]=c.ap[1]=.62f;c.ae[0]=c.ae[1]=1.0f;c.ar[0]=c.ar[1]=-.12f;}
	if(i==NIKO&&scene==CAVE){c.ap[1]=.85f;c.ae[1]=.70f;c.ar[1]=.05f;if(porte==4){c.ap[0]=.35f;c.ae[0]=.95f;c.ar[0]=.0f;}else{c.ap[0]*=.5f;c.ae[0]=.5f;c.ar[0]=.1f;}}
	if(a->assis){c.bas=-.40f+.004f*sinf(a->va);c.lp[0]=c.lp[1]=1.42f;c.lk[0]=c.lk[1]=1.38f;c.tx=.05f;if(i!=NIKO){c.ap[0]=c.ap[1]=.52f;c.ae[0]=c.ae[1]=.98f;c.ar[0]=c.ar[1]=-.05f;}}
	if(a->leve){c.ap[1]=a->leve==1?1.30f:1.15f;c.ae[1]=a->leve==1?.75f:.15f;c.ar[1]=-.08f;}
	if(i==NIKO&&frappe){c.ap[1]=1.72f;c.ae[1]=1.05f;c.ar[1]=-.10f;}
	if(a->cible>=0&&ac[a->cible].la&&v<.2f)c.hy=clampf(angd(a->a,atan2f(ac[a->cible].x-a->x,ac[a->cible].z-a->z)),-.9f,.9f);
	if(a->parle>0){a->parle-=dt;c.hx+=.05f*sinf(temps_()*7);c.hz=.03f*sinf(temps_()*3.1f);if(i==NIKO&&!frappe&&a->peur<=0)c.ae[1]+=.35f+.2f*sinf(temps_()*4);}
	if(a->peur>0){a->peur-=dt;float k=clampf(a->peur*2,0,1);c.bas-=.055f*k;c.tx+=.16f*k;c.hx-=.10f*k;c.hy+=.03f*sinf(temps_()*47)*k;c.ap[0]=lerp(c.ap[0],.95f,k);c.ap[1]=lerp(c.ap[1],.95f,k);c.ae[0]=lerp(c.ae[0],1.75f,k);c.ae[1]=lerp(c.ae[1],1.75f,k);c.ar[0]=c.ar[1]=lerp(c.ar[0],-.28f,k);}
	if(a->hoche>0){a->hoche-=dt;c.hx+=.24f*fabsf(sinf(a->hoche*4.2f));}
	mele(&a->p,&c,fminf(1,dt*9));a->clin-=dt;if(a->clin<-.13f)a->clin=hasard(1.8f,4.6f);a->voile=MY[i]*sinf(temps_()*1.7f+i)*(a->z<-.2f?1:.25f);}

// ------------------------------------------------------------------ état du jeu
enum{MENU,MICRO,NOIR,JEU,CHOIX,FERME,VIDE,FIN,PAUSE,PASSE,CARNET,CROCHET,REMONTE,PHOTO,SILENCE,TITRE,CARTE,CADRAN,PIANO,SOUFFLE,ENREG};static int etat=MENU;static float tEtat;
enum{DEBUT,TABLE,BUFFET,TICTAC,SERRURE,OUVRE,SALLE,DINER,FINI,COUCHER,CHAMBRE,AILES,BIBLI,FINI2,VOIX3,FINI3};
#define C3 (etape==VOIX3)
enum{C_EA,C_WB,C_VOIX,C_OUEST,C_ARRE,C_ARRO,C_RECUL,C_BLOQE,C_BLOQO,C_VUO};static int pSel,chA[3];static bool boucle,recul;static float rayT,rayB;   // chapitre 2, dans drap à partir du bit 16
#define F2(b) (drap>>(16+(b))&1)
#define P2(b) (drap|=1<<(16+(b)))
#define O2(b) (drap&=~(1<<(16+(b))))
static int etape,taches,notes,drap,dest,nAss;static bool blueSuit=true,crOuvert;static bool noir,tarte,restes;static float gres,glis[7],glisT;static float ecoute,ecouteB,onde[4],bruitT,gThr,chaiseA,noteT;static int ondeN,noteN;   // drap : 1 cave écoutée
static int vus,choixFait=-1,nCarnet;static float tJeu,toast,porteB,eclair,tEcl=6,tonn,tHum=9,noirF,tuto;static int inter,sel;
static struct{float x,y,z,lx,ly,lz;}cam;static float camA,camP=.16f,camD=3.6f;static char plan[16]="auto";static int parleur=NIKO;
typedef struct{char m[4];int ver,scene,vus,choix,carnet,fini;float t,seuil;int etape,taches,notes,drap;}Sauv;static Sauv sv;static bool svOK;
#define SAUV "sdmc:/3ds/AngelStolenVoices/partie.sav"
static char*svT;static void ecritL(FILE*f);static void litSauv(void){svOK=false;FILE*f=fopen(SAUV,"rb");if(!f)return;memset(&sv,0,sizeof sv);int n=fread(&sv,1,sizeof sv,f);free(svT);svT=calloc(1,16384);if(svT)fread(svT,1,16383,f);fclose(f);svOK=!memcmp(sv.m,"PRS1",4)&&sv.ver==n&&(n==36||n==(int)sizeof sv);
	if(svOK&&n==36){sv.notes=3|(sv.choix>=0?4<<sv.choix:0);if(sv.fini){sv.fini=0;sv.scene=CUISINE;sv.etape=TABLE;}else sv.notes=1;}
	if(svOK&&sv.fini&&sv.etape==OUVRE){sv.fini=0;sv.etape=SALLE;sv.scene=SALON;}
	if(svOK&&sv.fini&&sv.etape==FINI){sv.fini=0;sv.etape=COUCHER;sv.scene=ENTREE;}
	if(svOK&&sv.fini&&sv.etape==FINI2)sv.fini=0;
	if(svOK&&sv.fini&&sv.etape==FINI3&&svT&&!strstr(svT,"M d_fin")){sv.fini=0;sv.etape=VOIX3;}}      // chapitre 3 de la 0.8 : la suite      // chapitre 1 fini : la suite      // fin de la démo 0.4 : la suite      // partie de la démo 0.3 : elle continue
static void sauve(bool fini){memset(&sv,0,sizeof sv);memcpy(sv.m,"PRS1",4);sv.ver=sizeof sv;sv.scene=scene;sv.vus=vus;sv.choix=choixFait;sv.carnet=nCarnet;sv.fini=fini;sv.t=tJeu;sv.seuil=micSeuil;sv.etape=etape;sv.taches=taches;sv.notes=notes;sv.drap=drap;mkdir("sdmc:/3ds",0777);mkdir("sdmc:/3ds/AngelStolenVoices",0777);
	FILE*f=fopen(SAUV,"wb");bool ok=f&&fwrite(&sv,sizeof sv,1,f)==1;if(ok)ecritL(f);if(f)ok=!fclose(f)&&ok;svOK=ok;toast=ok?2.6f:-2.6f;J("sauvegarde %d vus %d",ok,vus);}
static void va(int e){etat=e;tEtat=0;}
static void met(int i,float x,float z,float a){Acteur*q=&ac[i];memset(q,0,sizeof*q);q->la=true;q->x=x;q->z=z;q->a=a;q->cible=-1;q->clin=2+i;}

// ------------------------------------------------------------------ dialogues et mise en scène (romfs/textes.txt)
static float vue[6];static char*textes;static struct{const char*p;char t[256];int qui,n;float a,pause;bool on,att,plein;void(*fin)(void);}D;
static int acteur(const char*n){for(int i=0;i<NA;i++)if(!strcasecmp(n,CLE[i]))return i;return -1;}
static void ordre(const char*l,int n){char b[80],c[16]="",a[24]="",e[24]="";float x=0,z=0;if(n>79)n=79;memcpy(b,l,n);b[n]=0;sscanf(b,"%15s %23s %23s",c,a,e);int i=acteur(a),nb=sscanf(b,"%*s %*s %f %f",&x,&z);if(!strcmp(c,"peur"))z=0;
	if(!strcmp(c,"cam"))snprintf(plan,16,"%.15s",a);
	else if(!strcmp(c,"attends"))D.att=true;
	else if(!strcmp(c,"frappe"))frappe=a[0]=='1';
	else if(!strcmp(c,"porte")){bool o=a[0]=='1';son(S_GRINCE,o?.75f:.45f);porteB=o?1.75f:0;}
	else if(!strcmp(c,"son")){char k[24];snprintf(k,24,"s_%s",a);for(int j=0;j<NS;j++)if(!strcmp(k,SN[j]))son(j,j==S_BOIS?.5f:.8f);if(ecouteB>0){onde[ondeN]=1;ondeN=(ondeN+1)%4;}}
	else if(!strcmp(c,"vue")){snprintf(plan,16,"vue");sscanf(b,"%*s %f %f %f %f %f %f",&vue[0],&vue[1],&vue[2],&vue[3],&vue[4],&vue[5]);}
	else if(!strcmp(c,"glisse")){memcpy(glis,vue,sizeof vue);sscanf(b,"%*s %f %f %f %f %f %f %f",&vue[0],&vue[1],&vue[2],&vue[3],&vue[4],&vue[5],&glis[6]);glisT=glis[6];}
	else if(!strcmp(c,"noir"))noir=a[0]=='1';
	else if(!strcmp(c,"forme")){mueB=a[0]=='f';mueT=1.1f;son(S_MUE,.7f);}
	else if(!strcmp(c,"rayon"))rayB=1;
	else if(!strcmp(c,"tarte"))tarte=a[0]=='1';
	else if(!strcmp(c,"restes"))restes=a[0]=='1';
	else if(!strcmp(c,"assiettes"))nAss=atoi(a);
	else if(!strcmp(c,"gresille"))gres=atof(a);
	else if(!strcmp(c,"ecoute"))ecouteB=a[0]=='1';
	else if(!strcmp(c,"donne"))porte=atoi(a);
	else if(!strcmp(c,"note")){int k=atoi(a);if(!(notes>>k&1)){notes|=1<<k;noteN=k;if(crOuvert){noteT=5;son(S_CRAYON,.5f);}}}
	else if(i<0)J("ordre inconnu %s",b);
	else if(!strcmp(c,"assis")){float s=1;sscanf(b,"%*s %*s %*f %*f %f",&s);met(i,x,z,s*PI/2);ac[i].assis=true;ac[i].tourne=true;ac[i].ta=s*PI/2;}
	else if(!strcmp(c,"leve"))ac[i].leve=atoi(e);
	else if(!strcmp(c,"va"))vers(i,x,z);
	else if(!strcmp(c,"la"))met(i,x,z,atan2f(-x,-z+4));
	else if(!strcmp(c,"place")&&nb==2){ac[i].x=x;ac[i].z=z;ac[i].n=0;ac[i].vx=ac[i].vz=0;}
	else if(!strcmp(c,"tourne")){ac[i].cible=-1;if(ac[i].assis)return;ac[i].tourne=true;ac[i].ta=atan2f(x-ac[i].x,z-ac[i].z);}
	else if(!strcmp(c,"regarde")){ac[i].cible=acteur(e);if(!ac[i].assis)ac[i].tourne=false;}
	else if(!strcmp(c,"face"))ac[i].face=atoi(e);
	else if(!strcmp(c,"peur"))ac[i].peur=z>0?z:x;
	else if(!strcmp(c,"hoche"))ac[i].hoche=1.5f;}
static int ordreL(const char*t,int n);static bool menuD(const char*l);static bool vObj;
static bool dlgLigne(void){D.plein=false;
	while(D.p&&*D.p){const char*e=strchr(D.p,'\n');int n=e?e-D.p:(int)strlen(D.p);const char*l=D.p;D.p=e?e+1:l+n;if(n>0&&l[n-1]=='\r')n--;if(!n||*l=='#')continue;if(*l=='[')break;if(*l=='>')return menuD(l);
		const char*b=memchr(l,'|',n);if(!b)continue;int q=b-l;const char*t=b+1;int m=l+n-t;
		if(*l=='@'){if(m>4&&!strncmp(t,"cam ",4))vObj=false;int o=ordreL(t,m);if(o==1)continue;if(o==2)return true;if(o==3)break;ordre(t,m);if(D.att)return true;continue;}
		if(*l=='~'){D.pause=atof(t);return true;}
		char w[16]={0};memcpy(w,l,q>15?15:q);D.qui=*l=='*'?-1:!strcmp(w,"Une voix")?-2:!strcmp(w,"Voix de Niko")?-3:!strcmp(w,"Voix de Blue")?-4:acteur(w);if(m>255)m=255;memcpy(D.t,t,m);D.t[m]=0;D.n=m;D.a=0;D.plein=true;
		if(D.qui>=0){parleur=D.qui;ac[D.qui].parle=m/30.f;if(scene)nCarnet++;}J("ligne %d %s",D.qui,D.t);return true;}
	return false;}
static void dlg(const char*s,void(*fin)(void)){char k[32];snprintf(k,32,"\n[%s]",s);const char*p=textes?strstr(textes,k):NULL;D.fin=fin;D.p=p?p+strlen(k):NULL;D.pause=0;D.att=false;for(int i=0;i<4;i++)ac[i].vx=ac[i].vz=0;D.on=dlgLigne();J("dialogue %s %d",s,D.on);if(!D.on&&fin&&D.fin==fin){D.fin=NULL;fin();}}
static void dlgFin(void){D.on=false;D.plein=false;ecouteB=0;phoV=-1;snprintf(plan,16,"auto");void(*f)(void)=D.fin;D.fin=NULL;if(f)f();}
static void dlgSuite(void){if(!D.plein)return;if(D.a<D.n){D.a=D.n;return;}son(S_BIP,.6f);if(!dlgLigne())dlgFin();}
static void dlgMaj(float dt){
	if(D.att){bool m=false;for(int i=0;i<NA;i++)if(ac[i].la&&ac[i].n)m=true;if(m)return;D.att=false;if(!dlgLigne())dlgFin();return;}
	if(D.pause>0){D.pause-=dt;if(D.pause<=0&&!dlgLigne())dlgFin();return;}
	if(D.plein)D.a+=dt*36;}

// ------------------------------------------------------------------ déroulement
static void derriere(void){camA=ac[moi].a;camP=.16f;camD=1;}
static void finElior(void){ac[ELIOR].la=false;ac[ELIOR].n=0;ac[NIKO].tourne=ac[BLUE].tourne=false;ac[NIKO].cible=-1;ac[BLUE].cible=NIKO;ac[NIKO].a=0;derriere();tuto=7;}
static void entre(void){scene=1;blueSuit=true;met(NIKO,.25f,.3f,0);met(BLUE,.75f,-.55f,0);dlg("elior",finElior);}
static void finP1(void){ac[BLUE].cible=NIKO;ac[NIKO].cible=-1;derriere();tuto=8;}
static void demarre(void){va(JEU);dlg("perron1",finP1);}
static void videL(void);
static void perron(void){scene=0;videL();moi=NIKO;lui=BLUE;femme=false;mueT=0;noir=tarte=restes=false;gres=glisT=0;etape=taches=notes=drap=porte=nAss=0;crOuvert=false;blueSuit=true;ecoute=ecouteB=0;chaiseA=0;vus=0;choixFait=-1;nCarnet=0;tJeu=0;porteA=porteB=0;memset(ac,0,sizeof ac);met(NIKO,.15f,-1.0f,0);met(BLUE,-.95f,-1.25f,.9f);ac[BLUE].cible=NIKO;frappe=true;snprintf(plan,16,"facade");}
static void entree(void){scene=1;blueSuit=true;porteA=porteB=0;frappe=false;memset(ac,0,sizeof ac);met(NIKO,-4.2f,4.5f,-PI/2);met(BLUE,-2.6f,3.6f,0);ac[BLUE].cible=NIKO;snprintf(plan,16,"auto");derriere();}
static void finChoix(void){va(FERME);}
static const char*CH[3]={"Oui. Promis, j'ai sonné.","Oui. Et vos serrures sont magnifiques.","(Se taire.)"},*CHC[2]={"Écouter la porte.","Utiliser la clé."},*SUJ[5]={"La rencontre de Blue et Niko","Le métier de Niko","La maison","Blue enfant","Les totems"},*chS[5],*chP[3],**chT=CH;static int chN=3,chI[5],nSuj;
static void apresAngel(void){chT=CH;chN=3;va(CHOIX);sel=0;}
static void passe(int s){dest=s;va(PASSE);son(S_GRINCE,.35f);J("passe vers %d",s);}
// --- scènes 3 et 4
static void finPorteCave(void){drap|=1;derriere();}
static void finSujet(void);
static void porteFait(int a);static void choisitG(void);static char*chGp[5];
static void choisit(void){if(chT==(const char**)chGp){choisitG();return;}if(chT==chP){son(S_BIP,.8f);va(JEU);porteFait(chA[sel]);return;}if(chT==chS){char k[8];int j=chI[sel];snprintf(k,8,"sujet%d",j);J("sujet %d",j);son(S_BIP,.8f);drap|=256<<j;nSuj++;va(JEU);dlg(k,finSujet);return;}if(chT==CHC){J("choix cave %d",sel);son(S_BIP,.8f);va(JEU);if(sel==0)dlg("porte_cave",finPorteCave);else{son(S_OUVRE,.7f);passe(CAVE);}return;}static const char*C[3]={"choix0","choix1","choix2"};choixFait=sel;va(JEU);son(S_BIP,.8f);J("choix %d",sel);dlg(C[sel],finChoix);}
static void vu(int b){vus|=1<<b;tuto=0;}
static void finHorl(void){vu(0);ac[NIKO].tourne=false;son(S_CLOCHE,.55f);sauve(false);derriere();}
static void finMir(void){vu(1);ac[NIKO].tourne=false;derriere();}
static void finPort(void){vu(2);ac[NIKO].tourne=false;derriere();}
enum{P_FRAPPE,P_GRILLE,P_HORL,P_MIR,P_PORTM,P_VCUIS,P_VENTR,P_ELIOR,P_BLUE,P_ANGEL,P_ASS,P_VER,P_COUV,P_TABLE,P_BUFFET,P_CAVE,P_VIN,P_CHAISE,P_MARQ,P_MONTE,P_PHOTO,P_E0,P_E1,P_E2,P_E3,P_O0,P_O1,P_O2,P_O3,P_HE,P_HO,P_SERV,P_DEL,P_DAN,NP};
static const struct{float x,z,r;int sc;const char*n;}PI_[NP]={{0,-1.0f,1.05f,0,"Frapper"},{0,-13.4f,1.6f,0,"Ouvrir la grille"},{-5,4.5f,1.35f,1,"Regarder l'horloge"},{5.6f,4.5f,1.5f,1,"Regarder le miroir"},{4.7f,.4f,1.35f,1,"Regarder"},
	{-3,10.6f,1.2f,1,"Aller à la cuisine"},{0,.6f,.75f,2,"Aller à l'entrée"},{-3.25f,8,1.35f,2,"Parler à Elior"},{3.2f,7.3f,1.35f,2,"Parler à Blue"},{-.45f,3.5f,1.3f,2,"Parler à Angel"},{0,8.45f,1.75f,2,"Prendre les assiettes"},{3.5f,7.3f,1.4f,2,"Prendre les verres"},{3.5f,9.9f,1.3f,2,"Prendre les couverts"},
	{0,14.2f,2.6f,2,"Poser sur la table"},{0,17.1f,1.25f,2,"Toucher la serrure"},{.8f,2.6f,.95f,2,"La porte de la cave"},{-3.3f,7.4f,1.4f,3,"Prendre une bouteille"},{0,8.5f,1.55f,3,"Regarder la chaise"},{2.5f,11.6f,1.1f,3,"Regarder le mur"},{0,2.6f,1.2f,3,"Remonter"},{.35f,5.4f,1.35f,4,"Rejoindre Blue"},
	{.95f,3.5f,.95f,5,"Toucher la porte"},{-.95f,5.5f,.95f,5,"Toucher la porte"},{.95f,7.5f,.95f,5,"Toucher la porte"},{-.95f,9.5f,.95f,5,"Toucher la porte"},{.95f,3.5f,.95f,6,"Toucher la porte"},{-.95f,5.5f,.95f,6,"Toucher la porte"},{.95f,7.5f,.95f,6,"Toucher la porte"},{-.95f,9.5f,.95f,6,"Toucher la porte"},{0,12.1f,1.15f,5,"Horloge : passer à l'ouest"},{0,12.1f,1.15f,6,"Horloge : passer à l'est"},
	{3,10.6f,1.2f,1,"Explorer le couloir de service"},{-3.25f,8,1.35f,2,"Discuter avec Elior"},{2.7f,12.5f,1.35f,2,"Discuter avec Angel"}};
static bool dispo(int k){switch(k){case P_VCUIS:return etape>=TABLE;case P_ELIOR:return etape==TABLE&&!(taches&1);case P_BLUE:return etape==TABLE&&!(taches&2);case P_ANGEL:return etape==TABLE&&!(taches&4);
	case P_ASS:return etape==TABLE&&!porte&&!(taches&8);case P_VER:return etape==TABLE&&!porte&&(taches&2)&&!(taches&16);case P_COUV:return etape==TABLE&&!porte&&!(taches&32);case P_TABLE:return porte&&porte<4;
	case P_BUFFET:return etape==BUFFET;case P_CAVE:return etape>=OUVRE;case P_VIN:return porte!=4;case P_CHAISE:return !(drap&2);case P_HE:case P_HO:return etape==AILES;case P_SERV:case P_DEL:case P_DAN:return etape>=BUFFET&&etape<=OUVRE;default:return true;}}
static const char*nomL(int k);
static bool hSauve(bool o){return o?F2(C_ARRE)&&!F2(C_EA):F2(C_ARRO)&&!F2(C_WB);}      // l'autre duo est arrivé et n'a plus de porte à refermer : l'horloge ne fait que sauvegarder
static const char*nomP(int k){return k>=1000?nomL(k):(k==P_HE&&hSauve(false))||(k==P_HO&&hSauve(true))?"Sauvegarder":k==P_HORL&&etape==TICTAC?"Toucher la serrure":k==P_HORL&&etape==SERRURE?"Crocheter la serrure":k==P_HORL&&(vus&1)?"Sauvegarder":PI_[k].n;}
static int carP;static int carPages(void);
static void ouvreCarnet(void){crOuvert=true;carP=carPages()-1;va(CARNET);son(S_CRAYON,.6f);}
static void vinTable(void){etape=BUFFET;nAss=5;blueSuit=true;derriere();J("etape buffet");}
static void verifie(void){if(etape==TABLE&&(taches&63)==63){noirF=1.2f;dlg("vin",vinTable);}}
static void finParle(void){Acteur*n=&ac[NIKO];n->cible=-1;n->tourne=false;derriere();if(!crOuvert)ouvreCarnet();else verifie();}
static void finCuisine(void){ac[NIKO].tourne=false;ac[NIKO].cible=-1;derriere();tuto=4;}
static void finBuffet(void){etape=TICTAC;ac[NIKO].tourne=false;derriere();}
// le crochetage : quatre goupilles, chacune sonne quand elle est bien placée
static void sauteD(const char*s);
static struct{float h[4],but[4],cran;bool bon[4],mis[4];int cur;bool tient;float fin;char sec[16];}G;
static const float NOTE[4]={.75f,.89f,1.f,1.335f};
static void crochete(void){static float vueS[6];memcpy(vueS,vue,sizeof vue);memset(&G,0,sizeof G);for(int i=0;i<4;i++)G.but[i]=hasard(.38f,.88f);snprintf(plan,16,"vue");static const float V[6]={-4.35f,1.38f,5.25f,-5.75f,1.05f,4.35f};memcpy(vue,V,sizeof V);
	if(scene==LIEU){Acteur*n=&ac[moi];const float*q=vue;(void)q;n->vx=n->vz=0;memcpy(vue,vueS,sizeof vue);va(CROCHET);return;}
	Acteur*n=&ac[NIKO];n->x=-4.62f;n->z=4.5f;n->vx=n->vz=0;n->tourne=true;n->ta=-PI/2;ac[BLUE].vx=ac[BLUE].vz=0;va(CROCHET);}
static void finCle(void){etape=OUVRE;ac[NIKO].tourne=false;sauve(false);derriere();}
static void gBouge(int i,float h){if(G.mis[i])return;h=clampf(h,0,1);float a=G.h[i];G.h[i]=h;G.cran+=fabsf(h-a);if(G.cran>.07f){G.cran=0;sonT(S_TIC,.35f,.7f+h*.7f);}bool b=fabsf(h-G.but[i])<.05f;if(b&&!G.bon[i])sonT(S_GOUPILLE,.8f,NOTE[i]);G.bon[i]=b;}
static void gLache(int i){if(G.mis[i])return;if(G.bon[i]){G.mis[i]=true;G.h[i]=G.but[i];sonT(S_OUVRE,.4f,1.5f);J("goupille %d",i);bool t=true;for(int k=0;k<4;k++)t&=G.mis[k];if(t){G.fin=1.2f;son(S_OUVRE,.9f);}else while(G.mis[G.cur])G.cur=(G.cur+1)&3;}else{if(G.h[i]>.05f)sonT(S_TAC,.4f,.8f);G.h[i]=0;G.bon[i]=false;}}
static void gMaj(float dt,u32 kd,touchPosition tp){u32 h=hidKeysHeld();
	if(G.fin>0){G.fin-=dt;if(G.fin<=0){va(JEU);if(G.sec[0])sauteD(G.sec);else dlg("cle",finCle);}return;}
	if(h&KEY_TOUCH){if(kd&KEY_TOUCH){int i=(tp.px-32)/64;if(tp.px>=32&&i<4&&tp.py>30&&tp.py<200&&!G.mis[i]){G.cur=i;G.tient=true;}}if(G.tient)gBouge(G.cur,(178-tp.py)/110.f);return;}
	if(G.tient){G.tient=false;gLache(G.cur);return;}
	if(kd&(KEY_LEFT|KEY_RIGHT)){if(!G.mis[G.cur]){G.h[G.cur]=0;G.bon[G.cur]=false;}do G.cur=(G.cur+(kd&KEY_RIGHT?1:3))&3;while(G.mis[G.cur]);}
	if(h&(KEY_UP|KEY_DOWN))gBouge(G.cur,G.h[G.cur]+(h&KEY_UP?.42f:-.42f)*dt);if(kd&KEY_A)gLache(G.cur);if(kd&KEY_B&&G.sec[0]){va(JEU);dlgFin();}else if(kd&KEY_B){va(JEU);snprintf(plan,16,"auto");ac[NIKO].tourne=false;derriere();}}
static void finCoffre(void){etape=SERRURE;crochete();}
static void finChaise(void){drap|=2;ac[NIKO].tourne=false;derriere();}
static void finMarques(void){drap|=4;ac[NIKO].tourne=false;derriere();}
static void finCave(void){derriere();tuto=0;micDebut();}
// --- la photo : caméra intérieure de la console. L'image reste sur la carte SD.
#define PHW 256
#define PHH 192
#define PHF "sdmc:/3ds/AngelStolenVoices/photo.bin"
static C3D_Tex photoT;static u16*camBuf,*phBuf;static bool camOK,photoOK;static Handle camEv,camErr;static u32 camTr;static int phEtape,phN;
static void photoTex(const u16*b){u16*d=photoT.data;for(int y=0;y<PHH;y++)for(int x=0;x<PHW;x++){int m=(x&1)|(y&1)<<1|(x&2)<<1|(y&2)<<2|(x&4)<<2|(y&4)<<3;d[(((y>>3)*32+(x>>3))<<6)+m]=b[y*PHW+x];}C3D_TexFlush(&photoT);}
static void photoVide(void){for(int y=0;y<PHH;y++)for(int x=0;x<PHW;x++){float a=(x-128)/38.f,b=(y-82)/46.f,c=(x-128)/84.f,d=(y-196)/62.f;bool o=a*a+b*b<1||c*c+d*d<1;int v=o?1:6+(191-y)/40;phBuf[y*PHW+x]=v<<11|(v*2)<<5|(o?2:v+2);}}      // pas de caméra : une silhouette
static void photoLit(void){FILE*f=fopen(PHF,"rb");photoOK=f&&phBuf&&fread(phBuf,2,PHW*PHH,f)==PHW*PHH;if(f)fclose(f);if(photoOK)photoTex(phBuf);}
static void camDebut(void){camOK=false;if(!camBuf)camBuf=memalign(0x1000,PHW*PHH*2);if(!camBuf||R_FAILED(camInit()))return;Result q=0;
	q|=CAMU_SetSize(SELECT_IN1,SIZE_DS_LCD,CONTEXT_A);q|=CAMU_SetOutputFormat(SELECT_IN1,OUTPUT_RGB_565,CONTEXT_A);CAMU_SetFrameRate(SELECT_IN1,FRAME_RATE_15);CAMU_SetNoiseFilter(SELECT_IN1,true);CAMU_SetAutoExposure(SELECT_IN1,true);CAMU_SetAutoWhiteBalance(SELECT_IN1,true);
	CAMU_SetTrimming(PORT_CAM1,false);q|=CAMU_GetMaxBytes(&camTr,PHW,PHH);q|=CAMU_SetTransferBytes(PORT_CAM1,camTr,PHW,PHH);q|=CAMU_Activate(SELECT_IN1);q|=CAMU_GetBufferErrorInterruptEvent(&camErr,PORT_CAM1);q|=CAMU_ClearBuffer(PORT_CAM1);
	q|=CAMU_SetReceiving(&camEv,camBuf,PORT_CAM1,PHW*PHH*2,(s16)camTr);q|=CAMU_StartCapture(PORT_CAM1);J("camera %lx",(unsigned long)q);
	if(R_FAILED(q)){CAMU_StopCapture(PORT_CAM1);CAMU_Activate(SELECT_NONE);camExit();return;}camOK=true;}
static bool camImage(void){if(!camOK)return false;
	if(svcWaitSynchronization(camErr,0)==0){if(camEv){svcCloseHandle(camEv);camEv=0;}CAMU_ClearBuffer(PORT_CAM1);CAMU_SetReceiving(&camEv,camBuf,PORT_CAM1,PHW*PHH*2,(s16)camTr);CAMU_StartCapture(PORT_CAM1);return false;}
	if(!camEv||svcWaitSynchronization(camEv,0)!=0)return false;svcCloseHandle(camEv);camEv=0;GSPGPU_InvalidateDataCache(camBuf,PHW*PHH*2);memcpy(phBuf,camBuf,PHW*PHH*2);CAMU_SetReceiving(&camEv,camBuf,PORT_CAM1,PHW*PHH*2,(s16)camTr);return true;}
static void camFin(void){if(!camOK)return;camOK=false;CAMU_StopCapture(PORT_CAM1);bool b=true;for(int i=0;i<40&&b;i++){if(R_FAILED(CAMU_IsBusy(&b,PORT_CAM1)))break;svcSleepThread(2000000);}CAMU_ClearBuffer(PORT_CAM1);CAMU_Activate(SELECT_NONE);if(camEv){svcCloseHandle(camEv);camEv=0;}if(camErr){svcCloseHandle(camErr);camErr=0;}camExit();}
static void prendPhoto(void){if(!phBuf||!photoT.data){dlg("photo2",NULL);return;}photoVide();photoTex(phBuf);phEtape=0;phN=0;va(PHOTO);snprintf(plan,16,"vue");camDebut();}
static void finPhoto2(void){etape=DINER;passe(CUISINE);}
static void photoMaj(void){float t=tEtat-1.6f;if(phEtape==0){if(camImage()){phN++;photoTex(phBuf);}
		static int c;int k=t<0?3:2-(int)t;if(k!=c){c=k;if(t>=0&&k>=0)son(S_BIP,.9f);}
		if(t>=3){phEtape=1;son(S_DECLIC,.9f);camFin();J("photo, %d images",phN);
			for(int i=0;i<PHW*PHH;i++){int p=phBuf[i],R=p>>11,g=(p>>5&63)>>1,B=p&31,l=(R*3+g*5+B)/9;R=(R+l*2)/3+1;g=(g+l*2)/3;B=(B+l*2)*9/30;if(R>31)R=31;phBuf[i]=R<<11|g<<6|B;}photoTex(phBuf);      // tirage un peu passé
			mkdir("sdmc:/3ds",0777);mkdir("sdmc:/3ds/AngelStolenVoices",0777);FILE*f=fopen(PHF,"wb");if(f){fwrite(phBuf,2,PHW*PHH,f);fclose(f);}photoOK=true;}}
	else if(t>6.2f){va(JEU);dlg("photo2",finPhoto2);}}
// --- le dîner et le noir
static void offreSujets(void){chN=0;for(int i=0;i<5;i++)if(!(drap>>(8+i)&1)){chS[chN]=SUJ[i];chI[chN++]=i;}chT=chS;sel=0;va(CHOIX);snprintf(plan,16,"vue");static const float V[6]={-.55f,1.85f,12.7f,.05f,.85f,14.7f};memcpy(vue,V,sizeof V);}
static struct{float t,calme,pause,seule;int k,cycles,ratees;float onde[5];}Z;
static void silence(void){memset(&Z,0,sizeof Z);Z.pause=1.6f;micDebut();va(SILENCE);}
static void finSujet(void){if(nSuj<3)offreSujets();else dlg("dessert",silence);}
static void finDiner(void){nSuj=0;offreSujets();}
static void finCompte(void){va(TITRE);noir=true;}
static void coupeSons(void){if(sonOK)for(int k=2;k<12;k++)ndspChnWaveBufClear(k);}
static void souffle(int i,float v){static const float S[5][3]={{.34f,.30f,1.f},{.08f,.46f,.82f},{.55f,.22f,1.14f},{.20f,.20f,1.42f},{.46f,.42f,.60f}};int k=sonP(S_SOUFFLE,S[i][0]*v,S[i][1]*v);if(k>=0)ndspChnSetRate(k,22050*S[i][2]);Z.onde[i]=1;}
static void silenceMaj(float dt,u32 kd){                           // cinq respirations ; le moindre bruit les arrête
	micLit();tJeu+=dt;for(int i=0;i<5;i++)Z.onde[i]=fmaxf(0,Z.onde[i]-dt*.45f);float s=fmaxf(.035f,micSeuil*4)*(1+.6f*Z.ratees);
	if(tEtat>1.5f&&Z.seule<=0&&Z.pause<=0&&(micNiv>s||kd)){J("bruit dans le noir %.3f",micNiv);coupeSons();Z.ratees++;Z.cycles=Z.k=0;Z.calme=0;Z.pause=2.4f;Z.seule=5.2f;memset(Z.onde,0,sizeof Z.onde);bruitT=2;return;}
	bruitT=fmaxf(0,bruitT-dt);if(Z.pause>0){Z.pause-=dt;if(Z.pause<=0&&Z.seule>0)souffle(4,1.9f);return;}if(Z.seule>0){Z.seule-=dt;return;}
	if((Z.t-=dt)<=0){Z.t=1.12f;if(Z.cycles>=3){micFin();coupeSons();va(JEU);J("silence gagne, %d bruits",Z.ratees);dlg("compte",finCompte);return;}souffle(Z.k,1);if(++Z.k==5){Z.k=0;Z.cycles++;}}}
typedef struct{float x,z,cam,camy;bool ok,court,pause;}Entree;static Entree E;
#define LIEU_JEU
#include "lieu.h"
static void npcs(void){                                            // qui est où dans la cuisine
	met(ELIOR,-3.25f,8,-PI/2);ac[ELIOR].tourne=true;ac[ELIOR].ta=-PI/2;
	if(etape==TABLE){met(BLUE,3.2f,7.3f,PI/2);ac[BLUE].tourne=true;ac[BLUE].ta=PI/2;met(ANGEL,-.45f,3.5f,PI);}else if(etape<DINER)met(ANGEL,2.7f,12.5f,PI);ac[ANGEL].cible=NIKO;}
static void finCoucher(void);static void finMarche(void);static void finNuit(void);static void finBiblio(void);static void finAile(void);
static void installe(int s){if(s==LIEU){installeL();return;}int de=scene;scene=s;vObj=false;cacheI=-1;moi=s==AILE_O?ANGEL:NIKO;lui=s==AILE_O?ELIOR:BLUE;mueT=0;frappe=false;porteA=porteB=0;ecoute=ecouteB=0;memset(ac,0,sizeof ac);snprintf(plan,16,"auto");blueSuit=etape!=TABLE;
	if(s==ENTREE&&etape>=COUCHER){blueSuit=false;}
	else if(AILE(s)){blueSuit=true;met(moi,.3f,2.7f,0);met(lui,-.5f,3.5f,0);ac[lui].cible=moi;if(s==AILE_E)O2(C_OUEST);else P2(C_OUEST);if(etape==AILES&&!boucle&&!recul)sauve(false);}
	else if(s==BIBLIO){blueSuit=false;etape=BIBLI;rayT=rayB=0;}
	else if(s==CUISINE&&etape==CHAMBRE){blueSuit=false;nAss=0;met(NIKO,.4f,6.35f,0);met(BLUE,-.5f,6.15f,0);}
	else if(s==ENTREE){float k=de==LIEU?1:-1;met(NIKO,3*k,9.7f,PI);if(blueSuit){met(BLUE,3.7f*k,9.9f,PI);ac[BLUE].cible=NIKO;}}
	else if(s==CUISINE){met(NIKO,.3f,1.25f,0);if(blueSuit){met(BLUE,-.35f,1.1f,0);ac[BLUE].cible=NIKO;}npcs();if((taches&8)&&de!=s)nAss=5;}
	else if(s==CAVE){blueSuit=false;lampe=1;chaiseA=0;met(NIKO,0,1.6f,0);}
	else if(s==SALON){blueSuit=false;porte=0;photoLit();met(NIKO,0,2.6f,0);met(BLUE,.45f,5.45f,0);ac[BLUE].tourne=true;met(ELIOR,-1.05f,3.9f,PI);met(ANGEL,1.5f,4.3f,PI);ac[ELIOR].cible=NIKO;ac[ANGEL].cible=NIKO;}
	derriere();noirF=1.3f;va(JEU);J("lieu %d etape %d taches %d",s,etape,taches);
	if(s==CUISINE&&etape==TABLE&&!taches&&!porte)dlg("cuisine",finCuisine);if(s==CAVE)dlg("cave",finCave);if(s==ENTREE&&etape==COUCHER)dlg("coucher",finCoucher);if(s==ENTREE&&etape==AILES)dlg("marche",finMarche);if(s==CUISINE&&etape==CHAMBRE)dlg("cuisine_nuit",finNuit);if(s==BIBLIO)dlg("biblio",finBiblio);
	if(AILE(s)){static bool vuE,vuO;if(etape==CHAMBRE){femme=true;vuE=vuO=false;sauve(false);dlg("aile1",finAile);}else if(recul){recul=false;dlg("recule2",finAile);}else if(boucle){boucle=false;dlg(s==AILE_E?"boucle_e":"boucle_o",finAile);}else if(s==AILE_E?!vuE:!vuO){if(s==AILE_E)vuE=true;else{vuO=true;femme=true;tuto=9;}dlg(s==AILE_E?"aile2":"aile_o",finAile);}}
	if(s==CUISINE&&etape==DINER){porte=0;taches=63;tarte=restes=noir=false;blueSuit=false;drap&=255;sauve(false);dlg("diner",finDiner);}}
static void carte3(void){va(CARTE);noir=false;etape=VOIX3;ouest=0;repos();scene=LIEU;taches=63;crOuvert=true;strcpy(cor[0],"b_cou");sauve(false);toast=0;}      // chapitre 3
static void reprend(void){etape=sv.etape;taches=sv.taches;notes=sv.notes;drap=sv.drap;appliqueL();crOuvert=taches&7;nAss=taches&8?5:0;if(etape==FINI2){carte3();return;}if(C3){ouest=0;femme=true;if(mq("c3_fin")&&!mq("c3_duo")){pose_("c3_duo",true);strcpy(cor[0],"d_ser");}snprintf(destL,28,"%s:.",strchr("bnd",cor[0][0])?cor[0]:"b_cou");installeL();return;}if(etape==COUCHER)va(CARTE);else if(etape==AILES&&!mq("nuit_ok")){femme=true;crOuvert=true;snprintf(destL,28,"%s:*",cor[ouest]);installeL();}else if(etape>COUCHER){femme=true;crOuvert=true;installe(etape==AILES&&F2(C_OUEST)?AILE_O:AILE_E);}else if(etape==SALLE)installe(SALON);else if(etape>=TABLE&&sv.scene>=CUISINE)installe(CUISINE);else{entree();if(etape==TABLE){ac[BLUE].la=false;blueSuit=false;}noirF=1.4f;va(JEU);}}
// ------------------------------------------------------------------ chapitre 2 : les portes menteuses. Une porte ouverte d'un côté en retient une de l'autre.
static void installe(int s);
static void carte(void){va(CARTE);noir=false;etape=COUCHER;videL();scene=ENTREE;taches=63;drap&=0xffff;femme=false;crOuvert=true;sauve(false);}
static void finAile(void){ac[moi].cible=ac[lui].cible=-1;ac[moi].tourne=ac[lui].tourne=false;ac[lui].cible=moi;derriere();}
static void versAile(void){passe(AILE_E);}
static void finCoucher(void){etape=CHAMBRE;versAile();}
static void finNuit(void){etape=AILES;nAss=0;ouest=0;repos();passeL("e_c1:.");}
static void versOuest(void){passe(F2(C_VUO)?AILE_O:ENTREE);}
static void finMarche(void){P2(C_VUO);if(mq("nuit_ok"))passe(AILE_O);else passeL("o_c1:.");}
static void finBiblio(void){va(TITRE);noir=true;}
static void arriveE(void){P2(C_ARRE);if(F2(C_ARRO))passe(BIBLIO);else versOuest();}
static void arriveO(void){P2(C_ARRO);if(F2(C_ARRE))passe(BIBLIO);else passe(AILE_E);}
static void finVoix(void){P2(C_VOIX);finAile();}
static void refait(void){boucle=false;recul=true;P2(C_RECUL);passe(AILE_O);}
static void entreO(void){dlg("arrive_o",arriveO);}
static void porteMenu(int k){static const char*const L[4]={"","Écouter la serrure.","Ouvrir la porte.","Fermer la porte."};pSel=k;bool ouv=k==0?scene==AILE_E&&F2(C_EA):k==1?scene==AILE_O&&F2(C_WB):false;chN=0;
	if(scene==AILE_E){chP[chN]=L[1];chA[chN++]=1;}chP[chN]=ouv?"Passer la porte.":L[2];chA[chN++]=2;if(ouv){chP[chN]=L[3];chA[chN++]=3;}
	if(chN==1){porteFait(chA[0]);return;}chT=chP;sel=0;va(CHOIX);}
static void porteFait(int a){char b[16];J("porte %d %d action %d femme %d",scene,pSel,a,femme);
	if(a==1){snprintf(b,16,"ecoute_e%d",pSel);dlg(b,pSel==3?finVoix:finAile);return;}
	if(scene==AILE_E){
		if(a==3){O2(C_EA);dlg("ferme_e",finAile);return;}
		if(pSel==2){if(F2(C_WB)){P2(C_BLOQE);dlg("bloque_e",finAile);}else{son(S_OUVRE,.6f);dlg("arrive_e",arriveE);}return;}
		if(pSel==3&&F2(C_VOIX)){dlg("non_voix",finAile);return;}
		boucle=true;passe(AILE_E);return;}
	if(a==3){if(femme)dlg("lourde",finAile);else{O2(C_WB);dlg("ferme_o",finAile);}return;}
	if(pSel==0){if(F2(C_EA)){P2(C_BLOQO);dlg("bloque_o",finAile);}else if(!femme)dlg("recule",refait);else dlg("hesite",entreO);return;}
	boucle=true;passe(AILE_O);}
static void agit(int k){Acteur*n=&ac[moi];n->vx=n->vz=0;son(S_BIP,.7f);J("agit %d",k);if(k>=1000){agitL(k);return;}
	switch(k){case P_FRAPPE:dlg("perron2",entre);break;case P_GRILLE:ac[BLUE].cible=NIKO;dlg("grille",NULL);break;
	case P_HORL:if(etape==TICTAC)dlg("coffre",finCoffre);else if(etape==SERRURE)crochete();else if(vus&1)finHorl();else dlg("horloge",finHorl);break;
	case P_MIR:dlg("miroir",finMir);break;case P_PORTM:dlg("portemanteau",finPort);break;
	case P_VCUIS:passe(CUISINE);break;case P_VENTR:passe(ENTREE);break;
	case P_ELIOR:taches|=1;dlg("parle_elior",finParle);break;case P_BLUE:taches|=2;dlg("parle_blue",finParle);break;case P_ANGEL:taches|=4;dlg("parle_angel",finParle);break;
	case P_ASS:porte=1;son(S_VAISSELLE,.6f);break;case P_VER:porte=2;son(S_VERRE,.7f);break;case P_COUV:porte=3;son(S_CLES,.35f);break;
	case P_TABLE:taches|=4<<porte;if(porte==1)nAss=4;son(porte==2?S_VERRE:S_VAISSELLE,.7f);porte=0;verifie();break;
	case P_BUFFET:dlg("buffet",finBuffet);break;
	case P_SERV:passeL("c_srv:entree");break;case P_DEL:n->cible=ELIOR;dlg("disc_elior",finL);break;case P_DAN:n->cible=ANGEL;dlg("disc_angel",finL);break;
	case P_CAVE:if(!mq("cad_ok")){dlg("cad_porte",finL);break;}if(drap&1){son(S_OUVRE,.7f);passe(CAVE);}else{chT=CHC;chN=2;sel=0;va(CHOIX);}break;
	case P_VIN:dlg("bouteille",NULL);break;case P_CHAISE:dlg("chaise",finChaise);break;case P_MARQ:dlg("marques",finMarques);break;
	case P_PHOTO:dlg("photo",prendPhoto);break;
	case P_E0:case P_E1:case P_E2:case P_E3:if(etape==CHAMBRE){passe(CUISINE);break;}porteMenu(k-P_E0);break;
	case P_O0:case P_O1:case P_O2:case P_O3:porteMenu(k-P_O0);break;
	case P_HE:son(S_CLOCHE,.5f);sauve(false);if(hSauve(false))noteT=0;else versOuest();break;case P_HO:son(S_CLOCHE,.5f);sauve(false);if(!hSauve(true))passe(AILE_E);break;
	case P_MONTE:if(porte!=4)dlg("retour",NULL);else{micFin();n->n=0;vers(NIKO,0,3.2f);vers(NIKO,0,.8f);va(REMONTE);J("remonte");}break;}}
static bool libreN(float x,float z){if(!libre(x,z))return false;const Acteur*n=&ac[moi];if(scene>=CUISINE)for(int i=0;i<4;i++)if(i!=moi&&ac[i].la&&!(i==lui&&blueSuit)){float d=hypotf(x-ac[i].x,z-ac[i].z);if(d<.52f&&d<hypotf(n->x-ac[i].x,n->z-ac[i].z))return false;}return true;}


static float temps_(void){return temps;}
static void toucheX(void){if(duo3()&&L.h>=1.6f){int n=0;if(mueT>0)return;ac[moi].vx=ac[moi].vz=0;snprintf(chG[n],48,chat?"Niko : redevenir lui-même.":"Niko : se changer en chat.");strcpy(chGs[n++],"#n");if(!solo()){snprintf(chG[n],48,"Blue : voir comme avant.");strcpy(chGs[n++],"#a");}snprintf(chG[n],48,"Rien.");strcpy(chGs[n++],"-");chN=n;chPo=-1;menuG();return;}
	if(moi==NIKO){if(!mq("c3_chat"))return;if(L.h<1.6f){cap("Il n'y a la place que pour un chat.",2);return;}chatB=!chat;mueQ=1;mueT=1.1f;son(S_MUE,.7f);J("chat %d",chatB);return;}
	if(!mq("sait_av"))return;avT=avT>0?0:9;son(S_MUE,.45f);if(avT>0)cap("Comme avant.",1.6f);J("avant %.0f",avT);}
static void entrees(void){hidScanInput();circlePosition c,cs={0,0};hidCircleRead(&c);irrstCstickRead(&cs);u32 k=hidKeysDown(),h=hidKeysHeld();memset(&E,0,sizeof E);
	float x=abs(c.dx)>22?c.dx/150.f:0,y=abs(c.dy)>22?c.dy/150.f:0;if(h&KEY_DLEFT)x=-1;if(h&KEY_DRIGHT)x=1;if(h&KEY_DUP)y=1;if(h&KEY_DDOWN)y=-1;float n=hypotf(x,y);if(n>1){x/=n;y/=n;}
	float s=sinf(camA),q=cosf(camA);E.x=y*s-x*q;E.z=y*q+x*s;                                               // repère de la caméra
	E.cam=((h&KEY_L)?1:0)-((h&KEY_R)?1:0);if(abs(cs.dx)>25)E.cam=-cs.dx/110.f;if(abs(cs.dy)>25)E.camy=-cs.dy/110.f;
	touchPosition t;hidTouchRead(&t);bool tc=t.px>196&&t.py>168&&t.py<202;if(etat==JEU&&!D.on&&crOuvert&&((k&KEY_Y)||((k&KEY_TOUCH)&&tc))){carP=carPages()-1;va(CARNET);son(S_CRAYON,.4f);return;}bool tb=(k&KEY_TOUCH)&&(D.on||(t.px>196&&!(tc&&crOuvert)&&!(aideOK()&&t.py>150&&t.py<170)));if(aideOK()&&((k&KEY_SELECT&&!(h&KEY_L))||((k&KEY_TOUCH)&&t.px>196&&t.py>150&&t.py<170))){aide();return;}
	if(etat==JEU&&!D.on&&cacheI<0&&(scene==AILE_O||(scene==LIEU&&etape>=AILES&&ouest))&&mueT<=0&&((k&KEY_X)||((k&KEY_TOUCH)&&t.px<54&&t.py>70&&t.py<140))){mueQ=0;mueB=!femme;mueT=1.1f;son(S_MUE,.7f);J("forme %d",mueB);}
	if(etat==JEU&&!D.on&&cacheI<0&&C3&&scene==LIEU&&mueT<=0&&((k&KEY_X)||((k&KEY_TOUCH)&&t.px<54&&t.py>70&&t.py<140)))toucheX();E.ok=(k&KEY_A)||tb;E.court=h&KEY_B;E.pause=k&KEY_START;}
static void majLibre(float dt){
	if(cacheI>=0){E.x=E.z=0;inter=0;interL();if(E.ok)agit(inter-1);return;}
	Acteur*n=&ac[moi],*b=&ac[lui];float v=chat?(E.court?3.9f:2.4f):E.court?3.3f:1.9f,vx=E.x*v,vz=E.z*v;n->vx=lerp(n->vx,vx,fminf(1,dt*10));n->vz=lerp(n->vz,vz,fminf(1,dt*10));
	if(libreN(n->x+n->vx*dt,n->z))n->x+=n->vx*dt;else n->vx=0;if(libreN(n->x,n->z+n->vz*dt))n->z+=n->vz*dt;else n->vz=0;if(hypotf(n->vx,n->vz)>.3f){n->tourne=false;tuto=fminf(tuto,2.5f);}
	if(blueSuit){float nv=hypotf(n->vx,n->vz),ex=b->x-n->x,ez=b->z-n->z,dn=hypotf(ex,ez)+.01f;static bool suit;static float ox,oz;static int cote=1;
	if(nv>.3f||dn>2.4f){float fx=sinf(camA),fz=cosf(camA),rx=-fz,rz=fx;if((ex*rx+ez*rz)*cote<-.55f)cote=-cote;bool ok=false;
		for(int k=0;k<4&&!ok;k++){float c=(k&1)?-cote:cote,l=k<2?1.15f:.75f;ox=rx*c*l+fx*.35f;oz=rz*c*l+fz*.35f;ok=libre(n->x+ox,n->z+oz);}if(!ok){ox=fx*1.0f;oz=fz*1.0f;}}
	float dx=n->x+ox-b->x,dz=n->z+oz-b->z,d=hypotf(dx,dz)+.01f;if(d>.75f)suit=true;if(d<.18f)suit=false;float w=suit?fminf(3.6f,.7f+d*1.9f):0,bx=dx/d*w,bz=dz/d*w;
	if(dn<.62f){bx+=ex/dn*1.4f;bz+=ez/dn*1.4f;}
	if(suit){if(!libre(b->x+bx*.25f,b->z)){bz=(bz>0?1:-1)*w;bx=0;}else if(!libre(b->x,b->z+bz*.25f)){bx=(bx>0?1:-1)*w;bz=0;}}
	b->vx=lerp(b->vx,bx,fminf(1,dt*7));b->vz=lerp(b->vz,bz,fminf(1,dt*7));if(libre(b->x+b->vx*dt,b->z))b->x+=b->vx*dt;else b->vx=0;if(libre(b->x,b->z+b->vz*dt))b->z+=b->vz*dt;else b->vz=0;if(!suit&&hypotf(b->vx,b->vz)<.12f)b->vx=b->vz=0;}
	if(scene&&scene!=CAVE&&ac[BLUE].la&&!C3&&!Ro.ph&&(tHum-=dt)<0){tHum=26;canC=sonP(S_COMPTINE,.30f,.30f);J("Blue fredonne");}
	inter=0;if(scene==LIEU)interL();float m=9;if(nAss==4&&scene==CUISINE&&n->z<10.6f&&cosf(camA)<.35f){nAss=5;J("cinq assiettes");}                   // personne ne le signale
	for(int i=0;i<NP;i++)if(PI_[i].sc==scene&&dispo(i)){float q=hypotf(n->x-PI_[i].x,n->z-PI_[i].z);if(q<PI_[i].r&&q<m){m=q;inter=i+1;}}
	if(E.ok&&inter&&mueT<=0)agit(inter-1);
	else if(scene==1&&etape==DEBUT&&vus==7&&!D.on){static float att;att+=dt;if(att>2.2f){att=0;if(canC>=0&&sonOK)ndspChnWaveBufClear(canC);dlg("angel",apresAngel);}}}
static bool est(const char*s){return !strcmp(plan,s);}
static void cadreC(float x,float y,float z,float lx,float ly,float lz){cam.x=x;cam.y=y;cam.z=z;cam.lx=lx;cam.ly=ly;cam.lz=lz;}
static void majCam(float dt){
	Acteur*n=&ac[moi];float t=tEtat;
#ifdef VUE
	{int k=(int)(temps/2.5f)%6;n->x=0;n->z=3;n->n=0;n->tourne=true;n->ta=n->a=0;ac[BLUE].x=.62f;ac[BLUE].z=2.9f;ac[BLUE].tourne=true;ac[BLUE].ta=ac[BLUE].a=0;ac[BLUE].la=k==4;n->peur=k==1||k==5?1:0;n->face=k==4?3:0;ac[BLUE].cible=-1;n->clin=2;etat=JEU;D.on=true;
	static const float P[6][5]={{.10f,1.30f,1.70f,1.57f,0},{-.3f,1.25f,1.68f,1.57f,0},{.5f,2.9f,1.35f,.95f,0},{.3f,-2.7f,1.45f,.95f,0},{.3f,2.3f,1.6f,1.35f,.3f},{-.4f,2.5f,1.3f,1.05f,0}};cadreC(P[k][0]*2,P[k][2],3+P[k][1],P[k][4],P[k][3],3);return;}
#endif

	if(etat==MENU){float a=sinf(temps*.13f);cadreC(1.9f+a*.5f,.35f,-9.2f+.2f*a,.0f,2.0f,-.3f);return;}
	if(etat==MICRO){cadreC(1.9f,.35f,-9.2f+tEtat*.10f,0,2.0f,-.3f);return;}
	if(etat==REMONTE){cadreC(1.15f,1.40f,10.9f,-.10f,.72f,6);return;}
	if(etat==VIDE){float k=clampf(t/7,0,1);cadreC(lerp(1.6f,3.3f,k),1.65f,lerp(2.3f,2.95f,k),lerp(7.2f,7.6f,k),1.45f,lerp(5.2f,5.5f,k));return;}
	if(camL())return;if(!D.on&&etat==JEU){camA+=E.cam*dt*2.3f;camP=clampf(camP+E.camy*dt*1.2f,-.05f,.6f);float v=hypotf(E.x,E.z);if(!E.cam&&v>.3f){float d=angd(camA,atan2f(E.x,E.z));if(fabsf(d)<2.2f)camA+=d*dt*.9f*v;}
		float cx=n->x,cz=n->z,cy=sol(cx,cz)+(chat?.50f:1.5f),dM=chat?2.1f:3.4f,d=dM;for(float q=.3f;q<=dM;q+=.15f)if(!libreCam(cx-sinf(camA)*q,cz-cosf(camA)*q)){d=fmaxf(.75f,q-.2f);break;}
		static float yL;yL=fabsf(yL-cy)>.8f?cy:lerp(yL,cy,fminf(1,dt*8));camD=d<camD?lerp(camD,d,fminf(1,dt*14)):lerp(camD,d,fminf(1,dt*3));float py=yL+sinf(camP)*camD+(dM-camD)*.12f,qx=cx-sinf(camA)*camD*cosf(camP),qz=cz-cosf(camA)*camD*cosf(camP);if(scene>=CUISINE){py=fminf(py,plafond(qz)-.2f);py=fmaxf(py,sol(qx,qz)+(chat?.35f:.7f));}
		cadreC(cx-sinf(camA)*camD*cosf(camP),py,cz-cosf(camA)*camD*cosf(camP),cx+sinf(camA)*.4f,yL,cz+cosf(camA)*.4f);return;}
	if(camL())return;
	int s=-1;for(int i=0;i<4;i++)if(est(CLE[i]))s=i;if(est("auto"))s=parleur;
	if(s>=0){Acteur*a=&ac[s];static const float O[13]={.42f,-.42f,.75f,-.75f,1.1f,-1.1f,.1f,1.45f,-1.45f,1.9f,-1.9f,2.4f,-2.4f};float y=hTete(s);static int der=-1;static float dx,dz,da,ra,rr;   // premier angle libre, du plus de face au plus de dos
		if(der!=s||hypotf(a->x-dx,a->z-dz)>.4f||fabsf(angd(da,a->a))>.5f){der=s;dx=a->x;dz=a->z;da=a->a;float mieux=1e9;ra=a->a+PI;rr=1.2f;
			for(int i=0;i<26;i++){float q=a->a+O[i%13],l=i<13?1.75f:1.3f,X=a->x+sinf(q)*l,Z=a->z+cosf(q)*l,c=i%13+(i<13?0:2.5f);if(c>=mieux||!libreCam(X,Z)||(Z<0)!=(a->z<-.15f))continue;bool ok=true;for(int k=0;k<NA&&ok;k++)if(k!=s&&ac[k].la)for(int m=0;m<6;m++){float f=.35f+m*.16f;if(hypotf(a->x+(X-a->x)*f-ac[k].x,a->z+(Z-a->z)*f-ac[k].z)<.56f)ok=false;}if(ok){mieux=c;ra=q;rr=l;}}}
		cadreC(a->x+sinf(ra)*rr,y+.02f,a->z+cosf(ra)*rr,a->x,y-.24f,a->z);return;}
	if(est("vue")){if(glisT>0){glisT=fmaxf(0,glisT-dt);float k=1-glisT/glis[6];k=k*k*(3-2*k);cadreC(lerp(glis[0],vue[0],k),lerp(glis[1],vue[1],k),lerp(glis[2],vue[2],k),lerp(glis[3],vue[3],k),lerp(glis[4],vue[4],k),lerp(glis[5],vue[5],k));return;}cadreC(vue[0],vue[1],vue[2],vue[3],vue[4],vue[5]);return;}
	if(est("facade"))cadreC(2.0f-fminf(t,26)*.03f,.75f,-5.4f+fminf(t,26)*.09f,-.1f,1.55f,-.4f);
	else if(est("duo"))cadreC(-.25f,1.45f,-4.1f,-.15f,1.35f,-.5f);
	else if(est("porte"))cadreC(1.05f,1.75f,-3.0f,-.05f,1.35f,.2f);
	else if(est("entree"))cadreC(-1.35f,2.2f,5.55f,.45f,1.15f,1.2f);
	else if(est("couloir"))cadreC(-3.7f,1.6f,3.7f,-2.6f,1.25f,11);
	else if(est("seuil"))cadreC(.35f,1.55f,2.5f,-.15f,1.22f,-1.2f);
	else if(est("horloge"))cadreC(-3.05f,1.72f,5.7f,-5.75f,1.60f,4.05f);
	else if(est("miroir"))cadreC(3.3f,1.72f,2.95f,7.5f,1.42f,5.0f);
	else if(est("portemanteau"))cadreC(5.25f,1.62f,2.55f,4.55f,1.33f,0);
	else if(est("escalier"))cadreC(1.0f,1.2f,2.9f,-.05f,2.75f,9);
	else if(est("oeil")){Acteur*a=&ac[ANGEL];float y=hTete(ANGEL);cadreC(a->x+sinf(a->a+.18f)*.92f,y+.0f,a->z+cosf(a->a+.18f)*.92f,a->x+.07f,y-.02f,a->z);}}

// ------------------------------------------------------------------ dessin
static void v6(float x,float y,float z,float dx,float dy,float dz,float ex,float ey,float ez,int tx,const u8*c){if(dynN+6>DYNMAX)return;Som*s=&dyn[dynB][dynN];dynN+=6;static const s8 U[6][2]={{-1,-1},{1,-1},{1,1},{-1,-1},{1,1},{-1,1}};
	for(int i=0;i<6;i++){float a=U[i][0],b=U[i][1];s[i].p[0]=x+dx*a+ex*b;s[i].p[1]=y+dy*a+ey*b;s[i].p[2]=z+dz*a+ez*b;s[i].t[0]=TUV[tx][0]+TUVL*(a*.5f+.5f);s[i].t[1]=TUV[tx][1]+TUVL*(b*.5f+.5f);s[i].n[0]=0;s[i].n[1]=1;s[i].n[2]=0;memcpy(s[i].c,c,4);}}
static int nOmb,nAlp,nAdd;
static void prepDyn(void){dynB^=1;dynN=0;float a=atan2f(cam.lx-cam.x,cam.lz-cam.z),rx=-cosf(a),rz=sinf(a);
	u8 c[4]={4,3,8,150};for(int i=0;i<4;i++)if(ac[i].la&&!ac[i].assis){float r=i==NIKO&&chat?.27f:.52f;v6(ac[i].x,sol(ac[i].x,ac[i].z)+.03f,ac[i].z,r,0,0,0,0,r,T_HALO,c);}if(Cr.la&&scene==LIEU){u8 o[4]={2,2,6,215};v6(Cr.x,.03f,Cr.z,.9f,0,0,0,0,.9f,T_HALO,o);o[3]=130;v6(Cr.x-rx*0,1.05f,Cr.z,rx*.95f,0,rz*.95f,0,1.35f,0,T_HALO,o);}if(scene==CAVE)v6(0,.03f,8.5f,.5f,0,0,0,0,.5f,T_HALO,c);nOmb=dynN;
	if(cam.z<-.3f||porteA>.1f){u8 p[4]={150,172,214,105};for(int i=0;i<190;i++){float h=i*7.31f,x,z,y;x=cam.x+fmodf(h*3.7f+temps*.8f-cam.x+4096,16)-8;z=cam.z+fmodf(h*5.3f-cam.z+4096,16)-8;y=cam.y+5-fmodf(h*1.7f+temps*(11+i%4),7.5f);if(z>-.35f||(fabsf(x)<2.5f&&z>-2.6f&&y<3.3f)||y<-.75f||hypotf(x-cam.x,z-cam.z)<1.1f)continue;v6(x,y,z,rx*.006f,0,rz*.006f,.02f,.19f,0,T_BLANC,p);}
		u8 q[4]={176,196,232,120};for(int i=0;i<34;i++){float k=temps*3.1f+i*.317f;int g=(int)k;float f=k-g,x=fmodf(i*4.13f+g*2.71f,11)-5.5f,z=-3-fmodf(i*3.37f+g*1.93f,9);if(fabsf(x)<2.2f&&z>-2.9f)continue;float s=.02f+.10f*f;q[3]=120*(1-f);v6(x,-.72f,z,s,0,0,0,0,s*.7f,T_ROND,q);}}
	nAlp=dynN-nOmb;
	{float f=.9f+.05f*sinf(temps*9)+.04f*sinf(temps*23);u8 q[4]={255,190,96,110*f};if(cam.z<0){v6(0,2.83f,-.82f,rx*1.0f,0,rz*1.0f,0,1.0f,0,T_HALO,q);q[3]=38;v6(0,2.6f,-.9f,rx*2.6f,0,rz*2.6f,0,2.6f,0,T_HALO,q);}else if(scene==CUISINE){q[3]=74;v6(0,2.15f,8.4f,rx*1.0f,0,rz*1.0f,0,.8f,0,T_HALO,q);q[3]=66*f;v6(0,2.45f,14.2f,rx*1.3f,0,rz*1.3f,0,.8f,0,T_HALO,q);q[3]=60;v6(-.86f,2.05f,2.7f,rx*.5f,0,rz*.5f,0,.5f,0,T_HALO,q);}
		else if(AILE(scene)){static const float L[4][2]={{1.12f,5.5f},{-1.12f,7.5f},{1.12f,10.2f},{-1.12f,3.2f}};q[3]=70*f;for(int i=0;i<4;i++)v6(L[i][0],2.08f,L[i][1],rx*.5f,0,rz*.5f,0,.5f,0,T_HALO,q);}
		else if(scene==LIEU){for(int i=0;i<L.nh;i++){float*o=L.l[i];u8 h[4]={o[4],o[5],o[6],(C3&&!strcmp(L.id,"n_mur")&&mq("n_nuit")?0:1)*o[7]*f*(1-.8f*Ro.pen)*(1-ecoute)};v6(o[0],o[1],o[2],rx*o[3],0,rz*o[3],0,o[3],0,T_HALO,h);}}
		else if(scene==BIBLIO){u8 g[4]={120,236,180,60};for(int i=-1;i<2;i+=2)v6(i*3.f-.38f,1.12f,4.05f,rx*.7f,0,rz*.7f,0,.6f,0,T_HALO,g);}
		else if(scene==SALON){q[3]=95*f;v6(0,.45f,6.75f,.75f,0,0,0,.6f,0,T_HALO,q);q[3]=64;v6(3.4f,1.58f,6.1f,rx*.7f,0,rz*.7f,0,.7f,0,T_HALO,q);}
		else if(scene==CAVE){if(lampe>0&&ac[NIKO].la){float a=ac[NIKO].a;q[3]=90*lampe*f;v6(ac[NIKO].x+sinf(a)*.42f-cosf(a)*.25f,sol(ac[NIKO].x,ac[NIKO].z)+.85f,ac[NIKO].z+cosf(a)*.42f+sinf(a)*.25f,rx*.6f,0,rz*.6f,0,.6f,0,T_HALO,q);}}else{q[3]=70*f;v6(0,4.3f,4.5f,rx*1.7f,0,rz*1.7f,0,1.1f,0,T_HALO,q);}}
	if(mueT>0&&mueQ&&ac[NIKO].la){float k=sinf(PI*clampf(mueT/1.1f,0,1));u8 w[4]={226,206,255,235*k};for(int i=0;i<2;i++)v6(ac[NIKO].x,.75f,ac[NIKO].z,rx*(1-.4f*i)*k,0,rz*(1-.4f*i)*k,0,1.3f*k,0,T_HALO,w);}
	if(scene==LIEU&&C3&&avT>0&&ac[moi].la&&!vObj){u8 w[4]={70,130,255,90};float a_=ac[moi].a;v6(ac[moi].x+sinf(a_)*.3f,1.55f,ac[moi].z+cosf(a_)*.3f,rx*.7f,0,rz*.7f,0,.7f,0,T_HALO,w);}
	if(mueT>0&&!mueQ&&ac[ANGEL].la){float k=sinf(PI*clampf(mueT/1.1f,0,1)),y=sol(ac[ANGEL].x,ac[ANGEL].z)+.95f;u8 w[4]={255,214,236,230*k};v6(ac[ANGEL].x,y,ac[ANGEL].z,rx*1.0f*k,0,rz*1.0f*k,0,1.6f*k,0,T_HALO,w);v6(ac[ANGEL].x,y,ac[ANGEL].z,rx*.6f*k,0,rz*.6f*k,0,1.25f*k,0,T_HALO,w);}
	nAdd=dynN-nOmb-nAlp;}
static void buf(Som*b){C3D_BufInfo*i=C3D_GetBufInfo();BufInfo_Init(i);BufInfo_Add(i,b,sizeof(Som),4,0x3210);}
static bool projette(float x,float y,float z,float*sx,float*sy){C3D_FVec p=Mtx_MultiplyFVec4(&VP,FVec4_New(x,y,z,1));if(p.w<.1f)return false;*sx=200-p.y/p.w*200;*sy=120-p.x/p.w*120;return true;}
static bool miroirVu(void){if(scene!=1||cam.z<0||cam.x>5.95f)return false;float a=1e9,b=-1e9;int n=0;for(int i=0;i<4;i++){float x,y;if(projette(6,i&1?3.5f:.5f,i&2?5.5f:3.5f,&x,&y)){n++;a=fminf(a,x);b=fmaxf(b,x);}}return n&&(n<4||(b>0&&a<400));}
static Som*phVb;static void buf(Som*b);
static void photoCadre(void){                                      // la photo du joueur, sur la cheminée
	if(!phVb){phVb=linearAlloc(6*sizeof(Som));if(!phVb)return;static const float P[6][4]={{.22f,1.275f,0,.25f},{-.22f,1.275f,1,.25f},{-.22f,1.66f,1,1},{.22f,1.275f,0,.25f},{-.22f,1.66f,1,1},{.22f,1.66f,0,1}};for(int i=0;i<6;i++){Som*v=&phVb[i];v->p[0]=P[i][0];v->p[1]=P[i][1];v->p[2]=6.488f;v->t[0]=.08f+P[i][2]*.84f;v->t[1]=P[i][3];v->n[0]=v->n[1]=0;v->n[2]=-1;v->c[0]=235;v->c[1]=222;v->c[2]=205;v->c[3]=255;}GSPGPU_FlushDataCache(phVb,6*sizeof(Som));}
	C3D_Mtx m=at(0,0,0,0,1);C3D_FVUnifMtx4x4(GPU_VERTEX_SHADER,uMdl,&m);C3D_CullFace(GPU_CULL_NONE);C3D_TexBind(0,&photoT);buf(phVb);C3D_DrawArrays(GPU_TRIANGLES,0,6);C3D_TexBind(0,&atlas);buf(vbo);cullN();}
static void mondeP(bool dehors,bool dedans){                      // décor et personnages ; appelé deux fois quand on voit le miroir
	C3D_Mtx m;float vac=.96f+.03f*sinf(temps*9)+.02f*sinf(temps*23),nuit=etat==VIDE?clampf(1-(tEtat-6.2f)*8,.0f,1):1;
	C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,0,0,0,0);lum(1,1,1,0);m=at(0,0,0,0,1);
	if(dehors){teinte(vac,vac,vac,.10f*eclair,.12f*eclair,.17f*eclair);C3D_FVUnifSet(GPU_VERTEX_SHADER,uFog,7,1/22.f,.92f,0);dess(mDehors,&m);}
	if(scene>=CUISINE){float e=1-.86f*ecoute;C3D_FVUnifSet(GPU_VERTEX_SHADER,uFog,scene==CAVE?3:9,1/(scene==CAVE?9.f:26.f),scene==CAVE?.8f:.5f,0);
		if(scene==CUISINE&&etape==CHAMBRE)e*=.46f;
		if(AILE(scene)){float f=.95f+.03f*sinf(temps*9)+.02f*sinf(temps*23),z=D.on?cam.lz:ac[moi].z;teinte(f*e,f*e,f*e*1.03f,0,0,0);dess(mAile[scene==AILE_O],&m);teinte(.46f*e,.43f*e,.48f*e,0,0,0);
			static const float PO[4][2]={{1,3.5f},{-1,5.5f},{1,7.5f},{-1,9.5f}};for(int k=0;k<4;k++){float sd=PO[k][0],a=-sd*PI/2,o=(scene==AILE_E?k==0&&F2(C_EA):k==1&&F2(C_WB))?1.0f+.03f*sinf(temps*.9f):0;m=at(sd*1.25f,0,PO[k][1]-sd*.47f,a-o,1);dess(mVant,&m);}
			lum(.56f*e,.54f*e,.62f*e,.20f*e);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLpos,0,2.0f,z,1/20.f);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,.36f*f*e,.25f*f*e,.14f*f*e,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLdir,.42f,.74f,-.52f,0);}
		else if(scene==LIEU){float f=.95f+.03f*sinf(temps*9)+.02f*sinf(temps*23),g=e*f*(1-.62f*Ro.pen*(Ro.ph?.85f+.15f*sinf(temps*31):1)),z=L.cou?(D.on?cam.lz:ac[moi].z):(L.z0+L.z1)*.5f;g*=vObj?1.45f:1.14f;g*=1+2.4f*eclL;if(C3&&!strcmp(L.id,"n_mur")&&mq("n_nuit"))g*=.42f;float ab=C3?clampf(avT*2,0,1)*clampf((9-avT)*2.5f,0,1):0;teinte(g*(1-.35f*ab),g*(1-.08f*ab),g*(1.02f+.42f*ab),0,.015f*ab,.05f*ab);dess(L.mP,&m);
			lum(.56f*g,.54f*g,.60f*g,.20f*g);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLpos,0,2.1f,z,1/24.f);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,.36f*g,.26f*g,.16f*g,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLdir,.42f,.74f,-.52f,0);
			teinte(.80f*(1-.35f*ab)*(g<.5f?.5f:1),.78f*(g<.5f?.5f:1),(.82f+.3f*ab)*(g<.5f?.5f:1),0,0,.04f*ab);for(int i=0;i<L.nd;i++)if(vrai(L.d[i].c)){m=at(L.d[i].x,L.d[i].y,L.d[i].z,L.d[i].ry,1);if(L.d[i].m==mMob&&clT>0)m=at(L.d[i].x-2.6f*clT*clT,L.d[i].y,L.d[i].z,L.d[i].ry,1);if(m.r[0].w>-9)dess(L.d[i].m,&m);}}
		else if(scene==BIBLIO){teinte(e,e,e,0,0,0);dess(mBib,&m);teinte(.50f,.47f,.48f,0,0,0);m=at(.20f,0,lerp(6.4f,3.5f,rayT*rayT*(3-2*rayT)),-PI/2,1);if(rayB>0)dess(mRay,&m);lum(.60f,.57f,.62f,.22f);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLpos,cam.lx<0?-2.6f:2.6f,1.6f,4.f,1/26.f);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,.40f,.30f,.18f,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLdir,.30f,.74f,-.52f,0);}
		else if(scene==CUISINE){vac=.98f+.02f*sinf(temps*9);if(gres>0)e*=.25f+.75f*(sinf(temps*43)*sinf(temps*17)>0);teinte(vac*e,vac*e,vac*e*1.02f,0,0,0);dess(mCuisine,&m);
			static const float T[5][2]={{-.46f,13.75f},{.46f,13.75f},{-.46f,14.8f},{.46f,14.8f},{0,15.25f}};
			for(int i=0;i<5;i++){float x=T[i][0],z=T[i][1],a=i==4?PI:x<0?PI/2:-PI/2;if(i<nAss){m=at(x,.787f,z,a,1);dess(mAss,&m);}if(i<4&&taches&32&&etape<=DINER){m=at(x,.787f,z,a,1);dess(mCouv,&m);}if(i<4&&taches&16&&etape<=DINER){m=at(x*.56f,.787f,z+(x<0?.17f:-.17f),0,1);dess(mVerre,&m);}}
			if(!(taches&8)&&porte!=1){m=at(-.35f,.92f,8.45f,0,1);dess(mPile,&m);}if(!(taches&32)&&porte!=3)for(int i=0;i<4;i++){m=at(4.12f,.925f,9.6f+i*.2f,PI/2,1);dess(mCouv,&m);}
			if(etape==DINER){m=at(0,.787f,14.27f,0,1);if(!tarte)dess(mRepas,&m);else{dess(mTarte,&m);}m=at(.16f,.787f,14.02f,.4f,1);dess(mBout,&m);if(restes){m=at(0,.787f,15.25f,PI,1);dess(mRestes,&m);}}
			if(etape==CHAMBRE){teinte(e,e,e*1.1f,0,0,0);m=at(0,0,0,0,1);dess(mCloi,&m);}
			vac=1;lum(.70f*e,.67f*e,.70f*e,.22f*e);}
		else if(scene==SALON){float f=.93f+.04f*sinf(temps*9)+.04f*sinf(temps*23);teinte(f,f,f,0,0,0);dess(mSalon,&m);if(photoOK&&etat!=PHOTO)photoCadre();lum(.62f,.60f,.66f,.20f);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLpos,0,1.f,5.9f,1/36.f);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,.55f*f,.32f*f,.15f*f,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLdir,.3f,.74f,.5f,0);}
		else{float f=lampe*(.92f+.05f*sinf(temps*9)+.05f*sinf(temps*23)),r=5.6f,a=ac[NIKO].a;teinte(e,e,e,0,0,0);{float g=etat==REMONTE?.19f*clampf((tEtat-3.6f)*1.2f,0,1):0;lum(.085f+g,.095f+g*1.1f,.15f+g*1.5f,.02f+g);}
			C3D_FVUnifSet(GPU_VERTEX_SHADER,uLpos,ac[NIKO].x+sinf(a)*.45f,sol(ac[NIKO].x,ac[NIKO].z)+1.05f,ac[NIKO].z+cosf(a)*.45f,1/(r*r));C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,1.35f*f,.96f*f,.56f*f,0);
			dess(mCave,&m);m=at(0,0,8.5f,chaiseA,1);dess(mChaise,&m);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,.62f*f,.46f*f,.30f*f,0);lum(.12f,.125f,.17f,.05f);}
		teinte(e,e,e,0,0,0);}
	else{
	if(dedans){float v=vac*nuit*(etat==VIDE?.62f:etape>=COUCHER?.66f:1);teinte(v,v,v,0,0,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uFog,9,1/26.f,.55f,0);dess(mDedans,&m);
		m=at(-6+.57f,1.66f,4.5f,PI/2,1);Mtx_RotateZ(&m,.16f*sinf(temps*PI),true);dess(mBal,&m);}}
	if(scene<CUISINE){lum(.62f*nuit,.60f*nuit,.66f*nuit,.22f);bool in=cam.z>0;float lx=0,ly=in?4.f:2.6f,lz=in?4.5f:-1.3f,lr=in?10:7.5f;C3D_FVUnifSet(GPU_VERTEX_SHADER,uLpos,mir?12-lx:lx,ly,lz,1/(lr*lr));C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,.52f*vac*nuit,.38f*vac*nuit,.22f*vac*nuit,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLdir,mir?-.42f:.42f,.74f,-.52f,0);}
	else if(scene==CUISINE){float z=ac[NIKO].z,k=(1-.8f*ecoute)*(etape==CHAMBRE?.5f:1);if(gres>0)k*=.3f+.7f*(sinf(temps*43)*sinf(temps*17)>0);if(D.on)z=cam.lz;C3D_FVUnifSet(GPU_VERTEX_SHADER,uLpos,0,2.5f,z<5?2.7f:z<11.1f?8.4f:14.2f,1/(z<5?16.f:42.f));C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,.42f*k,.32f*k,.20f*k,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLdir,.42f,.74f,-.52f,0);}
	if(scene<CUISINE)teinte(1,1,1,.08f*eclair,.09f*eclair,.12f*eclair);
	if(scene<CUISINE)for(int s=0;s<2;s++){m=at(s?.99f:-.99f,0,-.12f,s?PI:0,1);Mtx_RotateY(&m,s?porteA:-porteA,true);dess(mBatt,&m);}
	for(int i=0;i<4;i++){Acteur*a=&ac[i];if(!a->la)continue;bool in_=a->z>-.15f;if(in_?!dedans:!dehors)continue;if(!mir&&!D.on&&(i==moi||i==lui)&&hypotf(a->x-cam.x,a->z-cam.z)<(i==lui?AILE(scene)||scene==LIEU?.8f:1.25f:.55f))continue;if(vObj){if(i==moi)continue;float vx=cam.lx-cam.x,vz=cam.lz-cam.z,q=clampf(((a->x-cam.x)*vx+(a->z-cam.z)*vz)/(vx*vx+vz*vz+.01f),0,1);if(hypotf(a->x-cam.x-vx*q,a->z-cam.z-vz*q)<.5f+.35f*q||hypotf(a->x-cam.x,a->z-cam.z)<.9f)continue;}if(!mir&&hypotf(a->x-cam.x,a->z-cam.z)<.45f)continue;
		if(scene==1&&etape<COUCHER&&a->z>11){float k=clampf(1-(a->z-11)/2.4f,i==ELIOR?.45f:.06f,1);teinte(k,k,k,0,0,0);}else if(scene>=CUISINE){if(etat==REMONTE&&lampe<=0)continue;}else teinte(1,1,1,.02f+.08f*eclair*!in_,.015f+.09f*eclair*!in_,.02f+.12f*eclair*!in_);
		m=at(a->x,sol(a->x,a->z),a->z,a->a,taille(i));if(i==NIKO&&chat){m=at(a->x,0,a->z,a->a,1);teinte(1.35f,1.35f,1.35f,0,0,0);dessChat(&m,a);teinte(1,1,1,0,0,0);}else dessPerso(i,&m,&a->p,a->voile,a->peur>0?2:a->face?a->face:a->clin<0?1:0);}
	if(scene==LIEU)dessCreux();
	if(mir){                                                       // PROPOSITION : quelqu'un n'existe que dans le miroir
		float x=.75f,z=8.1f,y=sol(x,z);bool la=etape>=TABLE||vus!=7||etat==VIDE;if(etape>=TICTAC&&etat!=VIDE){z=5.4f;x=1.9f;y=sol(x,z);}if(etat==VIDE){z=tEtat<3.4f?8.1f:5.4f;x=tEtat<3.4f?.75f:1.9f;y=sol(x,z);}
		if(la){Pose p={0};p.ar[0]=p.ar[1]=.05f;p.hz=.24f;p.tx=.05f;teinte(0,0,0,.012f,.012f,.022f);m=at(x,y,z,atan2f(5.5f-x,3.4f-z),.95f);dessPerso(BLUE,&m,&p,0,0);}}
	teinte(1,1,1,0,0,0);}
static void scene3D(float iod){
	C3D_Mtx pr,vw,m;mir=false;Mtx_PerspStereoTilt(&pr,C3D_AngleFromDegrees(46),400.f/240,.12f,70,iod,3.2f,false);Mtx_LookAt(&vw,FVec3_New(cam.x,cam.y,cam.z),FVec3_New(cam.lx,cam.ly,cam.lz),FVec3_New(0,1,0),false);Mtx_Multiply(&VP,&pr,&vw);
	brume=scene==CAVE?0xFF0A0605:0xFF24170E;etat3D();C3D_FVUnifMtx4x4(GPU_VERTEX_SHADER,uVp,&VP);bool ouv=porteA>.02f,dehors=cam.z<-.1f||ouv,dedans=cam.z>-.1f||ouv;
	if(dehors){C3D_FVUnifSet(GPU_VERTEX_SHADER,uFog,0,0,0,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,0,0,0,0);lum(1,1,1,0);teinte(1,1,1,.16f*eclair,.19f*eclair,.28f*eclair);C3D_DepthTest(false,GPU_ALWAYS,GPU_WRITE_COLOR);C3D_CullFace(GPU_CULL_NONE);m=at(cam.x,cam.y-1,cam.z,0,1);dess(mCiel,&m);C3D_DepthTest(true,GPU_GREATER,GPU_WRITE_ALL);cullN();}
	mondeP(dehors,dedans);
	if(dedans&&miroirVu()){mir=true;cullN();mondeP(false,true);mir=false;cullN();}
	etatAlpha(false);lum(1,1,1,0);C3D_FVUnifSet(GPU_VERTEX_SHADER,uLcol,0,0,0,0);teinte(1,1,1,0,0,0);
	Mtx_Identity(&m);C3D_FVUnifMtx4x4(GPU_VERTEX_SHADER,uMdl,&m);buf(dyn[dynB]);if(nOmb)C3D_DrawArrays(GPU_TRIANGLES,0,nOmb);if(nAlp)C3D_DrawArrays(GPU_TRIANGLES,nOmb,nAlp);etatAlpha(true);if(nAdd&&etat!=VIDE&&ecoute<.3f)C3D_DrawArrays(GPU_TRIANGLES,nOmb+nAlp,nAdd);}

// ------------------------------------------------------------------ interface
#define CO(r,g,b,a) C2D_Color32(r,g,b,a)
enum{G_=0,C_=C2D_AlignCenter,D_=C2D_AlignRight};
static void txtF(C2D_Font fo,float x,float y,float s,u32 c,int al,float lw,const char*f,...){char b[400];va_list a;va_start(a,f);vsnprintf(b,400,f,a);va_end(a);C2D_Text t;C2D_TextFontParse(&t,fo,tbuf,b);C2D_TextOptimize(&t);if(lw>0)C2D_DrawText(&t,C2D_WithColor|C2D_WordWrap|al,x,y,.5f,s,s,c,lw);else C2D_DrawText(&t,C2D_WithColor|al,x,y,.5f,s,s,c);}
#define txt(...) txtF(police,__VA_ARGS__)
static void txtO(float x,float y,float s,u32 c,int al,const char*b){txt(x+1,y+1,s,CO(4,4,10,(c>>24)),al,0,"%s",b);txt(x,y,s,c,al,0,"%s",b);}
static void R_(float x,float y,float w,float h,u32 c){C2D_DrawRectSolid(x,y,.5f,w,h,c);}
static void cadre(float x,float y,float w,float h,u32 f,u32 b){R_(x,y,w,h,b);R_(x+1,y+1,w-2,h-2,f);}
#define OR_ CO(214,170,96,255)
#define PALE CO(232,226,214,255)
static void haut2D(void){
#ifdef VUE
	return;
#endif
	C3D_DepthTest(false,GPU_ALWAYS,GPU_WRITE_COLOR);C3D_AlphaTest(false,GPU_ALWAYS,0);C3D_AlphaBlend(GPU_BLEND_ADD,GPU_BLEND_ADD,GPU_SRC_ALPHA,GPU_ONE_MINUS_SRC_ALPHA,GPU_SRC_ALPHA,GPU_ONE_MINUS_SRC_ALPHA);
	const u32 N[4]={CO(222,170,112,255),CO(134,182,255,255),CO(120,214,160,255),CO(238,92,104,255)};
	if(etat==MENU){C2D_DrawRectangle(0,170,.5f,400,70,CO(4,5,12,0),CO(4,5,12,0),CO(4,5,12,220),CO(4,5,12,220));if(fmodf(temps,1.6f)<1.15f)txtO(200,196,.9f,PALE,C_,svOK&&sv.scene&&!sv.fini?"A : continuer     X : nouvelle partie":"A : commencer");txtO(6,222,.6f,CO(170,176,196,255),G_,"Un jeu de DidiKaria");txtO(394,222,.6f,CO(170,176,196,255),D_,"Démo " VERSION);R_(0,0,400,240,CO(2,2,6,255*clampf(1-tEtat/1.4f,0,1)));return;}
	if(etat==MICRO){R_(0,0,400,240,CO(2,2,6,150+40*clampf(tEtat,0,1)));txtO(200,84,1.05f,PALE,C_,"Ne fais aucun bruit.");txtO(200,114,.78f,CO(176,182,200,255),C_,"La maison écoute la pièce où tu es.");R_(0,0,400,240,CO(2,2,6,255*clampf(tEtat-3.4f,0,1)));return;}
	if(etat==NOIR){R_(0,0,400,240,CO(0,0,0,255));return;}
	if(etat==FIN){R_(0,0,400,240,CO(0,0,0,255));float a=clampf(tEtat/1.5f,0,1);txtF(titreF,200,34,1.35f,CO(238,92,104,255*a),C_,0,"Angel");txtF(titreF,200,74,.88f,CO(232,226,214,255*a),C_,0,"and the Stolen Voices");txt(200,124,.86f,CO(232,226,214,255*a),C_,0,etape>=FINI3?"Fin du chapitre 3 : La voix dans le couloir":etape>=FINI2?"Fin du chapitre 2 : Les portes menteuses":"Fin du chapitre 1 : Cinq couverts");txt(200,148,.72f,CO(176,182,200,255*a),C_,0,etape>=FINI3?"À suivre : le chapitre 4   (%d min %02d)":"(%d min %02d)",(int)tJeu/60,(int)tJeu%60);if(tEtat>2.5f)txt(200,196,.8f,PALE,C_,0,etape>=FINI3?"A : retour au début":etape>=FINI2?"A : commencer le chapitre 3":"A : commencer le chapitre 2");return;}
	if(etat==CARTE){R_(0,0,400,240,CO(0,0,0,255));float a=clampf(tEtat/.8f,0,1)*clampf((4.2f-tEtat)*2,0,1);txt(200,72,.9f,CO(214,170,96,255*a),C_,0,C3?"Chapitre 3":"Chapitre 2");txtF(titreF,200,98,1.15f,CO(232,226,214,255*a),C_,0,C3?"La voix dans le couloir":"Les portes menteuses");txt(200,146,.9f,CO(150,156,176,255*a),C_,0,C3?"22 h":"21 h");return;}
	if(etat==VIDE){if(tEtat>6.35f)R_(0,0,400,240,CO(0,0,0,255));else R_(0,0,400,240,CO(0,0,0,255*clampf(1-tEtat/1.5f,0,1)));return;}
	if(noir)R_(0,0,400,240,CO(0,0,0,255));
	if(etat==SILENCE)return;
	if(etat==TITRE){float a=clampf((tEtat-1.4f)/1.2f,0,1)*clampf(8.2f-tEtat,0,1);txtF(titreF,200,62,2.0f,CO(238,92,104,255*a),C_,0,"Angel");txtF(titreF,200,122,1.15f,CO(232,226,214,255*a),C_,0,"and the Stolen Voices");return;}
	if(etat==PHOTO){float t=tEtat-1.6f;float x=290,y=44;for(int i=0;i<4;i++)R_(x-12+i*2,y-12+i*2,120-i*4,132-i*4,i==1?CO(255,226,150,255):CO(196-i*18,146-i*14,62-i*8,255));
		C2D_Image im={&photoT,&(const Tex3DS_SubTexture){144,162,.21875f,.921875f,.78125f,.078125f+.2109375f}};C2D_DrawImageAt(im,x,y,.5f,NULL,96.f/144,108.f/162);
		if(phEtape==0&&t>=0){char k[2]={'3'-(int)t,0};txtO(200,150,2.4f,CO(255,244,226,255*(1-.6f*(t-(int)t))),C_,k);}else if(phEtape==0)txtO(200,200,.8f,PALE,C_,"Regarde l'appareil.");
		if(phEtape)R_(0,0,400,240,CO(255,255,250,255*clampf(1-(t-3)*1.1f,0,1)));return;}
	if(ecoute>.01f){R_(0,0,400,240,CO(2,3,10,150*ecoute));for(int i=0;i<4;i++)if(onde[i]>0){float q=(1-onde[i])*230+8;u32 c=CO(180,206,255,190*onde[i]*ecoute);for(int k=0;k<40;k++){float a=k*PI/20,b=(k+1)*PI/20;C2D_DrawLine(200+cosf(a)*q,105+sinf(a)*q*.62f,c,200+cosf(b)*q,105+sinf(b)*q*.62f,c,2,.5f);}}
		u32 c=CO(214,170,96,235*ecoute);C2D_DrawCircleSolid(200,99,.5f,13,c);C2D_DrawTriangle(200,99,c,189,134,c,211,134,c,.5f);u32 n=CO(6,6,14,255*ecoute);C2D_DrawCircleSolid(200,99,.5f,10,n);C2D_DrawTriangle(200,99,n,192,131,n,208,131,n,.5f);}
	if(etat==PASSE){R_(0,0,400,240,CO(0,0,0,255*clampf(tEtat/.45f,0,1)));return;}
	if(etat==REMONTE){if(tEtat>9.4f)R_(0,0,400,240,CO(0,0,0,255));return;}
	if(etat==CARNET){R_(0,0,400,240,CO(4,4,10,150));txtO(200,96,1.f,PALE,C_,"Le carnet");txtO(200,124,.72f,CO(176,182,200,255),C_,"A : refermer");return;}
	if(etat==CADRAN||etat==PIANO){cadre(50,8,300,24,CO(8,9,18,215),OR_);txt(200,10,.76f,PALE,C_,0,etat==PIANO?"Joue l'air au stylet, ou avec A.":"Tourne les cadrans, puis valide.");return;}
	if(etat==CROCHET){cadre(50,8,300,24,CO(8,9,18,215),OR_);txt(200,10,.76f,PALE,C_,0,G.fin>0?"La serrure s'ouvre.":"Soulève chaque goupille et écoute.");return;}
	if(cacheI>=0){for(int i=0;i<9;i++)R_(0,i*30-6,400,15,CO(5,4,8,246));R_(0,0,34,240,CO(5,4,8,255));R_(366,0,34,240,CO(5,4,8,255));}
	if(capT>0&&!noir&&etat==JEU&&!D.on){float k=clampf(capT*2,0,1);txtO(200,cacheI>=0?20:164,.84f,CO(240,224,190,255*k),C_,capS);}
	if(phoV>=0&&D.on&&photoT.data){float x=128,y=6;R_(0,0,400,240,CO(2,2,8,150));for(int i=0;i<4;i++)R_(x-10+i*2,y-4+i*2,164-i*4,150-i*4,i==1?CO(255,226,150,255):CO(196-i*18,146-i*14,62-i*8,255));C2D_Image im={&photoT,&(const Tex3DS_SubTexture){144,162,.21875f,.921875f,.78125f,.078125f+.2109375f}};C2D_DrawImageAt(im,x,y+2,.5f,NULL,144.f/144,138.f/162);
		if(phoV==1){float s=1+.03f*sinf(temps*.8f),X=x+121,Y=y+32;for(int i=0;i<5;i++){u32 o=CO(2,2,6,44+i*34);float r=(26-i*3)*s;C2D_DrawEllipseSolid(X-r*.72f,Y-r,.5f,r*1.44f,r*2,o);}for(int i=0;i<5;i++)R_(X-26+i*3,Y+18+i*4,(52-i*6)-(X+26-i*3>x+144?X+26-i*3-x-144:0),y+140-Y-18-i*4,CO(2,2,6,44+i*30));}if(!D.plein||D.pause>0)return;}
	if(etat==ENREG){R_(0,0,400,14,CO(0,0,0,255));R_(0,182,400,58,CO(4,4,10,200));txtO(200,188,1.0f,PALE,C_,"Dis « Personne ».");txtO(200,214,.60f,CO(176,182,200,255),C_,"Ta voix n'est ni sauvegardée, ni envoyée.");return;}
	if(etat==SOUFFLE){R_(0,0,400,14,CO(0,0,0,255));txtO(200,190,1.0f,PALE,C_,"Souffle sur la bougie.");if(soufT>7)txtO(200,214,.64f,CO(176,182,200,255),C_,"(Près du micro, sous l'écran du bas.)");return;}
	if(D.on){R_(0,0,400,14,CO(0,0,0,255));if(!D.plein||D.pause>0||D.att)R_(0,226,400,14,CO(0,0,0,255));}
	if(D.on&&D.plein&&D.pause<=0&&!D.att){bool q=D.qui>=0;cadre(6,162,388,72,CO(8,9,18,226),q?N[D.qui]:CO(92,96,116,255));if(D.qui<=-2){txt(18,164,.80f,CO(120,124,140,255),G_,0,"%s",D.qui==-2?"Une voix":D.qui==-3?"Voix de Niko":"Voix de Blue");txt(18,182,.78f,CO(240,238,234,255),G_,364,"%s",D.t);if(D.a>=D.n&&fmodf(temps,.8f)<.5f)C2D_DrawTriangle(378,225,OR_,388,225,OR_,383,231,OR_,.5f);return;}int n=D.a;if(n>D.n)n=D.n;while(n<D.n&&((u8)D.t[n]&0xC0)==0x80)n++;
		if(q)txt(18,164,.80f,N[D.qui],G_,0,"%s",NOM[D.qui]);txt(q?18:200,q?182:D.n>76?170:184,q&&D.n>68?.68f:.78f,q?CO(240,238,234,255):CO(184,190,208,255),q?G_:C_,364,"%.*s",n,D.t);if(D.a>=D.n&&fmodf(temps,.8f)<.5f)C2D_DrawTriangle(378,225,OR_,388,225,OR_,383,231,OR_,.5f);}
	if(etat==CHOIX){cadre(40,234-11-chN*29,320,11+chN*29,CO(8,9,18,232),N[NIKO]);if(chT==chS){char k[48];snprintf(k,48,"De quoi on parle ?   %d / 3",nSuj+1);cadre(100,234-39-chN*29,200,24,CO(8,9,18,232),N[NIKO]);txt(200,236-39-chN*29,.74f,PALE,C_,0,"%s",k);}for(int i=0;i<chN;i++){bool s=i==sel;R_(48,230-chN*29+i*29,304,26,s?CO(96,62,34,255):CO(24,24,38,255));txt(200,234-chN*29+i*29,.70f,s?CO(255,244,226,255):CO(180,182,196,255),C_,0,"%s",chT[i]);}}
	if(etat==JEU&&!D.on){if(inter&&!(cacheI>=0&&Ro.ph==2)){char b[48];snprintf(b,48,"A : %s",nomP(inter-1));float w=strlen(b)*8.3f+34;cadre(200-w/2,196,w,24,CO(8,9,18,226),OR_);txt(200,198,.82f,PALE,C_,0,"%s",b);}
		else if(tuto>0){txtO(200,212,.62f,CO(214,218,230,255*clampf(tuto,0,1)),C_,scene==AILE_O||(scene==LIEU&&ouest)?"X : changer de forme":scene?"L / R : tourner la caméra     B : marcher plus vite":"Pad circulaire : bouger     L / R : tourner la caméra");}}
	if(toast!=0){float k=clampf(fabsf(toast)*2,0,1);txtO(392,6,.75f,CO(240,224,190,255*k),D_,toast>0?"Partie sauvegardée":"Sauvegarde impossible");}
	if(etat==PAUSE){R_(0,0,400,240,CO(2,2,6,180));txt(200,76,1.5f,PALE,C_,0,"Pause");txt(200,126,.82f,CO(190,196,212,255),C_,0,"START : reprendre\nSELECT : revenir au début");}
	if(etat==FERME)R_(0,0,400,240,CO(0,0,0,255*clampf(tEtat/1.6f,0,1)));
	if(noirF>0)R_(0,0,400,240,CO(0,0,0,255*clampf(noirF,0,1)));}
static bool perf;static float ips=60;
static float lEch(void){return fminf(140/(L.x1-L.x0),160/(L.z1-L.z0));}
static float mx(float x){return scene==LIEU?122-(x-(L.x0+L.x1)*.5f)*lEch():scene==CUISINE?98-x*9.6f:scene==0?98-x*6.4f:98-x*12.6f;}
static float my(float z){if(scene==LIEU)return 110-(z-(L.z0+L.z1)*.5f)*lEch();if(scene==SALON)return 158-z*12.6f;if(AILE(scene))return 188-z*13.4f;return scene==CUISINE?188-z*9.6f:scene==CAVE?190-z*13.4f:scene?182-z*13.8f:30-(z+.3f)*12.0f;}
static void PT(float x,float z,float r,u32 c){C2D_DrawCircleSolid(mx(x),my(z),.5f,r,c);}
static void piece(float x0,float z0,float x1,float z1,u32 f,u32 b){cadre(mx(x1),my(z1),mx(x0)-mx(x1),my(z0)-my(z1),f,b);}
static float chH(void){return chN>3?38:54;}
static const char*butS(const char*s){static char b[64];const char*p=section(s);while(p&&*p&&*p!='['){int n=strcspn(p,"\n");const char*q=memchr(p,'|',n);if(q&&vraiS(p,q-p)){snprintf(b,64,"%.*s",(int)(p+n-q-1),q+1);return b;}p+=n;if(*p)p++;}return "...";}
static const char*but(void){static char b[64];if(etape>=BUFFET&&etape<=OUVRE&&(scene==ENTREE||scene==CUISINE||scene==LIEU))return D.on?"...":butS("buts1");if(C3)return D.on?"...":butS(duo3()?"buts_d":mq("c3_niko")?"buts_n":"buts_b");if(rodeur())return D.on?"...":butS(ouest?"buts_o":"buts_e");if(etape>=COUCHER)return D.on?"...":etape==CHAMBRE?"Première porte à gauche.":scene==AILE_E?F2(C_EA)&&F2(C_BLOQO)?"Une porte ouverte retient l'ouest.":F2(C_BLOQE)&&F2(C_WB)?"Va à l'horloge, au fond.":"Écoute les serrures.":F2(C_WB)&&F2(C_BLOQE)?"Une porte ouverte retient l'est.":F2(C_BLOQO)&&F2(C_EA)?"Va à l'horloge, au fond.":"Trouve la porte sans traces.";if(scene==SALON)return etape==SALLE&&!D.on?"Rejoins Blue près de la cheminée.":"...";if(etape>=DINER)return "À table.";if(scene==0)return "Frappe à la porte.";if(scene==CAVE)return porte==4?"Remonte.":"Prends une bouteille de vin.";
	if(etape==DEBUT){int n=__builtin_popcount(vus);if(n>=3)return "...";snprintf(b,64,"Regarde autour de toi.  %d / 3",n);return b;}
	if(etape==TABLE){int n=__builtin_popcount(taches&56);if(scene==1)return "Retourne à la cuisine.";if(n<3){snprintf(b,64,porte?"Pose tout sur la table.  %d / 3":"Mets la table.  %d / 3",n);return b;}return "Parle avec tout le monde.";}
	return etape==BUFFET?"Trouve la clé : écoute les serrures.":etape==TICTAC?"Suis le tic-tac.":etape==SERRURE?"Ouvre le coffre de l'horloge.":"Descends à la cave, par le couloir.";}
static int carBloc(const char*sec,bool ph,int de,bool des){const char*p=section(sec);int n=0,num=0;const u32 N[4]={CO(150,92,34,255),CO(40,84,170,255),CO(28,120,72,255),CO(170,30,46,255)};      // lignes vraies d'une section ; dessine celles de la page
	while(p&&*p&&*p!='['&&num<31){int l=strcspn(p,"\n");const char*q=memchr(p,'|',l);if(q&&(ph?notes>>num&1:vraiS(p,q-p))){int y=30+18*(n-de*10);if(des&&n/10==de){int m=p+l-q-1;if(ph){char w[16]={0};memcpy(w,p,q-p>15?15:q-p);int a=acteur(w);txt(61,y+1,.55f,a>=0?N[a]:CO(60,50,46,255),D_,0,"%s",w);txt(72,y+1,l-(q-p)>34?.50f:.55f,CO(52,42,44,255),G_,0,"%.*s",m,q+1);}else txt(24,y+1,m>44?.48f:.53f,CO(52,42,44,255),G_,0,"%.*s",m,q+1);}n++;}num++;p+=l;if(*p)p++;}return n;}
static int carN(int k){int n=k==0?carBloc("carnet",true,0,false):k==1?carBloc("indices",false,0,false):carBloc("poches",false,0,false);if(k==2&&papT())n++;return n?(n+9)/10:0;}
static int carPages(void){int n=carN(0)+carN(1)+carN(2);return n?n:1;}
static void pageCarnet(void){static const char*T[3]={"carnet","indices","poches"},*H[3]={"Phrases entendues","Indices","Dans les poches"};int k=0,p=carP;while(k<2&&p>=carN(k)){p-=carN(k);k++;}
	C2D_DrawRectSolid(0,0,.5f,320,240,CO(66,42,32,255));cadre(10,6,300,228,CO(236,226,202,255),CO(150,120,84,255));for(int i=0;i<11;i++)R_(18,45+i*18,284,1,CO(196,186,166,255));if(!k)R_(66,8,1,224,CO(214,150,140,255));
	txt(24,10,.6f,CO(150,60,50,255),G_,0,"%s",H[k]);int n=carBloc(T[k],!k,p,true);if(k==2&&papT()&&n/10==p)txt(24,31+18*(n-p*10),.53f,CO(150,60,50,255),G_,0,"Petits papiers trouvés : %d / %d",papT(),etape>=FINI2?24:12);
	txt(300,10,.6f,CO(150,120,84,255),D_,0,"A : refermer");if(carPages()>1)txt(300,214,.6f,CO(150,120,84,255),D_,0,"L / R : page %d / %d",carP+1,carPages());}
static void serrure2D(void){cadre(20,24,280,184,CO(96,74,40,255),CO(214,170,96,255));R_(24,28,272,176,CO(58,44,28,255));
	for(int i=0;i<4;i++){float x=32+i*64,y=178-G.h[i]*110;bool c=i==G.cur&&!G.mis[i];float tr=G.bon[i]&&!G.mis[i]?sinf(temps*60)*1.2f:0;R_(x+12,36,40,158,CO(28,22,18,255));
		for(int k=0;k<9;k++){float a=38+k*(y-22-38)/9;R_(x+22+(k&1)*8,a,8,2,CO(150,150,160,255));}
		R_(x+16+tr,y-22,32,44,G.mis[i]?CO(236,196,96,255):c?CO(206,190,160,255):CO(150,136,116,255));R_(x+16+tr,y-22,32,3,CO(255,236,190,255));C2D_DrawTriangle(x+16+tr,y+22,CO(120,96,60,255),x+48+tr,y+22,CO(120,96,60,255),x+32+tr,y+32,CO(120,96,60,255),.5f);if(c)R_(x+12,198,40,3,OR_);}
	txt(160,4,.66f,PALE,C_,0,"Soulève au stylet, lâche quand ça sonne.");txt(160,214,.6f,CO(170,176,196,255),C_,0,"Ou croix directionnelle, puis A.     B : arrêter");}
static void cadran2D(void){for(int i=0;i<Cd.n;i++){float x=cdX(i);bool c=i==Cd.cur;C2D_DrawTriangle(x-18,78,OR_,x+18,78,OR_,x,50,OR_,.5f);cadre(x-27,86,54,46,CO(236,226,202,255),c?OR_:CO(110,84,48,255));if(Cd.symb)txt(x,97,.86f,CO(52,34,30,255),C_,0,"%s",SYMB[Cd.v[i]]);else txt(x,89,1.5f,CO(52,34,30,255),C_,0,"%d",Cd.v[i]);C2D_DrawTriangle(x-18,140,OR_,x,168,OR_,x+18,140,OR_,.5f);if(c)R_(x-20,176,40,3,OR_);}
	cadre(12,196,144,32,CO(20,21,36,255),CO(60,64,84,255));txt(84,202,.8f,PALE,C_,0,"B : arrêter");cadre(164,196,144,32,CO(96,62,34,255),OR_);txt(236,202,.8f,PALE,C_,0,"A : valider");}
static void piano2D(void){static const char*N[8]={"do","ré","mi","fa","sol","la","si","do"};R_(4,44,312,150,CO(26,18,20,255));for(int i=0;i<8;i++){float x=8+i*38,a=Pi.ap[i];R_(x,50+a*4,36,138,CO(236-50*a,230-70*a,214-120*a,255));txt(x+18,158,.72f,CO(60,46,44,255),C_,0,"%s",N[i]);if(i==Pi.cur)R_(x+8,180,20,3,OR_);}for(int i=0;i<7;i++)if(i!=2&&i!=6)R_(8+i*38+26,50,22,78,CO(20,18,24,255));
	txt(160,10,.7f,PALE,C_,0,"Le piano");txt(160,206,.66f,CO(170,176,196,255),C_,0,"B, ou touche ici : se lever");}
static void bas2D(void){C2D_TargetClear(tB,CO(7,8,16,255));C2D_SceneBegin(tB);
	if(etat==MENU){txt(160,18,.95f,OR_,C_,0,"Commandes");static const char*T[6][2]={{"Pad circulaire","Bouger"},{"L / R","Tourner la caméra"},{"A (ou écran tactile)","Agir, parler"},{"B (maintenir)","Marcher plus vite"},{"SELECT","Demander de l'aide"},{"START","Pause"}};
		for(int i=0;i<6;i++){float y=46+i*22;R_(16,y,288,21,i&1?CO(14,15,27,255):CO(20,21,36,255));txt(24,y+2,.74f,OR_,G_,0,"%s",T[i][0]);txt(296,y+2,.74f,PALE,D_,0,"%s",T[i][1]);}
		txt(160,184,.62f,CO(170,176,196,255),C_,0,"Joue avec un casque, dans une pièce calme.");if(!sonOK)txt(160,214,.52f,CO(255,190,90,255),C_,0,"Pas de son : Rosalina, Miscellaneous options, Dump DSP firmware");return;}
	if(etat==MICRO){float k=clampf(micNiv*14,0,1);R_(40,112,240,12,CO(20,21,36,255));R_(40,112,240*k,12,OR_);txt(160,136,.7f,CO(150,156,176,255),C_,0,micOK?"Le micro reste toujours actif.":"Micro introuvable : la partie commence quand même.");return;}
	if(etat==NOIR||etat==FERME||etat==VIDE||etat==FIN||etat==PASSE||etat==REMONTE||etat==TITRE||etat==CARTE||(noir&&etat==JEU))return;
	if(etat==PHOTO){txt(160,96,.9f,PALE,C_,0,phEtape?"C'est dans la boîte.":"Regarde l'appareil.");txt(160,128,.62f,CO(150,156,176,255),C_,0,camOK||phEtape?"La photo reste sur ta carte SD.\nElle n'est jamais envoyée.":"Caméra introuvable : la photo se fait quand même.");return;}
	if(etat==SILENCE){static const float P[5][2]={{160,70},{250,96},{74,120},{160,132},{160,186}};for(int i=0;i<5;i++)if(Z.onde[i]>0){float a=Z.onde[i],q=10+(1-a)*(i==4?46:28);C2D_DrawCircleSolid(P[i][0],P[i][1],.5f,q,CO(150,170,214,46*a));}
		txt(160,10,.64f,CO(150,156,176,255),C_,0,"Garde le silence. Compte les respirations.");float k=clampf(micNiv*14,0,1);R_(100,226,120,5,CO(20,21,36,255));R_(100,226,120*k,5,bruitT>0?CO(238,92,104,255):OR_);return;}
	if(etat==CARNET){pageCarnet();return;}if(etat==CROCHET){serrure2D();return;}if(etat==CADRAN){cadran2D();return;}if(etat==PIANO){piano2D();return;}if(etat==ENREG){float k=clampf(micNiv*8,0,1);u32 l=CO(230,190,110,255);C2D_DrawCircleSolid(160,104,.5f,46,CO(60,42,30,255));C2D_DrawCircleSolid(160,104,.5f,40,CO(20,14,12,255));C2D_DrawCircleSolid(160,104,.5f,10+28*k,l);C2D_DrawCircleSolid(160,104,.5f,6,CO(20,14,12,255));txt(160,20,.8f,PALE,C_,0,recN>0?"L'aiguille descend.":"Le rouleau tourne.");R_(60,196,200,8,CO(20,21,36,255));R_(60,196,200.f*recN/RECM,8,OR_);return;}if(etat==SOUFFLE){float k=clampf(micNiv*8,0,1),f=(1-k*.7f)*(1+.08f*sinf(temps*13)),X=160+k*18*sinf(temps*31);cadre(148,120,24,84,CO(236,228,206,255),CO(150,130,100,255));C2D_DrawEllipseSolid(X-11,116-52*f,.5f,22,52*f,CO(255,170,60,230));C2D_DrawEllipseSolid(X-6,112-32*f,.5f,12,30*f,CO(255,240,170,255));txt(160,14,.8f,PALE,C_,0,"Souffle !");R_(60,216,200,8,CO(20,21,36,255));R_(60,216,200*k,8,OR_);return;}
	if(etat==CHOIX){for(int i=0;i<chN;i++){float h=chH();cadre(16,42+i*h,288,h-6,i==sel?CO(96,62,34,255):CO(20,21,36,255),OR_);txt(160,42+i*h+(h-30)*.5f,.82f,PALE,C_,0,"%s",chT[i]);}return;}
	u32 t=CO(116,124,152,255),f=CO(18,20,36,255);                  // plan dessiné
	u32 sb=CO(34,30,46,255);
	if(scene==CUISINE){piece(-1,.3f,1,5.2f,f,t);piece(-4.5f,5.2f,4.5f,11.1f,f,t);piece(-4.5f,11.1f,4.5f,18,f,t);R_(mx(1)+1,my(5.2f)-1,17,2,f);R_(mx(1.5f),my(11.1f)-1,28,2,f);piece(-4.5f,5.3f,-3.9f,10.95f,sb,t);piece(3.9f,5.3f,4.5f,10.95f,sb,t);piece(-.9f,7.95f,.9f,8.95f,sb,t);piece(-.72f,13,.72f,15.5f,sb,t);piece(-1.2f,17.4f,1.2f,18,etape==BUFFET?OR_:sb,t);R_(mx(1)-1,my(3.1f),3,10,etape>=OUVRE?OR_:t);R_(mx(.6f),my(.3f)-2,12,3,t);}
	else if(scene==CAVE){piece(-1,0,1,3.5f,f,t);piece(-4,3.5f,4,12,f,t);R_(mx(1)+1,my(3.5f)-1,24,2,f);for(int i=0;i<3;i++)piece(-4,4.5f+i*1.95f,-3.55f,6.3f+i*1.95f,sb,t);for(int i=0;i<2;i++)piece(3.55f,4.5f+i*2,4,6.3f+i*2,sb,t);piece(2.05f,9.75f,3.85f,10.2f,sb,t);piece(-.2f,8.3f,.2f,8.7f,sb,t);}
	else if(AILE(scene)){piece(-1.25f,.3f,1.25f,12.8f,f,t);piece(-.35f,12.3f,.35f,12.8f,sb,OR_);static const float PO[4][2]={{1,3.5f},{-1,5.5f},{1,7.5f},{-1,9.5f}};
		for(int k=0;k<4;k++){float x=mx(PO[k][0]*1.25f),y=my(PO[k][1]);bool o=scene==AILE_E?k==0&&F2(C_EA):k==1&&F2(C_WB);R_(x-2,y-6,4,12,o?PALE:OR_);
			if(scene==AILE_O&&k){float q=PO[k][0]>0?x-22:x+14;u32 c=CO(168,120,255,150+60*sinf(temps*2.2f+k));R_(q,y-1,8,7,c);for(int i=0;i<4;i++)R_(q+i*2.2f,y-7+(i==0||i==3),1.5f,6,c);R_(q-2,y+1,2,3,c);}}
		if(scene==AILE_O){cadre(4,72,46,62,CO(40,26,54,255),CO(168,120,255,255));txt(27,80,.95f,PALE,C_,0,"X");txt(27,106,.5f,CO(214,196,240,255),C_,0,"Changer");}}
	else if(scene==LIEU){piece(L.x0,L.z0,L.x1,L.z1,f,t);for(int i=0;i<L.nx;i++)piece(fmaxf(L.x[i][0]+.24f,L.x0),fmaxf(L.x[i][1]+.24f,L.z0),fminf(L.x[i][2]-.24f,L.x1),fminf(L.x[i][3]-.24f,L.z1),sb,t);
		for(int i=0;i<L.np;i++){float x=mx(L.p[i].x),y=my(L.p[i].z);bool h=fabsf(sinf(L.p[i].ry))<.5f;u32 c=vrai(L.p[i].c)?OR_:CO(150,70,70,255);if(h)R_(x-7,y-2,14,4,c);else R_(x-2,y-7,4,14,c);}
		if(L.aK){float x=mx(L.k[2]),y=my(L.k[4]);C2D_DrawCircleSolid(x,y,.5f,4.5f,PALE);C2D_DrawCircleSolid(x,y,.5f,3,sb);}
		for(int i=0;i<L.no;i++)if(vrai(L.o[i].c)){char k[16];snprintf(k,16,"v_%.11s",L.o[i].id);float x=mx(L.o[i].lx),y=my(L.o[i].lz);if(L.o[i].oeil&&ouest&&!mq(k)){u32 c=CO(168,120,255,150+60*sinf(temps*2.2f+i));R_(x-4,y-1,8,6,c);for(int q=0;q<4;q++)R_(x-4+q*2.2f,y-6+(q==0||q==3),1.5f,6,c);}else if(mq(k))C2D_DrawCircleSolid(x,y,.5f,1.6f,CO(120,110,96,255));}
		if(C3&&(duo3()||(moi==NIKO?mq("c3_chat"):mq("sait_av")))){u32 c=avT>0||chat?CO(170,210,255,255):CO(90,130,220,255);cadre(2,72,48,62,CO(20,28,60,255),c);txt(26,80,.95f,PALE,C_,0,"X");txt(26,106,.5f,CO(206,220,250,255),C_,0,duo3()?"Pouvoir":moi==NIKO?(chat?"Niko":"Chat"):"Avant");if(avT>0)R_(5,130,42*avT/9,2,PALE);}
		else if(etape>=AILES&&etape<FINI2&&ouest){cadre(2,72,44,62,CO(40,26,54,255),CO(168,120,255,255));txt(24,80,.95f,PALE,C_,0,"X");txt(24,106,.5f,CO(214,196,240,255),C_,0,"Changer");}}
	else if(scene==BIBLIO){float y0=150,y1=40;cadre(28,y1,68,y0-y1,f,t);cadre(100,y1,68,y0-y1,f,t);R_(96,y1+36,4,34,rayB>0?t:OR_);}
	else if(scene==SALON){piece(-4,.3f,4,7.3f,f,t);piece(-1.05f,6.45f,1.05f,7.3f,etape==SALLE?CO(96,62,34,255):sb,OR_);piece(-3.6f,2.6f,-2.75f,4.6f,sb,t);piece(2.5f,4.4f,3.4f,5.4f,sb,t);piece(-2.25f,3.15f,-1.65f,4.05f,sb,t);piece(3.6f,1.25f,4,2.95f,sb,t);R_(mx(.5f),my(.3f)-2,13,3,t);}
	else if(scene){cadre(98-76,182-152,152,152,f,t);cadre(98-20,30,40,70,CO(34,30,46,255),t);for(int i=1;i<9;i++)R_(78,30+i*7.6f,40,1,t);R_(86,181,24,2,OR_);R_(98+25,30,26,2,f);R_(98-51,30,26,2,f);
		cadre(98+66,182-69,9,16,f,!(vus&1)||etape==TICTAC||etape==SERRURE?OR_:t);R_(98-76,182-76,3,28,!(vus&2)?OR_:t);R_(98-70,179,20,3,!(vus&4)?OR_:t);}
	else{cadre(42,12,112,18,CO(34,30,46,255),t);R_(86,28,24,3,OR_);R_(54,30,88,158,f);R_(88,30,20,158,CO(32,33,48,255));R_(42,188,112,2,t);cadre(84,30,28,28,CO(46,47,64,255),t);}
	if(scene!=BIBLIO)for(int i=0;i<4;i++)if((ac[i].la||(cacheI>=0&&(i==moi||i==lui)))&&(scene==1?ac[i].z<10.8f:1)){const u32 N[4]={CO(255,214,150,255),CO(134,182,255,255),CO(120,214,160,255),CO(238,92,104,255)};PT(ac[i].x,ac[i].z,i!=moi?3.2f:4,N[i]);}
	if(scene!=BIBLIO){float a=ac[moi].a,x=mx(ac[moi].x),y=my(ac[moi].z);C2D_DrawTriangle(x-sinf(a)*9,y-cosf(a)*9,OR_,x-cosf(a)*3.5f,y+sinf(a)*3.5f,OR_,x+cosf(a)*3.5f,y-sinf(a)*3.5f,OR_,.5f);}
	cadre(198,30,110,96,inter&&!D.on?CO(96,62,34,255):CO(16,17,30,255),inter||D.on?OR_:CO(60,64,84,255));txt(253,66,.9f,inter||D.on?PALE:CO(90,94,114,255),C_,0,D.on?"Suite":inter?"Agir":"...");
	if(scene==LIEU)txt(253,aideOK()?133:138,strlen(L.nom)>19?.48f:strlen(L.nom)>15?.54f:.66f,OR_,C_,0,"%s",L.nom);else txt(253,aideOK()?131:137,scene==CUISINE&&ac[NIKO].z>=11.1f?.64f:.8f,OR_,C_,0,scene==0?"Le perron":scene==1?"L'entrée":scene==CAVE?"La cave":scene==SALON?"Le salon":scene==AILE_E?"L'aile est":scene==AILE_O?"L'aile ouest":scene==BIBLIO?"Bibliothèque":ac[NIKO].z<5.2f?"Le couloir":ac[NIKO].z<11.1f?"La cuisine":"La salle à manger");if(perf)txt(253,158,.55f,CO(140,255,170,255),C_,0,"%.0f images/s\nCPU %.1f  GPU %.1f ms",ips,C3D_GetProcessingTime(),C3D_GetDrawingTime());else if(aideOK()){char k[40];if(C3)snprintf(k,40,"SELECT : réfléchir");else snprintf(k,40,"SELECT : %s",NOM[lui]);cadre(198,154,110,17,CO(16,17,30,255),CO(60,64,84,255));txt(253,154,.55f,PALE,C_,0,"%s",k);}else txt(253,156,.6f,CO(150,156,176,255),C_,0,"START : pause");if(crOuvert){cadre(198,174,110,25,noteT>0?CO(96,62,34,255):CO(236,226,202,255),OR_);txt(253,177,.72f,noteT>0?PALE:CO(70,46,36,255),C_,0,noteT>0?"Noté.":"Y : carnet");}
	if((scene==CAVE||rodeur())&&micOK){float k=clampf(micNiv*14,0,1);R_(198,14,110,8,CO(20,21,36,255));R_(198,14,110*k,8,bruitT>(scene==CAVE?4:0)?CO(238,92,104,255):OR_);}
	cadre(12,204,296,26,CO(16,17,30,255),CO(60,64,84,255));txt(160,208,.76f,PALE,C_,0,"%s",but());}

#ifdef AUTOTEST
static int rCh;static const char*rS;
static const char*corDe(const char*r){static const char*T[][2]={{"e_at","e_c2"},{"e_de","e_c2"},{"e_c2","e_c2"},{"o_ob","o_c2"},{"o_vi","o_c2"},{"o_c2","o_c2"}};for(int i=0;i<6;i++)if(!strcmp(T[i][0],r))return T[i][1];return *r=='e'?"e_c1":r[0]=='o'&&r[1]=='_'?"o_c1":"c_srv";}
static bool versPt(float X,float Z,float tol){static u8 g[130][60];static short q[7800][2];const float st=.12f;int nx=(L.x1-L.x0)/st,nz=(L.z1-L.z0)/st;if(nx>59)nx=59;if(nz>129)nz=129;Acteur*n=&ac[moi];if(hypotf(n->x-X,n->z-Z)<tol)return true;
	memset(g,0,sizeof g);int a=(X-L.x0)/st+.5f,b=(Z-L.z0)/st+.5f,d=0,f=0;for(int R=0;R<6&&!f;R++)for(int i=-R;i<=R;i++)for(int j=-R;j<=R;j++){int u=a+i,v=b+j;if(u<0||v<0||u>nx||v>nz||g[v][u]||!lLibre(L.x0+u*st,L.z0+v*st))continue;g[v][u]=5;q[f][0]=u;q[f++][1]=v;}      // du but vers nous
	int px=(n->x-L.x0)/st+.5f,pz=(n->z-L.z0)/st+.5f;static const int D4[8][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,1},{1,-1},{-1,-1}};bool ok=false;float tx=X,tz=Z;while(d<f){int u=q[d][0],v=q[d++][1];if(abs(u-px)<=1&&abs(v-pz)<=1){int U=u,V=v;for(int k=0;k<2&&g[V][U]<5;k++){int h=g[V][U]-1;U-=D4[h][0];V-=D4[h][1];}tx=L.x0+U*st;tz=L.z0+V*st;ok=true;break;}for(int k=0;k<4;k++){int A=u+D4[k][0],B=v+D4[k][1];if(A<0||B<0||A>nx||B>nz||g[B][A]||!lLibre(L.x0+A*st,L.z0+B*st))continue;g[B][A]=k+1;q[f][0]=A;q[f++][1]=B;}}
	static float bl;static float ox,oz;if(fabsf(ox-n->x)+fabsf(oz-n->z)<.003f)bl+=1/30.f;else bl=0;ox=n->x;oz=n->z;if(!ok||bl>3){J("BLOQUE %s vers %.2f %.2f depuis %.2f %.2f chemin %d",L.id,X,Z,n->x,n->z,ok);bl=0;}
	float dx=tx-n->x,dz=tz-n->z,l=hypotf(dx,dz)+.001f;if(l<.02f){dx=X-n->x;dz=Z-n->z;l=hypotf(dx,dz)+.001f;}E.x=dx/l;E.z=dz/l;E.court=Ro.ph==1||mq("leurre")||(AUTOTEST==6&&nPris<2&&!strcmp(L.id,"d_cou"));return false;}
static const char*papa3(const char*r){static const char*T[][2]={{"b_ver","b_cou"},{"b_gri","b_cou"},{"b_fon","b_cou"},{"b_bua","b_cou"},{"b_cou","b_por"},{"b_por","b_jar"},{"n_co2","n_l1"},{"n_l1","n_l2"},{"n_l2","n_l3"},{"n_l3","n_cel"},{"n_cel","n_co4"},{"n_co4","b_jar"},{"d_fum","d_cou"},{"d_bil","d_cou"},{"d_tel","d_cou"},{"d_pho","d_cou"},{"d_hot","d_cou"},{"d_esc","d_cou"},{"d_ser","d_cou"},{"d_arg","d_cou"},{"d_k1","d_arg"},{"n_ma","n_co2"},{"n_co1","n_co2"},{"n_ve","n_co1"},{"n_mur","n_co1"}};for(int i=0;i<(int)(sizeof T/sizeof*T);i++)if(!strcmp(T[i][0],r))return T[i][1];return "";}
static void robot3(void){                                          // chapitre 3 : « ^ » avant l'objet : regarder comme avant
	static const char*B[]={"b_cou:b_cloison","b_cou:b_plaque","b_ver:*","b_gri:*","b_fon:b_nuit","b_fon:b_armoire","b_cou:b_cloison","b_cou:#port","b_bua:*","b_ver:^b_pend","b_gri:^b_lits","b_gri:^b_glace","b_cou:^b_plaque","b_bua:b_coffret","b_por:*","b_por:b_jarf","b_por:b_pt3","b_por:b_pt1","b_por:b_pt6","b_por:b_pt0","b_por:b_pt5","b_por:b_pt2","b_jar:*","b_por:b_drap",
		"b_cou:b_cloison","b_cou:b_cloison","b_cou:b_cloison","b_cou:b_cloison","b_jar:b_font","b_jar:^b_st0","b_jar:^b_st1","b_jar:^b_st2","b_jar:^b_st3","b_jar:!","b_jar:^b_banc",
		"n_mur:n_cloison","n_mur:n_briques","n_mur:#g","n_mur:*","n_mur:n_cloison","n_mur:#g","n_co1:*","n_ve:*","n_co2:#jar","n_ma:*","n_ve:n_casier","n_ma:n_roues","n_ma:n_lev0","n_ma:n_lev1","n_ma:n_lev3","n_ma:n_lev0","n_ma:n_lev2","n_l1:*","n_l1:#dd","n_l1:#dg","n_cel:n_bulb","n_cel:#co4","n_cel:n_plan","n_cel:n_van0","n_cel:n_van0","n_cel:n_van1","n_cel:n_van1","n_cel:n_van2","n_cel:n_van2","n_co4:*","b_jar:*",
		"d_ser:#cou","d_ser:d_caisse","d_ser:*","d_ser:#cou","d_ser:^d_osier","d_ser:~d_chat","d_cou:#arg","d_cou:#pho","d_fum:*","d_fum:d_fau","d_fum:~d_haut","d_fum:^d_chem","d_bil:*","d_bil:^d_ardoise","d_bil:d_b3","d_bil:d_b0","d_bil:d_b1","d_bil:d_b2","d_bil:d_b3","d_bil:d_b4","d_tel:*","d_arg:d_vitr","d_arg:^d_vitr","d_arg:*","d_k1:#pho","d_pho:d_phono","d_pho:*","d_pho:#cou","d_hot:*","d_hot:^d_faut","d_hot:d_livre","d_pho:d_phono","d_pho:d_phono","d_tel:?d_stand","d_tel:d_stand","d_esc:*"};
	static int b;static float att;if(b>=(int)(sizeof B/sizeof*B)||mueT>0||(att-=1/30.f)>0)return;
#ifdef DEPART
	if(DEPART==601&&b<35)b=35;
	if(DEPART==602&&b<52)b=52;
	if(DEPART==603&&b<22)b=22;
	if(DEPART==604&&b<66)b=66;if(DEPART==606&&b<66){while(strcmp(B[b],"d_hot:d_livre"))b++;b++;}
	if(DEPART==605&&b<52)b=52;
#endif
	if(cacheI>=0){if(Ro.ph==3||Ro.ph==0){E.ok=true;att=1;}return;}if(Ro.ph==1&&L.nc){LCache*c=&L.c[0];static int qui;if(AUTOTEST!=6||(qui++,false)||nPris>1){if(versPt(c->x,c->z,.2f)&&inter>=1201&&inter<1300)E.ok=true;return;}}
	const char*g=B[b];if(duo3()&&*g!='d'){b++;return;}if(moi==NIKO&&*g=='b'&&strcmp(g,"b_jar:*")){b++;return;}char room[12],ob[16];const char*k=strchr(g,':');snprintf(room,12,"%.*s",(int)(k-g),g);snprintf(ob,16,"%s",k+1);
	if(strcmp(room,L.id)){char ch[8][10];int n=0;const char*r=room;for(;*r&&n<8;r=papa3(r)){snprintf(ch[n++],10,"%s",r);if(!strcmp(r,L.id))break;}const char*v=n&&!strcmp(ch[n-1],L.id)?ch[n-2]:papa3(L.id);int P=-1,l=strlen(v);for(int i=0;i<L.np;i++)if(!strncmp(L.p[i].vers,v,l)&&L.p[i].vers[l]==':')P=i;
		if(P<0){J("PAS DE PORTE %s -> %s",L.id,room);att=2;return;}if(moi==NIKO&&!chat&&mq("c3_chat")&&(!duo3()||(*L.id=='d'&&!strcmp(L.p[P].id,"g")))){rS="#n";toucheX();att=1.3f;return;}if(duo3()&&chat&&L.h>1.6f&&strcmp(L.p[P].id,"g")){rS="#n";toucheX();att=1.3f;return;}if(duo3()&&moi==BLUE&&!strcmp(L.p[P].id,"g")){rS="#n";toucheX();att=1.3f;return;}if(versPt(L.p[P].x+sinf(L.p[P].ry)*.5f,L.p[P].z+cosf(L.p[P].ry)*.5f,.14f)){if(inter==1001+P){E.ok=true;att=.6f;if(!vrai(L.p[P].c)){J("PORTE FERMEE %s",L.p[P].id);att=2;}}else{J("PAS D'ACTION porte %s inter %d",L.p[P].id,inter);att=1;}}return;}
	if(*ob=='!'){static const char*S[4]={"st0_2","st1_1","st2_3","st3_0"};for(int i=0;i<4;i++)if(!mq(S[i])&&!mq("grille3")){snprintf(ob,16,"b_st%d",i);if(avT>0){toucheX();return;}for(int q=0;q<L.no;q++)if(!strcmp(L.o[q].id,ob)){if(inter==1101+q||versPt(L.o[q].x,L.o[q].z,.16f)){if(inter==1101+q)E.ok=true;att=.5f;}return;}}b++;return;}
	if(*ob=='*'){for(int i=0;i<L.no;i++){char v[16];snprintf(v,16,"v_%.11s",L.o[i].id);if(!mq(v)&&vrai(L.o[i].c)&&strncmp(L.o[i].id,"n_lev",5)){snprintf(ob,16,"%s",L.o[i].id);break;}}if(*ob=='*'){J("vu tout %s t %.0f",L.id,tJeu);b++;return;}}
	if(*ob=='#'){for(int i=0;i<L.np;i++)if(!strcmp(L.p[i].id,ob+1)){if(versPt(L.p[i].x+sinf(L.p[i].ry)*.5f,L.p[i].z+cosf(L.p[i].ry)*.5f,.14f)){if(inter==1001+i){E.ok=true;att=.6f;b++;}else{J("PAS D'ACTION porte %s inter %d",ob,inter);att=1;}}return;}J("porte inconnue %s",ob);b++;return;}
	bool av=*ob=='^',ct=*ob=='~',fx=*ob=='?';const char*o_=ob+(av||ct||fx);if(ct?!chat:(moi==NIKO&&chat&&L.h>1.6f)){rS="#n";toucheX();att=1.3f;return;}
	for(int i=0;i<L.no;i++)if(!strcmp(L.o[i].id,o_)){if(inter==1101+i||versPt(L.o[i].x,L.o[i].z,.16f)){E.x=E.z=0;if(inter==1101+i){if(av&&avT<2){rS="#a";toucheX();att=duo3()?1.2f:.5f;return;}E.ok=true;att=.4f;if(!strcmp(o_,"b_cloison"))rS=mq("appel2")?"ap_vrai":mq("appel1")?"ap_tait2":"ap_tait1";if(!strncmp(o_,"n_lev",5)){static char s[10];snprintf(s,10,"n_tire%c",o_[5]);rS=s;}if(!strcmp(o_,"d_stand"))rS=fx?"d_tu_non":"d_tu_oui";if(strcmp(k+1,"*"))b++;}else{J("PAS D'ACTION objet %s inter %d",ob,inter);att=1;}}return;}J("objet inconnu %s",ob);b++;}
static void robotL(void){                                          // buts : « pièce:objet », « pièce:* » tout voir, « pièce:#porte », « :#d » changer de duo, « :#k » horloge, « :#f » « :#m » forme
	static const char*B[]={"c_srv:*","bureau:*","musique:*","toilette:*","c_srv:#office","office:*","musique:mus_piano","toilette:toi_glace","c_srv:#entree",
		"e_c1:*","e_c1:#bleue","e_ch:*","e_bn:*","e_li:e_linge","e_li:*","e_li:e_monte","e_bn:e_bain","e_c1:#d",
		"o_c1:*","o_c1:#blanche","o_ch:*","o_cu:*","o_c1:#f","o_ga:o_arm","o_ga:#m","o_ga:o_arm","o_ga:o_monte","o_ga:o_monte","o_ga:*","o_c1:#d",
		"e_li:e_monte","e_c1:#bleue","e_at:*","e_at:e_manneq","e_c2:#deb","e_de:*","e_li:e_monte","e_c1:#d",
		"o_ga:o_monte","o_c1:#blanche","o_ob:*","o_c2:#m","o_c2:#vide","o_vi:#f","o_vi:*","o_vi:o_chaise","o_c2:#k","o_ga:o_monte","o_c1:#d","e_li:e_monte","e_c2:#k"};
	static int b;static float att;if(b>=(int)(sizeof B/sizeof*B))return;if(etape>=COUCHER&&b<9)b=9;
#ifdef DEPART
	if(DEPART==400&&b<13)b=13;
#endif
	if(mueT>0)return;if((att-=1/30.f)>0)return;
	if(cacheI>=0){if(Ro.ph==3||Ro.ph==0){E.ok=true;att=1;}return;}if(Ro.ph==1&&L.nc){LCache*c=&L.c[0];static int qui;if(AUTOTEST!=6||(qui++,false)||nPris>1||!mq("rode")){if(versPt(c->x,c->z,.2f)&&inter>=1201&&inter<1300)E.ok=true;return;}}
	char room[12],ob[16];const char*k=strchr(B[b],':');snprintf(room,12,"%.*s",(int)(k-B[b]),B[b]);snprintf(ob,16,"%s",k+1);
	if(strcmp(room,L.id)){const char*ic=corDe(L.id),*tc=corDe(room);int P=-1;bool enC=!strcmp(L.id,ic);for(int i=0;i<L.np;i++){if(!enC){if(L.p[i].vers[0]=='<'||!strncmp(L.p[i].vers,ic,strlen(ic)))P=i;}else if(strcmp(ic,tc)){if(!strcmp(L.p[i].id,"bleue")||!strcmp(L.p[i].id,"blanche")||(!strcmp(L.p[i].id,"s")&&!strncmp(L.p[i].vers,tc,4)))P=i;}else if(!strncmp(versP(i),room,strlen(room))&&versP(i)[strlen(room)]==':')P=i;}
		if(P<0){J("PAS DE PORTE %s -> %s",L.id,room);att=2;return;}rS="#o";float X=L.p[P].x+sinf(L.p[P].ry)*.55f,Z=L.p[P].z+cosf(L.p[P].ry)*.55f;if(versPt(X,Z,.14f)){if(inter==1001+P){E.ok=true;att=.6f;}else{J("PAS D'ACTION porte %s inter %d",L.p[P].id,inter);att=1;}}return;}
	if(*ob=='*'){for(int i=0;i<L.no;i++){char v[16];snprintf(v,16,"v_%.11s",L.o[i].id);if(!mq(v)&&vrai(L.o[i].c)){snprintf(ob,16,"%s",L.o[i].id);break;}}if(*ob=='*'){J("vu tout %s t %.0f",L.id,tJeu);b++;return;}}
	if(*ob=='#'){if(ob[1]=='f'&&!ob[2]){if(!femme){mueB=true;mueT=1.1f;}b++;return;}if(ob[1]=='m'&&!ob[2]){if(femme){mueB=false;mueT=1.1f;}b++;return;}
		if((ob[1]=='d'||ob[1]=='k')&&!ob[2]){rS=ob[1]=='k'?"-":"#d";if(versPt(L.k[0],L.k[1],.2f)){if(inter==1301){E.ok=true;att=.6f;J("horloge t %.0f",tJeu);b++;}else{J("PAS D'ACTION horloge %d",inter);att=1;}}return;}
		for(int i=0;i<L.np;i++)if(!strcmp(L.p[i].id,ob+1)){if(versPt(L.p[i].x+sinf(L.p[i].ry)*.55f,L.p[i].z+cosf(L.p[i].ry)*.55f,.14f)){if(inter==1001+i){E.ok=true;att=.6f;b++;}else{J("PAS D'ACTION porte %s inter %d",ob,inter);att=1;}}return;}J("porte inconnue %s",ob);b++;return;}
	for(int i=0;i<L.no;i++)if(!strcmp(L.o[i].id,ob)){if(inter==1101+i||versPt(L.o[i].x,L.o[i].z,.16f)){E.x=E.z=0;if(inter==1101+i){E.ok=true;att=.4f;if(strcmp(k+1,"*"))b++;}else{J("PAS D'ACTION objet %s inter %d",ob,inter);att=1;}}return;}J("objet inconnu %s",ob);b++;}
static void robot(void){static float t;t+=1/30.f;                   // joue tout seul du début à la fin
	if(D.on&&etat==JEU){E.ok=D.plein&&D.a>=D.n+(AUTOTEST==3?6:22);return;}if(etat==CADRAN){for(int i=0;i<Cd.n;i++)Cd.v[i]=Cd.rep[i]-(Cd.symb?'1':'0');E.ok=tEtat>1.2f;return;}if(etat==PIANO){static float w;if((w+=1/30.f)>.5f&&tEtat>1){static int k;w=0;int n=strlen(Pi.rep);if(tEtat<1.6f)k=0;joueP(Pi.rep[k%n]-'1');k++;}return;}if(etat==CHOIX){if(chT==(const char**)chGp){sel=0;for(int i=0;i<chN;i++)if((rS&&!strcmp(chGs[i],rS))||!strcmp(chGs[i],"d_choix"))sel=i;E.ok=tEtat>.8f;return;}if(chT==chP){sel=0;for(int i=0;i<chN;i++)if(chA[i]==rCh)sel=i;E.ok=tEtat>1;return;}sel=chT==CHC?0:chT==chS?(AUTOTEST&1?0:chN-1):AUTOTEST%3;E.ok=tEtat>1.5f;return;}if(etat==SILENCE)return;if(etat==CARNET){E.ok=tEtat>3;return;}
	if(etat==CROCHET){if(tEtat>1&&G.fin<=0){static float w;if(G.bon[G.cur]){if((w+=1/30.f)>.4f){w=0;gLache(G.cur);}}else gBouge(G.cur,G.h[G.cur]+.012f);}return;}
	if(etat!=JEU){E.ok=etat==MENU&&tEtat>2.5f;return;}
	static int e;
#ifdef DEPART
	
#endif
	static const struct{float x,z;int a,sc,ch;const char*s;}C[]={{0,-12.6f,2,0},{0,-1.3f,1,0},{-4.3f,3.f,0,1},{-4.3f,4.5f,3,1},{0,3,0,1},{4.6f,4.3f,4,1},{4.4f,1.1f,5,1},
		{0,7.2f,11,2},{1.8f,7.3f,0,2},{2.1f,10.2f,0,2},{0,11.1f,0,2},{0,12.3f,14,2},{0,10.6f,0,2},{-2.2f,9.6f,0,2},{-2.4f,8.5f,8,2},{-1.8f,6.3f,0,2},{2.0f,6.2f,0,2},{2.3f,7.1f,9,2},{2.6f,7.3f,12,2},{2.1f,10.2f,0,2},{0,11.1f,0,2},{0,12.3f,14,2},{0,11.0f,0,2},{2.1f,10.2f,0,2},{2.9f,9.9f,13,2},{2.1f,10.2f,0,2},{0,11.1f,0,2},{0,12.3f,14,2},{0,10.7f,0,2},{1.9f,10.0f,0,2},{1.9f,6.4f,0,2},{.4f,6.0f,0,2},{.4f,4.4f,10,2},
		{1.9f,6.6f,0,2},{1.9f,10.2f,0,2},{0,11.1f,0,2},{-2.2f,12.3f,0,2},{-2.2f,16.7f,0,2},{0,16.7f,15,2},{-2.2f,16.7f,0,2},{-2.2f,12.3f,0,2},{0,11.1f,0,2},{1.9f,10.0f,0,2},{1.9f,6.6f,0,2},{0,5.6f,0,2},{0,1.1f,7,2},
		{-4.2f,8.3f,0,1},{-4.2f,4.5f,3,1},{-4.2f,8.3f,0,1},{-3,9.9f,6,1},{.2f,2.3f,16,2,0,"-"},{0,1.1f,7,2},{-4.2f,8.3f,0,1},{-4.2f,5,0,1},{0,3,0,1},{4,5.4f,0,1},{4,9,0,1},{3,9.9f,32,1},{4,9,0,1},{4,5.4f,0,1},{0,3,0,1},{-4.2f,5,0,1},{-4.2f,8.3f,0,1},{-3,9.9f,6,1},
		{0,5.7f,0,2},{-1.9f,6.3f,0,2},{-2.4f,8.0f,33,2,0,"de_cad"},{-1.9f,6.3f,0,2},{0,5.7f,0,2},{.2f,2.3f,16,2,0,"cad_el"},{.2f,2.4f,16,2,0,"cad_an"},{.2f,2.3f,16,2},{.2f,2.4f,16,2},{0,4.6f,0,3},{1.2f,7.6f,18,3},{1.3f,9.0f,0,3},{1.2f,11.0f,0,3},{2.5f,11.1f,19,3},{1.2f,11.0f,0,3},{1.3f,7.4f,0,3},{-1.5f,6.6f,0,3},{-2.6f,7.4f,17,3},{0,5.0f,0,3},{0,3.0f,20,3},{0,3.0f,0,4},{.0f,4.6f,21,4},
		{.5f,3.4f,22,5},{.5f,3.5f,22,5,1},{-.5f,5.5f,23,5,1},{-.5f,5.5f,23,5,2},{-.5f,9.4f,25,5,1},{-.5f,9.4f,25,5,2},{.5f,7.5f,24,5,1},{.5f,7.5f,24,5,2},{0,11.6f,30,5},
		{.5f,3.5f,26,6},{-.5f,5.5f,27,6,3},{0,6.5f,-1,6},{-.5f,5.5f,27,6,3},{.5f,7.5f,28,6},{0,11.6f,31,6},{.5f,3.5f,22,5,3},{0,11.6f,30,5},{.5f,3.5f,26,6},{0,2.5f,-1,6},{.5f,3.5f,26,6},{.5f,7.5f,24,5,2},
		{.5f,7.5f,24,5,2},{0,11.6f,30,5},{-.5f,5.5f,27,6,3},{0,6.5f,-1,6},{-.5f,5.5f,27,6,3},{0,11.6f,31,6},{.5f,7.5f,24,5,2},      // 500 : l'ouest arrivé, sa porte restée ouverte
		{.5f,3.5f,26,6},{0,11.6f,31,6},{.5f,3.5f,22,5,3},{0,11.6f,30,5},{.5f,3.5f,26,6}};      // 501 : l'inverse
#ifdef DEPART
	if(!e){if(DEPART==500||DEPART==501)e=(int)(sizeof C/sizeof*C)-(DEPART==500?12:5);else if(DEPART==300){while(C[e].a!=32)e++;e++;}else while(C[e].sc!=(DEPART==100?4:DEPART==200?5:DEPART==101?5:3))e++;}
#endif
	if(scene==LIEU){if(C3)robot3();else robotL();return;}
	if(e>=(int)(sizeof C/sizeof*C)||C[e].sc!=scene)return;float dx=C[e].x-ac[moi].x,dz=C[e].z-ac[moi].z,d=hypotf(dx,dz);
	if(d>.25f){E.x=dx/d;E.z=dz/d;E.court=scene;static float px,pz,bl;if(fabsf(px-ac[moi].x)+fabsf(pz-ac[moi].z)<.004f)bl+=1/30.f;else bl=0;px=ac[moi].x;pz=ac[moi].z;if(bl>3){J("BLOQUE etape %d en %.2f %.2f",e,px,pz);bl=0;}}
	else if(!C[e].a)e++;else if(C[e].a<0){if(mueT<=0){mueB=!femme;mueT=1.1f;e++;}}else if(inter==C[e].a){if(mueT>0)return;E.ok=true;rCh=C[e].ch;rS=C[e].s;J("etape %d ok t %.1f",e,t);e++;}else{static float q;if((q+=1/30.f)>2){J("PAS D'ACTION etape %d inter %d",e,inter);q=0;}}}
#endif
int main(void){
	osSetSpeedupEnable(true);gfxInitDefault();gfxSet3D(true);majInit();irrstInit();
#ifdef AUTOTEST
	jl=fopen("sdmc:/personne_test.txt","w");
#endif
	C3D_Init(0x100000);C2D_Init(1024);
	tG=C3D_RenderTargetCreate(240,400,GPU_RB_RGBA8,GPU_RB_DEPTH24_STENCIL8);tD=C3D_RenderTargetCreate(240,400,GPU_RB_RGBA8,GPU_RB_DEPTH24_STENCIL8);C3D_RenderTargetSetOutput(tG,GFX_TOP,GFX_LEFT,DTF);C3D_RenderTargetSetOutput(tD,GFX_TOP,GFX_RIGHT,DTF);tB=C2D_CreateScreenTarget(GFX_BOTTOM,GFX_LEFT);
	u32 t;void*sh=lire("scene.shbin",&t,false);dvlb=DVLB_ParseFile(sh,t);shaderProgramInit(&prog);shaderProgramSetVsh(&prog,&dvlb->DVLE[0]);
#define U(v,n) v=shaderInstanceGetUniformLocation(prog.vertexShader,n)
	U(uVp,"vp");U(uMdl,"mdl");U(uLdir,"ldir");U(uAmb,"amb");U(uDif,"dif");U(uLpos,"lpos");U(uLcol,"lcol");U(uTei,"teinte");U(uPlus,"plus");U(uFog,"fogp");
	static const char*const FM[]={"m_personnages.bin","m_perron.bin","m_entree.bin","m_cuisine.bin","m_cave.bin","m_salon.bin","m_ailes.bin","m_ombre.bin"};enum{NFM=sizeof FM/sizeof*FM};      // un fichier par lieu : une mise à jour ne contient que ce qui change
	u32 nv=0;FILE*f;u32 h[NFM][2];for(int i=0;i<NFM;i++){f=majOuvrir(FM[i]);fread(h[i],4,2,f);fclose(f);nmods+=h[i][0];nv+=h[i][1];}modB=nmods;vboB=nv;mods=calloc(nmods+LMOD,sizeof(Modele));vbo=linearAlloc((nv+LSOM)*sizeof(Som));
	for(u32 i=0,m=0,v=0;i<NFM;i++){f=majOuvrir(FM[i]);fseek(f,8,SEEK_SET);fread(mods+m,sizeof(Modele),h[i][0],f);for(u32 k=0;k<h[i][0];k++)mods[m+k].d+=v;fread(vbo+v,sizeof(Som),h[i][1],f);fclose(f);m+=h[i][0];v+=h[i][1];}GSPGPU_FlushDataCache(vbo,nv*sizeof(Som));
	{char*a=lire("textes.txt",NULL,false),*b=lire("textes2.txt",NULL,false);textes=malloc(strlen(a?a:"")+strlen(b?b:"")+4);sprintf(textes,"%s\n%s\n",a?a:"",b?b:"");free(a);free(b);lieuxT=lire("lieux.txt",NULL,false);if(lieuxT){char*c=malloc(strlen(lieuxT)+2);*c='\n';strcpy(c+1,lieuxT);free(lieuxT);lieuxT=c;}}f=majOuvrir("atlas.t3x");Tex3DS_Texture tx=Tex3DS_TextureImportStdio(f,&atlas,NULL,false);fclose(f);Tex3DS_TextureFree(tx);C3D_TexSetFilter(&atlas,GPU_NEAREST,GPU_NEAREST);
	{char p[256];police=C2D_FontLoad(majChemin("pixel.bcfnt",p,sizeof p));titreF=C2D_FontLoad(majChemin("cinzel.bcfnt",p,sizeof p));}tbuf=C2D_TextBufNew(4096);for(int i=0;i<2;i++)dyn[i]=linearAlloc(DYNMAX*sizeof(Som));
	co[NIKO]=corps("k");co[BLUE]=corps("b");co[ELIOR]=corps("e");co[ANGEL]=corps("a");mCles=M("cles");mMontre=M("montre");mTorchon=M("torchon");mBatt=M("battant");mBal=M("balancier");mCiel=M("ciel");mDehors=M("dehors");mDedans=M("dedans");mCuisine=M("cuisine");mCave=M("cave");mAss=M("assiette");mPile=M("pile");mVerre=M("verre");mCouv=M("couvert");mBout=M("bouteille");mLampe=M("lampe");mChaise=M("chaise");mSalon=M("salon");mRepas=M("repas");mTarte=M("tarte");mRestes=M("restes");co[4]=corps("f");mVant=M("vantail");mCloi=M("cloison");mBib=M("biblio");mRay=M("rayon_m");mTc=M("t_corps");mTt=M("t_tete");mTp=M("t_patte");mTq=M("t_queue");mVc=M("v_corps");mVt=M("v_tete");mAile[0]=M("aile_e");mAile[1]=M("aile_o");phBuf=malloc(PHW*PHH*2);if(C3D_TexInit(&photoT,256,256,GPU_RGB565)){memset(photoT.data,0,photoT.size);C3D_TexSetFilter(&photoT,GPU_LINEAR,GPU_LINEAR);}
	sonInit();J("charge, son %d, lineaire libre %lu Ko",sonOK,(unsigned long)linearSpaceFree()/1024);litSauv();perron();
#ifdef VUE
	entree();
#endif
	u64 av=svcGetSystemTick();float micS=0;int micN=0;
	while(aptMainLoop()){
		u64 n=svcGetSystemTick();float dt=(n-av)/(float)SYSCLOCK_ARM11;av=n;ips=lerp(ips,1/fmaxf(dt,.001f),.08f);dt=clampf(dt,.001f,.05f);entrees();if(hidKeysDown()&KEY_SELECT&&hidKeysHeld()&KEY_L&&etat==JEU)perf=!perf;capT=fmaxf(0,capT-dt);
#ifdef AUTOTEST
		dt=1/30.f;robot();{static int im;if(++im%60==0)J("im %d etat %d niko %.1f %.1f cam %s ips %.0f",im,etat,ac[NIKO].x,ac[NIKO].z,plan,ips);}
#endif
		if((hidKeysHeld()&(KEY_START|KEY_SELECT|KEY_L|KEY_R))==(KEY_START|KEY_SELECT|KEY_L|KEY_R))break;
		if(etat!=PAUSE){temps+=dt;}tEtat+=dt;if(toast>0)toast=fmaxf(0,toast-dt);else if(toast<0)toast=fminf(0,toast+dt);noirF=fmaxf(0,noirF-dt);tuto=fmaxf(0,tuto-dt);noteT=fmaxf(0,noteT-dt);gres=fmaxf(0,gres-dt);if(rayB>0)rayT=fminf(1,rayT+dt/2.4f);if(mueT>0){mueT-=dt;if(mueT<.55f){if(mueQ)chat=chatB;else femme=mueB;}if(mueT<=0)mueQ=0;}clT=fmaxf(0,clT-dt/1.5f);eclL=fmaxf(0,eclL-dt*1.5f);if(avT>0&&!D.on&&etat==JEU)avT=fmaxf(0,avT-dt);if(Cr.la){Cr.p=lerp(Cr.p,Cr.pb,fminf(1,dt*1.6f));if(Cr.pas)Cr.ph+=dt*4.2f;}ecoute+=clampf(ecouteB-ecoute,-dt*1.6f,dt*1.1f);for(int i=0;i<4;i++)onde[i]=fmaxf(0,onde[i]-dt*.8f);
		if(etat!=PAUSE){float a0=porteA;porteA+=clampf(porteB-porteA,-dt*1.6f,dt*.85f);if(a0>0&&porteA<=0){son(S_CLAQUE,.7f);J("porte fermee");}
			if(scene==0||porteA>.02f){eclair=fmaxf(0,eclair-dt*(eclair>.75f?6:2.2f));if((tEcl-=dt)<0){tEcl=hasard(9,19);eclair=1;tonn=hasard(.7f,1.8f);}if(tonn>0&&(tonn-=dt)<=0){son(S_TONNERRE,.5f);if(etat==JEU&&ac[NIKO].z<0&&!frappe)ac[NIKO].peur=1.6f;}}else eclair=0;
			if(scene==1||scene==CUISINE||AILE(scene)||(scene==LIEU&&L.aK)){static int tic;int k=(int)(temps);if(k!=tic){tic=k;float d=hypotf(cam.x+5.5f,cam.z-4.5f),v=scene==1?.55f/(1+d*.28f):AILE(scene)||scene==LIEU?.4f/(1+fabsf(cam.z-L.k[4]*(scene==LIEU)-12.5f*(scene!=LIEU))*.35f):.12f/(1+cam.z*.45f);if(ecouteB>0)v=0;sonP(k&1?S_TIC:S_TAC,v,v);}}}
		volC[0]=etat==NOIR?.25f:etat==FIN||etat==VIDE||scene==CAVE||noir?0:ecouteB>0?.02f:scene?.07f+.3f*clampf(porteA,0,1):.62f;volC[1]=etat==FIN||noir?0:ecouteB>0?.15f:scene==CAVE?.85f:scene?.6f:0;if(sonOK)for(int i=0;i<2;i++){volM[i]+=clampf(volC[i]-volM[i],-dt*.8f,dt*.8f);volume(i,volM[i],volM[i]);}
		u32 kd=hidKeysDown();touchPosition tp;hidTouchRead(&tp);
		switch(etat){
		case MENU:if(tEtat>.6f){bool neuf=!(svOK&&sv.scene&&!sv.fini)||(kd&KEY_X);if((kd&(KEY_A|KEY_START|KEY_X|KEY_TOUCH))||E.ok){son(S_BIP,.8f);
#ifdef AUTOTEST
				neuf=true;
#endif
#ifdef DEPART
				etape=OUVRE;taches=63;notes=0xfff;drap=1;vus=7;crOuvert=true;if(DEPART==99){etape=SERRURE;drap=0;installe(ENTREE);crochete();}else if(DEPART==200)carte();else if(DEPART==500||DEPART==501){etape=AILES;femme=true;pose_("nuit_ok",true);pose_("est_vu",true);pose_("ouest_vu",true);P2(C_VUO);P2(C_BLOQE);P2(C_BLOQO);if(DEPART==500){P2(C_WB);P2(C_ARRO);}else{P2(C_EA);P2(C_ARRE);}passe(DEPART==500?AILE_E:AILE_O);}else if(DEPART>=600){etape=FINI2;femme=true;pose_("pa_a",true);if(DEPART==600)carte3();else{carte3();if(DEPART==603){static const char*T[]={"c3_deb","ent_b_cou","c3_clois","c3_piege","rode3","sait_av","por_ouv","port_ok","b_pf","coff_vu","coff3"};for(int i=0;i<11;i++)pose_(T[i],true);snprintf(destL,28,"b_por:jar");}else{pose_("c3_niko",true);pose_("rode3",true);if(DEPART==602){pose_("c3_chat",true);pose_("mach_ok",true);}if(DEPART==604||DEPART==606){pose_("c3_chat",true);pose_("c3_duo",true);}if(DEPART==606){static const char*T[]={"ent_d_ser","cha_vu","ser_ouv","guette","ent_d_cou","ent_d_pho","pho_ouv","sait_nom","i_cor","i_fil","std_vu","bil_ok","arg_ouv","coff4","tu_oe"};for(int i=0;i<15;i++)pose_(T[i],true);}if(DEPART==605){pose_("c3_chat",true);pose_("mach_ok",true);}snprintf(destL,28,DEPART==606?"d_pho:cou":DEPART==604?"d_ser:.":DEPART==605?"n_l1:.":DEPART==602?"b_jar:.":"n_mur:.");}installeL();}}else if(DEPART==400){etape=AILES;femme=true;pose_("est_vu",true);passeL("e_li:s");}else if(DEPART==300)passeL("c_srv:entree");else if(DEPART==100||DEPART==101){etape=DEPART==100?SALLE:DINER;installe(DEPART==100?SALON:CUISINE);}else installe(CAVE);break;
#endif
				if(neuf){micDebut();micS=0;micN=0;va(MICRO);}else{vus=sv.vus;choixFait=sv.choix;nCarnet=sv.carnet;tJeu=sv.t;micSeuil=sv.seuil;reprend();J("continue vus %d etape %d",vus,etape);}}}break;
		case MICRO:micLit();if(tEtat>.6f&&tEtat<3.4f){micS+=micNiv;micN++;}if(tEtat>4.4f){micSeuil=micN?micS/micN:0;J("bruit de la piece %.4f",micSeuil);micFin();perron();va(NOIR);son(S_CLES,.9f);}break;
		case NOIR:if(tEtat>2.6f){noirF=1.5f;demarre();}break;
		case PHOTO:photoMaj();break;
		case SILENCE:silenceMaj(dt,kd&~KEY_SELECT);break;
		case TITRE:{static bool s;if(tEtat<.1f)s=false;if(tEtat>1.4f&&!s){s=true;son(S_CLOCHE,.7f);}if(tEtat>8.6f){etape=C3?FINI3:etape>=BIBLI?FINI2:FINI;sauve(true);noir=false;va(FIN);J("FIN atteinte t %.0f choix %d notes %x drap %x",tJeu,choixFait,notes,drap);}}break;
		case CARTE:if(tEtat>4.4f){if(C3){snprintf(destL,28,"b_cou:.");installeL();}else installe(ENTREE);}break;
		case ENREG:recMaj(dt);break;
		case SOUFFLE:{micLit();static float f;if(tEtat<dt*1.5f)f=0;soufT+=dt;if(tEtat>.8f&&micOK&&micNiv>fmaxf(.10f,micSeuil*8))f+=dt;else f=fmaxf(0,f-dt*.5f);if(f>.30f||soufT>(micOK?25:6)){J("bougie soufflee %.1f",soufT);bruitT=0;sauteD(soufS);}}break;
		case PASSE:if(tEtat>.5f)installe(dest);break;
		case CARNET:{int n=carPages();if(kd&(KEY_R|KEY_RIGHT)&&carP<n-1){carP++;son(S_CRAYON,.3f);}if(kd&(KEY_L|KEY_LEFT)&&carP>0){carP--;son(S_CRAYON,.3f);}if(kd&KEY_TOUCH&&tp.px>200&&tp.py>200&&n>1){carP=(carP+1)%n;son(S_CRAYON,.3f);break;}}if(tEtat>.4f&&(kd&(KEY_A|KEY_B|KEY_Y|KEY_START|KEY_TOUCH)||E.ok)){va(JEU);verifie();}break;
		case CADRAN:Ro.proch=fmaxf(6,Ro.proch-dt*.5f);tJeu+=dt;cadranMaj(kd,tp);break;case PIANO:tJeu+=dt;pianoMaj(dt,kd,tp);break;
		case CROCHET:tJeu+=dt;gMaj(dt,kd,tp);break;
		case REMONTE:{static int k;if(tEtat<dt*1.5f)k=0;float x=tEtat;if(x>3.1f&&k==0){k=1;son(S_TAC,.8f);}lampe=clampf(1-(x-3.1f)*4,0,1);if(x>4.9f&&k==1){k=2;sonT(S_CHAISE,.75f,1.25f);}if(x>5.1f&&x<7.6f)chaiseA=PI*clampf((x-5.1f)/2.4f,0,1);if(x>10.6f){etape=SALLE;scene=SALON;porte=0;sauve(false);installe(SALON);}}break;
		case JEU:tJeu+=dt;if(scene==LIEU&&D.on&&!Ro.ph)Ro.proch=fmaxf(6,Ro.proch-dt*.6f);if(scene==LIEU&&!D.on){int r0=Ro.ph;rode(dt,kd);if(D.on||(r0==2&&Ro.ph==2&&cacheI>=0)){if(D.on)dlgMaj(0);break;}}if(scene==CAVE&&!D.on&&micOK){micLit();bruitT=fmaxf(0,bruitT-dt);if(bruitT<=0&&tEtat>2&&micNiv>fmaxf(.035f,micSeuil*4)){bruitT=7;gThr=1.6f;ac[NIKO].peur=2;sonT(S_CHAISE,.35f,1.1f);J("bruit %.3f",micNiv);}}      // un bruit dans la pièce : la lampe vacille
			if(scene==CAVE){gThr=fmaxf(0,gThr-dt);lampe=gThr>0?.25f+.35f*fabsf(sinf(temps*31)):1;}if(D.on){dlgMaj(dt);if(E.ok&&etat==JEU)dlgSuite();}else majLibre(dt);if(etat==JEU&&!D.on&&E.pause)va(PAUSE);break;
		case CHOIX:if(kd&(KEY_UP|KEY_DOWN)){sel=(sel+(kd&KEY_DOWN?1:chN-1))%chN;son(S_BIP,.6f);}if((kd&KEY_TOUCH)&&tp.py>=42){sel=(tp.py-42)/chH();if(sel<chN)choisit();else sel=0;}else if(!(kd&KEY_TOUCH)&&E.ok&&tEtat>.4f)choisit();break;
		case FERME:if(tEtat>2.2f){for(int i=0;i<4;i++)ac[i].la=false;va(VIDE);}break;
		case VIDE:if(tEtat>8.2f){etape=TABLE;scene=CUISINE;sauve(false);scene=1;installe(CUISINE);}break;
		case FIN:if(tEtat>2.5f&&((kd&(KEY_A|KEY_START|KEY_TOUCH))||(AUTOTEST_&&etape<FINI3))){if(etape==FINI){carte();break;}if(etape==FINI2){carte3();break;}litSauv();svOK=false;perron();va(MENU);}break;
		case PAUSE:if(kd&KEY_START&&tEtat>.05f)va(JEU);else if(kd&KEY_SELECT){micFin();litSauv();perron();va(MENU);}break;}
		if(etat==JEU||etat==CHOIX||etat==FERME||etat==MENU||etat==MICRO||etat==CROCHET||etat==CADRAN||etat==PIANO||etat==SOUFFLE||etat==ENREG||etat==CARNET||etat==REMONTE||etat==PHOTO)for(int i=0;i<4;i++)majActeur(i,dt);
		majCam(dt);prepDyn();float sl=osGet3DSliderState(),iod=sl*.10f;C2D_TextBufClear(tbuf);
		C3D_FrameBegin(C3D_FRAME_SYNCDRAW);
		for(int o=0;o<(sl>0?2:1);o++){C3D_RenderTarget*c=o?tD:tG;C3D_RenderTargetClear(c,C3D_CLEAR_ALL,scene==CAVE?0x05060AFF:0x0E1724FF,0);C3D_FrameDrawOn(c);if(etat!=NOIR&&etat!=FIN&&etat!=SILENCE&&etat!=TITRE&&etat!=CARTE&&!noir)scene3D(o?iod:-iod);C2D_Prepare();C2D_SceneTarget(c);haut2D();C2D_Flush();}
		C2D_Prepare();C3D_AlphaBlend(GPU_BLEND_ADD,GPU_BLEND_ADD,GPU_SRC_ALPHA,GPU_ONE_MINUS_SRC_ALPHA,GPU_SRC_ALPHA,GPU_ONE_MINUS_SRC_ALPHA);bas2D();C3D_FrameEnd(0);}
	camFin();micFin();if(sonOK)ndspExit();irrstExit();C2D_Fini();C3D_Fini();romfsExit();gfxExit();return 0;}
