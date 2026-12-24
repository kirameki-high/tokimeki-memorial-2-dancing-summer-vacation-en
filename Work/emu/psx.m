// Windowless driver for OpenEmu's own Mednafen core. Commands on argv: load=F save=F run=N tap=BTN[:hold[:after]] shot=F disc=N mash=BTN:count:hold:after
#import <Cocoa/Cocoa.h>
#import <objc/runtime.h>
#import <objc/message.h>
#import <dlfcn.h>
typedef struct{int w,h;}Sz; typedef struct{int x,y;Sz s;}Rc;
@interface NSObject(C)
-(void)setSystemIdentifier:(id)x;-(void)setSystemRegion:(id)x;-(BOOL)loadFileAtPath:(id)p error:(NSError**)e;-(void)setupEmulation;-(void)executeFrame;
-(const void*)getVideoBufferWithHint:(void*)h;-(Sz)bufferSize;-(Rc)screenRect;-(unsigned)pixelFormat;-(unsigned)pixelType;-(NSInteger)bytesPerRow;
-(NSData*)serializeStateWithError:(NSError**)e;-(BOOL)deserializeState:(NSData*)d withError:(NSError**)e;-(void)setDisc:(NSUInteger)n;
-(void)didPushPSXButton:(int)b forPlayer:(NSUInteger)p;-(void)didReleasePSXButton:(int)b forPlayer:(NSUInteger)p;-(id)ringBufferAtIndex:(NSUInteger)i;
@end
static NSString*sup,*bios;static id sp(id s,SEL c){return sup;}static id bp(id s,SEL c){return bios;}
static id core;static uint8_t*buf;
static uint8_t*ram;
#define G8(a) ram[(a)&0x1fffff]
#define G16(a) (*(int16_t*)(ram+((a)&0x1fffff)))
static void tap(int,int,int);static void shot(NSString*);static int btn(NSString*);
// every line that appears in the text buffer is logged on the frame it appears (some interrupted lines stay for less than 20 frames)
static FILE*LF;static char L3[3][256];static NSString*LP;static int wdone,wshot;static int want(char*,NSString*);
static void logline(void){for(int i=0;i<3;i++){char*r=(char*)&G8(0x80072e68+i*256);if(strncmp(L3[i],r,255)){strncpy(L3[i],r,255);if(r[0]){fprintf(LF,"%s\n",r);if(LP&&want(r,LP))wdone=1;}}}}
static void run(int n){while(n-->0)@autoreleasepool{[core executeFrame];if(LF)logline();if(wshot&&--wshot==0)shot([NSString stringWithFormat:@"%@_w%02d.png",LP,wdone?99:(int)(random()%99)]);}}
// the core opens the drive, then inserts the disc on the main queue 1 s later
static void setdisc(int d){[core setDisc:d];run(60);CFRunLoopRunInMode(kCFRunLoopDefaultMode,1.5,false);run(300);}
static int btn(NSString*n){NSArray*a=@[@"up",@"down",@"left",@"right",@"triangle",@"circle",@"cross",@"square",@"l1",@"l2",@"l3",@"r1",@"r2",@"r3",@"start",@"select"];NSUInteger i=[a indexOfObject:n];if(i==NSNotFound){NSLog(@"bad button %@",n);exit(2);}return(int)i;}
static void tap(int b,int h,int a){[core didPushPSXButton:b forPlayer:1];run(h);[core didReleasePSXButton:b forPlayer:1];run(a);}
static void shot(NSString*f){Rc r=[core screenRect];Sz z=[core bufferSize];long row=z.w*4;const uint8_t*p=buf;
 NSBitmapImageRep*b=[[NSBitmapImageRep alloc]initWithBitmapDataPlanes:0 pixelsWide:r.s.w pixelsHigh:r.s.h bitsPerSample:8 samplesPerPixel:3 hasAlpha:NO isPlanar:NO colorSpaceName:NSDeviceRGBColorSpace bytesPerRow:r.s.w*3 bitsPerPixel:24];uint8_t*q=[b bitmapData];
 for(int y=0;y<r.s.h;y++)for(int x=0;x<r.s.w;x++){const uint8_t*s=p+(y+r.y)*row+(x+r.x)*4;uint8_t*d=q+(y*r.s.w+x)*3;d[0]=s[2];d[1]=s[1];d[2]=s[0];}
 [[b representationUsingType:NSBitmapImageFileTypePNG properties:@{}]writeToFile:f atomically:YES];printf("shot %s %dx%d buf %dx%d\n",[f UTF8String],r.s.w,r.s.h,z.w,z.h);}
// press Circle through the story, log every new text page, pick choices at random, stop when nothing changes for `idle` frames
static void autoplay(int frames,int seed,int idle,NSString*pre,int every){srand(seed);char last[768]={0};int still=0,page=0,nch=0;FILE*f=fopen([[pre stringByAppendingString:@".txt"]UTF8String],"a");
 for(int t=0;t<frames;t+=20){@autoreleasepool{int nc=G16(0x8006fda0);
  if(nc>1){run(20);nch++;if(nch<=12)shot([NSString stringWithFormat:@"%@_c%02d.png",pre,nch]);fprintf(f,"[choice of %d]\n",nc);int d=rand()%nc;if(strstr((char*)&G8(0x80072e68),"Continue the game"))d=0;while(d--)tap(btn(@"down"),4,10);t+=40;}
  tap(btn(@"circle"),4,16);char*r=(char*)&G8(0x80072e68);
  static int disc=1;char*q=0;for(int i=0;i<3&&!q;i++)q=strstr(r+i*256,"\x82\x63\x82\x68\x82\x72\x82\x62\x81\x40\x82");
  if(q){int d=(uint8_t)q[11]-0x4f;if(d!=disc&&d>0&&d<3){printf("%s swap to disc %d\n",[pre UTF8String],d);setdisc(d);disc=d;}}
  if(memcmp(last,r,768)){memcpy(last,r,768);still=0;if(r[0]){page++;for(int i=0;i<3;i++)if(r[i*256])fprintf(f,"%s\n",r+i*256);if(every&&page%every==0)shot([NSString stringWithFormat:@"%@_%03d.png",pre,page]);}}
  else if((still+=20)>=idle){shot([pre stringByAppendingString:@"_stop.png"]);fprintf(f,"[stopped]\n");break;}}}
 fclose(f);printf("%s pages %d choices %d\n",[pre UTF8String],page,nch);}
// explore=FRAMES:SEED:IDLE:PREFIX:ENTRY:FLAGFILE:BASESTATE  play one scene again and again from the name screen: every new menu is saved and all its options are tried,
// and each fresh start gets random story flags (FLAGFILE lines: address size value value ...). Pages go to PREFIX.txt, one picture per 25 new pages and per new menu.
static uint32_t W32(unsigned a){return*(uint32_t*)&G8(a);}
static NSData*core_ddr;
// OVDIR=folder of overlay files: name of the overlay in memory. FORCE=file with "address word" lines (hex), written over the scene's code while it is loaded. WANT=file with lines to look for: a picture when one shows, stop when all have shown.
static NSString*ovname(void){static NSMutableDictionary*D;if(!D){D=[NSMutableDictionary new];char*p=getenv("OVDIR");if(p){NSString*d=[NSString stringWithUTF8String:p];for(NSString*f in[[NSFileManager defaultManager]contentsOfDirectoryAtPath:d error:nil])D[f]=[NSData dataWithContentsOfFile:[d stringByAppendingPathComponent:f]];}}
 for(NSString*f in D){NSData*b=D[f];if(b.length>0x1000&&!memcmp((char*)b.bytes+0x400,&G8(0x80098400),0x100)&&!memcmp((char*)b.bytes+0x800,&G8(0x80098800),0x100))return f;}return@"?";}
static void force(void){static NSMutableArray*A;if(!A){A=[NSMutableArray new];char*p=getenv("FORCE");if(p)for(NSString*l in[[NSString stringWithContentsOfFile:[NSString stringWithUTF8String:p] encoding:NSUTF8StringEncoding error:nil]componentsSeparatedByString:@"\n"]){NSArray*w=[l componentsSeparatedByString:@" "];if(w.count>1)[A addObject:@[@(strtoul([w[0] UTF8String],0,16)),@(strtoul([w[1] UTF8String],0,16))]];}}
 for(NSArray*a in A)*(uint32_t*)&G8([a[0] unsignedIntValue])=[a[1] unsignedIntValue];}
static int want(char*r,NSString*pre){static NSMutableArray*L;static int n;if(!L){L=[NSMutableArray new];char*p=getenv("WANT");if(p)for(NSData*d in@[[NSData dataWithContentsOfFile:[NSString stringWithUTF8String:p]]]){const char*s=d.bytes,*e=s+d.length;while(s<e){const char*q=memchr(s,10,e-s);if(!q)q=e;if(q>s)[L addObject:[NSMutableData dataWithBytes:s length:q-s]];s=q+1;}}if(!L.count)[L addObject:[NSNull null]];}
 if(L.count&&L[0]==[NSNull null])return 0;for(NSInteger j=L.count-1;j>=0;j--){NSData*d=L[j];if(strnlen(r,256)>=d.length&&!memcmp(r,d.bytes,d.length)){[L removeObjectAtIndex:j];wshot=4;}}return L.count==0;}
static void explore(int frames,int seed,int idle,NSString*pre,unsigned entry,NSString*ff,NSString*base){srand(seed);
 NSMutableArray*Q=[NSMutableArray new];NSMutableDictionary*K=[NSMutableDictionary new];NSMutableSet*P=[NSMutableSet new];NSArray*F=[[NSString stringWithContentsOfFile:ff encoding:NSUTF8StringEncoding error:nil]componentsSeparatedByString:@"\n"];
 NSData*S=[NSData dataWithContentsOfFile:base];LP=pre;FILE*f=LF=fopen([[pre stringByAppendingString:@".txt"]UTF8String],"w");int t=0,starts=0,paths=0,np=0,nm=0,nstop=0;uint8_t own[64];core_ddr=[[NSData dataWithContentsOfFile:[NSString stringWithUTF8String:getenv("DDR64")?:"ddr64"]]copy];
 while(t<frames){@autoreleasepool{char last[768]={0};int still=0,away=0,disc=1,opt=-1;NSError*e=nil;paths++;
  if(Q.count){NSUInteger i=rand()%Q.count;NSArray*q=Q[i];[Q removeObjectAtIndex:i];NSData*d=[q[0] decompressedDataUsingAlgorithm:NSDataCompressionAlgorithmLZ4 error:&e];[core deserializeState:d withError:&e];run(1);opt=[q[1] intValue];}
  else{[core deserializeState:S withError:&e];run(1);memmove(&G8(0x80061544),&G8(entry),8);uint8_t b[64];memcpy(b,&G8(0x80098000),64);tap(btn(@"circle"),6,1);int n=0;while(!memcmp(b,&G8(0x80098000),64)&&n++<3000)run(1);
   fprintf(f,"[start %d:",starts);NSMutableArray*A=[NSMutableArray new];for(NSString*l in F){NSArray*w=[l componentsSeparatedByString:@" "];if(w.count<3||(!starts&&rand()%2)||rand()%4==0)continue;[A addObject:@[@(strtoul([w[0] UTF8String],0,16)),w[1],w[2+rand()%(w.count-2)]]];}
   for(NSArray*a in A)fprintf(f," %x=%s",[a[0] unsignedIntValue],[a[2] UTF8String]);fprintf(f,"]\n");
   for(int i=0;i<90&&!G8(0x80072e68);i++){strcpy((char*)&G8(0x80070678),"Tanaka");strcpy((char*)&G8(0x80070670),"Ken");force();for(NSArray*a in A){unsigned x=[a[0] unsignedIntValue];if([a[1] intValue]==4)*(uint32_t*)&G8(x)=[a[2] intValue];else if([a[1] intValue]==2)*(uint16_t*)&G8(x)=[a[2] intValue];else G8(x)=[a[2] intValue];}run(1);t++;}
   memcpy(own,&G8(0x80098000),64);starts++;force();}
  int t0=t;
  while(t<frames&&t-t0<200000){@autoreleasepool{int nc=G16(0x8006fda0);
   if(nc>1||opt>=0){if(opt<0){run(20);t+=20;nc=G16(0x8006fda0);NSMutableString*k=[NSMutableString stringWithFormat:@"%d",nc];for(int i=0;i<nc&&i<20;i++)[k appendFormat:@"|%@",[[NSString alloc]initWithBytes:&G8(0x80071a40+i*258) length:strnlen((char*)&G8(0x80071a40+i*258),250) encoding:NSShiftJISStringEncoding]?:@"BAD"];
      NSMutableArray*m=K[k];if(!m){K[k]=m=[NSMutableArray new];for(int i=0;i<nc;i++)[m addObject:@0];nm++;fprintf(f,"[menu]\n");for(int i=0;i<nc&&i<20;i++)fprintf(f,"%s\n",(char*)&G8(0x80071a40+i*258));if(nm<200)shot([NSString stringWithFormat:@"%@_c%03d.png",pre,nm]);}
      opt=rand()%nc;if([k containsString:@"Continue the game"])opt=[k rangeOfString:@"Continue"].location<4?0:1;
      else{NSData*d=nil;int first=-1;for(int i=0;i<nc;i++)if([m[i] intValue]==0){m[i]=@1;if(first<0)first=i;else{if(!d)d=[[core serializeStateWithError:&e]compressedDataUsingAlgorithm:NSDataCompressionAlgorithmLZ4 error:&e];if(d&&Q.count<400)[Q addObject:@[d,@(i)]];}}if(first>=0)opt=first;}}
     for(int i=0;i<opt;i++){tap(btn(@"down"),4,10);t+=14;}opt=-1;}
   tap(btn(@"circle"),4,16);t+=20;char*r=(char*)&G8(0x80072e68);
   char*q=0;for(int i=0;i<3&&!q;i++){q=strstr(r+i*256,"disc ");if(!q)q=strstr(r+i*256,"Disc ");if(!q)q=strstr(r+i*256,"DISC ");}
   if(q){int d=q[5]-'0';if(d!=disc&&d>0&&d<3){fprintf(f,"[disc %d]\n",d);setdisc(d);disc=d;}}
   if(memcmp(own,&G8(0x80098000),64)){int dance=[core_ddr isEqual:[NSData dataWithBytes:&G8(0x80098000) length:64]];if(dance&&!away)fprintf(f,"[dance]\n");if(dance&&getenv("SKIPDANCE")&&rand()%atoi(getenv("SKIPDANCE")))break;if(dance){still=0;static int nds=0;if(away%300==0&&nds<120)shot([NSString stringWithFormat:@"%@_dance%03d.png",pre,++nds]);}if((away+=20)>(dance?15000:1500)){fprintf(f,"[left]\n");break;}}else{if(away)force();away=0;}
   if(wdone){run(5);LF=0;fprintf(f,"[all found]\n");fclose(f);printf("%s all found at %d\n",[pre UTF8String],t);return;}
   if(memcmp(last,r,768)){memcpy(last,r,768);still=0;NSData*h=[NSData dataWithBytes:r length:768];if(r[0]&&![P containsObject:h]){[P addObject:h];if(++np%25==1)shot([NSString stringWithFormat:@"%@_%04d.png",pre,np]);}}
   else if((still+=20)>=idle){nstop++;fprintf(f,"[stopped %d after: %s | overlay %08x flag %d]\n",nstop,r,W32(0x80098000),nc);if(nstop<30)shot([NSString stringWithFormat:@"%@_stop%02d.png",pre,nstop]);break;}}}
  if(t-t0>=200000)fprintf(f,"[long]\n");fflush(f);
  if(!Q.count&&starts>400)break;}}
 LF=0;fprintf(f,"[done]\n");fclose(f);printf("%s frames %d starts %d paths %d pages %d menus %d stops %d left in queue %d\n",[pre UTF8String],t,starts,paths,np,nm,nstop,(int)Q.count);}
// PICK="text|text": menu options to take when offered, first one wins. RFLAGS="date address value|...": story flags set on that date.
// route=FRAMES:SEED:PREFIX:DISC:SAVE  play straight on from the loaded state (random choices, real disc swaps, dances played by mashing), log pages and every new overlay
static void route(int frames,int seed,NSString*pre,int disc,NSString*sv){srand(seed);core_ddr=[[NSData dataWithContentsOfFile:[NSString stringWithUTF8String:getenv("DDR64")?:"ddr64"]]copy];
 FILE*f=fopen([[pre stringByAppendingString:@".txt"]UTF8String],"a");LF=f;NSData*smap=getenv("OVDIR")?[NSData dataWithContentsOfFile:[[NSString stringWithUTF8String:getenv("OVDIR")]stringByAppendingPathComponent:@"SMAP.BIN"]]:nil;char last[768]={0};uint8_t ov[64]={0};int still=0,np=0,no=0,nd=0,oshot=0;
 for(int t=0;t<frames;){@autoreleasepool{int nc=G16(0x8006fda0);BOOL dance=!memcmp(core_ddr.bytes,&G8(0x80098000),64);
  if(nc>1){run(20);t+=20;nc=G16(0x8006fda0);int o=rand()%nc;for(int k=0;k<9&&strlen((char*)&G8(0x80071a40+o*258))<4;k++)o=rand()%nc;fprintf(f,"[menu]\n");for(int i=0;i<nc&&i<20;i++)fprintf(f,"%s\n",(char*)&G8(0x80071a40+i*258));
   for(NSString*p in[[NSString stringWithUTF8String:getenv("PICK")?:""]componentsSeparatedByString:@"|"].reverseObjectEnumerator)if(p.length)for(int i=0;i<nc&&i<20;i++)if(strstr((char*)&G8(0x80071a40+i*258),[p cStringUsingEncoding:NSShiftJISStringEncoding]))o=i;
   for(int i=0;i<nc&&i<20;i++)if(strstr((char*)&G8(0x80071a40+i*258),"Continue the game"))o=i;fprintf(f,"[pick %d]\n",o);for(int i=0;i<o;i++){tap(btn(@"down"),4,10);t+=14;}}
  if(smap&&!memcmp(smap.bytes,&G8(0x80098000),64)&&rand()%2){tap(rand()%4,4,16);t+=20;}   // map: wander
  if(getenv("RFLAGS"))for(NSString*l in[[NSString stringWithUTF8String:getenv("RFLAGS")]componentsSeparatedByString:@"|"]){NSArray*w=[l componentsSeparatedByString:@" "];if(w.count==3&&G16(0x8006fd84)==[w[0] intValue])G8(strtoul([w[1] UTF8String],0,16))=[w[2] intValue];}   // "date address value"
  tap(btn(@"circle"),4,16);t+=20;
  if(memcmp(ov,&G8(0x80098000),64)){memcpy(ov,&G8(0x80098000),64);dance=!memcmp(core_ddr.bytes,ov,64);NSData*o=[NSData dataWithBytes:&G8(0x80061534) length:0];no++;fprintf(f,"[overlay %d at frame %d day %d: %s]\n",no,t,(int)W32(0x80070684),dance?"DANCE":(char*)&G8(0x80098000));fflush(f);if(sv.length&&no%10==0)[[core serializeStateWithError:nil]writeToFile:sv atomically:YES];nd=0;}
  if(dance&&(nd+=20)%600==0)shot([NSString stringWithFormat:@"%@_d%03d_%04d.png",pre,no,nd]);
  char*r=(char*)&G8(0x80072e68);char*q=0;for(int i=0;i<3&&!q;i++)q=strstr(r+i*256,"DISC ");
  char jd[8];if(!q)for(int i=0;i<3&&!q;i++){char*z=strstr(r+i*256,"\x82\x63\x82\x68\x82\x72\x82\x62\x81\x40\x82");if(z){sprintf(jd,"DISC %c",z[11]-0x1f);q=jd;}}   // Japanese version
  if(q){int d=q[5]-'0';if(d!=disc&&d>0&&d<3){fprintf(f,"[disc %d]\n",d);shot([NSString stringWithFormat:@"%@_disc%d.png",pre,d]);setdisc(d);disc=d;}}
  if(memcmp(last,r,768)){memcpy(last,r,768);still=0;if(r[0]){static NSString*on;NSString*nn=ovname();if(![nn isEqual:on]){on=nn;fprintf(f,"[in %s]\n",[nn UTF8String]);}if(++np%40==1)shot([NSString stringWithFormat:@"%@_%04d.png",pre,np]);}}
  else if((still+=20)%1500==0){shot([NSString stringWithFormat:@"%@_still%06d.png",pre,t]);if(still>25000){fprintf(f,"[stopped at frame %d]\n",t);break;}}
  fflush(f);}}
 LF=0;fclose(f);printf("%s pages %d overlays %d\n",[pre UTF8String],np,no);}
// until=FRAMES:SEED:TEXT  play on (random choices) until a menu with TEXT in it is open
static void until(int frames,int seed,NSString*txt){srand(seed);int disc=1;for(int t=0;t<frames;){@autoreleasepool{int nc=G16(0x8006fda0);
  if(nc>1){run(20);t+=20;nc=G16(0x8006fda0);for(int i=0;i<nc&&i<20;i++)if(strstr((char*)&G8(0x80071a40+i*258),[txt cStringUsingEncoding:NSShiftJISStringEncoding])){printf("menu found at frame %d\n",t);return;}int o=rand()%nc;while(o--){tap(btn(@"down"),4,10);t+=14;}}
  tap(btn(@"circle"),4,16);t+=20;char*r=(char*)&G8(0x80072e68);char*q=0;for(int i=0;i<3&&!q;i++)q=strstr(r+i*256,"DISC ");if(q){int d=q[5]-'0';if(d!=disc&&d>0&&d<3){setdisc(d);disc=d;}}}}
 puts("menu not found");}
// A second emulator behind the same commands: LR=/path/to/core_libretro.dylib uses a libretro core (tried: RetroArch's duckstation_libretro, software renderer) instead of OpenEmu's.
// LRSYS=folder with the BIOS (scph5500.bin). LROPT="key=value;key=value" changes core options. Memory cards go to SUP. Its saved states are its own.
typedef struct{const char*k,*d,*i;struct{const char*v,*l;}v[128];const char*def;}LOpt;typedef struct{const char*path;const void*data;size_t size;const char*meta;}LGame;
typedef struct{bool(*eject)(bool);bool(*ejected)(void);unsigned(*index)(void);bool(*setindex)(unsigned);unsigned(*count)(void);}LDisk;
static struct{void(*run)(void);size_t(*size)(void);bool(*ser)(void*,size_t),(*unser)(const void*,size_t);}lr;
static LDisk ld;static NSMutableDictionary*lopt;static int lfmt,lw,lh,lkeys;static const int lmap[16]={4,5,6,7,9,8,0,1,10,12,14,11,13,15,3,2};
static void llog(int l,const char*f,...){if(l<(getenv("LRLOG")?0:2))return;va_list a;va_start(a,f);vprintf(f,a);va_end(a);}
static bool lenv(unsigned c,void*d){switch(c&0xffff){case 3:*(bool*)d=true;return true;case 9:*(const char**)d=getenv("LRSYS")?:[bios UTF8String];return true;case 31:*(const char**)d=[sup UTF8String];return true;
 case 10:lfmt=*(int*)d;return true;case 13:case 58:ld=*(LDisk*)d;return true;case 27:*(void**)d=llog;return true;case 52:*(unsigned*)d=1;return true;case 17:*(bool*)d=false;return true;
 case 54:d=*(void**)d;case 53:for(LOpt*o=d;o->k;o++)lopt[@(o->k)]=@(o->def?:"");return true;
 case 15:{struct{const char*k,*v;}*q=d;NSString*s=lopt[@(q->k)];q->v=s?[s UTF8String]:0;return s!=nil;}}return false;}
static void lvid(const void*p,unsigned w,unsigned h,size_t pitch){if(!p||w>1024||h>1024)return;lw=w;lh=h;for(unsigned y=0;y<h;y++){const uint8_t*s=(const uint8_t*)p+y*pitch;uint8_t*q=buf+y*4096;
 if(lfmt==1)memcpy(q,s,w*4);else for(unsigned x=0;x<w;x++,q+=4){unsigned v=((const uint16_t*)s)[x];if(lfmt==2){q[2]=v>>11<<3;q[1]=(v>>5&63)<<2;}else{q[2]=(v>>10&31)<<3;q[1]=(v>>5&31)<<3;}q[0]=(v&31)<<3;}}}
static void laud(int16_t a,int16_t b){}static size_t laub(const int16_t*d,size_t n){return n;}static void lpoll(void){}
static int16_t linp(unsigned port,unsigned dev,unsigned i,unsigned id){return port==0&&(dev&255)==1&&id<16?lkeys>>id&1:0;}
@interface LRCore:NSObject @end
@implementation LRCore
-(void)executeFrame{lr.run();}-(Sz)bufferSize{return(Sz){1024,1024};}-(Rc)screenRect{return(Rc){0,0,{lw,lh}};}
-(NSData*)serializeStateWithError:(NSError**)e{NSMutableData*d=[NSMutableData dataWithLength:lr.size()];return lr.ser(d.mutableBytes,d.length)?d:nil;}
-(BOOL)deserializeState:(NSData*)d withError:(NSError**)e{return d&&lr.unser(d.bytes,d.length);}
-(void)setDisc:(NSUInteger)n{bool a=ld.eject(true);for(int i=0;i<60;i++)lr.run();bool b=ld.setindex((unsigned)n-1),c=ld.eject(false);if(!a||!b||!c||ld.index()!=n-1)printf("DISC CHANGE FAILED %d%d%d\n",a,b,c);}
-(void)didPushPSXButton:(int)b forPlayer:(NSUInteger)p{lkeys|=1<<lmap[b];}-(void)didReleasePSXButton:(int)b forPlayer:(NSUInteger)p{lkeys&=~(1<<lmap[b]);}
@end
static int lrstart(const char*so,const char*game){void*h=dlopen(so,RTLD_NOW|RTLD_LOCAL);if(!h){puts(dlerror());return 0;}
#define S(n) dlsym(h,"retro_" n)
 lopt=[NSMutableDictionary new];buf=calloc(1024*1024,4);((void(*)(void*))S("set_environment"))(lenv);
 lopt[@"duckstation_GPU.Renderer"]=@"Software";lopt[@"duckstation_Display.ShowOSDMessages"]=@"false";
 for(NSString*o in[@(getenv("LROPT")?:"")componentsSeparatedByString:@";"]){NSArray*w=[o componentsSeparatedByString:@"="];if(w.count==2)lopt[w[0]]=w[1];}
 ((void(*)(void*))S("set_video_refresh"))(lvid);((void(*)(void*))S("set_audio_sample"))(laud);((void(*)(void*))S("set_audio_sample_batch"))(laub);((void(*)(void*))S("set_input_poll"))(lpoll);((void(*)(void*))S("set_input_state"))(linp);
 lr.run=S("run");lr.size=S("serialize_size");lr.ser=S("serialize");lr.unser=S("unserialize");((void(*)(void))S("init"))();
 LGame g={game};if(!((bool(*)(LGame*))S("load_game"))(&g)){puts("the core could not load the game");return 0;}
 ((void(*)(unsigned,unsigned))S("set_controller_port_device"))(0,1);ram=((void*(*)(unsigned))S("get_memory_data"))(2);printf("ram %p size %zu discs %u\n",ram,((size_t(*)(unsigned))S("get_memory_size"))(2),ld.count?ld.count():0);core=[LRCore new];return ram!=0;}
int main(int c,char**v){@autoreleasepool{
 NSString*P=[NSHomeDirectory() stringByAppendingPathComponent:@"Library/Application Support/OpenEmu"];bios=[P stringByAppendingPathComponent:@"BIOS"];
 sup=[NSString stringWithUTF8String:v[1]];[[NSFileManager defaultManager]createDirectoryAtPath:sup withIntermediateDirectories:YES attributes:nil error:nil];
 NSError*e=nil;if(getenv("LR")){if(!lrstart(getenv("LR"),v[2]))return 1;}else{
 if(!dlopen("/Applications/OpenEmu.app/Contents/Frameworks/OpenEmuBase.framework/Versions/A/OpenEmuBase",RTLD_NOW|RTLD_GLOBAL)){puts(dlerror());return 1;}
 NSBundle*b=[NSBundle bundleWithPath:[P stringByAppendingPathComponent:@"Cores/Mednafen.oecoreplugin"]];if(![b loadAndReturnError:&e]){NSLog(@"%@",e);return 1;}
 Class M=NSClassFromString(@"MednafenGameCore");Class K=objc_allocateClassPair(M,"QuietCore",0);
 class_addMethod(K,@selector(supportDirectoryPath),(IMP)sp,"@@:");class_addMethod(K,@selector(batterySavesDirectoryPath),(IMP)sp,"@@:");class_addMethod(K,@selector(biosDirectoryPath),(IMP)bp,"@@:");objc_registerClassPair(K);
 ram=(uint8_t*)(__bridge void*)M-0xe1bee8+0xe43cc0;
 core=[[K alloc]init];[core setSystemIdentifier:@"openemu.system.psx"];[core setSystemRegion:@"Japan"];
 if(![core loadFileAtPath:[NSString stringWithUTF8String:v[2]] error:&e]){NSLog(@"load failed %@",e);return 1;}
 [core setupEmulation];Sz z=[core bufferSize];buf=calloc(z.w*z.h,8);const void*g=[core getVideoBufferWithHint:buf];if(g&&g!=buf)buf=(uint8_t*)g;}
 for(int i=3;i<c;i++)@autoreleasepool{NSArray*k=[[NSString stringWithUTF8String:v[i]]componentsSeparatedByString:@"="];NSString*o=k[0];NSString*a=k.count>1?k[1]:@"";NSArray*t=[a componentsSeparatedByString:@":"];
  int(^n)(int,int)=^(int j,int d){return(int)t.count>j?[t[j] intValue]:d;};
  if([o isEqual:@"run"])run([a intValue]);else if([o isEqual:@"tap"])tap(btn(t[0]),n(1,6),n(2,30));
  else if([o isEqual:@"mash"])for(int j=n(1,1);j>0;j--)tap(btn(t[0]),n(2,4),n(3,16));
  else if([o isEqual:@"poke"]){const char*q=[t[1] UTF8String];strcpy((char*)&G8(strtoul([t[0] UTF8String],0,16)),q);}
  else if([o isEqual:@"copyw"]){unsigned a=strtoul([t[0] UTF8String],0,16),b=strtoul([t[1] UTF8String],0,16);memmove(&G8(b),&G8(a),n(2,4));}
  else if([o isEqual:@"peek"])printf("%s\n",(char*)&G8(strtoul([t[0] UTF8String],0,16)));
  else if([o isEqual:@"auto"])autoplay([t[0] intValue],n(1,1),n(2,3000),t[3],n(4,0));
  else if([o isEqual:@"explore"])explore([t[0] intValue],n(1,1),n(2,9000),t[3],strtoul([t[4] UTF8String],0,16),t[5],t[6]);
  else if([o isEqual:@"route"])route([t[0] intValue],n(1,1),t[2],n(3,1),t.count>4?t[4]:@"");
  else if([o isEqual:@"until"])until([t[0] intValue],n(1,1),t[2]);
  else if([o isEqual:@"look"]){unsigned q=strtoul([t[0] UTF8String],0,16);printf("%08x:",q);for(int j=0;j<n(1,16);j++)printf(" %02x",G8(q+j));puts("");}
  else if([o isEqual:@"hex"]){unsigned q=strtoul([t[0] UTF8String],0,16);const char*h=[t[1] UTF8String];for(;h[0]&&h[1];h+=2,q++){unsigned x;sscanf(h,"%2x",&x);G8(q)=x;}}
  else if([o isEqual:@"ram"])[[NSData dataWithBytes:ram length:0x200000]writeToFile:a atomically:YES];
  else if([o isEqual:@"shot"])shot(a);else if([o isEqual:@"disc"])setdisc([a intValue]);
  else if([o isEqual:@"save"]){NSData*d=[core serializeStateWithError:&e];if(!d)NSLog(@"%@",e);else[d writeToFile:a atomically:YES];}
  else if([o isEqual:@"load"]){if(![core deserializeState:[NSData dataWithContentsOfFile:a] withError:&e])NSLog(@"load %@",e);run(1);}
  else{NSLog(@"?? %@",o);return 2;}}
 fflush(stdout);_exit(0);}}
