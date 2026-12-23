// openenc STR avg OLDLOGO.yuv | openenc STR LOGO.raw OUT.STR [preview.yuv] : put the English logo into the end of an opening movie.
// The logo cross-fades in over the last scene and fades out to black, so new frame = old frame + strength * (new logo - old logo).
#define DIMS W=320,H=176,MBW=20,MBH=11,NF=1369
#include "mdec.h"
int main(int c,char**v){vinit();load(v[1]);static Fr fr;static u8 b[21000],old[21000],chk[21000];static float F[PS],L[PS],D[PS],X[PS];FILE*p;long ns=0;p=fopen(v[1],"rb");fseek(p,0,2);ns=ftell(p)/SEC;fclose(p);
 int bad=0;
 if(!strcmp(v[2],"avg")){for(int t=1300;t<1325;t++){int n=gather(t,b);if(dec(b,FN[t]*CH,&fr)<0)return 1;topix(&fr,F);for(int i=0;i<PS;i++)L[i]+=F[i]/25;}p=fopen(v[3],"wb");fwrite(L,4,PS,p);fclose(p);return 0;}
 p=fopen("oldlogo.yuv","rb");fread(L,4,PS,p);fclose(p);p=fopen(v[2],"rb");fread(D,4,PS,p);fclose(p);FILE*pv=c>4?fopen(v[4],"wb"):0;
 int touched[NMB][6]={0};for(int m=0;m<NMB;m++)for(int k=0;k<6;k++){int st;float*s=blk(D,m,k,&st);for(int y=0;y<8;y++)for(int x=0;x<8;x++)if(fabsf(s[y*st+x])>1)touched[m][k]=1;}
 int mc=0,used=0;
 for(int t=1240;t<NF;t++){int sz0=gather(t,old),cap=FN[t]*CH,cc;if(dec(old,cap,&fr)<0){printf("bad frame %d\n",t);return 1;}
  int n=enc(&fr,chk,cap,&cc);if(n<0||memcmp(chk+8,old+8,n-8))bad++;
  topix(&fr,F);double sx=0,sl=0;for(int y=74;y<118;y++)for(int x=30;x<245;x++)   /* the big word only: Substories and Dancing Summer Vacation fade in later */
   {int i=y*W+x;double dl=2*L[i]-L[i-2]-L[i+2],df=2*F[i]-F[i-2]-F[i+2];sx+=dl*df;sl+=dl*dl;}float a=sx/sl;
  if(t<1272||a<.012){if(pv){static u8 q[PS];for(int i=0;i<PS;i++)q[i]=lrintf(F[i]);fwrite(q,PS,1,pv);}if(t>=1268)printf("%d:%.3f- ",t,a);continue;}
  if(a>.985)a=1;for(int i=0;i<PS;i++){float x=F[i]+a*D[i];X[i]=x<0?0:x>255?255:x;}
  Fr base=fr;float dz;int ok=0;for(dz=.45f;dz>-1.6f&&!ok;dz-=.1f){for(int m=0;m<NMB;m++)for(int k=0;k<6;k++)if(touched[m][k]){int st;float*s=blk(X,m,k,&st),q[64],G[64];for(int y=0;y<8;y++)for(int x=0;x<8;x++)q[y*8+x]=s[y*st+x];fdct(q,G);
    s16*z=base.c[m][k];int dc=lrintf(G[0]/2);z[0]=dc>511?511:dc<-511?-511:dc;for(int i=1;i<64;i++){float w=fabsf(G[ZZ[i]]*8/(QM[ZZ[i]]*fr.q))+dz;int l=w<1?0:(int)(w<2&&dz<.4f?1:w-dz+.45f);if(l>511)l=511;z[i]=G[ZZ[i]]<0?-l:l;}}
   n=enc(&base,b,cap,&cc);ok=n>0&&hsize(n)<=cap&&cc<=22600;}
  if(!ok){printf("frame %d does not fit\n",t);return 1;}
  printf("%d:%.3f q%d%s ",t,a,fr.q,dz<.3f?"*":"");if(cc>mc)mc=cc;used++;
  int hc=hcodes(cc),sz=hsize(n);b[0]=hc;b[1]=hc>>8;b[2]=0;b[3]=0x38;b[4]=fr.q;b[5]=0;b[6]=2;b[7]=0;
  for(int k=0;k<FN[t];k++){u8*s=RAW+(long)FS[t][k]*SEC+24;if(memcmp(s+20,old,8)){printf("header differs %d\n",t);return 1;}s[12]=sz;s[13]=sz>>8;s[14]=sz>>16;s[15]=0;memcpy(s+20,b,8);memcpy(s+32,b+k*CH,CH);}
  if(pv){static u8 q[PS];static float R[PS];topix(&base,R);for(int i=0;i<PS;i++)q[i]=lrintf(R[i]);fwrite(q,PS,1,pv);}}
 if(pv)fclose(pv);p=fopen(v[3],"wb");fwrite(RAW,SEC,ns,p);fclose(p);printf("\n%d frames changed, max codes %d, frames that did not re-encode bit for bit: %d\n",used,mc,bad);}
