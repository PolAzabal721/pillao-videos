import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
k=sys.argv[1];nuevo();SO=k.startswith('sony');CL='claro' in k
if CL:A=mat('a',(.60,.57,.50),.45);P1=mat('piel',(.58,.55,.48),.55,grano=170);TE=mat('tela',(.34,.32,.28),.9);SU=mat('surco',(.10,.095,.08),.7);LO=mat('logo',(.80,.66,.30),.3,.8);MA=mat('met',(.62,.59,.52),.35)
else:A=mat('a',(.036,.036,.039) if SO else (.028,.028,.030),.45);P1=mat('piel',(.024,.024,.025),.46,grano=170);TE=mat('tela',(.010,.010,.011),.9);SU=mat('surco',(.002,.002,.002),.7);LO=mat('logo',(.72,.55,.25) if SO else (.42,.42,.43),.3,.8);MA=mat('met',(.03,.03,.032),.35)
CR=mat('cromo',(.72,.73,.75),.13,1);RJ=mat('rojo',(.55,.03,.02),.5);VE=mat('luz',(.1,.8,.3),.4,luz=.4);CA=mat('cara',(.016,.016,.018) if not CL else (.55,.52,.45),.38 if SO else .30)
a0,b0=(36.5,43.) if SO else (36.,44.);X0=48 if SO else 50;LE=math.radians(13 if SO else 10)
def sup(t,e=2.18):c,s=math.cos(t),math.sin(t);return math.copysign(abs(c)**(2/e),c),math.copysign(abs(s)**(2/e),s)
def M(s,u,y,z):   # de la casca al mundo
    y,z=y*math.cos(LE)-z*math.sin(LE),y*math.sin(LE)+z*math.cos(LE);return (s*(X0+u-.055*z*(1 if SO else 1)),y,z)
def loft(n,s,An,m,nt=160,tapa=True,ang=32):   # anillos [(u, a, b, dy, dz)]
    V=[];F=[]
    for u,a,b,dy,dz in An:
        for i in range(nt):c,q=sup(2*math.pi*i/nt);V.append(M(s,u,a*c+dy,b*q+dz))
    for j in range(len(An)-1):
        for i in range(nt):F.append((j*nt+i,j*nt+(i+1)%nt,(j+1)*nt+(i+1)%nt,(j+1)*nt+i))
    return obj(n,V,F,m,ang=ang)
def fino(Q,n=8):   # afina un perfil [(u,f)] con una curva
    from scipy.interpolate import CubicSpline,PchipInterpolator
    Q=np.array(Q,float);d=np.r_[0,np.cumsum(np.hypot(np.diff(Q[:,0]),np.diff(Q[:,1]*40)))];t=np.linspace(0,d[-1],len(Q)*n);return np.c_[PchipInterpolator(d,Q[:,0])(t),PchipInterpolator(d,Q[:,1])(t)]
def calota(s,u,f,w=.5,h=.5):pass
def tira(n,s,pts,w,m,alto=.0):   # cinta sobre la casca siguiendo puntos (u,y,z) y desplazada hacia fuera
    V=[];F=[]
    P=np.array(pts);T=np.gradient(P,axis=0)
    for p,t in zip(P,T):V+=[M(s,p[0]-w/2,p[1],p[2]),M(s,p[0]+w/2,p[1],p[2])]
    for i in range(len(P)-1):F.append((2*i,2*i+1,2*i+3,2*i+2))
    return obj(n,V,F,m,suave=False)
def almohada(s,prof,lab):
    Q=[(-1.0,1.5),(-4,.3),(-9,-.2),(-14,.6),(-18.5,3.4),(-21,7.2),(-21.6,10.8),(-20.3,14.4),(-17,16.9),(-12,18.0),(-5,18.2)];Q=np.array(Q)*[prof/21.6,1]
    from scipy.interpolate import CubicSpline
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];t=np.linspace(0,d[-1],60);c=CubicSpline(d,Q)(t)
    loft('alm',s,[(u,a0-o*.95,b0-o,0,0) for u,o in c],P1)
    loft('tela',s,[(-6.0,a0-17,b0-17,0,0),(-6.6,8,10,0,0),(-6.6,.01,.01,0,0)],TE)
    texto('let',lab,lambda a,b:M(s,-6.8,-s*a*1,b),mat('lg',(.10,.10,.10) if not CL else (.22,.20,.17),.9),17,'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
# ---- diadema
if SO:XB,Z1,HB,ex,wb=X0+18.5,57.,79.,2.35,25.
else:XB,Z1,HB,ex,wb=X0+13,60.,78.,2.5,31.
T=np.linspace(0,math.pi,601);C=np.array([(XB*sup(t,ex)[0],Z1+HB*sup(t,ex)[1]) for t in T]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];LT=d[-1];S=np.unique(np.r_[np.linspace(0,5,14),np.linspace(5,LT-5,220),np.linspace(LT-5,LT,14)]);C=np.c_[np.interp(S,d,C[:,0]),np.interp(S,d,C[:,1])];G=np.gradient(C,S,axis=0);G/=np.hypot(*G.T)[:,None];N=np.c_[G[:,1],-G[:,0]]   # hacia fuera
def banda(n,sec,m,s0=0,s1=None,cap=3.,ang=35,anc=lambda s:1,gr=lambda s:1):
    s1=LT if s1 is None else s1;I=[i for i in range(len(S)) if s0-1e-6<=S[i]<=s1+1e-6];V=[];F=[];q=len(sec)
    for i in I:
        e=min(S[i]-s0,s1-S[i],cap)/cap;e=math.sqrt(max(1-(1-e)**2,0))*.30+.70 if cap else 1;cy=sum(h for _,h in sec)/q
        for y,h in sec:hh=cy+(h-cy)*e;V.append((C[i,0]+N[i,0]*hh*gr(S[i]),y*e**1.1*anc(S[i]),C[i,1]+N[i,1]*hh*gr(S[i])))
    for j in range(len(I)-1):
        for i in range(q):F.append((j*q+i,j*q+(i+1)%q,(j+1)*q+(i+1)%q,(j+1)*q+i))
    F+=[tuple(range(q)),tuple(range((len(I)-1)*q,len(I)*q))[::-1]];return obj(n,V,F,m,ang=ang)
def se(w,h0,h1,e=3.2,n=56):return [(w/2*sup(2*math.pi*i/n,e)[0],(h0+h1)/2+(h1-h0)/2*sup(2*math.pi*i/n,e)[1]) for i in range(n)]
med=lambda s:min(s,LT-s)
if SO:
    an=lambda s:1+.10*min(med(s)/70,1);banda('fuera',se(wb,-3.2,6.2,3.0),A,0,None,6.5,anc=an);banda('dentro',se(wb-.7,-6.6,1.4,2.7),P1,17,LT-17,2.5,anc=an,gr=lambda s:1+.16*min(max(med(s)-17,0)/50,1))
    for lo,hi in((0,17.4),(LT-17.4,LT)):banda('punta',se(wb-.3,-6.4,1.5,3),A,lo,hi,3.5)
    for s0 in(17.3,LT-17.9):banda('raya',se(wb+.12,-6.45,6.3,3.2),SU,s0,s0+1.2,0,anc=lambda s:1.0) if 0 else None
else:
    an=lambda s:1.0;banda('fuera',se(wb,.6,5.6,4.0),A,0,None,8,anc=an);banda('borde',se(wb-.5,-.6,2.2,4),SU,.6,LT-.6,8);banda('dentro',se(wb-.2,-8.8,.9,2.9),P1,.8,LT-.8,7,gr=lambda s:.72+.38*min(med(s)/45,1))
for s in(-1,1):
    lab='L' if s<0 else 'R'
    almohada(s,21.5 if SO else 20,lab)
    if SO:
        Q=fino([(-1.2,.94),(-.6,.985),(.6,1.0),(5.6,1.0)],6);loft('base',s,[(u,a0*f,b0*f,0,0) for u,f in Q],A);loft('ju',s,[(5.5,a0*.985,b0*.985,0,0),(6.3,a0*.985,b0*.985,0,0)],SU)
        Q=fino([(6.2,.988),(6.5,1.0),(9,.998),(13,.965),(17,.90),(20.5,.81),(23.3,.70),(24.9,.615)],9);g=lambda f:-8.5*np.clip((1-f)/.385,0,1)**1.15
        loft('casca',s,[(u,a0*f,b0*f,0,g(f)) for u,f in Q],A)
        Q=[(24.9,.615),(25.25,.606),(25.5,.57),(26.1,.40),(26.4,.2),(26.5,.001)];loft('cara',s,[(u,a0*f*1.0,b0*f,0,-8.5) for u,f in Q],CA,ang=12)
        sf=lambda f:np.interp(f,Q[::-1] and [q[1] for q in Q][::-1],[q[0] for q in Q][::-1])
        # ranuras de los micrófonos
        for t0,t1 in((.16,.26),(.74,.84),(1.10,1.20)):
            ts=np.linspace(t0*math.pi,t1*math.pi,20);P=[(9.6,a0*1.0015*sup(t)[0],b0*1.0015*sup(t)[1]) for t in ts];tira('mic',s,P,1.5,SU)
        # brazo con SONY: va derecho, sin la inclinación de la casca
        xa=s*(XB);ca=caja('hueco',(s*(XB-.6),0,31),(7.2,13.6,31),SU,2.2,4)
        o=prisma('brazo',rr(12.2,47,1.6,8),-3.9,3.9,MA,1.0,4,'x',(xa,0,37.2));prisma('tubo',rr(10.4,16,1.5,6),-3.1,3.1,A,.8,3,'x',(xa,0,64));caja('anillo',(xa,0,60.9),(8.0,12.4,.35),SU)
        texto('sony','SONY',lambda a,b:(s*(XB+3.97),-b*s,31+a) if 1 else 0,LO,5.0,'/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',espacio=1.06)
        # letra dentro de la punta
        rev('pu',[(0,-.05),(2.1,0),(2.2,.3)],RJ if s>0 else MA,(s*(XB-6.35),0,Z1+12),'x',48)
        if s<0:
            for z,l in((-4,9),(9,5)):pass
        # conexión y botones
        ts=np.linspace(1.5*math.pi-.11,1.5*math.pi+.11,12);tira('usb',s,[(10.5,a0*1.003*sup(t)[0],b0*1.003*sup(t)[1]) for t in ts],3.1,SU)
    else:
        Q=fino([(-1.2,.93),(-.5,.98),(.8,1.0),(7.0,1.0)],6);loft('base',s,[(u,a0*f,b0*f,0,0) for u,f in Q],A);loft('ju',s,[(6.9,a0*.988,b0*.988,0,0),(7.6,a0*.988,b0*.988,0,0)],SU)
        # casca con el asa: por arriba se abre un hueco cromado
        Q=fino([(7.5,.992),(7.8,1.003),(11,1.0),(15,.965),(18.0,.915),(19.5,.862),(20.0,.835)],9);NT=240
        pr=lambda t:np.clip((math.sin(t)-.30)/.16,0,1)*1.0
        V=[];F=[]
        def hu(t,f):   # hundimiento en la luna de arriba
            h=pr(t);h=h*h*(3-2*h);w=np.clip((f-.862)/.018,0,1)*np.clip((.985-f)/.03,0,1);return h*w
        Q2=[(u,f) for u,f in Q]
        for u,f in Q2:
            for i in range(NT):t=2*math.pi*i/NT;c,q=sup(t);V.append(M(s,u,a0*f*c,b0*f*q))
        fm=[];fa=[]
        for j in range(len(Q2)-1):
            for i in range(NT):
                t=2*math.pi*(i+.5)/NT;f=(Q2[j][1]+Q2[j+1][1])/2;g=(j*NT+i,j*NT+(i+1)%NT,(j+1)*NT+(i+1)%NT,(j+1)*NT+i);(fm if math.sin(t)>.42 and .872<f<.975 and Q2[j][0]>12 else fa).append(g)
        obj('casca',V,fa,A)
        # fondo cromado de la luna y paredes
        I=[i for i in range(NT+1) if math.sin(2*math.pi*(i+.5)/NT)>.415];VV=[];FF=[];R=[(16.5,.985),(13.2,.965),(11.0,.93),(10.6,.90),(12,.87),(17,.852),(19.6,.858)]
        R=fino(R,5)
        for u,f in R:
            for i in I:t=2*math.pi*i/NT;e=min(i-I[0],I[-1]-i,9)/9;uu=18.2+(u-18.2)*math.sqrt(max(1-(1-e)**2,0));c,q=sup(t);VV.append(M(s,min(uu,np.interp(-f,[-1.003,-1,-.965,-.915,-.862,-.835],[7.8,11,15,18,19.5,20])+.15),a0*f*c,b0*f*q))
        n=len(I)
        for j in range(len(R)-1):
            for i in range(n-1):FF.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
        obj('luna',VV,FF,CR)
        Q=fino([(20.0,.836),(19.2,.826),(19.2,.818),(20.3,.808),(21.0,.79),(21.9,.70),(22.7,.45),(22.9,.2),(22.95,.001)],6);loft('cara',s,[(u,a0*f,b0*f,0,0) for u,f in Q],CA,ang=30)
        # logotipo
        ux=lambda y,z:22.9-.9*(y*y/(a0*a0)+z*z/(b0*b0))*1.3+.12
        co,si=math.cos(.0),math.sin(.0);pl=lambda a,b:M(s,ux(a,b),s*(a+b*.22),b)
        texto('bose','BOSE',pl,LO,9.5,'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',espacio=.93)
        for x0,x1,z in((-20,-13.2,-3.3),(13.2,20,3.3)):
            obj('ln',[pl(x0+(x1-x0)*i/8,z+e) for i in range(9) for e in(-.4,.4)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)],LO,suave=False)
        # micrófonos: puntitos
        for t0 in(.02,.93):
            for c in range(3):
                for j in range(7):t=(t0+j*.0085)*math.pi;y,z=sup(t);p=M(s,10.6+c*1.3,a0*1.001*y,b0*1.001*z);caja('pt',p,(.7,.7,.7),SU)
        # barra: cara negra y canto cromado
        xa=s*(XB+2.2);prisma('tubo',rr(17,26,1.5,6),-1.5,1.9,MA,.7,3,'x',(xa,0,56));
        prisma('canto',rr(18.8,25,1.5,6),-1.1,1.2,CR,.4,3,'x',(xa,0,56));caja('an',(xa,0,50),(3.9,17.2,.35),SU)
        # unión en forma de T que baja hacia el asa
        V=[];F=[];n=18;q=25
        for cara_ in(0,1):
            for j in range(n+1):
                e=j/n;h=e*e*(3-2*e)
                for i in range(q):
                    c=-1+2*i/(q-1);tt=math.pi/2+math.radians(8)*0-c*math.radians(30);y,z=sup(tt);f=.838+.03*(1-e);R=np.array(M(s,20.9 if cara_ else 18.2,a0*f*y,b0*f*z));T0=np.array([xa+s*(1.9 if cara_ else -1.4),c*8.5,50.5])
                    k2=h if abs(c)<.99 else h;yy=T0[1]*(1-e**2.6)+R[1]*e**2.6 + (R[1]-T0[1])*0;V.append((T0[0]*(1-h)+R[0]*h,yy,T0[2]*(1-e)+R[2]*e))
        m0=(n+1)*q
        for j in range(n):
            for i in range(q-1):g=(j*q+i,j*q+i+1,(j+1)*q+i+1,(j+1)*q+i);F+=[g,tuple(x+m0 for x in g[::-1])]
            for i in(0,q-1):F.append((j*q+i,(j+1)*q+i,(j+1)*q+i+m0,j*q+i+m0))
        for j in(0,n):
            for i in range(q-1):F.append((j*q+i,j*q+i+1,j*q+i+1+m0,j*q+i+m0))
        bisel(obj('te',V,F,A),.5,3,50)
        ts=np.linspace(1.5*math.pi-.1,1.5*math.pi+.1,12);tira('usb',s,[(10.5,a0*1.003*sup(t)[0],b0*1.003*sup(t)[1]) for t in ts],3.1,SU)
        if s>0:ts=np.linspace(1.12*math.pi,1.3*math.pi,20);tira('tecla',s,[(11,a0*1.006*sup(t)[0],b0*1.006*sup(t)[1]) for t in ts],3.4,CR)
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
