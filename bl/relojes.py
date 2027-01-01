import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from PIL import Image,ImageDraw,ImageFont
k=sys.argv[1];nuevo();IF='/usr/share/fonts/opentype/inter/InterDisplay-';DB=IF+'Bold.otf';ME_=IF+'Medium.otf';N=1400
fu=lambda t,n=DB:ImageFont.truetype(n,int(t))
im=Image.new('RGB',(N,N),(0,0,0));d=ImageDraw.Draw(im);C=N/2
pol=lambda r,a:(C+r*math.sin(math.radians(a)),C-r*math.cos(math.radians(a)))   # ángulo de reloj
def marca(a,r0,r1,w,c):d.line((*pol(r0,a),*pol(r1,a)),fill=c,width=int(w))
def arco(r,a0,a1,w,c):
    d.arc((C-r,C-r,C+r,C+r),a0-90,a1-90,fill=c,width=int(w))
    for a in(a0,a1):x,y=pol(r-w/2,a);d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c)
def rot(t,a,r,f,c,dentro=True):
    m=f.getbbox(t);g=Image.new('L',(m[2]+40,m[3]+40),0);ImageDraw.Draw(g).text((20,20),t,font=f,fill=255);g=g.rotate(-a if dentro else 180-a,expand=True,resample=Image.BICUBIC);x,y=pol(r,a);im.paste(Image.new('RGB',g.size,c),(int(x-g.width/2),int(y-g.height/2)),g)
def curvo(t,a,r,f,c,paso):   # texto letra a letra siguiendo el círculo
    L=[f.getlength(q) for q in t];tot=sum(L)*1.06;p=-tot/2
    for q,l in zip(t,L):
        if q!=' ':rot(q,a+math.degrees((p+l*.53)/r)*(1 if paso>0 else -1),r,f,c,paso>0)
        p+=l*1.06
def aguja(a,l,w,c,c2=None,cola=0):
    x,y=pol(l,a);x0,y0=pol(-cola,a);d.line((x0,y0,x,y),fill=c,width=int(w));d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c)
    if c2:x1,y1=pol(l*.30,a);x2,y2=pol(l*.96,a);d.line((x1,y1,x2,y2),fill=c2,width=int(w*.45))
# ---------- camino de la correa: (y,z), de arriba hacia atrás y abajo
CY,AY,AZ,EX=dict([('watch-ultra-2',(29,31.5,36.5,2.35)),('galaxy-watch-7-44',(29,31.5,36.5,2.3)),('galaxy-watch-ultra',(30,32.5,38,2.35)),('garmin-fenix-7',(29,31,35,2.3))])[k]
t=np.linspace(math.radians(180),math.radians(-180),2001);sg=lambda v:np.sign(v)*np.abs(v)**(2/EX);P=np.c_[CY+AY*sg(np.cos(t)),AZ*sg(np.sin(t))];dd=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];LT=dd[-1]
def en(s):return np.array([np.interp(s,dd,P[:,0]),np.interp(s,dd,P[:,1])])
def eje(s):a,b=en(s-.25),en(s+.25);g=(b-a)/np.hypot(*(b-a));return g,np.array([-g[1],g[0]])   # tangente y normal hacia fuera
def zs(z):   # recorrido al que la correa asoma por encima de z
    i=np.argmax(P[:,1]>z);return dd[i]
def cinta(n,s0,s1,an,hi,ho,m,cap=2.,e=5.,paso=.45,ang=40):
    S=np.arange(s0,s1+paso/2,paso);V=[];F=[];q=44;u=[(math.copysign(abs(math.cos(a))**(2/e),math.cos(a)),math.copysign(abs(math.sin(a))**(2/e),math.sin(a))) for a in np.linspace(0,2*math.pi,q,endpoint=False)]
    for s in S:
        p=en(s);g,nn=eje(s);r=min(s-s0,s1-s,cap)/cap if cap else 1;r=math.sqrt(max(1-(1-r)**2,0));w=an(s)/2*(.72+.28*r);a,b=hi(s),ho(s);c,h=(a+b)/2,(b-a)/2*(.45+.55*r)
        for x,y in u:o=c+h*y;V.append((w*x,p[0]+nn[0]*o,p[1]+nn[1]*o))
    for j in range(len(S)-1):
        for i in range(q):F.append((j*q+i,j*q+(i+1)%q,(j+1)*q+(i+1)%q,(j+1)*q+i))
    F+=[tuple(range(q)),tuple(range((len(S)-1)*q,len(S)*q))[::-1]];return obj(n,V,F,m,ang=ang)
def pegado(s,x,Q,h0,h1,m,bi=0):   # contorno (x, a lo largo) levantado sobre la correa
    p=en(s);g,nn=eje(s);K=len(Q);V=[]
    for h in(h0,h1):
        for a,b in Q:V.append((x+a,p[0]+g[0]*b+nn[0]*h,p[1]+g[1]*b+nn[1]*h))
    o=obj('pg',V,[tuple(range(K)),tuple(range(2*K-1,K-1,-1))]+[(i,(i+1)%K,(i+1)%K+K,i+K) for i in range(K)],m,ang=30)
    if bi:bisel(o,bi,3,50)
    return o
def aro(s,w,l,g,h0,h1,m,rr_=1.2):   # marco de hebilla alrededor de la correa
    A=rr(w,l,rr_,8);B=rr(w-2*g,l-2*g,max(rr_-g*.6,.3),8);p=en(s);t_,nn=eje(s);K=len(A);V=[]
    for Q,h in((A,h0),(A,h1),(B,h1),(B,h0)):
        for a,b in Q:V.append((a,p[0]+t_[0]*b+nn[0]*h,p[1]+t_[1]*b+nn[1]*h))
    F=[(j*K+i,j*K+(i+1)%K,((j+1)%4)*K+(i+1)%K,((j+1)%4)*K+i) for j in range(4) for i in range(K)];return bisel(obj('aro',V,F,m),.35,3,50)
SI=lambda c:mat('correa',c,.58);NG=mat('negro',(.004,.004,.005),.06,capa=.5);HU=mat('hueco',(.006,.006,.007),.8);SU=mat('surco',(.02,.02,.02),.6);NA=mat('naranja',(.95,.20,.02),.4);AZ_=mat('azul',(.05,.25,.60),.6)
def red(D,y,y0,y1,Rf,Rb):
    c=(y0+y1)/2;R=np.where(y<c,Rf,Rb);h=(y1-y0)/2;return np.sqrt(np.maximum(D+R,0)**2+np.maximum(np.abs(y-c)-(h-R),0)**2)+np.minimum(np.maximum(D+R,np.abs(y-c)-(h-R)),0)-R
def caps(x,y,z,a,b,r):
    a,b=np.array(a,float),np.array(b,float);v=b-a;h=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1]+(z-a[2])*v[2])/v.dot(v),0,1);return np.sqrt((x-a[0]-h*v[0])**2+(y-a[1]-h*v[1])**2+(z-a[2]-h*v[2])**2)-r
def onda(p,f0=0):return lambda s:.5+.5*np.cos(2*np.pi*(s-f0)/p)
def sensor(R,y,m):
    rev('base',[(R,y-1.2),(R,y+.2),(R-.6,y+.6),(0,y+1.0)],m,k=128);rev('ce',[(R*.72,y+.78),(R*.70,y+.9),(0,y+1.5)],NG,k=128)
    for i in range(4):a=math.radians(45+90*i);rev('lu',[(0,y+1.36),(R*.1,y+1.34)],mat('le',(.03,.06,.04),.15),(R*.36*math.cos(a),0,R*.36*math.sin(a)),k=32)
if k=='watch-ultra-2':
    TI=mat('titanio',(.50,.455,.40),.36,.85);CO=SI((.070,.105,.150));W,H=44,49;M=Sdf2(np.array(rr(W,H,13.5,40)),h=.15,suave=.2);M2=Sdf2(np.array(rr(W-5.6,H-5.6,11,40)),h=.15)
    def cu(x,y,z):
        c=red(M(x,z),y,-7.2,5.2,2.2,3.2);g=np.maximum(np.maximum(np.abs(z-.2)-14.6,np.abs(y+.9)-4.4),np.maximum(20-x,x-24.3));R=1.6;q=np.stack([np.abs(z-.2)-14.6,np.abs(y+.9)-4.4,np.maximum(18-x,x-24.3)]);g=np.sqrt((np.maximum(q+R,0)**2).sum(0))+np.minimum((q+R).max(0),0)-R
        c=sm(c,g,2.0);return np.maximum(c,-np.maximum(M2(x,z),-(y+6.6)*-1 if 0 else y+6.55))
    implic('caja',cu,(-24,-9,-26),(27,7,26),.2,TI,40);prisma('cristal',np.array(rr(W-5.9,H-5.9,10.9,30)).tolist(),-7.25,-6,NG,.3,3)
    # corona y botón
    V=rev('corona',[(0,24.0),(4.5,24.0),(4.75,24.3),(4.75,27.2),(4.4,27.6),(0,27.7)],TI,(0,-.9,7),'x',96)
    for i in range(30):a=2*math.pi*i/30;caja('di',(25.75,-.9+4.72*math.cos(a),7+4.72*math.sin(a)),(2.7,.5,.42),TI,rot=(a+math.pi/2,0,0))
    rev('ar',[(3.5,27.68),(3.5,27.78),(3.05,27.78),(3.05,27.68)],NA,(0,-.9,7),'x',96);prisma('jb',rr(4.4,12.4,2.19,12),24,24.35,SU,0,2,'x',(0,-.9,-6.3));prisma('bt',rr(3.9,11.8,1.94,12),23,25.1,TI,.4,4,'x',(0,-.9,-6.3))
    prisma('ab',rr(3.6,12,1.79,12),-23,-21.6,NA,.35,3,'x',(0,-.9,0))
    for i in range(8):rev('al',[(0,-22.03),(.55,-22.02)],SU,(0,-.9+(i%2)*1.8-.9,-9.5-(i//2)*1.9),'x',20)
    rev('mi',[(0,22.03),(.6,22.02)],SU,(0,1.0,18.3),'x',20);sensor(15.5,5.1,mat('cer',(.02,.02,.022),.25))
    # correa de tubos con huecos en los cantos
    s0=zs(19);s1=LT-s0;p=6.2;on=onda(p,s0+3.1);an=lambda s:24-1.5*math.sin(math.pi*np.clip((s-s0)/(s1-s0),0,1));cinta('co',s0,s1,an,lambda s:-1.0-1.05*on(s),lambda s:1.0+1.05*on(s),CO,0)
    so,sf=LT*.335,LT*.55;cinta('co2',so,sf,lambda s:23.0,lambda s:2.35-.1*on(s),lambda s:3.5+1.0*on(s),CO,3)
    s=s0+3.1
    while s<s1-1:
        pp=en(s)
        for q in(-1,1):rev('hj',[(0,q*(an(s)/2+.02)),(1.12,q*(an(s)/2+.02))],HU,(0,pp[0],pp[1]),'x',32);rev('hr',[(1.12,q*(an(s)/2+.03)),(1.38,q*(an(s)/2-.1))],CO,(0,pp[0],pp[1]),'x',32)
        if s>LT*.56 and s<LT*.78:pegado(s,0,rr(4.0,1.7,.84,8),1.0,2.12,HU);pegado(s,0,rr(4.0,1.7,.84,8),-2.12,-1,HU)
        s+=p
    for s_ in(LT*.35,LT*.545):   # anillas de titanio
        pth=[(13.6*q*1,h) for q,h in((-1,-2.9),(1,-2.9),(1,5.4),(-1,5.4))];pp=en(s_);g,nn=eje(s_);cu2=rr(27.6,8.6,3.4,10);V=[];F=[];K=len(cu2);R=1.0
        for i,(a,b) in enumerate(cu2):
            a2,b2=cu2[(i+1)%K];a1,b1=cu2[i-1];tx,ty=a2-a1,b2-b1;l=math.hypot(tx,ty);nx,ny=ty/l,-tx/l
            for j in range(12):c,se=R*math.cos(j*math.pi/6),R*math.sin(j*math.pi/6);A=a+nx*c;B=b+ny*c+1.3;V.append((A,pp[0]+nn[0]*B+g[0]*se,pp[1]+nn[1]*B+g[1]*se))
        for i in range(K):
            for j in range(12):F.append((i*12+j,i*12+(j+1)%12,((i+1)%K)*12+(j+1)%12,((i+1)%K)*12+j))
        obj('anilla',V,F,TI)
    # esfera
    AZU=(150,196,232);G=(110,130,150);N2=int(N*43.4/38.4);im=Image.new('RGB',(N,N2),(0,0,0));d=ImageDraw.Draw(im);CC=C;C=N/2;oy=(N2-N)/2
    _p=pol;pol=lambda r,a:(C+r*math.sin(math.radians(a)),N2/2-r*math.cos(math.radians(a)))
    for i in range(120):marca(i*3,520 if i%10 else 500,560,7 if i%10 else 11,AZU if i%10 else (235,245,255))
    d.ellipse((C-430,N2/2-430,C+430,N2/2+430),outline=(60,80,100),width=5)
    for i,tt in enumerate('NESO'):rot(tt,i*90,455,fu(64),(255,255,255) if i else (255,120,60))
    for a in(45,135,225,315):x,y=pol(430,a);d.ellipse((x-30,y-30,x+30,y+30),fill=(25,45,65),outline=AZU,width=6)
    d.text((C,N2/2-230),'PUERTO OESTE',font=fu(70),fill='white',anchor='mm');d.text((C,N2/2-150),'117 m · 1 min',font=fu(58,ME_),fill=AZU,anchor='mm');d.text((C,N2/2+20),'10:09',font=fu(300,ME_),fill='white',anchor='mm')
    def gros(r,a0,a1,w,c):d.arc((C-r,N2/2-r,C+r,N2/2+r),a0-90,a1-90,fill=c,width=w)
    gros(690,300,336,46,AZU);d.text((170,170),'16°',font=fu(120),fill='white',anchor='mm');d.ellipse((N-270,80,N-90,260),outline=AZU,width=10);d.polygon([(N-180,110),(N-140,220),(N-180,195),(N-220,220)],fill='white')
    d.ellipse((N-500,N2-510,N-60,N2-70),fill=(30,36,42));d.text((N-280,N2-310),'0,5',font=fu(170),fill='white',anchor='mm');d.text((N-280,N2-180),'M',font=fu(90),fill=AZU,anchor='mm')
    for j in range(3):d.arc((N-350,N2-460+j*26,N-280,N2-420+j*26),200,340,fill=AZU,width=9);d.arc((N-283,N2-460+j*26,N-213,N2-420+j*26),200,340,fill=AZU,width=9)
    d.ellipse((90,N2-260,250,N2-100),fill=(30,36,42));d.polygon([(170,N2-235),(215,N2-130),(170,N2-155),(125,N2-130)],fill='white')
    im.save('/tmp/w.png');pantalla('pan',36.6,41.5,10.0,'/tmp/w.png',(0,-7.27,0),.05,1.0)
elif k=='galaxy-watch-7-44':
    AL=mat('alu',(.150,.140,.112),.38,.75);CO=SI((.060,.066,.038));R=22
    def cu(x,y,z):
        c=red(np.hypot(x,z)-R,y,-4.6,4.2,1.2,2.6)
        for a in(-1,1):
            for b in(-1,1):c=sm(c,np.maximum(caps(x,y*.7,z,(a*15.2,.3,b*13),(a*12.3,1.1,b*23.2),1.75),-4.3-y+np.clip((np.abs(z)-19)*.45,0,3)),3.2)
        return np.maximum(c,-4.6-y)
    implic('caja',cu,(-26,-7,-29),(26,7,29),.22,AL,45);rev('bisel',[(21.3,-4.5),(21.3,-5.0),(20.9,-5.35),(0,-5.4)],NG,k=160)
    for z,c in((9.5,1),(-9.5,0)):
        a=math.atan2(z,R);x=R*math.cos(a);o=prisma('bo',rr(3.0,9.6,1.49,12),-1.5,1.35,AL,.45,4,'x',(x,-.3,z));o.rotation_euler=(0,-a,0);o=prisma('bo',rr(.9,7.2,.44,8),1.2,1.42,NA if c else AL,.05,2,'x',(x,-.3,z));o.rotation_euler=(0,-a,0)
    rev('mi',[(0,22.03),(.5,22.02)],SU,(0,0,0),'x',20);sensor(15.5,4.1,mat('cer',(.02,.022,.018),.25))
    s0=zs(21);s1=LT-s0;on=onda(5.4,s0+13.5);sv=lambda s:np.clip((min(s-s0,s1-s)-9)/5,0,1);an=lambda s:20.2-.2*sv(s)*6;cinta('co',s0,s1,an,lambda s:-1.25-.45*on(s)*sv(s),lambda s:1.45+.55*on(s)*sv(s),CO,0)
    for so,z in((s0+11.5,1),(s1-11.5,-1)):
        for x,m in((an(so)/2-1.25,NA),(-an(so)/2+1.25,AZ_)):pegado(so,x,rr(2.3,1.9,.4,4),-1.33,1.53,m,.1)
    cinta('co2',LT*.36,LT*.60,lambda s:18.8,lambda s:1.75,lambda s:3.35+.5*on(s),CO,5)
    for i in range(8):
        for h0,h1 in((1.2,2.12),(-1.85,-1.)):pegado(s0+13.5+5.4*.5+5.4*(11+i),0,rr(2.9,1.7,.8,8),h0,h1,HU)
    aro(LT*.50,23.0,9.5,1.9,1.6,4.5,AL,1.6);pegado(LT*.485,0,rr(2.4,10,.9,6),3.7,4.6,AL,.3);aro(LT*.40,21.0,5.2,.9,-1.9,4.35,CO,1.0)
    d.ellipse((0,0,N,N),fill=(20,32,20))
    for i in range(0,61):marca(225+40-i*0 if 0 else 60+i,610,660,7,(200,225,140) if i%5 else (240,255,200)) if i<=60 else None
    arco(650,238,300,46,(70,92,52));arco(650,238,282,46,(200,230,150));curvo('3.457',222,620,fu(66),(200,230,150),-1);curvo('2',123,625,fu(72),(200,230,150),1)
    ly=Image.new('RGBA',(N,N),(0,0,0,0));e=ImageDraw.Draw(ly);e.line((*pol(40,20),*pol(440,205)),fill=(205,232,24,255),width=250)
    for a_,r_ in((20,40),(205,440)):x,y=pol(r_,a_);e.ellipse((x-125,y-125,x+125,y+125),fill=(205,232,24,255))
    g=Image.linear_gradient('L').rotate(90).resize((720,330));x0,y0=C-370,C-470;pl=Image.new('L',(720,330),0);ImageDraw.Draw(pl).rounded_rectangle((0,0,719,329),164,fill=235);co=Image.composite(Image.new('RGB',(720,330),(205,232,60)),Image.new('RGB',(720,330),(150,160,148)),g);im.paste(ly,(0,0),ly);im.paste(co,(int(x0),int(y0)),pl);d=ImageDraw.Draw(im)
    aguja(0,560,40,(245,250,235),(170,195,40),0);aguja(203,320,50,(250,252,245),(25,38,25),0);d.ellipse((C-38,C-38,C+38,C+38),fill=(250,252,245));d.ellipse((C-14,C-14,C+14,C+14),fill=(25,38,25))
    im.save('/tmp/w.png');pantalla('pan',37.6,37.6,18.79,'/tmp/w.png',(0,-5.43,0),.05,1.0)
elif k=='galaxy-watch-ultra':
    TI=mat('titanio',(.52,.50,.47),.30,.9);NE=mat('cuerpo',(.016,.016,.018),.45);CO=SI((.022,.022,.024));CR=mat('cromo',(.10,.10,.11),.22,.8);a=np.linspace(0,2*np.pi,240,endpoint=False);sq=np.sign(np.cos(a))*np.abs(np.cos(a))**(2/3.1)*23.7,np.sign(np.sin(a))*np.abs(np.sin(a))**(2/3.1)*23.6;M=Sdf2(np.c_[sq[0],sq[1]],h=.15,suave=.1)
    implic('placa',lambda x,y,z:np.maximum(red(M(x,z),y,-5.9,-1.4,2.0,.5),20.9-np.hypot(x,z)-0*y) if 0 else np.maximum(red(M(x,z),y,-5.9,-1.4,2.0,.5),-np.maximum(np.hypot(x,z)-20.9,y+4.6)),(-25,-7,-25),(25,0,25),.2,TI,40)
    implic('cuerpo',lambda x,y,z:sm(red(M(x,z)+.5,y,-1.6,5.4,.3,3.0),np.maximum(np.maximum(np.abs(z)-16.5,np.abs(y-1.2)-3.3),np.maximum(18-x,x-24.4)),1.5),(-25,-3,-25),(27,7,25),.25,NE,40)
    rev('bisel',[(20.85,-4.8),(20.85,-6.0),(20.4,-6.35),(18.9,-6.4),(18.7,-6.25)],CR,k=180);rev('cri',[(18.75,-6.2),(18.5,-6.3),(0,-6.32)],NG,k=160)
    for i in range(12):
        a=math.radians(30*i);o=caja('ma',(19.65*math.sin(a),-6.40,19.65*math.cos(a)),(.34 if i%3 else .55,.06,1.5),mat('bl',(.85,.85,.85),.4));o.rotation_euler=(0,a,0)
    for z in(11,-11):prisma('bo',rr(3.0,8.2,1.3,10),24,25.6,CR,.4,4,'x',(0,1.0,z));prisma('bi',rr(.7,5.2,.34,8),25.55,25.68,NA if z>0 else TI,0,2,'x',(0,1.0,z))
    rev('co',[(4.0,24),(4.0,25.4),(3.7,25.9),(3.1,26.0)],NA,(0,1.0,0),'x',96);rev('co',[(3.1,25.9),(3.0,26.5),(2.6,26.8),(0,26.85)],CR,(0,1.0,0),'x',96);sensor(16.5,5.2,mat('cer',(.02,.02,.022),.25))
    s0=zs(19.5);s1=LT-s0;p=5.6;on=onda(p,s0+2.8);an=lambda s:25-4.0*float(np.clip(min(s-s0,s1-s)/22,0,1));cinta('co',s0,s1,an,lambda s:-1.0-.95*on(s),lambda s:1.0+1.0*on(s),CO,0);cinta('co2',LT*.35,LT*.58,lambda s:20.4,lambda s:2.2,lambda s:3.4+.9*on(s),CO,4)
    s=s0+2.8+p*1;i=0
    while s<s1-6:
        ov=LT*.34<s<LT*.585;pp=en(s)
        for x in(-5.2,5.2):pegado(s+p/2,x,[(-2.3,-.9),(1.7,-.9),(2.3,.9),(-1.7,.9)],-1.35,-1.0,HU);pegado(s+p/2,x,[(-2.3,-.9),(1.7,-.9),(2.3,.9),(-1.7,.9)],(3.3 if ov else .9),(3.6 if ov else 1.2),HU)
        for q in(-1,1):rev('hj',[(0,q*(an(s)/2+.02)),(.95,q*(an(s)/2+.02))],HU,(0,pp[0],pp[1]),'x',6)
        s+=p
    aro(LT*.52,25.4,10,2.2,1.9,5.1,TI,1.4)
    for x in(-3.6,3.6):pegado(LT*.505,x,rr(2.2,10,.8,6),4.3,5.2,TI,.3)
    aro(LT*.40,23.4,7.0,.8,-2.4,5.0,TI,.9)
    F_=fu(128)
    for i in range(60):marca(i*6,672,696,7 if i%5 else 12,(220,220,220))
    for h in range(1,13):rot(str(h),h*30,590,F_,(245,245,245),not 3<h<9)
    arco(500,272,328,34,(40,110,150));arco(500,212,262,20,(40,90,230));arco(500,98,150,40,(30,205,90))
    for i in range(14):marca(28+i*4,470,505,11,[(230,60,200),(240,70,120),(250,140,40),(240,210,40)][i*4//14])
    for i in range(24):marca(i*15,140,440,2,(34,38,42))
    for a_,t_ in((270,'92'),(90,'23°')):x,y=pol(330,a_);d.ellipse((x-112,y-112,x+112,y+112),fill=(14,15,17));d.text((x,y+38),t_,font=fu(92),fill='white',anchor='mm')
    x,y=pol(330,270);d.polygon([(x,y-90),(x+34,y-40),(x,y-14),(x-34,y-40)],fill=(40,150,240));x,y=pol(330,90);d.ellipse((x-50,y-88,x,y-38),fill=(250,190,50));d.rounded_rectangle((x-30,y-62,x+56,y-22),20,fill='white')
    x,y=pol(300,180);d.ellipse((x-120,y-120,x+120,y+120),fill=(14,15,17));d.ellipse((x-34,y-84,x,y-50),fill=(240,40,40));d.ellipse((x,y-84,x+34,y-50),fill=(240,40,40));d.polygon([(x-33,y-60),(x+33,y-60),(x,y-20)],fill=(240,40,40));d.text((x,y+30),'89',font=fu(110),fill='white',anchor='mm')
    for i,q in enumerate('LMXJVSD'):x,y=pol(330,-45+i*15);d.text((x,y),q,font=fu(58,ME_),fill=(210,210,210),anchor='mm');x,y=pol(262,-45+i*15);d.ellipse((x-20,y-20,x+20,y+20),fill=(120,122,126) if i!=4 else (235,235,235))
    aguja(305,380,52,(245,245,245),(20,20,22));aguja(52,560,44,(245,245,245),(20,20,22));aguja(181,600,10,(235,30,30),None,210);d.ellipse((C-34,C-34,C+34,C+34),fill=(235,30,30));d.ellipse((C-12,C-12,C+12,C+12),fill=(30,0,0))
    im.save('/tmp/w.png');pantalla('pan',36.8,36.8,18.39,'/tmp/w.png',(0,-6.35,0),.05,1.0)
else:
    AC=mat('acero',(.56,.57,.58),.32,.92);AC2=mat('acero2',(.50,.51,.52),.24,.92);GR=mat('cuerpo',(.045,.047,.050),.5);CO=SI((.060,.060,.062));GB=mat('grab',(.16,.165,.17),.5,.3)
    def cu(x,y,z):return red(np.hypot(x,z)-20.4,y,-3.4,5.8,.6,2.4)
    implic('cuerpo',cu,(-22,-5,-22),(22,7,22),.25,GR,45)
    # asas de acero
    def asa(x,y,z):
        a,b=np.abs(x),np.abs(z);w=np.clip((b-10)/14.4,0,1);xi,xo=10.35,19.6-6.2*w**1.15;D=np.maximum(np.maximum(xi-a,a-xo),np.maximum(b-24.4,10-b));D=np.maximum(D,19.6-np.hypot(x,z));y0=-4.7+3.9*w**1.5;R=1.1;t_=np.maximum(y0-y,y-(3.2+1.2*w));return np.sqrt(np.maximum(D+R,0)**2+np.maximum(t_+R,0)**2)+np.minimum(np.maximum(D+R,t_+R),0)-R
    implic('asas',asa,(-22,-6,-27),(22,6,27),.22,AC,35)
    rev('bisel',[(21.1,-2.6),(21.1,-5.0),(20.6,-5.9),(19.6,-6.25),(16.6,-6.35),(16.2,-6.1),(16.1,-5.6)],AC2,k=200);rev('cri',[(16.25,-5.9),(0,-5.95)],NG,k=160)
    def grab(t_,a,al,r,inv):
        f=lambda u,v:((r+(-v if inv else v))*math.sin(math.radians(a)+(-u if inv else u)/r),-6.335+.0*v,(r+(-v if inv else v))*math.cos(math.radians(a)+(-u if inv else u)/r));texto('gr',t_,f,GB,al,DB,espacio=1.06)
    for t_,a,r,inv in(('START',58,19.3,0),('STOP',77,19.3,0),('LAP',104,19.3,1),('BACK',122,19.3,1),('LIGHT',-58,19.3,0),('UP · MENU',-90,19.3,0),('DOWN',-122,19.3,1)):grab(t_,a,1.75,18.3 if 0 else 18.4,inv)
    for a in(0,180):o=caja('mk',(18.4*math.sin(math.radians(a)),-6.36,18.4*math.cos(math.radians(a))),(.35,.05,2.2),GB)
    def bt(a,r,l,big):
        x,z=math.sin(math.radians(a)),math.cos(math.radians(a));o=rev('bt',[(0,0),(0,l),(r-.3,l),(r,l-.3),(r,-1.5)],AC,k=64);o.rotation_euler=(0,0,0);V=o.data.vertices
        for v in V:q=v.co.copy();v.co=(x*(q.y+20.6)+z*q.x,.4+q.z,z*(q.y+20.6)-x*q.x)
        if big:
            o=rev('gu',[(r+.9,-1.5),(r+.9,l*.45),(r+.1,l*.6)],AC2,k=64)
            for v in o.data.vertices:q=v.co.copy();v.co=(x*(q.y+20.6)+z*q.x,.4+q.z,z*(q.y+20.6)-x*q.x)
    bt(62,2.5,2.9,1);bt(118,1.9,2.2,0);bt(-62,1.9,2.0,0);bt(-90,2.0,2.2,0);bt(-118,1.9,2.0,0);sensor(14.5,5.6,mat('cer',(.02,.02,.022),.25))
    s0=zs(18.5);s1=LT-s0;an=lambda s:20.2-1.2*float(np.clip(min(s-s0,s1-s)/20,0,1));cinta('co',s0,s1,an,lambda s:-1.1,lambda s:1.5,CO,0);cinta('co2',LT*.34,LT*.60,lambda s:18.4,lambda s:1.6,lambda s:3.5,CO,7)
    for i in range(9):
        for h0,h1 in((1.3,1.56),(-1.16,-1.0)):pegado(LT*.57+i*5.2,0,rr(4.0,1.9,.94,8),h0,h1,HU)
    for i in range(3):pegado(LT*.40+i*5.2,0,rr(4.0,1.9,.94,8),3.4,3.56,HU)
    for s in(s0+12,s0+22):cinta('re',s,s+.9,lambda q:15,lambda q:1.4,lambda q:1.62,CO,.4)
    aro(LT*.53,22.6,9.5,1.8,1.7,4.6,AC,1.3);pegado(LT*.515,0,rr(2.4,10,.9,6),3.8,4.7,AC,.3);aro(LT*.42,20.9,5.0,.9,-1.8,4.35,CO,1.0);aro(LT*.37,20.9,5.0,.9,-1.8,4.35,CO,1.0)
    d.ellipse((8,8,N-8,N-8),outline=(25,18,19),width=86);AZU=(20,135,225)
    for i,t_ in((0,'60'),(10,'10'),(20,'20'),(30,'30'),(40,'40'),(50,'50')):rot(t_,i*6,672,fu(40,ME_),(130,130,134),not 90<i*6<270) 
    for i in range(60):
        if i%10:marca(i*6,668,690,4 if i%5 else 9,(110,110,114))
    d.ellipse((C+10,215,C+58,263),fill=AZU);d.line([(C+20,275),(C-30,345),(C+25,390),(C-5,455)],fill=AZU,width=26,joint='curve');d.line([(C-20,350),(C-75,415),(C-130,415)],fill=AZU,width=24,joint='curve');d.line([(C+12,290),(C+70,325),(C+105,300)],fill=AZU,width=20,joint='curve');d.line([(C+2,290),(C-65,290),(C-90,335)],fill=AZU,width=20,joint='curve')
    d.text((C,550),'7332',font=fu(210),fill=AZU,anchor='mm');d.text((C,700),'Experto',font=fu(110,ME_),fill='white',anchor='mm')
    for y,t_ in((800,'8000'),(900,'7000'),(1000,'6000')):
        for x in range(260,1010,22):d.line((x,y,x+9,y),fill=(95,95,98),width=4)
        d.text((1140,y),t_,font=fu(72),fill='white',anchor='mm')
    d.line([(270,980),(360,915),(450,925),(520,918),(600,893),(700,890),(800,862),(900,858),(1000,825)],fill=(240,240,240),width=8,joint='curve')
    for x,t_ in((340,'Nov'),(600,'Dic'),(860,'Ene')):d.text((x,1085),t_,font=fu(78),fill='white',anchor='mm')
    d.text((C,1265),'GARMIN',font=fu(58),fill=(170,170,172),anchor='mm');x,y=pol(560,76);d.ellipse((x-44,y-44,x+44,y+44),fill=(220,220,222));d.text((x,y),'i',font=fu(66),fill='black',anchor='mm');arco(620,60,76,16,(235,235,235))
    im.save('/tmp/w.png');pantalla('pan',32.0,32.0,15.99,'/tmp/w.png',(0,-5.98,0),.05,1.0)
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
