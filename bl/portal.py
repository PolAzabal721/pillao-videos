import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from PIL import Image,ImageFilter,ImageDraw
k='ps-portal';nuevo();q=.1018;CX=1600;CZ=1070
P=lambda L:[((x-CX)*q,(CZ-y)*q) for x,y in L]
B=mat('blanco',(.80,.81,.83),.38);N=mat('negro',(.022,.024,.031),.42);NG=mat('goma',(.016,.017,.020),.62);VI=mat('vidrio',(.006,.006,.007),.10);AZ=mat('azul',(.01,.07,.80),.35,luz=.35);GR=mat('gris',(.30,.31,.34),.4);CL=mat('claro',(.70,.72,.77),.16,capa=.6);SU=mat('surco',(.10,.105,.12),.5)
izq=[(300,1086),(262,1076),(215,1042),(180,985),(157,920),(140,820),(133,710),(135,610),(146,500),(165,390),(190,300),(215,215),(235,150)]
arr=[(300,133),(380,112),(455,95),(500,97),(528,115),(540,150),(548,200),(562,262),(578,340),(586,385)]
W=izq+arr+[(579,420),(560,445),(530,462),(508,485),(492,520),(488,555),(495,590),(502,618),(495,655),(475,700),(440,780),(400,875),(370,950),(345,1010),(318,1080)]
G=izq+arr+[(600,450),(606,560),(590,640),(562,684),(520,740),(480,800),(440,880),(410,960),(385,1020),(360,1078),(330,1084)]
V=[(470,110),(540,104),(600,92),(650,66),(690,36),(760,30),(760,420),(735,470),(738,600),(700,660),(655,676),(610,680),(560,684),(500,640),(470,400)]   # puente negro
dW=Sdf2(chaikin(P(W)),suave=.25);dG=Sdf2(chaikin(P(G)),suave=.5);dV=Sdf2(chaikin(P(V)),suave=.4)
def grip(x,y,z,inf=0):
    d=dG(x,z)-inf;t=np.clip(z/104,0,1);R=15;u=np.clip(1+d/R,0,None)
    yc=7+3*(1-t)**2;hf=15.5-3.5*(1-t)**2+inf;hb=23-9*(1-t)**1.5+inf;a=np.where(y<yc,(yc-y)/hf,(y-yc)/hb)
    return (np.sqrt(u**2.2+np.abs(a)**2.4+1e-9)-1)*9
alto=lambda x,z:None
def cara(x,z):   # altura del frente de la empuñadura en un punto
    ys=np.linspace(-14,7,420);v=grip(np.full(420,x),ys,np.full(420,z));return ys[np.argmax(v<0)]
def esp(f,l):   # el lado derecho es el espejo del izquierdo
    return (lambda x,y,z:f(x,y,z)) if l<0 else (lambda x,y,z:f(-x,y,z))
xs=[p[0] for p in P(G)];lo0,hi0=min(xs)-2,max(xs)+2
def ho(l,a,b):return (a,b) if l<0 else (-b,-a)
H=.5
for l in(-1,1):
    a,b=ho(l,lo0,hi0)
    implic(f'grip{l}',esp(lambda x,y,z:grip(x,y,z,-.55),l),(a,-12,-2),(b,34,104),H,N,180)
    # cáscara blanca: delante según el dibujo y, por detrás, casi entera
    def blanca(x,y,z):
        g=grip(x,y,z);co=np.where(y<9,dW(x,z),dW(x,z)*.6+np.clip((y-9)*.10,0,2));return np.maximum(np.maximum(g,-grip(x,y,z,-1.6)),co+.15)
    implic(f'blanca{l}',esp(blanca,l),(a,-12,-2),(b,34,104),.4,B,48)
    implic(f'azul{l}',esp(lambda x,y,z:np.maximum(np.maximum(grip(x,y,z,-.25),-grip(x,y,z,-1.5)),np.maximum(np.abs(dW(x,z)-.35)-.55,np.maximum(y-8,np.maximum(z-91,30-z)*.5-0)) ),l),(a,-12,-2),(b,9,104),.35,AZ,48)
    # puente negro entre la empuñadura y la pantalla, con la cúpula de la palanca
    sx,sz=(610-CX)*q,(CZ-552)*q
    def puente(x,y,z):
        d=dV(x,z);p=np.maximum(d,np.abs(y-8.5)-9.5);p=np.sqrt(np.maximum(d+2.5,0)**2+np.maximum(np.abs(y-8.5)-7,0)**2)-2.5
        r=np.sqrt((x-sx)**2+(z-sz)**2+((y-3.5)*.95)**2)-13.2;s=sm(p,r,3.5);cav=np.maximum(np.sqrt((x-sx)**2+(z-sz)**2)-9.5-np.clip(-y-6,0,4)*.25,y+4.6);return np.maximum(s,-cav)
    a2,b2=ho(l,-116,-80);implic(f'puente{l}',esp(puente,l),(a2,-14,30),(b2,24,110),.4,N,60)
    X=sx if l<0 else -sx
    rev(f'copa{l}',[(0,-4.2),(6,-4.6),(9.3,-4.2),(9.6,-3)],NG,(X,0,sz));rev(f'cuello{l}',[(0,-15),(3.6,-15),(3.9,-12),(5.5,-6.5),(7,-4.4),(0,-4)],NG,(X,0,sz))
    rev(f'palanca{l}',[(0,-17.0),(3.6,-17.1),(4.5,-17.5),(5.3,-18.5),(6.4,-18.9),(7.3,-18.5),(7.8,-17.4),(7.8,-15.9),(7.2,-14.9),(5,-14.4),(0,-14.4)],NG,(X,0,sz),k=128)
    for i in range(60):   # estrías del borde
        t=2*math.pi*i/60;caja('es',(X+7.75*math.cos(t),-16.6,sz+7.75*math.sin(t)),(.32,1.3,.32),N)
    # gatillos
    ga=P([(262,142),(262,118),(300,95),(360,72),(420,66),(448,72),(455,98),(455,150),(262,190)]);dT=Sdf2(chaikin(ga,2),suave=.3)
    implic(f'gatillo{l}',esp(lambda x,y,z:np.sqrt(np.maximum(dT(x,z)+1.6,0)**2+np.maximum(np.abs(y-9.5)-6.4,0)**2)-1.6,l),(ho(l,-138,-113)[0],0,84),(ho(l,-138,-113)[1],19,105),.4,N,180)
    g2=P([(252,190),(262,150),(310,120),(420,98),(470,110),(470,200),(252,240)]);dU=Sdf2(chaikin(g2,2),suave=.3)
    implic(f'gatillo2{l}',esp(lambda x,y,z:np.sqrt(np.maximum(dU(x,z)+2.5,0)**2+np.maximum(np.abs(y-25)-6.5,0)**2)-2.5,l),(ho(l,-139,-112)[0],14,80),(ho(l,-139,-112)[1],36,103),.45,N,180)
# tableta
def tab(w,h,r):return rr(w,h,r,16)
zc=(CZ-550)*q
prisma('tableta',tab(191.4,105.9,6.2),.2,13.5,N,1.6,5,en=(0,0,zc));prisma('vidrio',tab(188.6,103.2,5),-.25,1,VI,.25,3,en=(0,0,zc))
prisma('tapa',tab(150,70,8),13,14.2,N,.6,3,en=(0,0,zc))
# imagen de la pantalla
wi,hi_=1770,996;yy,xx=np.mgrid[0:hi_,0:wi].astype(float);r=np.hypot((xx-wi/2),(yy-hi_/2)*1)/1;im=np.zeros((hi_,wi,3))
im+=np.array([22,22,26])*(1-.55*yy/hi_)[...,None];ring=lambda R,s:np.exp(-((r-R)/s)**2)
im+=ring(318,95)[...,None]*np.array([58,24,190])*.85+ring(312,26)[...,None]*np.array([150,92,235])+ring(372,10)[...,None]*np.array([70,40,190])*.5+ring(352,5)[...,None]*np.array([120,80,230])*.5
ins=np.clip((302-r)/3,0,1)[...,None];im=im*(1-ins)+ins*(np.array([24,18,70])+np.array([22,10,70])*(r/302)[...,None]**3)
g=np.random.default_rng(4)
for _ in range(190):
    a,R=g.uniform(0,6.283),300*math.sqrt(g.uniform(0,1));x,y=int(wi/2+R*math.cos(a)),int(hi_/2+R*math.sin(a));s=g.choice([1,1,2,3]);im[y-s:y+s,x-s:x+s]+=np.array([70,70,230])*g.uniform(.4,1)
I=Image.fromarray(np.clip(im,0,255).astype('uint8'));lg=Image.open('/tmp/fo/g1/pro_00.png').convert('L').resize((300,300));m=lg.point(lambda v:255-v);bb=m.crop((20,20,262,262)).getbbox();m=m.crop((20,20,262,262)).crop(bb);m=m.resize((170,int(170*m.height/m.width)),Image.LANCZOS);I.paste((255,255,255),(wi//2-85,hi_//2-m.height//2),m)
D=ImageDraw.Draw(I);from PIL import ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',34);D.text((1400,72),'22:22',fill=(225,225,232),font=f)
D.rounded_rectangle((1310,78,1352,102),5,outline=(225,225,232),width=3);D.rectangle((1316,84,1340,96),fill=(225,225,232));D.line((1540,82,1584,82),fill=(225,225,232),width=4);D.line((1540,98,1584,98),fill=(225,225,232),width=4);D.ellipse((1562,75,1576,89),fill=(225,225,232));D.ellipse((1548,91,1562,105),fill=(225,225,232))
I.save('/tmp/portal.png');pantalla('pan',177,99.6,.5,'/tmp/portal.png',(0,-.30,(CZ-530)*q))
# cruceta y botones
def petalo(cx,cz,rot,mt):
    L=[(-4.4,6.0),(4.4,6.0),(4.7,1.5),(4.3,-.6),(.9,-4.6),(-.9,-4.6),(-4.3,-.6),(-4.7,1.5)];c,s=math.cos(rot),math.sin(rot);return [(cx+x*c-z*s,cz+x*s+z*c) for x,z in chaikin(L,3)]
def sobre(n,C,mt,h0,h1,r):   # pieza que sigue la inclinación de la empuñadura
    cx,cz=np.mean(C,0);l=-1 if cx<0 else 1;e=.8;f=lambda x,z:cara(-abs(x),z);y0=f(cx,cz);gx=(f(cx+e,cz)-f(cx-e,cz))/2/e;gz=(f(cx,cz+e)-f(cx,cz-e))/2/e
    o=prisma(n,[(x-cx,z-cz) for x,z in C],h0,h1,mt,r,4);o.location=(cx,y0,cz)
    from mathutils import Vector as Ve;nn=Ve((gx,-1,gz)).normalized();o.rotation_euler=Ve((0,-1,0)).rotation_difference(nn).to_euler();return o,y0
dx,dz=(384-CX)*q,(CZ-349)*q
for i,(ox,oz,ro) in enumerate(((0,7.1,0),(0,-7.3,math.pi),(-7.3,0,math.pi/2),(7.3,0,-math.pi/2))):
    C=petalo(dx+ox,dz+oz,ro,CL);sobre(f'sur{i}',[(np.mean(C,0)[0]+(x-np.mean(C,0)[0])*1.07,np.mean(C,0)[1]+(z-np.mean(C,0)[1])*1.06) for x,z in C],SU,-.12,.6,.05);sobre(f'pet{i}',C,CL,-1.5,.5,.7)
    t=[(-.9,-.6),(.9,-.6),(0,.8)];c,s=math.cos(ro),math.sin(ro);a=(dx+ox*1.18,dz+oz*1.18);sobre(f'fl{i}',[(a[0]+x*c-z*s,a[1]+x*s+z*c) for x,z in t],GR,-1.58,-1.3,0)
for i,(ox,oz,s) in enumerate(((0,7.4,'t'),(0,-7.4,'x'),(-7.4,0,'c'),(7.4,0,'o'))):
    cx,cz=-dx+ox,dz+oz;sobre(f'bs{i}',[(cx+x,cz+z) for x,z in circ(4.95)],SU,-.12,.6,.05);sobre(f'bo{i}',[(cx+x,cz+z) for x,z in circ(4.65)],CL,-1.7,.5,.9)
    def tr(A,B_,n,w=.2):
        A,B_=np.array(A),np.array(B_);v=B_-A;L=np.hypot(*v);u=v/L;p=np.array([-u[1],u[0]])*w;sobre(n,[tuple(np.array((cx,cz))+c) for c in(A+p,B_+p,B_-p,A-p)],GR,-1.80,-1.5,0)
    if s=='t':T=[(0,2.1),(-1.95,-1.25),(1.95,-1.25)];[tr(T[j],T[(j+1)%3],f'g{i}{j}') for j in range(3)]
    if s=='x':tr((-1.7,-1.7),(1.7,1.7),'x1');tr((-1.7,1.7),(1.7,-1.7),'x2')
    if s=='c':T=[(-1.6,-1.6),(1.6,-1.6),(1.6,1.6),(-1.6,1.6)];[tr(T[j],T[(j+1)%4],f'g{i}{j}') for j in range(4)]
    if s=='o':T=circ(2,28);[tr(T[j],T[(j+1)%28],f'g{i}{j}') for j in range(28)]
for l in(-1,1):   # crear y opciones
    cx,cz=(495-CX)*q,(CZ-186)*q;t=.14;L=[(x*math.cos(t)-z*math.sin(t),x*math.sin(t)+z*math.cos(t)) for x,z in rr(3.9,7,1.95,10)];C=[(l*-1*(cx+x),cz+z) for x,z in L]
    sobre(f'cs{l}',[(np.mean(C,0)[0]+(x-np.mean(C,0)[0])*1.08,cz+(z-cz)*1.05) for x,z in C],SU,-.1,.4,.03);sobre(f'cr{l}',C,B,-.6,.4,.3)
# logotipo y silencio en el puente
calco('ps','/tmp/fo/g1/pro_00.png',lambda u,v:((600-CX)*q+u,-1.1,(CZ-190)*q+v),VI,alto=6.6);prisma('mute',rr(7,1.5,.7),-1.5,0,NG,.3,2,en=(-(600-CX)*q,0,(CZ-205)*q))
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
