// Rebuild the still pictures behind the scrolling credits.
// credplate STR MASK OFFSETS OUTPREFIX -> OUT.plates (float planes per shot), OUT.info (per frame: shot, gain)
#include "mdec.h"
#define O 200
static float*V;static u8*S;static int o[NF],sh[NF],Q[NF];static float g[NF];
static u8 mk(int t,int x,int y){return S[(y+o[t]+O)*W+x];}
static double dif(int a,int b){float*A=V+(long)a*PS,*B=V+(long)b*PS;double s=0;int k=0;for(int y=0;y<H;y+=2)for(int x=0;x<W;x+=2)if(!mk(a,x,y)&&!mk(b,x,y)){s+=fabs(A[y*W+x]-B[y*W+x]);k++;}return s/(k+1);}
int main(int c,char**v){vinit();load(v[1]);V=malloc((long)PS*NF*4);static Fr f;static u8 b[20000];for(int t=0;t<NF;t++){gather(t,b);if(dec(b,FN[t]*CH,&f)<0)return 1;Q[t]=f.q;topix(&f,V+(long)t*PS);}
 FILE*p=fopen(v[2],"rb");S=calloc(W,6000);fread(S,W,5600,p);fclose(p);p=fopen(v[3],"r");for(int t=0;t<NF;t++)fscanf(p,"%d",o+t);fclose(p);
 int n=0;sh[0]=0;for(int t=1;t<NF;t++){double d=dif(t-1,t);if(d>22&&t>40&&t<1330)n++,printf("cut %d %.0f; ",t,d);sh[t]=n;}n++;printf("\nshots %d\n",n);
 float*P=calloc((long)PS*n,4);static float sw[PS],ss[PS];
 for(int s=0;s<n;s++){float*pl=P+(long)s*PS;int a=0;while(sh[a]!=s)a++;int e=a;while(e<NF&&sh[e]==s)e++;for(int t=a;t<e;t++)g[t]=1;
  int ref=s==0?e-3:a+3;if(s==0)for(int t=a;t<72;t++)g[t]=0;if(s==n-1)for(int t=1330;t<e;t++)g[t]=0;
  for(int it=0;it<3;it++){memset(sw,0,sizeof sw);memset(ss,0,sizeof ss);for(int t=a;t<e;t++)if(g[t]>.98){float w=1.f/(Q[t]*Q[t]);float*F=V+(long)t*PS;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(!mk(t,x,y)){int i=y*W+x;if(it&&fabs(F[i]-pl[i])>30)continue;sw[i]+=w;ss[i]+=w*F[i];}
    for(int y=0;y<H/2;y++)for(int x=0;x<W/2;x++)if(!mk(t,2*x,2*y)&&!mk(t,2*x+1,2*y)&&!mk(t,2*x,2*y+1)&&!mk(t,2*x+1,2*y+1))for(int k=0;k<2;k++){int i=W*H+k*W*H/4+y*W/2+x;if(it&&fabs(F[i]-pl[i])>30)continue;sw[i]+=w;ss[i]+=w*F[i];}}
   int miss=0;for(int i=0;i<PS;i++)if(sw[i]>0)pl[i]=ss[i]/sw[i];else miss++,pl[i]=-1;
   if(it==2)printf("shot %d: %d-%d never seen %d\n",s,a,e-1,miss);
   // fill unseen from neighbours
   for(int k=0,ww=W,hh=H,of=0;k<3;k++){for(int r=0;r<300&&miss;r++){static float cp[PS];memcpy(cp+of,pl+of,ww*hh*4);for(int y=0;y<hh;y++)for(int x=0;x<ww;x++)if(cp[of+y*ww+x]<0){float q=0;int m=0;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++)if(y+j>=0&&y+j<hh&&x+i>=0&&x+i<ww&&cp[of+(y+j)*ww+x+i]>=0)q+=cp[of+(y+j)*ww+x+i],m++;if(m)pl[of+y*ww+x]=q/m;}}of+=ww*hh;ww=W/2;hh=H/2;}}
  // gains
  double worst=0;int wt=0;for(int t=a;t<e;t++){float*F=V+(long)t*PS;double fp=0,pp=0;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(!mk(t,x,y)){fp+=F[y*W+x]*pl[y*W+x];pp+=pl[y*W+x]*pl[y*W+x];}double gg=fp/pp;g[t]=(s==0&&t<72)||(s==n-1&&t>=1320)?(gg>.985?1:gg):1;
   double d=0;int k=0;for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(!mk(t,x,y))d+=fabs(F[y*W+x]-g[t]*pl[y*W+x]),k++;d/=k;if(d>worst)worst=d,wt=t;}
  printf("   worst difference %.2f at %d\n",worst,wt);}
 printf("fade in:");for(int t=0;t<40;t++)printf(" %.2f",g[t]);printf("\nfade out:");for(int t=1325;t<1430;t+=3)printf(" %.2f",g[t]);puts("");
 char q[300];sprintf(q,"%s.plates",v[4]);p=fopen(q,"wb");fwrite(P,4,(long)PS*n,p);fclose(p);sprintf(q,"%s.info",v[4]);p=fopen(q,"w");for(int t=0;t<NF;t++)fprintf(p,"%d %.4f\n",sh[t],g[t]);fclose(p);}
