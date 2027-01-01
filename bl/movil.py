import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
k=sys.argv[1];nuevo();R0='/home/claude/pv/m3g_sal/rec/'
E={'pixel-8':NS(w=70.8,h=150.5,t=8.9,r=14.5,bi=3.6,ho=(0,8.3,2.0),c=(.33,.565,.58),m=(.36,.55,.56),pu=(40,50),vo=(58,78)),
'galaxy-s23':NS(w=70.9,h=146.3,t=7.6,r=12.5,bi=2.5,ho=(0,7.0,1.75),c=(.78,.66,.75),m=(.70,.62,.68),pu=(62,73),vo=(33,53)),
'galaxy-s25':NS(w=70.5,h=146.9,t=7.2,r=14,bi=1.9,ho=(0,8.1,2.15),c=(.018,.05,.19),m=(.06,.10,.25),pu=(62,73),vo=(33,53))}[k]
W,H,T=E.w,E.h,E.t;f,b=-T/2,T/2;SA=k.startswith('gal')
TR=mat('tras',E.c,.30 if SA else .16,capa=.35 if SA else .8);ME=mat('metal',E.m,.24 if k!='pixel-8' else .33,.9);ME2=mat('metal2',tuple(x*.9 for x in E.m),.22,.9)
VI=mat('vidrio',(.002,.002,.003),.05,capa=.5);NG=mat('negro',(.006,.006,.007),.2);SU=mat('surco',(.01,.01,.012),.6);AN=mat('antena',tuple(x*.78 for x in E.m),.5);LZ=mat('lente',(.010,.014,.05),.04,capa=1);L2=mat('lente2',(.03,.02,.07),.08,capa=1);FL=mat('flash',(.85,.78,.55),.25,luz=.25);LO=mat('logo',tuple(x*.62 for x in E.c) if k=='galaxy-s23' else tuple(x*.45 for x in E.c) if k=='pixel-8' else (.006,.014,.05),.25,.3)
def anillo(n,prof,m,nn=20,tapas=(0,0),ang=30):
    V=[];F=[]
    for y,i in prof:P=rr(W-2*i,H-2*i,max(E.r-i,.6),nn);V+=[(x,y,z+H/2) for x,z in P]
    q=len(P)
    for j in range(len(prof)-1):
        for i in range(q):F.append((j*q+i,j*q+(i+1)%q,(j+1)*q+(i+1)%q,(j+1)*q+i))
    if tapas[0]:F.append(tuple(range(q))[::-1])
    if tapas[1]:F.append(tuple(range((len(prof)-1)*q,len(prof)*q)))
    return obj(n,V,F,m,ang=ang)
arco=lambda y0,i0,y1,i1,n=8:[(y0+(y1-y0)*math.sin(math.pi/2*j/n),i0+(i1-i0)*(1-math.cos(math.pi/2*j/n))) for j in range(n+1)]
if k=='galaxy-s25':
    marco=arco(f+.9,0,f+.35,.55)[::-1]+arco(b-1.0,0,b-.35,.6);tr=[(b-.35,.68)]+arco(b-.3,.72,b,1.15)+[(b,1.6)];fr=[(f+.35,.62)]+arco(f+.28,.66,f,1.05)+[(f,1.5)]
elif k=='galaxy-s23':
    marco=[(y,i) for y,i in arco(0,0,f+.45,.95,14)[::-1]]+arco(0,0,b-.5,1.0,14)[1:];tr=[(b-.5,1.08)]+arco(b-.42,1.12,b,1.9)+[(b,2.4)];fr=[(f+.45,1.03)]+arco(f+.38,1.07,f,1.7)+[(f,2.2)]
else:
    marco=arco(-.9,0,f+.7,1.15,14)[::-1]+arco(.6,0,b-1.6,.9,14);tr=[(b-1.6,.97)]+arco(b-1.5,1.0,b,4.8,18)+[(b,5.4)];fr=[(f+.7,1.22)]+arco(f+.6,1.26,f,2.1)+[(f,2.6)]
anillo('marco',marco,ME);anillo('tras',tr,TR,tapas=(0,1));anillo('frente',fr,VI,tapas=(0,1))
anillo('jt',[(tr[0][0]-.05,tr[0][1]+.02),(tr[0][0]+.05,tr[0][1]+.05)],SU);anillo('jd',[(fr[0][0]-.05,fr[0][1]+.05),(fr[0][0]+.05,fr[0][1]+.02)],SU)
I=sorted(marco);ins=lambda y:float(np.interp(y,[q[0] for q in I],[q[1] for q in I]))
# líneas de antena
Ys=np.linspace(I[0][0]+.02,I[-1][0]-.02,24)
def antena(lado,p,w=1.0):
    V=[];F=[]
    for y in Ys:
        d=ins(y)-.018
        for e in(-w/2,w/2):V.append({'d':(W/2-d,y,p+e),'i':(-W/2+d,y,p+e),'a':(p+e,y,H-d),'b':(p+e,y,d)}[lado])
    for j in range(len(Ys)-1):F.append((2*j,2*j+1,2*j+3,2*j+2))
    obj('ant',V,F,AN)
for l,p in((('i',H-19),('d',17),('i',17),('a',-15.5),('a',15.5),('b',19)) if SA else (('i',H-17),('d',17),('i',17),('a',-16),('b',17))):antena(l,p)
# botones a la derecha mirando de frente
yc=0 if k!='pixel-8' else -.1
for z0,z1 in(E.pu,E.vo):
    L=z1-z0;z=H-(z0+z1)/2;g=2.3 if SA else 2.7;prisma('hu',rr(g+.35,L+.35,g/2,8),W/2-1,W/2+.03-ins(g/2)*0,SU,0,2,'x',(0,yc,z));prisma('bo',rr(g,L,g/2-.01,8),W/2-1,W/2+.48,ME2,.22,3,'x',(0,yc,z))
# canto de abajo
prisma('usb',rr(9,3.1,1.5,8),-.03,.3,SU,0,2,'z',(0,0,0));
for i in range(6):rev('alt',[(0,-.03),(.75,-.02)],SU,(13+i*2.4 if SA else 12+i*2.6,0,0),'z',20)
# pantalla
ph=H-2*E.bi;pw=W-2*E.bi
if SA:
    im=Image.open(R0+('galaxy-s23-128_pan.png' if k=='galaxy-s23' else 'galaxy-s25-256_pan.png')).convert('RGB');A=im.size;m=[18,20] if k=='galaxy-s23' else [20,20];im=im.crop((m[0],m[1],A[0]-m[0],A[1]-m[1]))
    if k=='galaxy-s23':
        im=im.resize((1100,int(1100*ph/pw)),Image.LANCZOS);d=ImageDraw.Draw(im);d.ellipse((520,20,580,80),fill=im.getpixel((500,50)))
    else:im=im.resize((1100,int(1100*ph/pw)),Image.LANCZOS)
else:
    w,h=1100,int(1100*ph/pw);yy,xx=np.mgrid[0:h,0:w];u=xx/w;v=yy/h;g=np.stack([205-70*v+18*u,232-38*v,228-40*v+10*u],-1);im=Image.fromarray(np.clip(g,0,255).astype('uint8')).convert('RGBA')
    def hoja(cx,cy,r,a,c1,c2,n=5):
        global im
        t=np.linspace(0,2*np.pi,400);ro=r*(1+.13*np.cos(n*t+a));P=list(zip(cx+ro*np.cos(t),cy+ro*np.sin(t)));ms=Image.new('L',(w,h),0);ImageDraw.Draw(ms).polygon(P,fill=255);ms=ms.filter(ImageFilter.GaussianBlur(1.2));so=Image.new('RGBA',(w,h),(10,40,45,0));so.putalpha(ms.filter(ImageFilter.GaussianBlur(34)).point(lambda q:int(q*.32)));im=Image.alpha_composite(im,so)
        q=np.clip((xx-cx+yy-cy)/(2.4*r)+.5,0,1)[...,None];co=Image.fromarray((np.array(c1)*(1-q)+np.array(c2)*q).astype('uint8')).convert('RGB');im.paste(co,(0,0),ms)
    hoja(980,int(h*.16),330,.4,(150,205,200),(95,165,165),6);hoja(150,int(h*.66),420,1.1,(70,140,146),(28,84,96),7);hoja(880,int(h*.86),470,2.2,(245,196,150),(226,128,96),8);hoja(330,int(h*1.0),300,.2,(36,96,106),(16,56,70),5)
    im=im.convert('RGB');d=ImageDraw.Draw(im);fu=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf',400)
    for s,y in(('10',.33),('08',.475)):d.text((w/2,h*y),s,font=fu,fill=(16,58,66),anchor='mm')
    fp=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf',46);d.text((70,150),'vie, 1 ene',font=fp,fill=(16,58,66))
im.save(f'/tmp/p_{k}.png');pantalla('pan',pw,ph,E.r-E.bi+.6,f'/tmp/p_{k}.png',(0,f-.015,H/2),.05,.85)
if k!='galaxy-s25':rev('ag',[(0,f-.03),(E.ho[2],f-.03)],NG,(E.ho[0],0,H-E.ho[1]))   # en la foto del S25 ya viene
if k!='pixel-8':prisma('ra',rr(9,.45,.2,4),f-.02,f+.1,SU,en=(0,0,H-1.35))
# cámaras
def lente(x,zt,r,alto,bor,o=.66):
    z=H-zt;y=b
    rev('rg',[(r,y-.3),(r,y+alto-.35),(r-.12,y+alto-.1),(r-.4,y+alto),(r-bor,y+alto),(r-bor-.06,y+alto-.14)],ME2 if SA else ME,(x,0,z),k=128)
    ri=r-bor;q=y+alto-.14;rev('cr',[(ri,q),(ri*o,q),(ri*o-.05,q-.1)],NG,(x,0,z),k=128);interior(x,z,q-.1,ri*o-.05)
def interior(x,z,q,r,p=1.0):
    rev('co',[(r,q),(r*.86,q-.25*p),(r*.84,q-.5*p),(r*.68,q-.6*p),(r*.66,q-.8*p)],NG,(x,0,z),k=96,ang=15);rev('do',[(r*.66,q-.8*p),(r*.55,q-.55*p),(r*.35,q-.38*p),(r*.15,q-.31*p),(0,q-.3*p)],LZ,(x,0,z),k=96)
if k=='galaxy-s23':
    for zt in(11,26.4,41.8):lente(W/2-12.4,zt,6.3,1.35,.55)
    rev('fl',[(0,b+.03),(1.7,b+.03),(1.9,b)],FL,(W/2-25,0,H-12));rev('fm',[(1.9,b+.04),(2.15,b+.02)],ME,(W/2-25,0,H-12))
if k=='galaxy-s25':
    for zt in(12.6,28.6,44.6):lente(W/2-12.8,zt,7.1,1.5,.9,.60)
    rev('fl',[(0,b+.03),(1.6,b+.03),(1.8,b)],FL,(W/2-27.3,0,H-20.6));rev('mi',[(0,b+.02),(.45,b+.02)],SU,(W/2-27.3,0,H-28.6))
if SA:
    texto('sam','SAMSUNG',lambda u,v:(-u,b+.012,H-117+v),LO,4.5,'/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',espacio=1.22)
else:
    # visera de lado a lado, que dobla por los cantos
    z0,z1=H-34.6,H-12.4;V=[];F=[];zs=[];al=1.75
    for e in np.linspace(0,1,7):zs.append((z0+.9*(1-math.cos(e*math.pi/2)),math.sin(e*math.pi/2)))
    for e in np.linspace(1,0,7):zs.append((z1-.9*(1-math.cos(e*math.pi/2)),math.sin(e*math.pi/2)))
    ys=[(y,i) for y,i in sorted(tr)];cam=[(y,-W/2+i) for y,i in ys]+[(y,W/2-i) for y,i in ys[::-1]]
    nx=len(cam)
    for z,e in zs:
        for j,(y,x) in enumerate(cam):
            s=np.clip((y-(b-1.6))/1.3,0,1);V.append((x*(1+.0022*e),y+al*e*s**.8,z))
    for j in range(len(zs)-1):
        for i in range(nx-1):F.append((j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i))
    obj('visera',V,F,mat('vis',(.30,.47,.49),.28,.9),ang=40)
    yb=b+al;prisma('pil',rr(34,15.6,7.79,20),yb-.3,yb+.22,VI,.2,3,en=(W/2-28.5,0,H-23.5))
    for dx,r in((-8.6,4.4),(8.6,4.4)):
        x=W/2-28.5+dx;z=H-23.5;rev('ar',[(r+.55,yb+.235),(r,yb+.24)],mat('ao',(.03,.03,.035),.3),(x,0,z),k=96);rev('do',[(r,yb+.24),(r*.8,yb+.25),(0,yb+.26)],NG,(x,0,z),k=96)
        rev('d2',[(r*.72,yb+.262),(r*.5,yb+.30),(r*.25,yb+.33),(0,yb+.34)],LZ,(x,0,z),k=96);rev('d3',[(r*.34,yb+.335),(r*.18,yb+.36),(0,yb+.37)],L2,(x,0,z),k=64)
    rev('fl',[(0,yb+.03),(2.2,yb+.03),(2.4,yb)],FL,(W/2-59.5,0,H-23.5));rev('mi',[(0,yb+.03),(.5,yb+.02)],SU,(W/2-53.5,0,H-23.5))
    # G
    t=np.linspace(math.radians(48),math.radians(360),60);ro,ri=5.0,3.15;P=[(ro*math.cos(a),ro*math.sin(a)) for a in t]+[(ro,.95),(0.1,.95),(.1,-.85),(ri*.96,-.85)]+[(ri*math.cos(a),ri*math.sin(a)) for a in t[::-1] if a<math.radians(343)]
    P=[(-x,z) for x,z in P];prisma('G',P,b-.02,b+.025,LO,en=(0,0,H-72))
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
