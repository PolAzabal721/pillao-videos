import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from mathutils import Matrix
from PIL import Image,ImageDraw,ImageFont
k=sys.argv[1];nuevo();LG='/home/claude/pv/bl/logos/';IB='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf';IM='/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf';SB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf';SU=mat('surco',(.008,.008,.009),.7);HU=mat('hueco',(.002,.002,.002),.8)
if k=='wii':
    B=mat('blanco',(.80,.80,.81),.16,capa=.6);G=mat('gris',(.30,.31,.33),.42);GC=mat('gclaro',(.52,.53,.55),.35);AZ=mat('azul',(.03,.35,1),.3,luz=3.0);LE=mat('letra',(.42,.44,.47),.4);J=mat('junta',(.34,.35,.37),.6);VE=mat('verde',(.1,.9,.25),.3,luz=1.5)
    W,D,H=44.,215.4,157.;f=-D/2
    # la consola, algo echada hacia atrás sobre su base
    a=set(bpy.data.objects)
    caja('cuerpo',(0,0,H/2),(W,D,H),B,1.5,5)
    for x in(-W/2,W/2):caja('ln',(x,0,H-9),(.14,D-3,.5),J);caja('ln',(x,f+13,H/2),(.14,.5,H-3),J);caja('ln',(x,0,7),(.14,D-3,.5),J)
    F=lambda n,w,h,x,z,m,y=-.1,g=.3,r=1.2,b=.08:prisma(n,rr(w,h,r,10),f+y,f+g,m,b,2,en=(x,0,z))
    F('ral',5.2,122,-7.5,86,HU,-.05,r=2.5);F('luz',5.9,122.7,-7.5,86,AZ,-.03,r=2.8);o=caja('lab',(-7.5,f+.4,86),(3.9,.9,119),SU,.3)
    F('sdj',8.4,55,10.5,78,J,-.02,r=1.4);F('sd',7.8,54.4,10.5,78,B,-.3,r=1.2,b=.25);F('sdt',2.4,8,10.5,101,GC,-.4,r=1.1)
    for z,t_,m in((141,'POWER',1),(121,'RESET',0),(31,'EJECT',0)):
        F('bj',9.4,7.2,10.5,z,J,-.02,r=1.4);F('bt',8.8,6.6,10.5,z,B,-1.1,r=1.2,b=.35);texto('t',t_,lambda u,v:(10.5+u,f-.03,z-5.8+v),LE,1.9,IB)
    rev('lz',[(0,f-1.15),(1.0,f-1.15)],VE,(10.5,0,141),k=32)
    texto('wii','Wii',lambda u,v:(u+.5,f-.05,12+v),LE,13.5,'/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf',espacio=.98);texto('nin','Nintendo',lambda u,v:(W/2+.05,f+26+u if 0 else -(-f-28)+u,H-16+v) if 0 else (W/2+.06,f+32+u,H-22+v),LE,6.5,IB)
    # trasera
    r=-f;T=lambda n,w,h,x,z,m,g=.06,q=.6:prisma(n,rr(w,h,q,6),r-.3,r+g,m,0,2,en=(x,0,z))
    T('vent',33,40,0,112,SU,.02,2)
    for i in range(7):
        for j in range(8):T('vh',3.0,3.6,-13.5+i*4.5,95.5+j*4.8,HU,.06,.3)
    T('av',11,18,-9,72,HU);T('dc',12,11,8,76,HU);T('usb',13,6,-7,52,HU);T('usb',13,6,-7,43,HU);T('sen',7,8,11,50,HU);T('pl',30,14,0,24,GC,.05,1)
    bpy.context.view_layer.update();M=Matrix.Translation((0,0,13))@Matrix.Rotation(math.radians(-7),4,'X')@Matrix.Translation((0,0,0))
    for o in set(bpy.data.objects)-a:o.matrix_world=M@o.matrix_world
    # base gris
    def base(x,y,z):
        q=np.stack([np.abs(x)-28,np.abs(y-3)-92,np.abs(z-16)-16]);R=3.;d=np.sqrt((np.maximum(q+R,0)**2).sum(0))+np.minimum((q+R).max(0),0)-R
        c,s_=math.cos(math.radians(7)),math.sin(math.radians(7));zl=(z-13)*c+y*s_;h=np.maximum(np.abs(x)-W/2-.35,-zl);return np.maximum(d,-h)
    implic('base',base,(-30,-92,-2),(30,98,34),.7,G,40)
elif k=='ps-vita':
    N=mat('negro',(.010,.010,.011),.10,capa=.7);N2=mat('negro2',(.014,.014,.016),.45);PL=mat('plata',(.52,.53,.55),.25,.95);BO=mat('boton',(.020,.020,.022),.28,capa=.3);LE=mat('letra',(.62,.63,.66),.4);GO=mat('goma',(.016,.016,.018),.6);VI=mat('vid',(.002,.002,.003),.05,capa=.5);TR=mat('trans',(.03,.03,.034),.08,capa=1);GR=mat('grab',(.055,.055,.06),.35)
    W,H,T=182.,83.5,17.;f,b=-T/2,T/2
    a_=np.linspace(0,2*np.pi,360,endpoint=False);e=2.9;n=.5
    def cont(i):   # lados muy redondos y arriba y abajo casi rectos
        R=H/2-i;P=[]
        for sx in(1,-1):
            for t in np.linspace(-math.pi/2,math.pi/2,120):
                c,s_=math.cos(t),math.sin(t);P.append((sx*((W/2-41.5)+ (41.5-i)*abs(c)**(2/2.25)),sx*R*math.copysign(abs(s_)**(2/2.25),s_)))
        return P
    def piel(nm,prof,m,tapas=(0,0),ang=30):
        V=[];F=[]
        for y,i in prof:V+=[(x,y,z) for x,z in cont(i)]
        q=240
        for j in range(len(prof)-1):
            for i in range(q):F.append((j*q+i,j*q+(i+1)%q,(j+1)*q+(i+1)%q,(j+1)*q+i))
        if tapas[0]:F.append(tuple(range(q))[::-1])
        if tapas[1]:F.append(tuple(range((len(prof)-1)*q,len(prof)*q)))
        return obj(nm,V,F,m,ang=ang)
    ar=lambda y0,i0,y1,i1,n=10:[(y0+(y1-y0)*math.sin(math.pi/2*j/n),i0+(i1-i0)*(1-math.cos(math.pi/2*j/n))) for j in range(n+1)]
    piel('aro',ar(-1.2,0,f+2.0,.9)[::-1]+ar(1.4,0,4.2,.9),PL);piel('del',[(f+2.0,1.0)]+ar(f+1.9,1.05,f,2.9)+[(f,3.6)],N,(0,1));piel('tra',[(4.2,1.0)]+ar(4.3,1.05,b,10.,18)+[(b,12)],N2,(0,1),180)
    # pantalla y rótulos
    w,h=1760,990;yy,xx=np.mgrid[0:h,0:w];u=xx/w;v=yy/h;im=np.stack([20+40*u+60*np.exp(-((u-.8)**2/.08+(v-.1)**2/.2)),60+70*(1-v)*u+30*u,130+95*u*(1-.5*v)],-1);I=Image.fromarray(np.clip(im,0,255).astype('uint8')).convert('RGBA');cap=Image.new('RGBA',(w,h),(0,0,0,0));E=ImageDraw.Draw(cap)
    for i in range(5):P=[(x,h*(.42+.09*i)+70*math.sin(x/260+i*1.1)+30*math.sin(x/110+i)) for x in range(0,w+20,20)];E.polygon(P+[(w,h),(0,h)],fill=(255,255,255,13))
    I=Image.alpha_composite(I,cap);d=ImageDraw.Draw(I);fu=lambda t,n_=IM:ImageFont.truetype(n_,t);d.text((w-60,48),'20:45',font=fu(48),fill='white',anchor='rm');d.rounded_rectangle((w-300,28,w-220,68),8,outline='white',width=5);d.rectangle((w-292,36,w-240,60),fill='white')
    C=[((240,90,70),'▶'),((60,170,240),'♪'),((250,180,50),'★'),((90,190,110),'✉'),((170,100,220),'◆'),((40,190,190),'●'),((240,110,160),'♥'),((110,130,160),'⚙'),((70,110,230),'✈'),((230,140,60),'☀')];fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',110);p=0
    for fi,n_ in enumerate((3,4,3)):
        for j in range(n_):
            cx=w/2+(j-(n_-1)/2)*330;cy=225+fi*275;c_,g=C[p];p+=1;R=112;so=Image.new('RGBA',(w,h),(0,0,0,0));ImageDraw.Draw(so).ellipse((cx-R-4,cy-R+8,cx+R+4,cy+R+16),fill=(0,10,40,70));I=Image.alpha_composite(I,so);d=ImageDraw.Draw(I);d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=c_);ov=Image.new('RGBA',(w,h),(0,0,0,0));ImageDraw.Draw(ov).ellipse((cx-R*.86,cy-R*.95,cx+R*.86,cy+R*.1),fill=(255,255,255,46));I=Image.alpha_composite(I,ov);d=ImageDraw.Draw(I);d.text((cx,cy),g,font=fs,fill='white',anchor='mm')
    I.convert('RGB').save('/tmp/vi.png');prisma('cri',rr(114.5,66,1.2,6),f-.03,f+.1,VI,0,2,en=(0,0,.8));pantalla('pan',110.4,62.2,.3,'/tmp/vi.png',(0,f-.05,.8),.05,.9)
    texto('sony','SONY',lambda u,v:(-64+u,f-.03,34.5+v),LE,4.6,SB,espacio=1.05);texto('ps','PlayStation',lambda u,v:(u,f-.03,-36.3+v),LE,4.2,IM,espacio=1.0)
    def palo(x,z):
        rev('ar',[(8.6,f+.3),(8.6,f-.35),(8.3,f-.5),(7.9,f-.45),(7.7,f+.1)],PL,(x,0,z),k=96);rev('fo',[(0,f-.03),(7.8,f-.04)],HU,(x,0,z));rev('cu',[(0,f-3),(3.2,f-3),(3.6,f-.8),(5.6,f-.05)],GO,(x,0,z));rev('se',[(0,f-3.9),(3.9,f-4.0),(4.8,f-4.3),(5.5,f-4.4),(6.2,f-4.1),(6.4,f-3.4),(6.0,f-2.7),(0,f-2.6)],GO,(x,0,z),k=96)
    palo(-71.5,-8);palo(71.5,-8)
    x0,z0=-71.5,15.5;rev('pl',[(0,f-.02),(11.2,f-.03)],mat('pla',(.018,.018,.02),.3),(x0,0,z0),k=96)
    for i in range(4):
        t=i*math.pi/2;c,s_=math.cos(t),math.sin(t);Q=[(1.3,0),(4.4,-3.0),(9.0,-3.0),(9.0,3.0),(4.4,3.0)];prisma('cz',[(p_*c-q_*s_,p_*s_+q_*c) for p_,q_ in Q],f-1.3,f+.2,BO,.55,3,en=(x0,0,z0));Q=[(8.0,0),(6.4,1.1),(6.4,-1.1)];prisma('fl',[(p_*c-q_*s_,p_*s_+q_*c) for p_,q_ in Q],f-1.34,f-1.2,LE,en=(x0,0,z0))
    x0=71.5;rev('pl',[(0,f-.02),(12.6,f-.03)],mat('pla2',(.018,.018,.02),.3),(x0,0,z0),k=96)
    for i,(c_,s_) in enumerate(((0,1),(1,0),(0,-1),(-1,0))):
        x,z=x0+c_*7.3,z0+s_*7.3;y=f-1.5;rev('bo',[(0,y),(2.4,y+.02),(3.2,y+.25),(3.5,y+.8),(3.5,f+.1)],BO,(x,0,z),k=64);col=[(.10,.55,.42),(.70,.14,.12),(.20,.32,.70),(.62,.25,.50)][i];m=mat('s%d'%i,col,.35,luz=.3);tb=lambda P:[prisma('s',[(x1+nx,z1+nz),(x2+nx,z2+nz),(x2-nx,z2-nz),(x1-nx,z1-nz)],y-.02,y+.05,m,en=(x,0,z)) for (x1,z1),(x2,z2) in zip(P,P[1:]) for nx,nz in [((z2-z1)/math.hypot(x2-x1,z2-z1)*.16,-(x2-x1)/math.hypot(x2-x1,z2-z1)*.16)]]
        if i==0:tb([(-1.5,-.95),(1.5,-.95),(0,1.65),(-1.5,-.95)])
        if i==1:rev('ci',[(1.25,y-.02),(1.57,y-.02)],m,(x,0,z),k=48)
        if i==2:tb([(-1.2,-1.2),(1.2,1.2)]);tb([(-1.2,1.2),(1.2,-1.2)])
        if i==3:tb([(-1.25,-1.25),(1.25,-1.25),(1.25,1.25),(-1.25,1.25),(-1.25,-1.25)])
    prisma('psb',rr(9.4,5.6,2.79,12),f-.5,f+.2,BO,.3,3,en=(-73,0,-25));calco('psl','/home/claude/pv/bl/logos/playstation.png',lambda u,v:(-73+u,f-.53,-25+v),LE,alto=3.0,canal='alfa')
    for x,t_ in((67.5,'SELECT'),(76,'START')):prisma('ss',rr(6.2,3.2,1.59,10),f-.5,f+.2,BO,.3,3,en=(x,0,-25));texto('t',t_,lambda u,v:(x+u,f-.53,-25+v),LE,1.15,IB)
    for i in range(3):
        for j in range(2):
            for s in(-1,1):rev('al',[(0,f-.03),(.5,f-.025)],SU,(s*84.5+(i-1)*1.7*0+(j-.5)*1.9,0,3+(i-1)*1.9),k=16)
    rev('cam',[(0,f-.04),(1.3,f-.04),(1.6,f-.03)],TR,(64,0,31.5),k=32)
    # arriba: gatillos, encendido y volumen
    for s in(-1,1):
        P=[(s*x,z) for x,z in((48,40.2),(48,42.0),(66,42.1),(78,38.0),(87,27),(90.6,15),(88.8,15),(85,25.5),(76.5,35.8),(65,40.2))];D2=Sdf2(chaikin(P,2),h=.2,suave=.25)
        implic('ga',lambda x,y,z:red_(D2(x,z),y),(min(s*46,s*93),-7,13),(max(s*46,s*93),7,44),.3,TR,60) if 0 else None
        o=prisma('ga',chaikin(P,2).tolist(),-3.4,3.6,TR,.5,3)
    for x,w_ in((-38,7.5),(30,8.5),(40,8.5)):o=prisma('tk',rr(w_,3.0,1.45,8),H/2-.3,H/2+.75,PL,.25,3,'z',(x,0,0))
    o=prisma('ta',rr(26,4.2,1,8),H/2-.3,H/2+.12,N2,.1,2,'z',(-10,0,0))
    # detrás
    prisma('pad',rr(104,46,3,8),b-.2,b+.05,mat('pad',(.022,.022,.024),.28),en=(0,0,0));
    for i in range(20):
        for j in range(9):
            x,z=-49.5+i*5.2,-20.5+j*5.1;q=(i+j)%4;R=1.25;y=b+.06
            if q==0:rev('p',[(R-.28,y),(R,y)],GR,(x,0,z),k=18)
            elif q==1:[prisma('p',[(c_*t-s_*.14,s_*t+c_*.14),(c_*-t-s_*.14,s_*-t+c_*.14),(c_*-t+s_*.14,s_*-t-c_*.14),(c_*t+s_*.14,s_*t-c_*.14)],y-.02,y,GR,en=(x,0,z)) for t in(1.5,) for c_,s_ in((.707,.707),(.707,-.707))]
            elif q==2:
                for lo,la in((rr(2.3,2.3,.05,1),rr(1.75,1.75,.05,1)),):K=len(lo);obj('p',[(x+a1,y,z+b1) for a1,b1 in lo+la],[(t,(t+1)%K,(t+1)%K+K,t+K) for t in range(K)],GR,suave=False)
            else:lo=[(1.5*math.sin(t),1.5*math.cos(t)) for t in(0,2.094,4.189)];la=[(.95*math.sin(t),.95*math.cos(t)) for t in(0,2.094,4.189)];obj('p',[(x+a1,y,z+b1) for a1,b1 in lo+la],[(t,(t+1)%3,(t+1)%3+3,t+3) for t in range(3)],GR,suave=False)
    for s in(-1,1):rev('dedo',[(0,b-.9),(7,b-.75),(10.5,b-.35),(12,b+.02),(12.5,b-.2)],GO,(s*66,0,-4),k=72)
    rev('ca',[(0,b+.1),(2.0,b+.1),(2.4,b+.35),(3.4,b+.4),(3.8,b-.1)],TR,(0,0,31),k=48);texto('sv','SONY',lambda u,v:(-u,b+.03,-31+v),LE,4.0,SB,espacio=1.05)
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
