import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
k=sys.argv[1];pro=k=='ps5-pro';nuevo()
H=388 if pro else 358;D=216;e3=lambda a:a
B=mat('blanco',(.80,.81,.83),.36);N=mat('negro',(.020,.021,.025),.34);NM=mat('mate',(.018,.019,.022),.5);AZ=mat('azul',(.02,.05,.55),.4,luz=.55);ME=mat('metal',(.72,.73,.75),.16,1);LO=mat('logo',(.02,.02,.025),.3);HU=mat('hueco',(.002,.002,.002),.6);GR=mat('gris',(.25,.26,.28),.4)
e=1
xf=pchip([0,.37,.62,.81,1],[10,14,19,24.6,33]);xm=pchip([0,.1,.23,.45,.62,.8,1],[37.6,35.2,32.6,30,29.2,32.6,37])
ss=lambda a:(lambda q:q*q*(3-2*q))(min(max(a,0),1))
def X(s,t,d=False):
    a,b=xf(t),xm(t);u=min(s/.78,1);x=a+(b-a)*(1-(1-u)**2.1)-(2.5*max(0,(s-.78)/.22)**2)
    if d:
        w=ss((.53-t)/.115)
        if w>0:q=min(s/.17,1);x2=a+(53.8-a)*(1-(1-q)**2.6)**(1/1.25)-3*max(0,(s-.8)/.2)**2;x=x*(1-w)+x2*w
    return x
R=9
def borde(z,z0,z1,r=R):
    """recorte de las esquinas redondeadas: cuánto entra el borde a esa altura"""
    q=min(z-z0,z1-z);return r-math.sqrt(max(0,r*r-(r-q)**2)) if q<r else 0
raya=lambda s:(.622-.092*s)*H   # altura de la raya: baja hacia atrás
gap=34 if pro else 4.6
def placa(n,lado,arriba,disco=False):
    nu,nv=90,120
    def zz(s,v):
        v2=v;c=raya(s);return (c+gap/2)+(H-c-gap/2)*v2 if arriba else (c-gap/2)*v2
    def fil(v):   # más filas junto a las esquinas
        return .5-.5*math.cos(math.pi*v)
    def col(u):return .5-.5*math.cos(math.pi*u)
    def punto(u,v,den):
        v=fil(v);u=col(u);s=u;z=zz(s,v);lo,hi=((raya(s)+gap/2),H) if arriba else (0,raya(s)-gap/2)
        rlo,rhi=(3.2,R) if arriba else (R,3.2);a=max(borde(z,lo,hi+1e6,rlo),borde(z,lo-1e6,hi,rhi))
        y=a+(D-2*a)*u;s=y/D;z=zz(s,v);x=X(s,z/H,disco);return x,y-D/2,z
    def fuera(u,v):x,y,z=punto(u,v,0);return lado*x,y,z
    def dentro(u,v):
        x,y,z=punto(u,v,1);h=.5;s=(y+D/2)/D;t=z/H;dx=(X(min(s+.004,1),t,disco)-X(max(s-.004,0),t,disco))/(D*(min(s+.004,1)-max(s-.004,0)));n=math.hypot(1,dx);g=2.6;return lado*(x-g/n),y+g*dx/n,z
    return chapa(n,nu,nv,fuera,dentro,B,.8)
for l in(1,-1):
    d=(l==1 and not pro);placa(f'arriba{l}',l,True,d);placa(f'abajo{l}',l,False,d)
    # lamas o raya negra que abraza la placa
    n=4 if pro else 1
    for i in range(n):
        al=gap/n if pro else gap+3
        def lam(u,v,den,i=i,al=al,l=l,d=d):
            s=.012+.976*u;c=raya(s)-gap/2+(i+.5)*gap/n if pro else raya(s);w=(v-.5)*(al-(1.6 if pro else 0));z=c+w;b=(1.2+3.2*math.sqrt(max(0,1-(2*v-1)**2))) if pro else -1.4
            x=X(s,z/H,d)-3.2+(b if not den else -3);return l*x,s*D-D/2,z
        o=chapa(f'lama{l}{i}',60,13,lambda u,v:lam(u,v,0),lambda u,v:lam(u,v,1),N,.3)
# cuerpo negro
def W(s,t):a=(pchip([0,.37,.62,.81,1],[8.2,13,18,22,25.6]))(t);b=xm(t)-5;u=min(s/.6,1);return a+(b-a)*(1-(1-u)**2)
zt=lambda s:H-11-16*s*s
def cuerpo(n,z0,mt):
    nz,ny=70,40;V=[];F=[];per=[]
    def anillo(v):
        P=[]
        for j in range(ny+1):
            s=j/ny;z=z0+(zt(s)-z0)*v;rec=7+5*ss((z/H-.3)/.7);y=rec+(D-rec-6)*s;P.append((W(s,z/H),y-D/2,z))
        Q=[]
        for i in range(1,14):   # frente ligeramente hundido
            q=i/14;x0,y0,_=P[0];z=P[0][2];Q.append((-x0+2*x0*q,y0+2.2*math.sin(math.pi*q)*ss((z/H-.15)/.6),z-(3.5*math.sin(math.pi*q) if v>.97 else 0)))
        return [(-a,b,c) for a,b,c in reversed(P)]+Q+P
    A=[anillo(v/nz) for v in range(nz+1)];m=len(A[0])
    for a in A:V+=a
    for v in range(nz):
        for i in range(m):F.append((v*m+i,v*m+(i+1)%m,(v+1)*m+(i+1)%m,(v+1)*m+i))
    F.append(tuple(range(m-1,-1,-1)));F.append(tuple(nz*m+i for i in range(m)));o=obj(n,V,F,mt,ang=50);bisel(o,1.6,4,55);return o
cu=cuerpo('cuerpo',3,N)
yf=lambda z:7+5*ss((z/H-.3)/.7)-D/2
# luz azul entre el cuerpo y las placas
for l in(1,-1):
    def tira(u,v,den,l=l):z=14+(H-44)*v;x=W(0,z/H)+.5+1.5*u;return l*x,yf(z)+1.3+(1.4 if den else 0),z
    cr=(.622*H-gap/2-4-14)/(H-44),(.622*H+gap/2+4-14)/(H-44)
    for q,(a0,a1) in enumerate(((0,cr[0]),(cr[1],1))):chapa(f'luz{l}{q}',3,40,lambda u,v,a0=a0,a1=a1:tira(u,a0+(a1-a0)*v,0),lambda u,v,a0=a0,a1=a1:tira(u,a0+(a1-a0)*v,1),AZ,.1)
    # costillas de ventilación por dentro
    for i in range(int((H-150)/5.2)):
        z=H-26-i*5.2;t=z/H;x0=W(.06,t);x1=X(.07,t,l==1 and not pro)-3.2
        if x1-x0>1.2:caja(f'cos{l}{i}',(l*(x0+x1)/2,yf(z)+11,z),(x1-x0+1,9,2.1),NM)
# conexiones del frente
def frente(x,z):
    w=W(0,z/H);q=(x+w)/(2*w);return yf(z)+2.2*math.sin(math.pi*q)*ss((z/H-.15)/.6)
for t in((.292,.238) if pro else (.314,.258)):
    z=t*H;y=frente(0,z);o=prisma('usb',rr(3.4,9.4,1.7),y-.35,y+1,GR,.15,2,en=(0,0,z));prisma('usb2',rr(2.5,8.5,1.25),y-.42,y+.5,HU,en=(0,0,z))
z=.112*H;y=frente(0,z);prisma('enc',rr(.9,13,.45),y-.3,y+.6,GR,.1,2,en=(0,0,z))
# trasera: rejilla de lamas y conexiones
for i in range(int((H-130)/6)):
    z=112+i*6
    if z<H-32:caja(f'tr{i}',(0,D/2-4,z),(2*W(1,z/H)-5,7,2.8),NM,.5,2)
for z,w,h in((96,22,14),(74,15,6),(60,7,13),(42,7,13),(24,16,11)):caja('con',(0,D/2-5.6,z),(w,1.6,h),GR,.4,2);caja('con2',(0,D/2-5,z),(w-3,2,h-3),HU)
# logotipo en la placa izquierda, arriba y atrás
cal=lambda u,v:(lambda y,z:(-X((y+D/2)/D,z/H)-.12,y,z))(D/2-24-u,H*.915+v)
calco('logo','/tmp/fo/g1/pro_00.png',cal,LO,alto=13)
if not pro:   # ranura del disco y botón de expulsar
    def enx(x,z):
        a,b=0,.17
        for _ in range(40):
            m=(a+b)/2
            if X(m,z/H,True)<x:a=m
            else:b=m
        return a*D-D/2
    def sobre(w,h,cz,mt,sal,n):
        P=rr(w,h,w/2,10);q=len(P);V=[(31.4+p[0],enx(31.4+p[0],cz+p[1])-sal,cz+p[1]) for p in P]+[(31.4,enx(31.4,cz+f*h/2)-sal,cz+f*h/2) for f in(0,)]
        # tiras horizontales para seguir la curva
        nz=80;V=[];F=[]
        for i in range(nz+1):
            z=cz-h/2+h*(.5-.5*math.cos(math.pi*i/nz));r=w/2;dz=max(0,abs(z-cz)-(h/2-r));a=math.sqrt(max(1e-6,r*r-dz*dz))
            for j in range(7):x=31.4-a+2*a*j/6;V.append((x,enx(x,z)-sal,z))
        for i in range(nz):
            for j in range(6):F.append((i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j))
        return obj(n,V,F,mt)
    sobre(7.6,136,83,GR,.10,'marco');sobre(6.4,134.8,83,N,.16,'ranura');sobre(5.4,8.2,21,B,.34,'expulsar')
# peana de metal
rev('peana',[(70,-5),(76,-5),(77.5,-3.5),(77.5,-2),(76,-.8),(70,-.8),(68.5,-2),(68.5,-3.8),(70,-5)],ME,(0,0,0),'z',160);caja('pie',(0,0,-2.4),(16,142,2.6),ME,.8);caja('pie2',(0,8,1),(22,60,6),NM,1)
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
