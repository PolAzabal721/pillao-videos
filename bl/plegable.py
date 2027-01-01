# Nintendo 3DS y DS Lite. Se modelan planas (x ancho, y hacia la bisagra, z arriba) y al final se abre la tapa y se inclina todo
import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from mathutils import Matrix
from PIL import Image,ImageDraw,ImageFont
k=sys.argv[1];nuevo();DS=k=='ds-lite';XL=k=='3ds-xl';IB='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf';IM='/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf';fu=lambda t,n=IB:ImageFont.truetype(n,int(t))
if DS:C1=mat('negro',(.024,.024,.026),.50);C2=mat('negro2',(.020,.020,.022),.45);C3=C1;PAN=mat('panel',(.026,.026,.028),.48);LE=mat('letra',(.55,.55,.56),.5);BO=mat('boton',(.015,.015,.017),.35)
else:C1=mat('agua',(.008,.235,.300),.26,.55,capa=.6);C2=mat('agua2',(.020,.400,.470),.22,.35,capa=.7);C3=mat('agua3',(.006,.190,.250),.24,.6,capa=.6);PAN=mat('panel',(.006,.006,.007),.10,capa=.6);LE=mat('letra',(.62,.80,.84),.4);BO=C1
if XL:C1=mat('azul',(.030,.085,.190),.30,.6,capa=.35);C2=mat('azul2',(.016,.050,.120),.34,.55,capa=.3);C3=mat('azul3',(.024,.070,.160),.32,.6,capa=.3);PAN=C3;LE=mat('letra',(.010,.022,.050),.5);BO=mat('boton',(.018,.045,.100),.28,.4,capa=.4)
NG=mat('ng',(.004,.004,.005),.07,capa=.5);SU=mat('surco',(.006,.006,.007),.6);GO=mat('goma',(.03,.03,.032),.8);GC=mat('gris',(.50,.51,.53),.45);CR=mat('cromo',(.6,.6,.62),.2,.9)
W=160. if XL else 133.5;RZ=lambda n,P,z0,z1,m,r=0,en=(0,0,0),s=4:prisma(n,P,z0,z1,m,r,s,'z',en)
def antes():return set(bpy.data.objects)
def mueve(a,M):
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-a:o.matrix_world=M@o.matrix_world
def pant(n,w,h,ruta,x,y,z,r=.3):o=pantalla(n,w,h,r,ruta,(0,0,0),.06,.95);o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(-math.pi/2,4,'X');return o
def letra(t,x,y,z,al,m=LE,f=IB):return texto('t',t,lambda u,v:(x+u,y+v,z+.02),m,al,f)
def bot(x,y,z,r,al,m,t=None,tm=None,ta=None):
    rev('jg',[(0,z+.02),(r+.3,z+.03)],SU,(x,y,0),'z',64);rev('bo',[(0,z+al),(r*.6,z+al-.02),(r-.5,z+al-.12),(r-.1,z+al-.5),(r,z+al-.9),(r,z-.3)],m,(x,y,0),'z',72)
    if t:letra(t,x,y,z+al,ta or r*1.25,tm or LE)
def cruz(x,y,z,l,w,al,m):
    a,b=l/2,w/2;r=.9;Q=[(b,b),(a,b),(a,-b),(b,-b),(b,-a),(-b,-a),(-b,-b),(-a,-b),(-a,b),(-b,b),(-b,a),(b,a)]
    RZ('cj',[(p*1.05,q*1.05) for p,q in Q],z-.2,z+.03,SU,0,(x,y,0));RZ('cz',Q,z-.2,z+al,m,.7,(x,y,0))
    for i in range(4):t=i*math.pi/2;o=caja('ra',(x+a*.62*math.cos(t),y+a*.62*math.sin(t),z+al),(3.0,.5,.1),LE if DS else SU);o.rotation_euler=(0,0,t)
D,HY,HR=(93.5,88.,5.4) if XL else (73.,68.5,5.0 if DS else 4.9)
# ---------- base
TB=11.6 if DS else 11.8;Q=rr(W,D-2,7 if DS else 6.5,14)
if DS:
    RZ('base',Q,0,TB,C1,2.2,(0,(D-2)/2,0),6);RZ('ju',rr(W+.06,D-1.94,7,14),4.6,4.85,SU,0,(0,(D-2)/2,0))
else:
    RZ('b1',Q,0,5.2,C2,1.6,(0,(D-2)/2,0),5);RZ('b2',rr(W-1.6,D-3.6,6,14),4.8,6.2,SU,0,(0,(D-2)/2,0));RZ('b3',rr(W-.2,D-2.2,6.4,14),5.9,TB,C1,1.5,(0,(D-2)/2,0),5)
z=TB
def icono(d,cx,cy,c,t):
    d.rounded_rectangle((cx-94,cy-94,cx+94,cy+94),34,fill=c);b=(255,255,255)
    if t=='cam':d.rounded_rectangle((cx-62,cy-36,cx+62,cy+48),16,fill=b);d.ellipse((cx-32,cy-26,cx+32,cy+38),fill=c);d.rectangle((cx-24,cy-52,cx+24,cy-34),fill=b)
    if t=='nota':d.rectangle((cx-48,cy-58,cx+48,cy+58),fill=b);[d.line((cx-30,cy-30+j*28,cx+30,cy-30+j*28),fill=c,width=9) for j in range(3)]
    if t=='cor':d.ellipse((cx-58,cy-48,cx+2,cy+12),fill=b);d.ellipse((cx-2,cy-48,cx+58,cy+12),fill=b);d.polygon([(cx-54,cy-4),(cx+54,cy-4),(cx,cy+60)],fill=b)
    if t=='sol':d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=b);[d.line((cx+44*math.cos(a),cy+44*math.sin(a),cx+66*math.cos(a),cy+66*math.sin(a)),fill=b,width=11) for a in np.arange(8)*math.pi/4]
    if t=='mus':d.ellipse((cx-56,cy+14,cx-12,cy+52),fill=b);d.ellipse((cx+14,cy+2,cx+58,cy+40),fill=b);d.line((cx-18,cy+30,cx-18,cy-46),fill=b,width=12);d.line((cx+52,cy+20,cx+52,cy-58),fill=b,width=12);d.polygon([(cx-24,cy-46),(cx+58,cy-62),(cx+58,cy-34),(cx-24,cy-18)],fill=b)
    if t=='est':d.polygon([(cx+(64 if j%2==0 else 27)*math.sin(j*math.pi/5),cy-(64 if j%2==0 else 27)*math.cos(j*math.pi/5)) for j in range(10)],fill=b)
    if t=='rel':d.ellipse((cx-58,cy-58,cx+58,cy+58),fill=b);d.line((cx,cy,cx,cy-38),fill=c,width=11);d.line((cx,cy,cx+28,cy+12),fill=c,width=11)
    if t=='glo':d.ellipse((cx-58,cy-58,cx+58,cy+58),outline=b,width=11);d.ellipse((cx-24,cy-58,cx+24,cy+58),outline=b,width=9);d.line((cx-54,cy,cx+54,cy),fill=b,width=9)
if XL:
    RZ('plj',rr(107.6,86,3.2,8),z-.2,z+.02,SU,0,(0,42.5,0));RZ('pl',rr(107,85.4,3,8),z-.2,z+.5,C3,.45,(0,42.5,0),4);RZ('ma',rr(88,66.6,1.0,6),z,z+.56,NG,.12,(0,47,0),2);zs=z+.58
    im=Image.new('RGB',(1280,960),(232,231,226));d=ImageDraw.Draw(im);d.rectangle((0,0,1280,112),fill=(205,206,205));d.rectangle((0,860,1280,960),fill=(214,213,208));d.rounded_rectangle((470,876,810,944),30,fill=(246,246,243));d.text((640,910),'Abrir',font=fu(50),fill=(90,95,98),anchor='mm')
    for i,q in enumerate(((250,180,40),(120,130,140),(90,180,80),(240,120,60),(70,160,210))):x=150+i*245;d.ellipse((x-32,24,x+32,88),fill=q)
    for i,(q,tt) in enumerate([((255,150,30),'cam'),((60,170,90),'nota'),((240,80,90),'cor'),((70,130,220),'sol'),((60,120,210),'mus'),((120,90,200),'est'),((250,190,40),'rel'),((40,170,180),'glo')]):
        x0=58+(i%4)*296;y0=160+(i//4)*340;x1,y1=x0+272,y0+300;d.rounded_rectangle((x0+5,y0+9,x1+5,y1+9),48,fill=(190,189,184));d.rounded_rectangle((x0,y0,x1,y1),48,fill=(252,252,250));icono(d,(x0+x1)/2,(y0+y1)/2,q,tt)
    d.rounded_rectangle((52,154,336,466),52,outline=(50,190,220),width=12);im.save('/tmp/d1.png');pant('p1',84.6,63.4,'/tmp/d1.png',0,47,zs)
    rev('ps',[(11.8,z-.1),(11.8,z+.05),(11.2,z+.3),(10.6,z+.05),(10.0,z-.02),(0,z+.03)],C3,(-66,69,0),'z',96);rev('pd',[(0,z+.03),(9.9,z+.04)],SU,(-66,69,0),'z',96);rev('pa',[(0,z+1.75),(4.5,z+1.8),(5.8,z+2.05),(6.9,z+2.3),(7.6,z+2.1),(7.9,z+1.4),(7.9,z+.9),(5,z+.5),(5,z)],GC,(-66,69,0),'z',96)
    cruz(-66,43,z,19,6.6,1.8,BO)
    for x,y,tt,q in((65.5,69,'X',(.10,.30,.75)),(65.5,53,'B',(.60,.55,.04)),(57.5,61,'Y',(.02,.40,.28)),(73.5,61,'A',(.65,.05,.06))):bot(x,y,z,3.9,1.5,BO,tt,mat('l'+tt,q,.4,luz=.25),4.0)
    rev('cs',[(0,z+1.4),(1.4,z+1.5),(2.3,z+1.3),(2.7,z+.6),(2.7,z-.1)],GC,(55.5,78,0),'z',48)
    for y,tt in((35,'START'),(25.5,'SELECT')):bot(58,y,z,2.3,.9,BO);letra(tt,67.5,y,z,2.6,LE,IM)
    RZ('hj',rr(11.6,5.0,2.48,12),z,z+.53,SU,0,(0,8.2,0));RZ('ho',rr(11,4.4,2.18,12),z,z+1.1,BO,.35,(0,8.2,0));RZ('cas',[(-.9,-.8),(.9,-.8),(.9,.2),(1.3,.2),(0,1.3),(-1.3,.2),(-.9,.2)],z,z+1.13,LE,0,(0,8.2,0));caja('mic',(43,4,z+.1),(.8,1.6,.2),SU)
    for x,q,l in((54,(.05,.6,.9),1.6),(63,(.12,.12,.13),0),(71,(.7,.75,.05),1.4)):caja('lu',(x,2.2,z-.25),(.9,1.8,.7),mat('lz',q,.3,luz=l),.15,2)
    for x,w_ in((-44,40),):o=RZ('ran',rr(w_,3.4,.8,6),-.05,.25,SU);o.matrix_world=Matrix.Translation((x,1.0,5.4))@Matrix.Rotation(math.pi/2,4,'X')
    rev('ja',[(3.0,-.1),(2.8,-.15),(2.1,-.05),(1.7,.5),(0,.9)],SU,(0,0,2.9),'y',48)
    for s in(-1,1):caja('gat',(s*70,D-8,TB-3.2),(17,11.5,5.0),C2,1.6,5)
elif DS:
    RZ('plj',rr(77.5,57.5,3.2,8),z-.2,z+.45,C1,.45,(0,33.5,0),4);RZ('pl',rr(70,53,1.6,8),z-.2,z+.55,NG,.2,(0,33.5,0),2);zs=z+.57
    im=Image.new('RGB',(1280,960),(246,247,250));d=ImageDraw.Draw(im)
    for i in range(0,1280,40):d.line((i,0,i,960),fill=(228,230,238),width=3)
    for i in range(0,960,40):d.line((0,i,1280,i),fill=(228,230,238),width=3)
    def cj(x0,y0,x1,y1,c):d.rounded_rectangle((x0+6,y0+8,x1+6,y1+8),26,fill=(196,199,210));d.rounded_rectangle((x0,y0,x1,y1),26,fill=(255,255,255),outline=c,width=8)
    cj(150,110,1130,360,(70,130,210));d.rounded_rectangle((195,150,365,320),14,fill=(60,60,66));d.rectangle((225,180,335,265),fill=(220,60,70));d.text((420,235),'No hay ninguna tarjeta',font=fu(62,IM),fill=(60,62,70),anchor='lm')
    cj(150,420,620,660,(70,130,210));cj(660,420,1130,660,(70,130,210));d.text((385,540),'PICTOCHAT',font=fu(64),fill=(60,62,70),anchor='mm');d.text((895,540),'DESCARGA',font=fu(64),fill=(60,62,70),anchor='mm');cj(150,720,1130,870,(200,203,214));d.text((640,795),'Ajustes',font=fu(62,IM),fill=(60,62,70),anchor='mm')
    im.save('/tmp/d1.png');pant('p1',62.4,46.8,'/tmp/d1.png',0,33.5,zs)
    cruz(-52,33,z,17.5,6.2,1.9,BO)
    for x,y,t in((52,44.5,'X'),(52,30.5,'B'),(45,37.5,'Y'),(59,37.5,'A')):bot(x,y,z,3.3,1.5,BO,t,LE,3.3)
    for y,t in((19.5,'START'),(12.8,'SELECT')):bot(45.2,y,z,1.55,.8,BO);letra(t,54,y,z,2.5,LE,IM)
    for y in(56.5,):
        for x,c in((61.5,(.1,.9,.2)),(61.5-3,(.9,.35,.05))):rev('luz',[(0,z+.05),(.55,z+.04)],mat('lz',c,.3,luz=1.2 if c[1]>.5 else 0),(x,y,0),'z',20)
    # canto de delante
    o=RZ('vo',rr(13,3.0,1.2,6),0,.12,SU);o.matrix_world=Matrix.Translation((-50,.0,6.9))@Matrix.Rotation(math.pi/2,4,'X');o=RZ('vt',rr(3.6,2.2,.7,6),0,1.1,BO,.25);o.matrix_world=Matrix.Translation((-52,0,6.9))@Matrix.Rotation(math.pi/2,4,'X')
    texto('vl','VOL.',lambda u,v:(-50+u,-.02,9.6+v),LE,1.7,IM);o=RZ('gba',rr(60,7.0,.8,6),0,.1,SU);o.matrix_world=Matrix.Translation((0,0,5.2))@Matrix.Rotation(math.pi/2,4,'X');o=RZ('gb2',rr(59.4,6.4,.6,6),0,.16,C1,.05);o.matrix_world=Matrix.Translation((0,0,5.2))@Matrix.Rotation(math.pi/2,4,'X')
    for x in(47,54):rev('ja',[(2.1,-.14),(2.0,-.12),(1.5,0),(0,.6)],SU,(x,0,6.3),'y',40)
    for s in(-1,1):caja('gat',(s*57.5,D-7,TB-3.0),(17,11,5.2),C2,1.6,5)
else:
    RZ('plj',rr(75.5,60.5,2.2,8),z-.2,z+.02,SU,0,(0,31.5,0));RZ('pl',rr(75,60,2,8),z-.2,z+.28,C3,.25,(0,31.5,0),3);RZ('ma',rr(64,49,1.0,6),z,z+.34,NG,.12,(0,36.3,0),2);zs=z+.36
    im=Image.new('RGB',(1280,960),(232,231,226));d=ImageDraw.Draw(im);d.rectangle((0,0,1280,112),fill=(205,206,205));d.rectangle((0,860,1280,960),fill=(214,213,208));d.rounded_rectangle((470,876,810,944),30,fill=(246,246,243));d.text((640,910),'Abrir',font=fu(50),fill=(90,95,98),anchor='mm')
    for i,c in enumerate(((250,180,40),(120,130,140),(90,180,80),(240,120,60),(70,160,210))):x=150+i*245;d.ellipse((x-32,24,x+32,88),fill=c)
    R_=[((255,150,30),'cam'),((60,170,90),'nota'),((240,80,90),'cor'),((70,130,220),'sol'),((60,120,210),'mus'),((120,90,200),'est'),((250,190,40),'rel'),((40,170,180),'glo')]
    for i,(c,t) in enumerate(R_):
        x0=58+(i%4)*296;y0=160+(i//4)*340;x1,y1=x0+272,y0+300;d.rounded_rectangle((x0+5,y0+9,x1+5,y1+9),48,fill=(190,189,184));d.rounded_rectangle((x0,y0,x1,y1),48,fill=(252,252,250));cx,cy=(x0+x1)/2,(y0+y1)/2;d.rounded_rectangle((cx-94,cy-94,cx+94,cy+94),34,fill=c);b=(255,255,255)
        if t=='cam':d.rounded_rectangle((cx-62,cy-36,cx+62,cy+48),16,fill=b);d.ellipse((cx-32,cy-26,cx+32,cy+38),fill=c);d.rectangle((cx-24,cy-52,cx+24,cy-34),fill=b)
        if t=='nota':d.rectangle((cx-48,cy-58,cx+48,cy+58),fill=b);[d.line((cx-30,cy-30+j*28,cx+30,cy-30+j*28),fill=c,width=9) for j in range(3)]
        if t=='cor':d.ellipse((cx-58,cy-48,cx+2,cy+12),fill=b);d.ellipse((cx-2,cy-48,cx+58,cy+12),fill=b);d.polygon([(cx-54,cy-4),(cx+54,cy-4),(cx,cy+60)],fill=b)
        if t=='sol':d.ellipse((cx-34,cy-34,cx+34,cy+34),fill=b);[d.line((cx+44*math.cos(a),cy+44*math.sin(a),cx+66*math.cos(a),cy+66*math.sin(a)),fill=b,width=11) for a in np.arange(8)*math.pi/4]
        if t=='mus':d.ellipse((cx-56,cy+14,cx-12,cy+52),fill=b);d.ellipse((cx+14,cy+2,cx+58,cy+40),fill=b);d.line((cx-18,cy+30,cx-18,cy-46),fill=b,width=12);d.line((cx+52,cy+20,cx+52,cy-58),fill=b,width=12);d.polygon([(cx-24,cy-46),(cx+58,cy-62),(cx+58,cy-34),(cx-24,cy-18)],fill=b)
        if t=='est':d.polygon([(cx+(64 if j%2==0 else 27)*math.sin(j*math.pi/5),cy-(64 if j%2==0 else 27)*math.cos(j*math.pi/5)) for j in range(10)],fill=b)
        if t=='rel':d.ellipse((cx-58,cy-58,cx+58,cy+58),fill=b);d.line((cx,cy,cx,cy-38),fill=c,width=11);d.line((cx,cy,cx+28,cy+12),fill=c,width=11)
        if t=='glo':d.ellipse((cx-58,cy-58,cx+58,cy+58),outline=b,width=11);d.ellipse((cx-24,cy-58,cx+24,cy+58),outline=b,width=9);d.line((cx-54,cy,cx+54,cy),fill=b,width=9)
    d.rounded_rectangle((52,154,336,466),52,outline=(50,190,220),width=12);im.save('/tmp/d1.png');pant('p1',60.6,45.4,'/tmp/d1.png',0,36.3,zs)
    rev('ps',[(11.2,z-.1),(11.2,z+.05),(10.6,z+.35),(10.0,z+.05),(9.4,z-.02),(0,z+.03)],C3,(-50,46,0),'z',96);rev('pd',[(0,z+.03),(9.3,z+.04)],SU,(-50,46,0),'z',96)
    rev('pa',[(0,z+1.75),(4.5,z+1.8),(5.8,z+2.05),(6.7,z+2.3),(7.3,z+2.1),(7.6,z+1.4),(7.6,z+.9),(5,z+.5),(5,z)],GC,(-50,46,0),'z',96);cruz(-51.5,21.5,z,18,6.3,1.7,C1)
    for x,y,t in((50,52,'X'),(50,36.5,'B'),(42.3,44.3,'Y'),(57.7,44.3,'A')):bot(x,y,z,3.7,1.4,C1,t,LE,3.7)
    RZ('pw',rr(6.0,6.0,1.3,6),z-.2,z+.7,C1,.4,(44.5,11,0));rev('pwi',[(1.25,z+.72),(1.6,z+.72)],LE,(44.5,11,0),'z',40);caja('pwl',(44.5,12.3,z+.72),(.35,1.6,.04),LE);letra('POWER',54.5,11,z,2.1,LE,IM)
    RZ('tira',rr(66,6.0,1.0,6),z,z+.33,C3,.1,(0,6.2,0));zt=z+.34
    for x,t in((-22,'SELECT'),(0,'HOME'),(22,'START')):RZ('te',rr(15,4.2,1.2,6),z,z+.62,C1,.25,(x,6.2,0));letra(t,x+(1.3 if t=='HOME' else 0),6.2,z+.62,2.1,LE,IM)
    RZ('cas',[(-.9,-.8),(.9,-.8),(.9,.2),(1.3,.2),(0,1.3),(-1.3,.2),(-.9,.2)],zt,z+.65,LE,0,(-4.2,6.2,0));rev('mic',[(0,z+.3),(.45,z+.3)],SU,(30,3.2,0),'z',20)
    rev('ja',[(3.0,-.25),(2.8,-.3),(2.1,-.2),(1.7,.5),(0,.9)],SU,(0,0,2.7),'y',48)
    for x,c in((44,(.1,.5,1)),(56,(1,.45,.05))):o=RZ('lu',rr(2.2,1.0,.4,4),0,.2,mat('lz',c,.3,luz=1.3 if c[2]>.5 else .1));o.matrix_world=Matrix.Translation((x,1.0,5.6))@Matrix.Rotation(math.pi/2,4,'X')
    for s in(-1,1):caja('gat',(s*58.5,D-7.2,TB-3.2),(15.5,10.5,5.0),C3,1.6,5)
# ---------- bisagra
HZ=TB+.6 if DS else TB-.2
for a,b,m in((-W/2+.6,-W/2+15.5,C1),(-W/2+15.9,W/2-15.9,C2 if DS else C1),(W/2-15.5,W/2-.6,C1)):rev('bi',[(0,a),(HR-.7,a),(HR-.2,a+.2),(HR,a+.7),(HR,b-.7),(HR-.2,b-.2),(HR-.7,b),(0,b)],m,(0,HY,HZ),'x',72)
if DS:caja('mi',(0,HY-1.6,HZ+HR-.28),(.8,3.0,.3),SU)
for s in(-1,1):caja('so',(s*(W/2-8.2),HY-1,TB-1.5),(14.2,8,4),C1,1.2,4)
# ---------- tapa: del eje hacia atrás, la cara de dentro arriba
a=antes();TL=8.2 if DS else 8.4;L=80. if XL else 70.;z1=HZ+1.2;yc=HY+(3.9 if XL else 3.6)+L/2
if XL:
    RZ('tapa',rr(W,L,11,18),z1-TL,z1,C1,2.0,(0,yc,0),6);RZ('hj',rr(114.6,70.6,4.2,10),z1-.1,z1+.03,C2,0,(0,yc-4.0,0));RZ('ho',rr(109.4,66.8,1.2,8),z1-.1,z1+.12,NG,.08,(0,yc-4.4,0),2)
    w,h=1700,1020;im=Image.new('RGB',(w,h),(252,252,252));d=ImageDraw.Draw(im);f1=fu(100,IM);f2=fu(206);tot=f1.getlength('NINTENDO')+16+78+f2.getlength('3')+2+f2.getlength('DS')+30+f1.getlength('XL')*1.25;x=x9=(w-tot)/2;y=h/2+50;d.text((x,y+10),'NINTENDO',font=f1,fill=(24,24,26),anchor='ls');x+=f1.getlength('NINTENDO')+16
    for yy in(-64,20):d.rounded_rectangle((x,y+yy,x+62,y+yy+62),8,outline=(24,24,26) if yy<0 else (160,160,164),width=8)
    x+=78;d.text((x,y+84),'3',font=f2,fill=(206,20,34),anchor='ls');x+=f2.getlength('3')+2;d.text((x,y+84),'DS',font=f2,fill=(24,24,26),anchor='ls');x+=f2.getlength('DS')+30;d.text((x,y+84),'XL',font=fu(125,IM),fill=(24,24,26),anchor='ls')
    fn=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',170);nx=x9+40;d.text((nx,y-92),'new',font=fn,fill=(20,20,22),anchor='ls');nw=fn.getlength('new')
    for xx,cs in((nx-44,((230,40,50),(150,200,40),(30,150,220))),(nx+nw+44,((20,160,120),(245,170,40),(230,60,150)))):
        for j,q in enumerate(cs):s=-1 if xx<nx else 1;yy=y-142+(j-1)*52;xm=xx+(0 if j!=1 else s*12);d.polygon([(xm-17,yy-13+(j-1)*-s*6),(xm+17,yy-13+(j-1)*s*6),(xm+17,yy+13+(j-1)*s*6),(xm-17,yy+13+(j-1)*-s*6)],fill=q)
    im.save('/tmp/d2.png');pant('p2',105.8,63.4,'/tmp/d2.png',0,yc-4.4,z1+.14)
    rev('cm',[(3.0,z1+.02),(2.9,z1+.12),(2.4,z1+.14),(1.7,z1+.05),(1.2,z1+.02),(0,z1+.06)],mat('cm',(.015,.015,.018),.12,capa=1),(0,yc+L/2-5.0,0),'z',48);rev('ir',[(1.3,z1+.03),(0,z1+.08)],NG,(5.2,yc+L/2-5,0),'z',32)
    for s in(-1,1):
        rev('to',[(0,z1+1.0),(1.3,z1+.85),(2.0,z1+.3),(2.1,z1-.1)],C1,(s*38,yc+L/2-5,0),'z',40)
        for dx,dy in((0,0),(0,4.3),(0,-4.3),(4.3,0),(-4.3,0)):rev('al',[(0,z1+.05),(.85,z1+.045)],SU,(s*68.5+dx,yc+2+dy,0),'z',24)
        caja('co',(s*(W/2-.35),yc-20,z1-3),(1.2,16,2.2),SU,.4,3);caja('co2',(s*(W/2+.25),yc-13.5,z1-3),(1.4,5,1.9),CR,.4,3);letra('3D' if s>0 else 'VOL',s*70.5,yc-19,z1+.03,2.6,LE,IM);letra('OFF',s*73,yc-26.5,z1+.03,2.2,LE,IM)
        rev('ce',[(3.2,z1-TL+.1),(3.2,z1-TL-.3),(2.7,z1-TL-.4),(2.5,z1-TL-.15),(0,z1-TL-.1)],mat('ce',(.012,.012,.014),.12,capa=.8),(s*13,yc+L/2-8,0),'z',48)
    texto('lg','NINTENDO 3DS XL',lambda u,v:(-u,yc-4+v,z1-TL-.03),mat('lo',(.45,.52,.62),.2,.7),6.5,IB)
elif DS:
    RZ('tapa',rr(W,L,6.5,14),z1-TL,z1,C1,2.0,(0,yc,0),6);RZ('hun',rr(W-5.5,L-5.5,4.5,10),z1-.1,z1+.03,PAN,0,(0,yc,0));RZ('ho',rr(70.5,54,1.6,8),z1-.1,z1+.25,NG,.12,(0,yc+1,0),2)
    im=Image.new('RGB',(1280,960),(246,247,250));d=ImageDraw.Draw(im)
    for i in range(0,1280,40):d.line((i,0,i,960),fill=(228,230,238),width=3)
    for i in range(0,960,40):d.line((0,i,1280,i),fill=(228,230,238),width=3)
    d.rectangle((0,0,1280,92),fill=(70,130,210));d.text((40,46),'PILLAO',font=fu(52),fill='white',anchor='lm');d.text((1240,46),'20:45   01/01',font=fu(52),fill='white',anchor='rm');cx,cy=350,520;d.ellipse((cx-262,cy-262,cx+262,cy+262),fill='white',outline=(90,94,106),width=16)
    for i in range(12):t=i*math.pi/6;d.line((cx+214*math.sin(t),cy-214*math.cos(t),cx+240*math.sin(t),cy-240*math.cos(t)),fill=(90,94,106),width=14)
    t=math.radians(45*6);d.line((cx,cy,cx+190*math.sin(t),cy-190*math.cos(t)),fill=(70,130,210),width=18);t=math.radians(30*8.75);d.line((cx,cy,cx+125*math.sin(t),cy-125*math.cos(t)),fill=(60,62,70),width=24);d.ellipse((cx-20,cy-20,cx+20,cy+20),fill=(60,62,70))
    d.rounded_rectangle((690,250,1220,800),24,fill='white',outline=(200,203,214),width=8);d.rectangle((690,270,1220,330),fill=(70,130,210));d.text((955,300),'ENERO',font=fu(46),fill='white',anchor='mm')
    for i,q in enumerate('LMXJVSD'):d.text((735+i*73,372),q,font=fu(40),fill=(200,60,70) if i==6 else (90,94,106),anchor='mm')
    for n in range(1,32):
        c=(n+3)%7;f=(n+3)//7;x,y=735+c*73,436+f*68
        if n==1:d.rounded_rectangle((x-31,y-29,x+31,y+29),10,fill=(70,130,210))
        d.text((x,y),str(n),font=fu(40,IM),fill='white' if n==1 else (200,60,70) if c==6 else (60,62,70),anchor='mm')
    im.save('/tmp/d2.png');pant('p2',62.4,46.8,'/tmp/d2.png',0,yc+1,z1+.27)
    for s in(-1,1):
        for i in range(3):
            for j in range(2):rev('al',[(0,z1+.05),(.62,z1+.045)],SU,(s*50+(i-1)*4.2+(j-.5)*0,yc-3+(j-.5)*5.2+(.0),0),'z',24)
        for yy in(L/2-7.5,-L/2+8):RZ('go',rr(3.4,3.4,.7,4),z1,z1+.5,GO,.15,(s*41.5,yc+yy,0))
    # logotipo de fuera
    for dx in(0,5.2):RZ('lg',rr(4.4,7.2,.9,6),z1-TL-.06,z1-TL+.1,LE,0,(-52+dx,yc+L/2-11,0));RZ('lg2',rr(3.1,5.9,.5,6),z1-TL-.09,z1-TL+.1,C1,0,(-52+dx,yc+L/2-11,0))
else:
    RZ('tapa',rr(W,L,8,14),z1-TL,z1,C1,2.2,(0,yc,0),6);RZ('ca',rr(W-.3,L-.3,7.8,14),z1-TL+3.6,z1-TL+3.9,SU,0,(0,yc,0)) if 0 else None;RZ('mar',rr(W-1.4,L-1.4,7.2,14),z1-.5,z1+.35,mat('mar',(.010,.010,.011),.3),.5,(0,yc,0),4);RZ('pan',rr(W-5.4,L-4.6,5,12),z1,z1+.42,PAN,.1,(0,yc,0),2)
    w,h=1400,840;im=Image.new('RGB',(w,h),(252,252,252));d=ImageDraw.Draw(im);f1=fu(98,IM);f2=fu(196);x=(w-f1.getlength('NINTENDO')-16-78-f2.getlength('3')-2-f2.getlength('DS'))/2;y=h/2+8;d.text((x,y+66),'NINTENDO',font=f1,fill=(24,24,26),anchor='ls');x+=f1.getlength('NINTENDO')+16
    for yy in(-66,18):d.rounded_rectangle((x,y+yy,x+62,y+yy+62),8,outline=(24,24,26) if yy<0 else (160,160,164),width=8)
    x+=78;d.text((x,y+72),'3',font=f2,fill=(206,20,34),anchor='ls');x+=f2.getlength('3')+2;d.text((x,y+72),'DS',font=f2,fill=(24,24,26),anchor='ls');im.save('/tmp/d2.png');pant('p2',76.8,46.1,'/tmp/d2.png',0,yc-3.2,z1+.44)
    rev('cm',[(2.5,z1+.45),(2.3,z1+.5),(1.7,z1+.46),(1.2,z1+.44),(0,z1+.47)],mat('cm',(.02,.02,.024),.15,capa=1),(0,yc+L/2-8.0,0),'z',48)
    for s in(-1,1):
        for dx,dy in((0,0),(0,3.2),(0,-3.2),(3.2,0),(-3.2,0),(0,6.0) if 0 else (2.3,2.3),(-2.3,2.3),(2.3,-2.3),(-2.3,-2.3)):rev('al',[(0,z1+.45),(.48,z1+.445)],SU if 0 else mat('hu',(.05,.05,.055),.9),(s*52.5+dx,yc+2+dy,0),'z',20)
    caja('co',(W/2-.4,yc-12,z1-2.5),(1.4,16,2.2),SU,.4,3);caja('co2',(W/2+.3,yc-9,z1-2.5),(1.4,5,1.9),CR,.4,3);RZ('cu',[(0,0),(1.6,7),(0,7)],z1+.42,z1+.46,LE,0,(60.5,yc-15,0));letra('3D',56.5,yc-9,z1+.45,1.8,LE,IM);letra('OFF',56.5,yc-15,z1+.45,1.8,LE,IM)
    for s in(-1,1):rev('ce',[(3.0,z1-TL+.1),(3.0,z1-TL-.35),(2.5,z1-TL-.45),(2.3,z1-TL-.2),(0,z1-TL-.15)],NG if 0 else mat('ce',(.012,.012,.014),.12,capa=.8),(s*12,yc+L/2-9,0),'z',48)
    texto('lg','NINTENDO 3DS',lambda u,v:(-u,yc-4+v,z1-TL-.03),mat('lo',(.55,.75,.78),.2,.7),6.5,IB)
P=Matrix.Translation((0,HY,HZ));AB=math.radians(32)   # la tapa sube 32° respecto a estar plana del todo
mueve(a,P@Matrix.Rotation(AB,4,'X')@P.inverted())
mueve(set(),Matrix.Rotation(math.radians(30),4,'X'))
bpy.context.view_layer.update()
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
