# móviles con sus medidas reales: todo va en anchos del móvil, desde arriba a la izquierda mirando la trasera
import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from PIL import Image,ImageDraw
k=sys.argv[1];nuevo();R0='/home/claude/pv/m3g_sal/rec/';LG='/home/claude/pv/bl/logos/'
PW=[(1,.62,.86),(-1,.44,.50),(-1,.58,.73),(-1,.77,.92)];P6=PW[:1]+[(-1,.44,.50),(-1,.58,.73),(-1,.77,.92),(1,1.2,1.38)];PS=[(1,.40,.62),(1,.80,.94)];PG=[(1,.57,.69),(1,.82,1.09)]
def q(h):h=h.lstrip('#');return tuple(((v/12.92) if v<=.04045 else ((v+.055)/1.055)**2.4) for v in (int(h[i:i+2],16)/255 for i in(0,2,4)))
I=lambda a,b,c,d,r,h:(a,b,c,d,r,h)
D={
'iphone-12-64':dict(mm=(146.7,71.5,7.4),rc=.19,e=.5,t='#14406c',m='#1d4a78',ru=.13,isla=I(.035,.47,.035,.475,.13,1.1),ic='#0f3860',L=[(.158,.160,.092,1.4),(.158,.348,.092,1.4)],fl=(.355,.262,.044),mi=(.355,.14),lg=('apple',1.0,.275,'#c9d4df',.25,.3),bo=PW),
'iphone-13-128':dict(mm=(146.7,71.5,7.65),rc=.19,e=.5,t='#f6dedb',m='#e9c6c1',ru=.13,isla=I(.035,.47,.035,.475,.13,1.3),ic='#f0cfca',L=[(.160,.163,.098,1.6),(.343,.343,.098,1.6)],fl=(.365,.140,.044),mi=(.148,.36),lg=('apple',1.0,.275,'#fdf3f1',.25,.2),bo=PW),
'iphone-14-128':dict(mm=(146.7,71.5,7.8),rc=.19,e=.7,t='#9fb4c6',m='#8ea6bb',ru=.13,isla=I(.035,.47,.035,.475,.13,1.4),ic='#a5bacb',L=[(.162,.165,.102,1.8),(.343,.343,.102,1.8)],fl=(.365,.138,.046),mi=(.148,.36),lg=('apple',1.0,.275,'#f4f7fa',.3,.15),bo=PW),
'iphone-15-128':dict(mm=(147.6,71.6,7.8),rc=.19,e=1.5,t='#f6d6d7',m='#ecc3c5',ru=.42,isla=I(.053,.485,.053,.482,.13,1.4),ic='#f4c9cd',L=[(.175,.178,.104,1.8),(.355,.355,.104,1.8)],fl=(.386,.148,.046),mi=(.16,.37),lg=('apple',1.0,.275,'#f2bcc2',.25,.2),bo=PW),
'iphone-15-pro-256':dict(mm=(146.6,70.6,8.25),rc=.19,e=1.5,t='#aea89c',m='#8f887b',ru=.44,isla=I(.055,.595,.055,.612,.15,1.8),ic='#a8a296',L=[(.2,.197,.112,2.1),(.2,.468,.112,2.1),(.455,.332,.114,2.1)],fl=(.46,.145,.05),li=(.455,.524,.05),mi=(.545,.47),lg=('apple',1.016,.28,'#8a857a',.25,.3),bo=PW),
'iphone-16-128':dict(mm=(147.6,71.6,7.8),rc=.19,e=1.5,t='#8fa0ee',m='#6f82e0',ru=.42,isla=I(.05,.335,.038,.575,.142,1.6),ic='#4a55dd',L=[(.19,.187,.107,1.9),(.19,.433,.107,1.9)],fl=(.42,.31,.042),mi=(.318,.31),lg=('apple',1.01,.28,'#6c7ee6',.25,.2),bo=P6),
'iphone-16-pro-256':dict(mm=(149.6,71.5,8.25),rc=.19,e=1.5,t='#e3cfbd',m='#c6a589',ru=.44,isla=I(.052,.6,.052,.612,.15,2.0),ic='#dcc3ad',L=[(.197,.195,.111,2.2),(.197,.465,.111,2.2),(.45,.328,.111,2.2)],fl=(.444,.14,.05),li=(.444,.517,.05),mi=(.55,.47),lg=('apple',1.016,.28,'#cdb49e',.25,.3),bo=P6),
'iphone-17-256':dict(mm=(149.6,71.5,7.95),rc=.19,e=1.5,t='#e6daf0',m='#d3c0e2',ru=.42,isla=I(.05,.335,.038,.575,.142,1.6),ic='#c9b2e0',L=[(.19,.187,.107,1.9),(.19,.433,.107,1.9)],fl=(.42,.31,.042),mi=(.318,.31),lg=('apple',1.01,.28,'#cdbbe0',.25,.2),bo=P6),
'iphone-17-pro-256':dict(mm=(150,71.9,8.75),rc=.2,e=2.9,t='#3a415c',m='#3a415c',ru=.40,me=.55,isla=I(.045,.955,.045,.612,.16,2.3),ic='#3a415c',L=[(.2,.195,.111,2.3),(.2,.467,.111,2.3),(.452,.33,.111,2.3)],fl=(.815,.185,.05),li=(.81,.468,.052),mi=(.81,.33),vent=(.05,.95,.677,2.035,.14,'#434a63'),lg=('apple',1.344,.28,'#232a42',.25,.3),bo=P6),
'galaxy-s24-256':dict(mm=(147,70.6,7.6),rc=.19,e=.9,t='#34383b',m='#3b4043',ru=.42,L=[(.172,.164,.100,1.5),(.172,.396,.100,1.5),(.172,.63,.100,1.5)],fl=(.365,.27,.026),lg=('samsung',1.645,.053,'#0c0d0e',.3,.3),bo=PS),
'galaxy-s24-ultra-256':dict(mm=(162.3,79,8.6),rc=.035,e=1.9,t='#a59d93',m='#857d73',ru=.46,L=[(.178,.17,.094,1.6),(.178,.404,.094,1.6),(.178,.638,.094,1.6)],l2=[(.394,.17,.057,.6),(.394,.404,.057,.6)],fl=(.394,.29,.022),lg=('samsung',1.69,.05,'#8d857b',.3,.3),bo=PS),
'galaxy-s25-ultra-256':dict(mm=(162.8,77.6,8.2),rc=.085,e=.9,t='#b9bdcc',m='#a9adbd',ru=.42,ne=1,L=[(.183,.185,.106,1.7),(.183,.42,.106,1.7),(.183,.654,.106,1.7)],l2=[(.4,.183,.062,.6),(.4,.42,.062,.6)],fl=(.40,.30,.022),lg=('samsung',1.70,.05,'#9a9eb0',.3,.3),bo=PS),
'galaxy-s26-ultra-256':dict(mm=(163.6,78.1,7.9),rc=.1,e=1.0,t='#56557a',m='#4b4a6c',ru=.42,isla=I(.06,.322,.058,.778,.131,1.5),ic='#504f74',L=[(.19,.19,.103,1.7),(.19,.42,.103,1.7),(.19,.65,.103,1.7)],l2=[(.418,.19,.060,.6),(.418,.42,.060,.6)],fl=(.42,.305,.022),lg=('samsung',1.70,.05,'#3c3b58',.3,.3),bo=PS),
'pixel-9-128':dict(mm=(152.8,72,8.5),rc=.2,e=1.0,t='#f59aa6',m='#ea8d9a',ru=.13,pil=(.047,.953,.338,.143,2.6),ic='#e9949f',ng=(.062,.625,.338,.126),pl=[(.168,.338,.062),(.41,.338,.062)],fl=(.80,.338,.042),lg=('google',1.053,.17,'#ef7f8f',.2,.3),bo=PG),
'pixel-9-pro-256':dict(mm=(152.8,72,8.5),rc=.2,e=1.0,t='#8d938d',m='#a7aba5',ru=.44,pu=1,pil=(.047,.953,.338,.143,2.6),ic='#a9aea8',ng=(.058,.745,.338,.126),pl=[(.15,.338,.060),(.40,.338,.062),(.585,.338,.062)],fl=(.825,.285,.036),li=(.825,.40,.040),lg=('google',1.053,.17,'#6d736e',.2,.3),bo=PG)}
E=D[k];H,W,T=E['mm'];f,b=-T/2,T/2;IP=k[0]=='i';SA=k[0]=='g';r=E['rc']*W;e=E['e'];PR=E.get('me',0)
TR=mat('tras',q(E['t']),E['ru'],PR,capa=.8 if E['ru']<.2 else .12);ME=mat('marco',q(E['m']),.16 if E.get('pu') else .33,.9 if not PR else PR);IC=mat('isla',q(E.get('ic',E['t'])),.30 if E['ru']>.2 else .14,PR or (.45 if 'pil' in E else 0),capa=.3)
AR=mat('aro',tuple(min(x*1.05,1) for x in q(E.get('ic',E['m']))),.2,.9) if not E.get('ne') and k!='galaxy-s24-256' else mat('aro',(.02,.02,.022),.25,.6)
VI=mat('vidrio',(.002,.002,.003),.05,capa=.5);NG=mat('negro',(.005,.005,.006),.16);N2=mat('negro2',(.012,.012,.014),.35);SU=mat('surco',(.01,.01,.012),.6);AN=mat('antena',tuple(x*.72 for x in q(E['m'])),.5);LZ=mat('lente',(.010,.014,.05),.04,capa=1);L2=mat('lente2',(.035,.02,.075),.06,capa=1);FL=mat('flash',(.80,.76,.62),.22,luz=.04)
X=lambda x:W/2-x*W;Z=lambda y:H-y*W
def anillo(n,prof,m,nn=24,tapas=(0,0),ang=30):
    V=[];F=[]
    for y,i in prof:P=rr(W-2*i,H-2*i,max(r-i,.5),nn);V+=[(x,y,z+H/2) for x,z in P]
    c=len(P)
    for j in range(len(prof)-1):
        for i in range(c):F.append((j*c+i,j*c+(i+1)%c,(j+1)*c+(i+1)%c,(j+1)*c+i))
    if tapas[0]:F.append(tuple(range(c))[::-1])
    if tapas[1]:F.append(tuple(range((len(prof)-1)*c,len(prof)*c)))
    return obj(n,V,F,m,ang=ang)
arco=lambda y0,i0,y1,i1,n=12:[(y0+(y1-y0)*math.sin(math.pi/2*j/n),i0+(i1-i0)*(1-math.cos(math.pi/2*j/n))) for j in range(n+1)]
s=min(e*.62,.95);marco=arco(f+e+.3,0,f+.35,s)[::-1]
if PR:marco+=arco(b-e-.2,0,b,e*1.15,18)+[(b,e*1.15+.6)]
else:marco+=arco(b-e-.3,0,b-.35,s)
anillo('marco',marco,ME if not PR else TR,tapas=(0,1 if PR else 0))
if not PR:
    tr=[(b-.35,s+.08)]+arco(b-.3,s+.12,b,s+.75)+[(b,s+1.1)];anillo('tras',tr,TR,tapas=(0,1));anillo('jt',[(tr[0][0]-.05,tr[0][1]+.02),(tr[0][0]+.05,tr[0][1]+.05)],SU)
fr=[(f+.35,s+.07)]+arco(f+.3,s+.1,f,s+.55)+[(f,s+.8)];anillo('frente',fr,VI,tapas=(0,1));anillo('jd',[(fr[0][0]-.05,fr[0][1]+.05),(fr[0][0]+.05,fr[0][1]+.02)],SU)
Q=sorted(marco,key=lambda p:p[0]);ins=lambda y:float(np.interp(y,[a for a,_ in Q],[c for _,c in Q]));yb=min(Q[-1][0],b-.02);Ys=np.linspace(Q[0][0]+.02,(b-.1 if PR else Q[-1][0]-.02),26)
def antena(l,p,w=.95):
    V=[];F=[]
    for y in Ys:
        d=ins(y)-.018
        for c in(-w/2,w/2):V.append({'d':(W/2-d,y,p+c),'i':(-W/2+d,y,p+c),'a':(p+c,y,H-d),'b':(p+c,y,d)}[l])
    for j in range(len(Ys)-1):F.append((2*j,2*j+1,2*j+3,2*j+2))
    obj('ant',V,F,AN)
for l,p in((('d',H-.27*W),('i',H-.27*W),('d',.27*W),('i',.27*W)) if IP else (('i',H-19),('d',17),('i',17),('a',-15.5),('a',15.5),('b',19))):antena(l,p)
for sg,y0,y1 in E['bo']:
    L=(y1-y0)*W;z=H-(y0+y1)/2*W;g=2.9 if IP else 2.4;ta=IP and sg>0 and y0>1
    prisma('hu',rr(g+.4,L+.4,g/2+.15,10),sg*(W/2-1),sg*(W/2+.03),SU,0,2,'x',(0,0,z))
    if ta:prisma('bo',rr(g,L,g/2-.01,10),sg*(W/2-1),sg*(W/2+.06),mat('bz',tuple(x*.55 for x in q(E['m'])),.12,.7),.1,3,'x',(0,0,z))
    else:prisma('bo',rr(g,L,g/2-.01,10),sg*(W/2-1),sg*(W/2+.5),ME if not PR else TR,.25,4,'x',(0,0,z))
prisma('usb',rr(9,3.1,1.5,8),-.03,.3,SU,0,2,'z',(0,0,0));
for i in range(6):
    rev('alt',[(0,-.03),(.75,-.02)],SU,(12+i*2.5,0,0),'z',20)
    if IP:rev('alt',[(0,-.03),(.75,-.02)],SU,(-12-i*2.5,0,0),'z',20)
# pantalla: la foto oficial del frente entero, con su borde negro
def propia():   # fondo inventado y muesca de los iPhone 12 y 13
    w,h=1150,int(1150*H/W);yy,xx=np.mgrid[0:h,0:w];u=xx/w;v=yy/h;D1=k=='iphone-12-64'
    def mz(a,b,q):q=np.clip(q,0,1)[...,None];return np.array(a)*(1-q)+np.array(b)*q
    im=mz((8,24,74),(20,70,150),v) if D1 else mz((250,214,206),(238,150,150),v)
    capas=[((40,120,220),(120,200,250),.30,.20,2.1,0),((250,130,70),(255,200,110),.55,.16,1.7,1.4),((220,50,90),(250,120,110),.74,.13,2.4,2.9)] if D1 else [((255,240,232),(252,190,180),.28,.17,1.9,.6),((214,70,92),(250,140,120),.52,.15,2.2,2.0),((90,26,70),(190,50,90),.76,.12,1.8,3.6)]
    for a_,b_,y0,am,fr_,fa in capas:
        bo=y0+am*np.sin(u*fr_*2+fa)+.35*(u-.5)*am;s_=np.clip((v-bo)*h/1.5,0,1)[...,None];so=np.exp(-np.maximum(bo-v,0)*26)*(v<bo)*.34;im=im*(1-so[...,None]);im=im*(1-s_)+mz(a_,b_,(v-bo)*2.6+.25*u)*s_
    im=Image.fromarray(np.clip(im,0,255).astype('uint8'));bz=int(w*.040);r_=int((E['rc']-.032)*w);ms=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(ms).rounded_rectangle((bz*2,bz*2,(w-bz)*2,(h-bz)*2),r_*2,fill=255);Q=Image.new('RGB',(w,h),(3,3,4));Q.paste(im,(0,0),ms.resize((w,h),Image.LANCZOS));nw=(.44 if D1 else .35)*w;nh=(.072 if D1 else .078)*w
    g=Image.new('L',(w*2,int(bz+nh+40)*2),0);dg=ImageDraw.Draw(g);x0,x1=w-nw,w+nw;y1=2*(bz+nh);dg.rounded_rectangle((x0,0,x1,y1),56,fill=255);rr_=26
    for s_,x_ in((-1,x0),(1,x1)):dg.rectangle((min(x_,x_+s_*rr_),bz*2-4,max(x_,x_+s_*rr_),bz*2+rr_),fill=255);dg.ellipse((x_+(s_-1)*rr_,bz*2,x_+(s_+1)*rr_,bz*2+2*rr_),fill=0)
    g=g.resize((w,g.height//2),Image.LANCZOS);Q.paste((3,3,4),(0,0),g);d=ImageDraw.Draw(Q);cx=w/2+nw*.30*(1 if D1 else -1);cy=bz+nh*.48;d.ellipse((cx-13,cy-13,cx+13,cy+13),fill=(10,14,34));d.ellipse((cx-5,cy-5,cx+5,cy+5),fill=(30,40,90));d.rounded_rectangle((w/2-60,cy-5,w/2+60,cy+5) if D1 else (w/2-60,bz-16,w/2+60,bz-8),5,fill=(22,22,24))
    d.rounded_rectangle((w/2-190,h-bz-34,w/2+190,h-bz-24),5,fill=(255,255,255));Q.save(R0+k+'_pan.png')
if k in('iphone-12-64','iphone-13-128'):propia()
im=Image.open(R0+k+'_pan.png').convert('RGB')
if k=='galaxy-s24-256':
    u=Image.open(R0+'galaxy-s24-ultra-256_pan.png').convert('RGB');a,c=u.size;w,h=1100,int(1100*H/W);bz=int(1100*.030);fo=u.crop((26,75,a-26,c-28)).resize((w-2*bz,h-2*bz),Image.LANCZOS);im=Image.new('RGB',(w,h),(3,3,4));ms=Image.new('L',(2*fo.width,2*fo.height),0);ImageDraw.Draw(ms).rounded_rectangle((0,0,2*fo.width-1,2*fo.height-1),2*int((E['rc']-.03)*1100),fill=255);im.paste(fo,(bz,bz),ms.resize(fo.size));d=ImageDraw.Draw(im);d.ellipse((522,78,578,134),fill=(2,2,3))
i0=s+.6;c0=i0/W*im.width*.92;im=im.crop((int(c0),int(c0),int(im.width-c0),int(im.height-c0)));im=im.resize((im.width*2,im.height*2),Image.LANCZOS) if im.width<700 else im;im.save(f'/tmp/p_{k}.png');pantalla('pan',W-2*i0,H-2*i0,max(r-i0,.5),f'/tmp/p_{k}.png',(0,f-.015,H/2),.05,.85)
# isla, ventana y cámaras
base=b
if 'vent' in E:
    x0,x1,y0,y1,ra,c=E['vent'];cw,ch=(x1-x0)*W,(y1-y0)*W;ce=(X((x0+x1)/2),0,Z((y0+y1)/2));prisma('vj',rr(cw+.25,ch+.25,ra*W+.12,20),b-.2,b+.012,SU,en=ce);prisma('ve',rr(cw,ch,ra*W,20),b-.2,b+.05,mat('ven',q(c),.42,capa=.15),.04,2,en=ce)
if 'isla' in E:
    x0,x1,y0,y1,ra,h=E['isla'];cw,ch=(x1-x0)*W,(y1-y0)*W;ra=min(ra*W,cw/2-.01);ce=(X((x0+x1)/2),0,Z((y0+y1)/2));pe=arco(b+h*.35,0,b+h,h*.75,10);V=[];F=[];pf=[(b-.1,-h*.55),(b+.03,-h*.5),(b+h*.10,-h*.20),(b+h*.35,0)]+pe[1:]+[(b+h,h*.75+.5)]
    for y,i in pf:P=rr(cw-2*i,ch-2*i,max(ra-i,.3),24);V+=[(x+ce[0],y,z+ce[2]) for x,z in P]
    c=len(P)
    for j in range(len(pf)-1):
        for i in range(c):F.append((j*c+i,j*c+(i+1)%c,(j+1)*c+(i+1)%c,(j+1)*c+i))
    F.append(tuple(range((len(pf)-1)*c,len(pf)*c)));obj('isla',V,F,IC if not PR else TR,ang=50);base=b+h
def dentro(x,z,y,ri,g=1):   # cristal: aro negro, hueco y lente
    rev('cr',[(ri,y),(ri*.70,y),(ri*.69,y-.08)],NG,(x,0,z),k=128)
    R=ri*.69;rev('co',[(R,y-.08),(R*.90,y-.3*g),(R*.87,y-.55*g),(R*.70,y-.65*g),(R*.67,y-.9*g)],N2,(x,0,z),k=96,ang=15);rev('do',[(R*.67,y-.9*g),(R*.58,y-.62*g),(R*.42,y-.45*g),(R*.30,y-.38*g)],LZ,(x,0,z),k=96);rev('dq',[(R*.30,y-.38*g),(R*.15,y-.34*g),(0,y-.33*g)],L2,(x,0,z),k=64)
def lente(x,y,rr_,h,yb0,bor):
    x,z,ra=X(x),Z(y),rr_*W;t=yb0+h;rev('rg',[(ra+.25,yb0-.02),(ra+.02,yb0+.18),(ra,yb0+.4),(ra,t-.3),(ra-.1,t-.08),(ra-.3,t),(ra-bor,t),(ra-bor-.05,t-.12)],AR,(x,0,z),k=128);dentro(x,z,t-.12,ra-bor-.05,min(ra/6.5,1))
for x,y,ra,h in E.get('L',[]):lente(x,y,ra,h if 'isla' in E or 1 else h,base if 'isla' in E else b,.55 if IP else (1.0 if E.get('ne') else .6))
for x,y,ra,h in E.get('l2',[]):lente(x,y,ra,h,b,.35)
if 'pil' in E:
    x0,x1,yc,ra,h=E['pil'];cw=(x1-x0)*W;ce=(X((x0+x1)/2),0,Z(yc));prisma('pj',rr(cw+.5,2*ra*W+.5,ra*W+.24,30),b-.2,b+.02,SU,en=ce);prisma('pil',rr(cw,2*ra*W,ra*W-.01,30),b-.3,b+h,IC,.9,6,en=ce);base=b+h
    x0,x1,yc,ra=E['ng'];prisma('ng',rr((x1-x0)*W,2*ra*W,ra*W-.01,30),base-.2,base+.12,VI,.1,3,en=(X((x0+x1)/2),0,Z(yc)))
    for x,y,ra in E['pl']:
        x,z,R=X(x),Z(y),ra*W;y=base+.13;rev('ar',[(R+.4,y),(R,y+.005)],mat('ao',(.03,.03,.035),.3),(x,0,z),k=96);rev('do',[(R,y+.005),(R*.8,y+.015),(0,y+.02)],NG,(x,0,z),k=96);rev('d2',[(R*.72,y+.022),(R*.5,y+.06),(R*.3,y+.085)],LZ,(x,0,z),k=96);rev('d3',[(R*.3,y+.085),(R*.15,y+.10),(0,y+.105)],L2,(x,0,z),k=64)
fx,fy,fr_=E['fl'];yf=base if (IP and k not in('iphone-16-128','iphone-17-256')) or 'pil' in E else b
rev('fl',[(0,yf+.04),(fr_*W*.86,yf+.04),(fr_*W*.9,yf+.02)],FL,(X(fx),0,Z(fy)));rev('fm',[(fr_*W*.9,yf+.05),(fr_*W,yf+.04),(fr_*W*1.02,yf)],mat('fa',(.55,.55,.55),.3,.6),(X(fx),0,Z(fy)))
if fr_>.035:
    for j in(1,2,3):rev('fa',[(fr_*W*.86*j/4-.05,yf+.046),(fr_*W*.86*j/4+.05,yf+.046)],mat('fr',(.55,.5,.38),.4),(X(fx),0,Z(fy)),k=64)
if 'li' in E:x,y,ra=E['li'];rev('li',[(0,base+.05),(ra*W*.94,base+.05),(ra*W,base+.01)],NG,(X(x),0,Z(y)))
if 'mi' in E:x,y=E['mi'];rev('mi',[(0,base+.03),(.5,base+.02)],SU,(X(x),0,Z(y)))
n,y,al,c,ru,me=E['lg'];pl=b+(.055 if 'vent' in E else .012);al*=W
calco('logo',LG+n+'.png',lambda u,v:(-u,pl,Z(y)+v),mat('lg',q(c),ru,me),alto=al,canal='alfa',paso=2)
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
