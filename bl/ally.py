import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from PIL import Image,ImageDraw,ImageFilter
k='rog-ally';nuevo()
B=mat('blanco',(.74,.74,.75),.42);NG=mat('negro',(.010,.010,.012),.3);BR=mat('brillo',(.004,.004,.005),.07,capa=.6);GO=mat('goma',(.017,.017,.019),.6);VI=mat('vidrio',(.003,.003,.004),.06);HU=mat('hueco',(.003,.003,.003),.8);SU=mat('surco',(.25,.25,.26),.6);GR=mat('gris',(.30,.30,.32),.5);LU=mat('luz',(.03,.42,1),.3,luz=3.2)
DB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
Y=-10.5
# contorno de frente (mitad izquierda) y cuerpo con la cara inclinada en las empuñaduras
P=[(0,109),(-112,109),(-119,107.5),(-134,94),(-137,88),(-140,60),(-140,40),(-136,22),(-129,8),(-122,1.5),(-115,0),(-104,2),(-90,6.2),(-76,8),(0,8)]
C=P+[(-x,z) for x,z in P[::-1][1:-1]];M=Sdf2(chaikin(C,2),suave=.3)
L0,L1=np.array([-139.,96.]),np.array([-92.,2.]);nL=np.array([L1[1]-L0[1],-(L1[0]-L0[0])]);nL=nL/np.hypot(*nL)   # normal hacia fuera (abajo-izquierda)
fac=lambda x,z:np.maximum((-np.abs(x)-L0[0])*nL[0]+(z-L0[1])*nL[1],0)
def cara(x,z):return Y+fac(x,z)*.24
def atras(x,z):
    a=np.abs(x);g=np.clip((a-76)/34,0,1);g=g*g*(3-2*g);v=np.clip((100-z)/38,0,1);v=v*v*(3-2*v);return 9.5+11.5*g*v-2.0*np.clip((z-90)/20,0,1)
def cu(x,y,z):
    d=M(x,z);f=cara(x,z)-y;t=(y-atras(x,z))*.93
    q=-sm(-d,-f,-0.0001) if 0 else None
    R=3.2;a=np.sqrt(np.maximum(d+R,0)**2+np.maximum(t+R,0)**2)+np.minimum(np.maximum(d+R,t+R),0)-R
    r=1.6;return np.sqrt(np.maximum(a+r,0)**2+np.maximum(f+r,0)**2)+np.minimum(np.maximum(a+r,f+r),0)-r
implic('cuerpo',cu,(-143,-13,-2),(143,25,112),.5,B,28)
pl=lambda x,z,dy=.05:(lambda u,v:(x+u,cara(x+u,z+v)-dy,z+v))
def linea(a,b,w,m,dy=.03,n=24,cf=cara):
    a,b=np.array(a,float),np.array(b,float);t=(b-a)/np.hypot(*(b-a));p=np.array([-t[1],t[0]])*w/2;V=[];F=[]
    for i in range(n+1):
        c=a+(b-a)*i/n
        for s in(-1,1):q=c+s*p;V.append((q[0],cf(q[0],q[1])-dy,q[1]))
    for i in range(n):F.append((2*i,2*i+1,2*i+3,2*i+2))
    return obj('lin',V,F,m,suave=False)
for s in(-1,1):
    for i in range(6):   # rayitas finas de la empuñadura
        o=5+i*3.3;a=L0+nL*o+(L1-L0)*(.16+.035*i);b=L0+nL*o+(L1-L0)*(.70-.06*i);linea((s*-a[0] if s>0 else a[0],a[1]),(s*-b[0] if s>0 else b[0],b[1]),.22,SU)
# pantalla
prisma('cristal',rr(171,98.6,1.6,6),Y-.55,Y+.5,VI,.3,3,en=(0,0,58.2))
W,H=1760,990;yy,xx=np.mgrid[0:H,0:W].astype(float);u=xx/W;v=yy/H
im=np.stack([16+150*np.exp(-((u-.92)**2/.10+(v-.15)**2/.25)),12+26*np.exp(-((u-.1)**2/.1+(v-.9)**2/.3)),26+110*np.exp(-((u-.08)**2/.12+(v-.85)**2/.3))+50*np.exp(-((u-.92)**2/.10+(v-.15)**2/.25))],-1)
I=Image.fromarray(np.clip(im,0,255).astype('uint8')).convert('RGBA');D=ImageDraw.Draw(I)
# rayas diagonales rojas y una hilera de juegos inventados
cap=Image.new('RGBA',(W,H),(0,0,0,0));E=ImageDraw.Draw(cap)
for i,(x,w,a) in enumerate(((980,90,70),(1120,40,120),(1210,150,46),(1420,26,150),(1500,210,36))):E.polygon([(x+420,0),(x+420+w,0),(x+w-120,H),(x-120,H)],fill=(255,40,70,a))
I=Image.alpha_composite(I,cap);D=ImageDraw.Draw(I)
from PIL import ImageFont
f=lambda t:ImageFont.truetype(DB,t)
D.text((96,70),'20:45',font=f(54),fill=(255,255,255));D.rounded_rectangle((1560,82,1640,120),8,outline=(255,255,255),width=5);D.rectangle((1568,90,1622,112),fill=(255,255,255))
col=[((20,120,170),(8,40,90)),((230,120,30),(120,30,20)),((60,170,90),(10,60,50)),((170,60,200),(50,20,100)),((220,50,70),(80,10,40))]
def tarj(x,y,w,h,c,i,sel=0):
    g=np.linspace(0,1,h)[:,None,None];q=np.broadcast_to(np.array(c[0])*(1-g)+np.array(c[1])*g,(h,w,3)).astype('uint8');t=Image.fromarray(q).convert('RGB');d=ImageDraw.Draw(t);r=np.random.default_rng(i)
    if i%5==0:d.ellipse((w*.58,h*.12,w*.84,h*.12+w*.26),fill=(255,230,170));d.polygon([(0,h),(0,h*.7),(w*.3,h*.45),(w*.55,h*.72),(w*.8,h*.5),(w,h*.68),(w,h)],fill=(6,30,60))
    elif i%5==1:d.polygon([(w*.1,h),(w*.45,h*.3),(w*.55,h*.3),(w*.9,h)],fill=(60,16,16));d.rectangle((w*.485,h*.45,w*.515,h*.6),fill=(255,220,120));d.rectangle((w*.48,h*.7,w*.52,h*.95),fill=(255,220,120))
    elif i%5==2:[d.polygon([(x0,h*.9),(x0+w*.11,h*(.3+.2*r.random())),(x0+w*.22,h*.9)],fill=(8,50,44)) for x0 in np.linspace(-20,w*.85,7)]
    elif i%5==3:d.polygon([(w*.5,h*.16),(w*.68,h*.5),(w*.5,h*.84),(w*.32,h*.5)],fill=(240,200,255));d.polygon([(w*.5,h*.16),(w*.5,h*.84),(w*.32,h*.5)],fill=(200,140,240))
    else:d.ellipse((w*.3,h*.25,w*.7,h*.25+w*.4),outline=(255,210,210),width=int(w*.05));d.line((w*.5,h*.12,w*.5,h*.85),fill=(255,210,210),width=int(w*.03))
    ms=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(ms).rounded_rectangle((0,0,w*2-1,h*2-1),44,fill=255);I.paste(t,(x,y),ms.resize((w,h)))
    if sel:ImageDraw.Draw(I).rounded_rectangle((x-12,y-12,x+w+12,y+h+12),30,outline=(255,255,255),width=7)
tarj(96,200,560,330,col[0],0,1)
for i in range(3):tarj(700+i*330,200,290,330,col[i+1],i+1)
for i in range(5):tarj(96+i*320,600,290,210,col[(i+4)%5],(i+4)%5)
I.convert('RGB').save('/tmp/ally.png')
pantalla('pan',155,87.2,.3,'/tmp/ally.png',(0,Y-.58,59.5),luz=.8)
texto('rog','R O G',lambda a,b:(a,Y-.58,11.9+b),mat('rg',(.10,.10,.11),.4),2.6,DB)
# palancas con aro de luz
def palanca(cx,cz):
    y=Y;rev('marco',[(11.3,y+.6),(11.3,y-.35),(11.0,y-.55),(10.7,y-.5)],B,(cx,0,cz),k=128)
    rev('aro',[(10.75,y-.45),(9.2,y-.28),(8.7,y+.1)],LU,(cx,0,cz),k=128);rev('fondo',[(0,y-.1),(8.8,y-.14)],HU,(cx,0,cz))
    rev('cuello',[(0,y-5),(4,y-5),(4.6,y-2),(7.6,y-.1)],GO,(cx,0,cz));rev('seta',[(0,y-7.1),(4.9,y-7.3),(6.2,y-7.9),(7.1,y-8.35),(8.1,y-8.1),(8.6,y-7.2),(8.5,y-6.0),(7.3,y-5.0),(0,y-4.9)],GO,(cx,0,cz),k=128)
    for i in range(64):   # canto moleteado
        t=2*math.pi*i/64;caja('mo',(cx+8.55*math.cos(t),y-6.8,cz+8.55*math.sin(t)),(.35,1.9,.4),GO,rot=(0,-t,0))
palanca(-116,88);palanca(105,64)
# cruceta redonda de brillo
cx,cz=-100,65;rev('cr',[(0,Y-1.0),(4,Y-1.15),(9,Y-1.9),(10.6,Y-2.1),(11.3,Y-1.7),(11.5,Y-.8),(11.5,Y+.4)],BR,(cx,0,cz),k=128)
for r in(0,math.pi/2):
    V=[];F=[]
    for i in range(25):
        t=-10.3+20.6*i/24;h=Y-1.35-1.5*abs(t/10.3)**1.4
        for s in(-3.6,-3.1,3.1,3.6):a,b=(t,s) if not r else (s,t);V.append((cx+a,h+(.9 if abs(s)>3.5 else 0),cz+b))
    for i in range(24):
        for j in range(3):F.append((4*i+j,4*i+j+1,4*i+j+5,4*i+j+4))
    obj('cruz',V,F,BR)
def boton(x,z,t,c):
    y=Y;rev('jg',[(0,y-.02),(5.0,y-.05)],HU,(x,0,z));rev('bo',[(0,y-2.35),(2.6,y-2.3),(3.9,y-2.05),(4.55,y-1.5),(4.7,y-.8),(4.7,y+.3)],BR,(x,0,z));texto('t',t,lambda u,v:(x+u,y-2.42+.0125*((u*u+v*v)),z+v),mat('c'+t,c,.35,luz=.35),5.2,DB)
boton(117,100,'Y',(.50,.04,.10));boton(117,82,'A',(.05,.12,.50));boton(108,91,'X',(.02,.36,.34));boton(126,91,'B',(.25,.08,.45))
# teclas de al lado de la pantalla
def tecla(s,z,arr):
    x=s*90.2;Q=[(-2.6,-3.5),(2.6,-2.1 if arr else -3.5),(2.6,3.5 if arr else 2.1),(-2.6,3.5)];Q=[(-s*a,b) for a,b in Q]
    prisma('jg',[(a*1.13,b*1.1) for a,b in Q],Y-.04,Y+.3,SU,en=(x,0,z));prisma('te',Q,Y-.85,Y+.4,B,.45,3,en=(x,0,z));return x
x=tecla(-1,91,0);[prisma('i',rr(1.5,1.3,.2,3),Y-.9,Y-.8,GR,en=(x+a,0,91+b)) for a,b in((-.5,-.35),(.6,.5))]
x=tecla(-1,81.5,1);prisma('i',[(-1,-1),(-1,1),(1.1,0)],Y-.9,Y-.8,GR,en=(x,0,81.5))
x=tecla(1,91,0);[caja('i',(x,Y-.85,91+b),(2.3,.12,.34),GR) for b in(-.8,0,.8)]
x=tecla(1,81.5,1);prisma('i',rr(2.1,1.8,.5,4),Y-.9,Y-.8,GR,en=(x,0,81.5));prisma('i',rr(1.4,1.1,.3,4),Y-.94,Y-.8,B,en=(x,0,81.5))
for s in(-1,1):rev('mic',[(0,Y-.06),(.45,Y-.05)],HU,(s*88.5,0,102))
# altavoces: dos tiras de ranuras en diagonal
for s in(-1,1):
    for c in range(2):
        for i in range(17):
            z=38.5-i*1.62-c*3.2;x=93.2+ (0 if s>0 else 0)+c*6.1 if s>0 else -(99.3-c*6.1)
            an=-.62*1;ln=4.6 if 0<i<16 else 2.3;o=prisma('ra',rr(ln,.72,.35,4),0,.5,HU,en=(0,0,0));o.location=(x,cara(x,z)-.05,z);o.rotation_euler=(0,(.62 if s<0 else -.62),0)
# botones superiores
for s in(-1,1):
    Q=[(-84,108.4),(-84,110.6),(-113,110.9),(-121,108.6),(-136.2,95.2),(-137.6,90.5),(-136.0,89.5),(-133,93),(-118.5,106.5),(-111.5,108.3)];Q=[(s*-a,b) for a,b in Q];D2=Sdf2(chaikin(Q,2),h=.2,suave=.25)
    implic(f'lb{s}',lambda x,y,z:np.maximum(np.sqrt(np.maximum(D2(x,z)+.2,0)**2+np.maximum(np.abs(y+4.6)-3.4,0)**2)-.9,-99),(-140 if s<0 else 82,-10,87),(-82 if s<0 else 140,2,113),.35,BR,60)
    Q=[(-88,106),(-88,110),(-112,110.6),(-122,107),(-137,94),(-140,84),(-137,80),(-131,88),(-117,100),(-106,104)];Q=[(s*-a,b) for a,b in Q];D3=Sdf2(chaikin(Q,2),h=.25,suave=.4)
    def lt(x,y,z):
        d=D3(x,z);R=2.2;t=np.abs(y-11)-(9+np.clip((z-98)*-.15,-1,1.5));return np.sqrt(np.maximum(d+R,0)**2+np.maximum(t+R,0)**2)+np.minimum(np.maximum(d+R,t+R),0)-R
    implic(f'lt{s}',lt,(-142 if s<0 else 86,0,78),(-86 if s<0 else 142,24,113),.4,GO,60)
# canto de arriba: rejillas, encendido, volumen, auriculares
for x0 in(-52,26):
    prisma('rej',rr(40,6.2,1,5),108.6,109.1,HU,.0,2,'z',(x0+10,1.5,0))
    for i in range(20):caja('al',(x0-8.5+i*1.95,1.5,109.05),(.75,6.0,.5),B)
for x,w,h in((-76,9,3.2),(-63,5,3.2)):prisma('tk',rr(w,h,1.5,8),108.8,109.9,B,.3,3,'z',(x,1,0));prisma('tj',rr(w+.7,h+.7,1.8,8),108.8,109.08,SU,0,2,'z',(x,1,0))
prisma('usb',rr(9,3.2,1.55,8),108.8,109.12,HU,0,2,'z',(6,1.5,0));rev('jk',[(0,109.05),(1.8,109.1),(2.5,109.15),(2.6,109)],HU,(72,1,0),'z')
# parte de atrás
at=lambda x,z:float(atras(np.float64(x),np.float64(z)))
def detras(n,Q,x0,z0,m,dy=.06):
    return obj(n,[(x0+a,at(x0+a,z0+b)+dy,z0+b) for a,b in Q],[tuple(range(len(Q)))],m,suave=False)
for s in(-1,1):
    for i in range(13):
        w=46-i*1.1;detras('ve',[(-w/2+1.0,-.75),(w/2+1.0-1.5,-.75),(w/2+1.0,.75),(-w/2+2.5,.75)] if s>0 else [(-w/2-1.0+1.5,-.75),(w/2-1.0,-.75),(w/2-2.5,.75),(-w/2-1.0,.75)],s*(40-i*.55),93-i*2.7,HU)
    Q=rr(9,25,3.4,8);o=prisma('pal',Q,-1.2,1.5,GO,.9,4,en=(s*97,at(s*97,50)+.1,50));o.rotation_euler=(0,math.radians(-s*14),math.radians(s*17))
tx=lambda x0,z0,dy=.07:(lambda u,v:(x0-u,at(x0-u,z0+v)+dy,z0+v))
texto('rep','REPUBLIC OF GAMERS',tx(0,28),GR,5.2,DB,espacio=1.12)
for i,(x,w) in enumerate(((-52,2.2),(-46,1.2),(-41,3.4),(49,1.2),(54,2.6))):detras('di',[(-w/2-7,-9),(w/2-7,-9),(w/2+7,9),(-w/2+7,9)],x,47,SU)
for x,z in((-72,101),(72,101),(-70,14),(70,14),(0,101),(0,13)):rev('tor',[(0,0),(1.1,0),(1.5,.02)],SU,(x,at(x,z)+.06,z))
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
