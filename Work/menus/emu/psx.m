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
static void run(int n){while(n-->0)@autoreleasepool{[core executeFrame];}}
static int btn(NSString*n){NSArray*a=@[@"up",@"down",@"left",@"right",@"triangle",@"circle",@"cross",@"square",@"l1",@"l2",@"l3",@"r1",@"r2",@"r3",@"start",@"select"];NSUInteger i=[a indexOfObject:n];if(i==NSNotFound){NSLog(@"bad button %@",n);exit(2);}return(int)i;}
static void tap(int b,int h,int a){[core didPushPSXButton:b forPlayer:1];run(h);[core didReleasePSXButton:b forPlayer:1];run(a);}
static void shot(NSString*f){Rc r=[core screenRect];Sz z=[core bufferSize];long row=z.w*4;const uint8_t*p=buf;
 NSBitmapImageRep*b=[[NSBitmapImageRep alloc]initWithBitmapDataPlanes:0 pixelsWide:r.s.w pixelsHigh:r.s.h bitsPerSample:8 samplesPerPixel:3 hasAlpha:NO isPlanar:NO colorSpaceName:NSDeviceRGBColorSpace bytesPerRow:r.s.w*3 bitsPerPixel:24];uint8_t*q=[b bitmapData];
 for(int y=0;y<r.s.h;y++)for(int x=0;x<r.s.w;x++){const uint8_t*s=p+(y+r.y)*row+(x+r.x)*4;uint8_t*d=q+(y*r.s.w+x)*3;d[0]=s[2];d[1]=s[1];d[2]=s[0];}
 [[b representationUsingType:NSBitmapImageFileTypePNG properties:@{}]writeToFile:f atomically:YES];printf("shot %s %dx%d buf %dx%d\n",[f UTF8String],r.s.w,r.s.h,z.w,z.h);}
// press Circle through the story, log every new text page, pick choices at random, stop when nothing changes for `idle` frames
static void autoplay(int frames,int seed,int idle,NSString*pre,int every,int stopc){srand(seed);char last[768]={0};int still=0,page=0,nch=0;FILE*f=fopen([[pre stringByAppendingString:@".txt"]UTF8String],"a");
 for(int t=0;t<frames;t+=20){@autoreleasepool{int nc=G16(0x8006fda0);
  if(nc>1){run(20);nch++;if(nch==stopc)break;if(nch<=12)shot([NSString stringWithFormat:@"%@_c%02d.png",pre,nch]);fprintf(f,"[choice of %d]\n",nc);int d=rand()%nc;while(d--)tap(btn(@"down"),4,10);t+=40;}
  tap(btn(@"circle"),4,16);char*r=(char*)&G8(0x80072e68);
  if(memcmp(last,r,768)){memcpy(last,r,768);still=0;if(r[0]){page++;for(int i=0;i<3;i++)if(r[i*256])fprintf(f,"%s\n",r+i*256);if(every&&page%every==0)shot([NSString stringWithFormat:@"%@_%03d.png",pre,page]);}}
  else if((still+=20)>=idle){shot([pre stringByAppendingString:@"_stop.png"]);fprintf(f,"[stopped]\n");break;}}}
 fclose(f);printf("%s pages %d choices %d\n",[pre UTF8String],page,nch);}
int main(int c,char**v){@autoreleasepool{
 NSString*P=[NSHomeDirectory() stringByAppendingPathComponent:@"Library/Application Support/OpenEmu"];bios=[P stringByAppendingPathComponent:@"BIOS"];
 sup=[NSString stringWithUTF8String:v[1]];[[NSFileManager defaultManager]createDirectoryAtPath:sup withIntermediateDirectories:YES attributes:nil error:nil];
 if(!dlopen("/Applications/OpenEmu.app/Contents/Frameworks/OpenEmuBase.framework/Versions/A/OpenEmuBase",RTLD_NOW|RTLD_GLOBAL)){puts(dlerror());return 1;}
 NSBundle*b=[NSBundle bundleWithPath:[P stringByAppendingPathComponent:@"Cores/Mednafen.oecoreplugin"]];NSError*e=nil;if(![b loadAndReturnError:&e]){NSLog(@"%@",e);return 1;}
 Class M=NSClassFromString(@"MednafenGameCore");Class K=objc_allocateClassPair(M,"QuietCore",0);
 class_addMethod(K,@selector(supportDirectoryPath),(IMP)sp,"@@:");class_addMethod(K,@selector(batterySavesDirectoryPath),(IMP)sp,"@@:");class_addMethod(K,@selector(biosDirectoryPath),(IMP)bp,"@@:");objc_registerClassPair(K);
 ram=(uint8_t*)(__bridge void*)M-0xe1bee8+0xe43cc0;
 core=[[K alloc]init];[core setSystemIdentifier:@"openemu.system.psx"];[core setSystemRegion:@"Japan"];
 if(![core loadFileAtPath:[NSString stringWithUTF8String:v[2]] error:&e]){NSLog(@"load failed %@",e);return 1;}
 [core setupEmulation];Sz z=[core bufferSize];buf=calloc(z.w*z.h,8);const void*g=[core getVideoBufferWithHint:buf];if(g&&g!=buf)buf=(uint8_t*)g;
 for(int i=3;i<c;i++)@autoreleasepool{NSArray*k=[[NSString stringWithUTF8String:v[i]]componentsSeparatedByString:@"="];NSString*o=k[0];NSString*a=k.count>1?k[1]:@"";NSArray*t=[a componentsSeparatedByString:@":"];
  int(^n)(int,int)=^(int j,int d){return(int)t.count>j?[t[j] intValue]:d;};
  if([o isEqual:@"run"])run([a intValue]);else if([o isEqual:@"tap"])tap(btn(t[0]),n(1,6),n(2,30));
  else if([o isEqual:@"mash"])for(int j=n(1,1);j>0;j--)tap(btn(t[0]),n(2,4),n(3,16));
  else if([o isEqual:@"poke"]){const char*q=[t[1] UTF8String];strcpy((char*)&G8(strtoul([t[0] UTF8String],0,16)),q);}
  else if([o isEqual:@"copyw"]){unsigned a=strtoul([t[0] UTF8String],0,16),b=strtoul([t[1] UTF8String],0,16);memmove(&G8(b),&G8(a),n(2,4));}
  else if([o isEqual:@"peek"])printf("%s\n",(char*)&G8(strtoul([t[0] UTF8String],0,16)));
  else if([o isEqual:@"auto"])autoplay([t[0] intValue],n(1,1),n(2,3000),t[3],n(4,0),n(5,0));
  else if([o isEqual:@"ram"])[[NSData dataWithBytes:ram length:0x200000]writeToFile:a atomically:YES];
  else if([o isEqual:@"hex"]){unsigned q=strtoul([t[0] UTF8String],0,16);const char*h=[t[1] UTF8String];for(;h[0]&&h[1];h+=2,q++){unsigned x;sscanf(h,"%2x",&x);G8(q)=x;}}
  else if([o isEqual:@"look"]){unsigned q=strtoul([t[0] UTF8String],0,16);printf("%08x:",q);for(int j=0;j<n(1,16);j++)printf(" %02x",G8(q+j));puts("");}
  else if([o isEqual:@"shot"])shot(a);else if([o isEqual:@"disc"]){[core setDisc:[a intValue]];run(60);[[NSRunLoop mainRunLoop]runUntilDate:[NSDate dateWithTimeIntervalSinceNow:1.5]];run(120);}
  else if([o isEqual:@"save"]){NSData*d=[core serializeStateWithError:&e];if(!d)NSLog(@"%@",e);else[d writeToFile:a atomically:YES];}
  else if([o isEqual:@"load"]){if(![core deserializeState:[NSData dataWithContentsOfFile:a] withError:&e])NSLog(@"load %@",e);run(1);}
  else{NSLog(@"?? %@",o);return 2;}}
 fflush(stdout);_exit(0);}}
