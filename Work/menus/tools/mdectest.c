#include "mdec.h"
int main(int c,char**v){vinit();load(v[1]);FILE*y=fopen(v[2],"rb");static Fr f;static u8 b[20000],e[20000],Y[PS];static float P[PS];double mx=0,s=0;int bad=0,mc=0,qh[20]={0};
 for(int t=0;t<NF;t++){int sz=gather(t,b),n=dec(b,FN[t]*CH,&f);if(n<0){printf("frame %d err %d\n",t,n);bad++;continue;}qh[f.q]++;
  int cc,m=enc(&f,e,FN[t]*CH,&cc);if(memcmp(e+8,b+8,FN[t]*CH-8)||hcodes(cc)!=(b[0]|b[1]<<8)||hsize(m)!=sz){bad++;if(bad<8)printf("differs %d: %d %d sz %d codes %d hdr %d\n",t,m,n,sz,cc,b[0]|b[1]<<8);}if(f.codes>mc)mc=f.codes;fread(Y,PS,1,y);topix(&f,P);double d=0;for(int i=0;i<PS;i++)d+=fabs(P[i]-Y[i]);d/=PS;s+=d;if(d>mx)mx=d;
  if(0)printf("t%d q%d size %d used %d chunks %d codes %d hdr %d -> %.3f tail %02x%02x%02x%02x\n",t,f.q,sz,n,FN[t],f.codes,b[0]|b[1]<<8,(b[0]|b[1]<<8)/(double)f.codes,b[n],b[n+1],b[n+2],b[n+3]);}
 printf("bad %d meandiff %.3f max %.3f maxcodes %d q:",bad,s/NF,mx,mc);for(int i=0;i<20;i++)printf(" %d",qh[i]);puts("");}
