#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define W 272
#define H 192
#define F (W*H*3/2)
#define O 200
typedef unsigned char u8;static u8*M;static float S[6200][W],N[6200][W];static float*L;static int o[1500];
static float at(int y,int x){return N[y][x]>0?S[y][x]/(N[y][x]+3):0;}
static void add(int t){for(int y=0;y<H;y++)for(int x=0;x<W;x++){S[y+o[t]+O][x]+=L[(long)t*H*W+y*W+x];N[y+o[t]+O][x]++;}}
static double sc(int t,int q){double e=0;for(int y=2;y<H-2;y++)for(int x=0;x<W;x++)e+=L[(long)t*H*W+y*W+x]*at(y+q+O,x);return e;}
int main(int c,char**A){char f[60];sprintf(f,"%s.yuv",A[1]);FILE*p=fopen(f,"rb");M=malloc((long)F*1500);fread(M,F,1500,p);fclose(p);
 L=malloc(4L*H*W*1500);for(int t=0;t<1500;t++){u8*a=M+(long)t*F;for(int y=0;y<H;y++)for(int x=0;x<W;x++){int s=0,k=0;for(int j=-2;j<=2;j++)for(int q=-2;q<=2;q++)if(y+j>=0&&y+j<H&&x+q>=0&&x+q<W)s+=a[(y+j)*W+x+q],k++;L[(long)t*H*W+y*W+x]=a[y*W+x]-(float)s/k;}}
 double be=0,bv=0;for(double v=3.80;v<4.08;v+=.001){memset(S,0,sizeof S);for(int t=100;t<1200;t++){int q=(int)(v*t);for(int y=0;y<H;y++)for(int x=0;x<W;x++)S[y+q][x]+=L[(long)t*H*W+y*W+x];}
  double e=0;for(int y=0;y<5400;y++)for(int x=0;x<W;x++)e+=(double)S[y][x]*S[y][x];if(e>be)be=e,bv=v;}
 memset(S,0,sizeof S);for(int t=0;t<1500;t++)o[t]=(int)(bv*t+.5);for(int t=100;t<1200;t++)add(t);
 for(int r=0;r<6;r++){int hi=1200+r*50;static int z[1500];for(int t=0;t<1500;t++){int cc=(int)(bv*t+.5),w=2;if(t>=1180){cc=z[t-1]+2;w=2;}double b=-1e18;for(int q=cc-w;q<=cc+w;q++){double e=sc(t,q);if(e>b)b=e,z[t]=q;}if(t>=1180&&t>=hi-50)  {o[t]=z[t];add(t);}}
  memcpy(o,z,sizeof o);memset(S,0,sizeof S);memset(N,0,sizeof N);for(int t=25;t<hi;t++)add(t);}
 printf("%s v %.3f end %d; stop at",A[1],bv,o[1499]);for(int t=1200;t<1499;t++)if(o[t]==o[t+5]){printf(" %d",t);break;}
 printf("\n");for(int t=1;t<1360;t++)printf("%d",o[t]-o[t-1]);puts("");
 sprintf(f,"%s.off",A[1]);FILE*g=fopen(f,"w");for(int t=0;t<1500;t++)fprintf(g,"%d\n",o[t]);fclose(g);
 memset(S,0,sizeof S);memset(N,0,sizeof N);for(int t=48;t<1400;t++)for(int y=0;y<H;y++)for(int x=0;x<W;x++){S[y+o[t]+O][x]+=M[(long)t*F+y*W+x];N[y+o[t]+O][x]++;}
 int T=o[1499]+H+O;sprintf(f,"%s.pgm",A[1]);p=fopen(f,"wb");fprintf(p,"P5\n%d %d\n255\n",W,T);for(int y=0;y<T;y++)for(int x=0;x<W;x++)fputc(N[y][x]>0?(int)(S[y][x]/N[y][x]):0,p);fclose(p);}
