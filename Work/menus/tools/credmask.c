#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum{W=272,H=192,F=W*H*3/2,O=200,SH=5600};typedef unsigned char u8;static int hh[SH][W][256],nn[SH][W];static u8 m[SH][W],d[SH][W];
int main(int c,char**v){char f[80];static int o[1500];sprintf(f,"%s.o2",v[1]);FILE*p=fopen(f,"r");for(int t=0;t<1500;t++)fscanf(p,"%d",o+t);fclose(p);sprintf(f,"%s.yuv",v[1]);p=fopen(f,"rb");static u8 a[F];
 for(int t=0;t<1500;t++){fread(a,F,1,p);if(t<4)continue;if(t>1330)continue;for(int y=1;y<H-1;y++)for(int x=0;x<W;x++){hh[y+o[t]+O][x][a[y*W+x]]++;nn[y+o[t]+O][x]++;}}
 static u8 lo[SH][W],hi[SH][W];for(int y=0;y<SH;y++)for(int x=0;x<W;x++){int n=nn[y][x],s=0;lo[y][x]=0;hi[y][x]=255;if(n<4)continue;int k=0;for(;k<256;k++){s+=hh[y][x][k];if(s>n*.15)break;}lo[y][x]=k;s=0;for(k=0;k<256;k++){s+=hh[y][x][k];if(s>=n*.85)break;}hi[y][x]=k;}
 for(int y=4;y<SH-4;y++)for(int x=0;x<W;x++)if(lo[y][x]>128){int k=0;for(int j=-4;j<=4;j++)for(int i=-4;i<=4;i++)if(x+i>=0&&x+i<W&&hi[y+j][x+i]<95)k++;m[y][x]=k>=5;}
 for(int y=4;y<SH-4;y++)for(int x=0;x<W;x++)if(m[y][x])for(int j=-4;j<=4;j++)for(int i=-4;i<=4;i++)if(i*i+j*j<=20&&x+i>=0&&x+i<W)d[y+j][x+i]=1;
 sprintf(f,"%s.msk",v[1]);p=fopen(f,"wb");fprintf(p,"P5\n%d %d\n255\n",W,SH);for(int y=0;y<SH;y++)for(int x=0;x<W;x++)fputc(m[y][x]?255:d[y][x]?110:0,p);fclose(p);
 // rows
 int in=0,st=0;for(int y=0;y<SH;y++){int k=0;for(int x=0;x<W;x++)k+=m[y][x];if(k&&!in)in=1,st=y;if(!k&&in){in=0;printf("%d-%d ",st,y);}}puts("");}
