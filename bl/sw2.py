import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from PIL import Image,ImageFilter,ImageDraw
k='switch-2';nuevo();q=.1018;HT=116.;T=13.9;WT=201.
G=mat('gris',(.052,.054,.058),.50);G2=mat('gris2',(.030,.032,.035),.42);NG=mat('goma',(.020,.021,.023),.58);VI=mat('vidrio',(.004,.004,.005),.07);AZ=mat('azul',(.045,.42,.72),.4);RO=mat('rojo',(.85,.12,.07),.4);LE=mat('letra',(.34,.35,.37),.5);HU=mat('hueco',(.003,.003,.003),.6);LO=mat('logo',(.16,.165,.175),.45);SU=mat('surco',(.010,.010,.011),.6)
zz=lambda y:(1148-y)*q;xi=lambda x:-WT/2-(349-x)*q;xd=lambda x:WT/2+(x-653)*q
IZ=[(520,8),(349,8),(300,10),(220,25),(140,70),(75,145),(32,230),(11,320),(5,450),(5,700),(12,860),(40,960),(92,1050),(170,1114),(260,1143),(349,1148),(520,1148)]
M=Sdf2(chaikin([(xi(x),zz(y)) for x,y in IZ],3),suave=.3)
def red(d,y,y0,y1,Rf,Rb):   # extrusión con el canto redondeado, distinto delante y detrás
    c=(y0+y1)/2;R=np.where(y<c,Rf,Rb);h=(y1-y0)/2;return np.sqrt(np.maximum(d+R,0)**2+np.maximum(np.abs(y-c)-(h-R),0)**2)+np.minimum(np.maximum(d+R,np.abs(y-c)-(h-R)),0)-R
esp=lambda f,l:(lambda x,y,z:f(x,y,z)) if l<0 else (lambda x,y,z:f(-x,y,z))
B0=(-T/2,T/2)
for l in(-1,1):
    a,b=(-138,-100.5) if l<0 else (100.5,138)
    def cu(x,y,z):return np.maximum(red(M(x,z),y,*B0,5.2,4.2),x+100.72)
    implic(f'mando{l}',esp(cu,l),(a,-9,-1),(b,9,118),.35,G,50)
    # L / R: banda que abraza la esquina de arriba
    def ele(x,y,z):
        d=M(x,z);return np.maximum(np.maximum(np.sqrt(np.maximum(np.abs(d-.2)-.9,0)**2+np.maximum(np.abs(y+.2)-3.0,0)**2)-.55,86.5-z),x+105.3)
    implic(f'ele{l}',esp(ele,l),(a-2,-6,80),(b+2,6,121),.3,G2,60)
    ZL=[(xi(x),zz(y)) for x,y in((296,2),(220,18),(140,62),(72,140),(28,225),(4,268),(62,270),(112,236),(160,176),(222,128),(296,104))];DZ=Sdf2(chaikin(ZL,3),suave=.5)
    implic(f'zeta{l}',esp(lambda x,y,z:red(DZ(x,z)-.4,y,T/2-1,T/2+8.4-np.clip((z-88)*.09,-2,2.4),1,4.6),l),(a-2,4,80),(b+2,18,120),.35,G2,180)
    implic(f'base{l}',esp(lambda x,y,z:red(DZ(x,z)-1.6,y,T/2-2,T/2+3.2,1,2.8),l),(a-3,3,80),(b+3,13,122),.4,G,180)
def palanca(cx,cz,m):
    y=-T/2;rev('aro',[(8.3,y+.5),(8.3,y-.25),(8.7,y-.55),(9.2,y-.55),(9.55,y-.25),(9.55,y+.5)],m,(cx,0,cz),k=128);rev('fondo',[(0,y-.05),(8.4,y-.1)],SU,(cx,0,cz))
    rev('cuello',[(0,y-4),(4,y-4),(4.6,y-1.4),(7.2,y+.1)],m if False else NG,(cx,0,cz));rev('seta',[(0,y-5.9),(4.6,y-5.95),(5.5,y-6.15),(5.9,y-6.75),(6.9,y-6.85),(7.8,y-6.3),(8.15,y-5.3),(7.9,y-4.3),(6.6,y-3.7),(0,y-3.7)],NG,(cx,0,cz),k=128)
    for i in range(4):
        t=i*math.pi/2;caja('muesca',(cx+6.6*math.cos(t),y-6.83,cz+6.6*math.sin(t)),(2.0 if i%2==0 else .4,.35,.4 if i%2==0 else 2.0),SU)
def boton(cx,cz,r=4.15,alto=1.25,n='b'):
    y=-T/2;rev('jg',[(0,y-.02),(r+.32,y-.04)],SU,(cx,0,cz));rev(n,[(0,y-alto),(r-.9,y-alto+.02),(r-.28,y-alto+.2),(r,y-alto+.7),(r,y+.3)],G2,(cx,0,cz),k=96);return y-alto
def plano(y):return lambda cx,cz:(lambda u,v:(cx+u,y-.06,cz+v))
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-ExtraLight.ttf'
def poli(n,P,y,m):return prisma(n,P,y-.07,y+.05,m)
palanca(xi(184),zz(298),AZ);palanca(xd(816),zz(592),RO)
for (x,y),ro in zip(((184,506),(100,587),(267,587),(184,668)),(0,math.pi/2,-math.pi/2,math.pi)):
    h=boton(xi(x),zz(y));c,s=math.cos(ro),math.sin(ro);poli('fl',[(xi(x)+u*c-v*s,zz(y)+u*s+v*c) for u,v in((-1.45,-1.1),(1.45,-1.1),(0,1.5))],h,SU)
for (x,y),t in zip(((816,222),(732,303),(900,303),(816,384)),'XYAB'):
    h=boton(xd(x),zz(y));texto('t',t,plano(h)(xd(x),zz(y)),LE,5.6,F)
def barra(cx,cz,w,hh,alt=.9,r=.5):prisma('jg',rr(w+.6,hh+.6,r+.2,6),-T/2-.04,-T/2+.2,SU,en=(cx,0,cz));prisma('ba',rr(w,hh,r,6),-T/2-alt,-T/2+.3,G2,.25,3,en=(cx,0,cz))
barra(xi(288),zz(137),5.7,1.7)
mx,mz=xd(712),zz(142);barra(mx,mz,5.8,1.8);barra(mx,mz,1.8,5.8)
barra(xi(256),zz(791),6.1,6.1,.7,.9);rev('cap',[(1.95,-T/2-.72),(2.2,-T/2-.78),(2.45,-T/2-.72)],SU,(xi(256),0,zz(791)))
h=boton(xd(744),zz(797),3.75,.9);hx,hz=xd(744),zz(797);poli('casa',[(hx+a,hz+b) for a,b in((-1.5,-1.5),(1.5,-1.5),(1.5,.1),(2.1,.1),(0,2.0),(-2.1,.1),(-1.5,.1))],h,SU)
barra(xd(744),zz(914),6.1,6.1,.7,.9);texto('c','C',plano(-T/2-.7)(xd(744),zz(914)),SU,5.0,'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
# consola
c=caja('tableta',(0,0,HT/2),(WT-.25,T,HT),G,1.1,4)
prisma('cristal',rr(WT-3.2,HT-4.4,1.2,8),-T/2-.35,-T/2+.5,VI,.25,3,en=(0,0,HT/2))
W,Hh=1750,984;yy,xx=np.mgrid[0:Hh,0:W].astype(float);u=xx/W;v=yy/Hh
im=np.stack([20+150*np.clip(u*1.5-.55,0,1)**1.1+30*(1-v)*u,40*(1-u)**1.5+18,70*(1-u)+40],-1)*(1-.35*v)[...,None];im[...,1]+=70*np.clip(.55-u,0,1)*(1-abs(v-.35));im[...,2]+=50*np.exp(-((u-.42)/.2)**2)
I=Image.fromarray(np.clip(im,0,255).astype('uint8')).convert('RGB');g=np.random.default_rng(11)
for _ in range(58):
    r=int(g.uniform(40,170));x=int(g.uniform(0,W));y=int(g.uniform(0,Hh));t=x/W;col=(int(25+190*t),int(150*(1-t)+40),int(150*(1-t)+70));cap=Image.new('RGBA',(W,Hh),(0,0,0,0));ImageDraw.Draw(cap).ellipse((x-r,y-r,x+r,y+r),fill=col+(int(g.uniform(22,60)),));I=Image.alpha_composite(I.convert('RGBA'),cap.filter(ImageFilter.GaussianBlur(g.uniform(2,9)))).convert('RGB')
lg=Image.open('/tmp/fo/g1/sw2_23.png').convert('RGBA');m=lg.split()[3];m=m.crop(m.getbbox());m=m.resize((560,560*m.height//m.width),Image.LANCZOS);I.paste((255,255,255),((W-m.width)//2,(Hh-m.height)//2),m);I.save('/tmp/sw2.png')
pantalla('pan',175,98.4,.4,'/tmp/sw2.png',(0,-T/2-.37,HT/2),luz=.8)
# trasera: logotipo, pata y altavoces
calco('logo2','/tmp/fo/g1/sw2_23.png',lambda a,b:(-a,T/2+.05,HT*.56+b),LO,alto=34,canal='alfa')
def linea(n,P,y,w,m):
    for (a,b),(c,d) in zip(P,P[1:]):
        L=math.hypot(c-a,d-b);o=caja(n,((a+c)/2,y,(b+d)/2),(L+w,.12,w),m);o.rotation_euler=(0,-math.atan2(d-b,c-a),0)
linea('pata',[(-92,4),(-92,46),(-82,46),(-82,18),(82,18),(82,46),(92,46),(92,4)],T/2+.02,.55,SU)
prisma('pie',rr(163,12.4,2),T/2-.1,T/2+.5,G2,.3,3,en=(0,0,10.2))
# canto de arriba: rejillas, encendido, volumen, auriculares, conexión y tapa del juego
def arriba(x0,x1,w,m,z=HT,alt=.12,r=None):
    a=(500-x0)*.201*-1;b=(500-x1)*.201*-1;P=rr(abs(b-a),w,min(w/2-.01,abs(b-a)/2-.01) if r is None else r,10);o=prisma('ar',P,z-.3,z+alt,m,.05,2,'z',((a+b)/2*1,.2,0));return o
for a,b in((401,478),(485,562),(569,646)):
    arriba(a,b,5.0,HU);
    for i in range(9):x=(a+6+i*8.2-500)*.201;caja('al',(x,.2,HT+.06),(.5,4.4,.2),G)
arriba(72,109,4.2,G2,alt=.5);arriba(125,204,3.8,G2,alt=.5);arriba(669,713,3.6,SU);arriba(672,710,2.6,HU,alt=.15);rev('jack',[(0,HT+.14),(1.6,HT+.14),(2.1,HT+.1),(2.1,HT)],SU,((754-500)*.201,.2,0),'z');arriba(785,915,9.6,G2,alt=.18,r=.8);rev('sens',[(0,HT+.12),(1.9,HT+.1)],SU,((291-500)*.201,.2,0),'z')
for a,b in((192,397),(604,808)):
    P=rr((b-a)*.201,5.2,1,8);prisma('alt',P,-.12,.3,HU,.05,2,'z',(((a+b)/2-500)*.201,.4,0))
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
