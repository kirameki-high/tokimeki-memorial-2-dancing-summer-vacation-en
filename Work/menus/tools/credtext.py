"""English credits for the four ending movies. Writes one tall strip per movie: NAME.txt8 = white and shade planes."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,SH,Z=272,5600,4
B='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
SF='(Studio Foma)'
# y, then: H heading / C centred / P role + name / N name / S small line under a name / R role line only
L=[(430,'H','Voice Cast')]
for y,a,b in ((482,'Miyuki Kotobuki','Naoko Takano'),(512,'Miho / Maho Shirayuki','Hikari Tachibana'),(540,'Kaori Yae','Kazusa Murai'),(568,'Hikari Hinomoto','Junko Noda'),(596,'Kotoko Minazuki','Mami Kosuge'),(624,'Akane Ichimonji','Mayumi Nomura'),(652,'Homura Akai','Motoko Kumai'),(680,'Kaedeko Sakura','Chiaki Maeda'),(708,'Mei Ijuin','Yukari Tamura'),(744,'Takumi Sakaki','Yuki Masuda'),(772,'Junichiro Hokari','Kenji Nojima'),(800,'Maeka Kudanshita','Miho Yamada'),(841,'Yuko Asahina','Yoko Teppozuka'),(868,'Yuina Himoo','Tomoko Naka'),(897,"Miyuki's Mom",'Emi Motoi')):L.append((y,'P',a,b))
L+=[(930,'C','Ben Takada'),(958,'C','Masaya Hashimoto'),(986,'C','Yasuyuki Matsui'),
(1139,'H','Staff'),(1181,'H','Main Story Unit'),(1227,'P','Production','Studio Foma'),
(1256,'P','Game Design','Yasuhiro Iwata'),(1271,'R','& Scenario'),(1271,'S',SF),
(1303,'P','Programming','Yoshitaka Sakemi'),(1319,'S',SF),(1341,'N','Yoshihisa Segawa'),(1358,'S','(Denrakusha)'),
(1389,'P','Animation','Tatsuhiro Tanaka'),(1406,'R','Tools'),(1406,'S','(Denrakusha)'),
(1437,'P','Graphics','Masayoshi Takahashi'),(1453,'S',SF),(1475,'N','Junpei Kato'),(1492,'S',SF),(1513,'N','Shintaro Watanabe'),(1529,'S',SF),(1551,'N','Hatsumi Yamaguchi'),(1574,'N','Yoshihisa Segawa'),
(1610,'P','Character Design &','Akira Otsuka'),(1626,'R','Animation Director'),(1626,'S','(Studio Kikan)'),
(1655,'P','Layout & Direction','Junichi Watanabe'),(1669,'S',SF),(1702,'P','Key Animation','Yuji Takahashi'),(1717,'S',SF),(1739,'N','Akira Otsuka'),
(1776,'c','In-betweens & Digital Paint'),(1798,'C','Buyuu'),(1835,'c','In-betweens'),(1857,'C','Studio Kikan'),(1873,'c','Tatsuya Kawashima   Doppe Matsumoto'),(1889,'c','Yuki Ito   Yoko Ariizumi'),
(1928,'P','Art Director','Shigemi Ikeda'),(1944,'S','(Atelier Musa)'),(1974,'c','Backgrounds'),(1996,'C','Jiwoo Animation'),(2012,'c','Park Myung-sik   Lim Kyung-hwa'),(2028,'c','Lim Jung-chul   Han Eun-sil   Choi Kwang-seok'),
(2072,'P','Animation Assistance','Studio Kikan'),(2096,'P','Production Manager','Osamu Shimizu'),(2116,'N','Hideyuki Niisato'),
(2187,'H','Opening Movie'),(2219,'P','Production','Studio Kikan'),(2247,'R','Recompositing &'),(2255,'N','Junichi Watanabe'),(2261,'R','Digital Effects'),
(2308,'H','Mini-Game Unit'),(2339,'P','Programming','Takao Yamagishi'),(2362,'N','Hisashi Kato'),(2385,'N','Yuu Watashiba'),(2415,'P','Design','Rieko Komatsubara'),(2438,'N','Toshiharu Furukawa'),(2461,'N','Shinichiro Niide'),(2491,'P','Step Charts','Shinichiro Niide'),(2514,'N','Yoko Yanagisawa'),(2537,'N','Rieko Komatsubara'),(2567,'P','Sound','Osamu Kasai'),(2590,'N','Nobuhiko Matsufuji'),
(2618,'c','Special Thanks'),(2635,'c','U1-ASAMi  Yukihiro Yamazaki  Rei Yamashita  Kaname Tanaka'),(2653,'c','Tadashi Yamauchi  Eitetsu Yamamoto  Keiko Yamazaki  Taku'),
(2716,'H','Sound Unit'),(2747,'R','Sound Driver'),(2754,'N','Osamu Kasai'),(2761,'R','Programming'),(2788,'P','Sound Production','Atsushi Sato'),(2818,'P','Sound Production','Studio Foma'),(2849,'P','Sound Director','Yasuhiro Iwata'),(2878,'P','Recording Engineers','Osamu Takizawa'),(2901,'N','Toshihiko Harashinai'),(2932,'P','Voice Editing','Ryosuke Mayuzumi'),(2954,'N','Satoru Tsugawa'),(2978,'N','Takao Okuyama'),(3008,'P','Sound Effects','Ryosuke Mayuzumi'),(3038,'P','Sound Effect Sources','Yukiyoshi Itokawa'),(3067,'P','Voice Recording','Akiko Kitazawa'),(3084,'R','Coordinator'),(3084,'S','(Aoni Production)'),
(3119,'P','Cooperation','Aoni Production'),(3141,'N','Arts Vision'),(3164,'N','Sigma Seven'),(3186,'N','81 Produce'),(3209,'N','Haikyo'),(3231,'N','Ezaki Production'),(3254,'N','Production Baobab'),
(3338,'H','Vocal Songs')]
def song(y,head,title,l,m,a,v,d):   # d = the four line positions
    r=[]
    if head:r.append((y,'c',head))
    r.append((title[0],'C',title[1]))
    return r+[(d[i],'P',n,p) for i,(n,p) in enumerate((('Lyrics',l),('Music',m),('Arrangement',a),('Vocals',v)))]
MY='Metal Yuhki'
L+=song(3369,'Opening Theme',(3391,"\u201cMotto! Motto! Tokimeki '99\u201d"),'SANOPPI',MY,'Motoyoshi Iwasaki','Junko Noda',(3421,3445,3468,3491))
L+=song(0,None,(3537,'\u201cADVENTURE\u201d'),'Kiyomi Kumano','Motoyoshi Iwasaki','Motoyoshi Iwasaki','Junko Noda',(3566,3590,3613,3636))
ED={'END':('\u201cSMILE AGAIN\u201d','Nana Shibata','Mitsuhiro Tada','Mitsuhiro Tada','Junko Noda'),
'ENDKR':('\u201cOn a Starry Night\u201d','Sayurin',MY,'Nories M / Yoshio Tsuru','Kazusa Murai'),
'ENDMI':('\u201cCan\u2019t You See?\u201d','Sayurin',MY,'Yoshio Tsuru','Hikari Tachibana'),
'ENDMY':('\u201cWhere Are We Going?\u201d','Masashi Takehiro',MY,'Nories M / Yoshio Tsuru','Naoko Takano')}
T=[(3834,'H','Dance Mixes')]
def mix(t,sub,l,a,v,y):
    r=[(y[0],'C',t)]
    if sub:r.append((y[1],'c','~ '+sub+' ~'))
    return r+[(y[2+i],'p',n,p) for i,(n,p) in enumerate((('Lyrics',l),('Music',MY),('Arrangement',a),('Vocals',v)))]
D='dancing summer mix #'
T+=mix('Motto! Motto! Tokimeki',D+'01','SANOPPI','Koichi Namiki','Mami Kingetsu',(3856,3873,3893,3912,3932,3952))
T+=mix('Our Time Together',D+'02','Tokimeki Lyrics Committee','Koichi Namiki','Mami Kingetsu',(3984,3999,4019,4038,4058,4078))
T+=mix('Heartbeat Music Box',D+'03','Hiroaki Miura','Ryo Yonemitsu','Mami Kingetsu',(4111,4126,4146,4166,4186,4206))
T+=mix('In a Spring Breeze',D+'04','Ryuichi Inoue','Ryo Yonemitsu','Mami Kingetsu',(4238,4253,4273,4293,4313,4333))
T+=mix('Hero',None,'Hiroaki Miura','H\u039bL','Yoko Teppozuka',(4365,0,4389,4408,4429,4449))
T+=mix('Hero','dancing summer mix english ver.','Donna Burke','H\u039bL','Donna Burke',(4480,4496,4517,4536,4556,4576))
T+=mix('God of Courage',D+'06','Masashi Takehiro','Koichi Namiki','Junko Noda',(4607,4623,4643,4662,4682,4702))
T+=mix('Glad I Met You',D+'07','Masashi Takehiro','Koichi Namiki','Junko Noda',(4735,4750,4770,4789,4809,4829))
T+=[(4876,'c','Vocal Song Production Assistance'),(4897,'C','Shigeru Fukutake'),(4914,'c','(KME)'),(4933,'C','Hitomi Saito'),(4949,'c','(KME)'),(4968,'C','Sumiko Shindo'),(4984,'c','(KME)'),
(5041,'P','Package Design','Nobuyo Takeda'),(5074,'P','Public Relations','Yoko Sekiguchi'),(5097,'N','Hiroki Tabata'),(5130,'P','Debug Manager','Tatsuhiko Urushibara'),(5163,'P','Schedule Manager','Masaaki Harada'),(5232,'P','Director','Shinsuke Nishiura'),(5265,'P','Producer',MY),
(5456,'P','Copyright / Developer','KCE Tokyo'),(5488,'P','Copyright / Publisher','Konami')]
FC={}
def F(s):
    if s not in FC:FC[s]=ImageFont.truetype(B,int(s*Z))
    return FC[s]
RX,NX=128,140
def items(e):
    y,k=e[0],e[1]
    if k=='H':return[(e[2],15,'m',W/2)]
    if k=='C':return[(e[2],13,'m',W/2)]
    if k=='c':return[(e[2],10.5,'m',W/2)]
    if k=='P':return[(e[2],10.5,'r',RX),(e[3],13,'l',NX)]
    if k=='p':return[(e[2],10.5,'r',RX),(e[3],12,'l',NX)]
    if k=='N':return[(e[2],13,'l',NX)]
    if k=='S':return[(e[2],10,'l',NX)]
    if k=='R':return[(e[2],10.5,'r',RX)]
def draw(name):
    ed=ED[name];E=L+song(3671,'Ending Theme',(3695,ed[0]),*ed[1:],d=(3725,3747,3771,3794))+T
    white=Image.new('L',(W,SH));shade=Image.new('L',(W,SH));warn=set()
    for e in E:
        y=e[0]
        if name=='END':y=y+(y-230)*.0048
        for s,sz,al,x in items(e):
            room=(W-10) if al=='m' else x-6 if al=='r' else W-5-x
            while F(sz).getlength(s)/Z>room:sz-=.25;warn.add((s,sz))
            w=F(sz).getlength(s)/Z;x0=x-w/2 if al=='m' else x-w if al=='r' else x
            h=26;t=Image.new('L',(W*Z,h*Z));y0=round(y)-h//2
            ImageDraw.Draw(t).text((round(x0)*Z,(h/2+sz*.36)*Z),s,255,F(sz),anchor='ls')
            o=t.filter(ImageFilter.MaxFilter(2*7+1)).filter(ImageFilter.GaussianBlur(2.5))
            w1=t.resize((W,h),Image.BOX);o1=o.resize((W,h),Image.BOX)
            for im,p in((white,w1),(shade,o1)):
                box=(0,y0,W,y0+h);im.paste(ImageChops.lighter(im.crop(box),p),box)
    open(name+'.txt8','wb').write(white.tobytes()+shade.tobytes())
    for w in sorted(warn):print(name,'smaller:',*w)
    return white,shade
if __name__=='__main__':
    for n in ED:w,s=draw(n)
