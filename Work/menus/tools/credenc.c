// credenc STR PREFIX OUT.STR [preview.yuv]: pictures + English text, encoded back into the same sectors
#include "mdec.h"
#define O 200
int main(int c,char**v){vinit();load(v[1]);char f[300];static u8 S[2][5800][W];static int o[NF],sh[NF];static float g[NF];FILE*p;
 sprintf(f,"%s.txt8",v[2]);p=fopen(f,"rb");fread(S[0],W,5600,p);fread(S[1],W,5600,p);fclose(p);sprintf(f,"%s.o3",v[2]);p=fopen(f,"r");for(int t=0;t<NF;t++)fscanf(p,"%d",o+t);fclose(p);
 sprintf(f,"%s.info",v[2]);p=fopen(f,"r");for(int t=0;t<NF;t++)fscanf(p,"%d %f",sh+t,g+t);fclose(p);sprintf(f,"%s.plates",v[2]);p=fopen(f,"rb");float*P=malloc((long)PS*4*12);fread(P,4,(long)PS*12,p);fclose(p);
 FILE*pv=c>4?fopen(v[4],"wb"):0;static float X[PS],D[NMB][6][64];static Fr fr;static u8 b[20000],old[20000];int qh[20]={0},oq[20]={0},mc=0;double err=0;
 for(int t=0;t<NF;t++){float*pl=P+(long)sh[t]*PS;
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x;float w=S[0][y+o[t]+O][x]/255.f,d=S[1][y+o[t]+O][x]/255.f;float a=pl[i]*g[t];a=a*(1-d)+10*d;X[i]=a*(1-w)+245*w;}
  for(int y=0;y<H/2;y++)for(int x=0;x<W/2;x++){float d=0;for(int j=0;j<2;j++)for(int i=0;i<2;i++)d+=S[1][2*y+j+o[t]+O][2*x+i]/1020.f;for(int k=0;k<2;k++){int i=W*H+k*W*H/4+y*W/2+x;X[i]=128+(pl[i]-128)*g[t]*(1-d);}}
  for(int m=0;m<NMB;m++)for(int k=0;k<6;k++){int st;float*s=blk(X,m,k,&st),q[64];for(int y=0;y<8;y++)for(int x=0;x<8;x++)q[y*8+x]=s[y*st+x];fdct(q,D[m][k]);}
  gather(t,old);oq[old[4]]++;int n=0,cc=0,cap=FN[t]*CH;
  for(fr.q=1;fr.q<20;fr.q++){for(int m=0;m<NMB;m++)for(int k=0;k<6;k++){s16*z=fr.c[m][k];int dc=lrintf(D[m][k][0]/2);z[0]=dc>511?511:dc<-511?-511:dc;for(int i=1;i<64;i++){float a=D[m][k][ZZ[i]]*8/(QM[ZZ[i]]*fr.q);int l=(int)(fabsf(a)+.45f);if(l>511)l=511;z[i]=a<0?-l:l;}}
   n=enc(&fr,b,cap,&cc);if(n>0&&hsize(n)<=cap&&cc<=22600)break;}
  if(fr.q==20){printf("frame %d does not fit\n",t);return 1;}qh[fr.q]++;if(cc>mc)mc=cc;
  int hc=hcodes(cc),sz=hsize(n);b[0]=hc;b[1]=hc>>8;b[2]=0;b[3]=0x38;b[4]=fr.q;b[5]=0;b[6]=2;b[7]=0;
  for(int k=0;k<FN[t];k++){u8*s=RAW+(long)FS[t][k]*SEC+24;if(memcmp(s+20,old,8)){printf("header differs %d\n",t);return 1;}s[12]=sz;s[13]=sz>>8;s[14]=sz>>16;s[15]=0;memcpy(s+20,b,8);memcpy(s+32,b+k*CH,CH);}
  static float R[PS];topix(&fr,R);double e=0;for(int i=0;i<PS;i++)e+=fabs(R[i]-X[i]);err+=e/PS;if(pv){static u8 q[PS];for(int i=0;i<PS;i++)q[i]=lrintf(R[i]);fwrite(q,PS,1,pv);}}
 if(pv)fclose(pv);p=fopen(v[3],"wb");fwrite(RAW,SEC,15000,p);fclose(p);printf("%s max codes %d, mean error %.2f\n quality now:",v[2],mc,err/NF);for(int i=1;i<12;i++)printf(" %d",qh[i]);printf("\n      before:");for(int i=1;i<12;i++)printf(" %d",oq[i]);puts("");}
