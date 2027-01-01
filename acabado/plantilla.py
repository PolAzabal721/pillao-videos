# Completa los iPhone que salen tapados por un lado, usando el iPhone 17 (mismo ángulo, se ve entero) solo para el trozo que falta
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
K=3   # se trabaja a 3/z por píxel original
def abre(k,c,z,Z=1.6):
    x=Image.open('ori/'+k).convert('RGB').crop(c);return np.asarray(x.resize((round(x.width*z*Z),round(x.height*z*Z)),Image.LANCZOS)).astype(float)
Z=1.6;q=.83/.669
T=abre('iphone-17-256',(1420,240,1890,1540),.83)
P=[(75,28),(52,34),(34,48),(22,70),(15,100),(13,140),(13,790),(16,815),(24,838),(38,852),(58,862),(400,900),(400,0),(90,0)]
m=Image.new('L',(T.shape[1],T.shape[0]));ImageDraw.Draw(m).polygon([(a*q*Z,b*q*Z) for a,b in P],fill=255);m=np.asarray(m)>0
B=(T.min(2)>246)|~m;L,n=nd.label(B);bo=set(np.concatenate([L[0],L[-1],L[:,0],L[:,-1]]))-{0};m&=~np.isin(L,list(bo));m=nd.binary_opening(m,iterations=2);l,n=nd.label(m);m=nd.binary_fill_holes(l==np.argmax(nd.sum(m,l,range(1,n+1)))+1);al=np.clip((nd.gaussian_filter(m.astype(float),1.8)-.5)*2.4+.35,0,1)
# logotipo de la plantilla
lum=T.mean(2);fondo=nd.median_filter(lum,size=(1,221));lg=np.zeros_like(lum);y0,y1,x0,x1=[int(v*Z) for v in(488,628,178,262)];d=(fondo-lum)[y0:y1,x0:x1];lg[y0:y1,x0:x1]=np.clip(d/np.percentile(d,97),0,1);lg=np.clip((nd.gaussian_filter(lg,1.2)-.25)*2,0,1)
tl,ta,tb=16,38,1064
D={'iphone-14-128':((525,150,800,720),1.418,5,22,775,168,.52,1.018),'iphone-15-128':((520,200,730,710),1.857,11,30,913,204,.9,1.014),'iphone-15-pro-256':((490,160,700,710),1.857,18,30,987,277,.80,1.007),'iphone-16-128':((530,0,720,612),1.797,24,26,1058,252,.72,1.014),'iphone-16-pro-256':((630,0,900,788),1.396,20,1,1097,317,.86,1.0)}
R=[]
for k,(c,z,li,ap,ba,cx,logo,an) in D.items():
    I=abre(k,c,z);s=(ba-ap)/(tb-ta);W,H=int((li+365*s*an+20)*Z),int((ba+16)*Z)
    yy,xx=np.mgrid[0:H,0:W].astype(float);ty=(yy/Z-ap)/s+ta;tx=(xx/Z-li)/(s*an)+tl;co=[ty*Z,tx*Z]
    w=lambda A:nd.map_coordinates(A,co,order=1,mode='constant',cval=0)
    M=np.stack([w(T[...,i]) for i in range(3)],2);a=w(al);g=w(lg)
    O=np.zeros((H,W,3));hh,ww=min(H,I.shape[0]),min(W,I.shape[1]);O[:hh,:ww]=I[:hh,:ww]
    e=int((cx-7)*Z);f=int((cx-(112 if logo else 28))*Z);e=int((cx-(70 if logo else 7))*Z)
    # color de cada fila: lo visible junto al corte, comparado con la plantilla en el mismo sitio
    nl=1-np.clip(g*3,0,1);ok=(nl[:,f:e]>.9)&(a[:,f:e]>.98)
    if logo is None:  # en los Pro el logotipo llega casi al corte: se salta esa zona
        pass
    p0,p1=int((cx-{'iphone-14-128':112,'iphone-15-128':132}.get(k,155))*Z),int((cx-{'iphone-14-128':88,'iphone-15-128':105}.get(k,118))*Z)
    ga=np.ones((H,3));Y=np.arange(H);t=(Y-H/2)/(H/2)
    for i in range(3):
        r=np.median(O[:,p0:p1,i]/np.maximum(M[:,p0:p1,i],1),axis=1);v=(a[:,p0:p1]>.98).all(1);v&=(Y<.95*H);cam={'iphone-14-128':245,'iphone-15-128':290,'iphone-15-pro-256':375,'iphone-16-128':345,'iphone-16-pro-256':365}[k];v&=Y>cam*Z
        if i==0:sel=v.copy()
        vv=sel.copy()
        for _ in range(8):
            c5=np.polyfit(t[vv],r[vv],4);e5=r-np.polyval(c5,t);sd=np.median(np.abs(e5[vv]))*1.48+.004;vv=sel&(e5>-1.8*sd)&(e5<3*sd)
        ga[:,i]=np.polyval(c5,np.clip(t,t[sel].min(),t[sel].max()))
        if i==0:print(k,ga[::400,0].round(2))
    lim=M.copy();md=np.stack([nd.median_filter(M[...,i],size=(1,int(230))) for i in range(3)],2);lim=lim*(1-np.clip(g*2.2,0,1))[...,None]+md*np.clip(g*2.2,0,1)[...,None]   # plantilla sin logotipo
    Q=np.clip(lim*ga[:,None],0,255);c0,c1=int((cam+5)*Z),int((cam+32)*Z)
    pr=np.median(Q[c0:c1]/np.maximum(O[c0:c1],1),0);pr=nd.gaussian_filter1d(nd.median_filter(pr,(15,1)),5,axis=0);j0=int((cx-95)*Z);pr=np.clip(pr,.6,1.7);xr=np.arange(W);en=np.clip((xr-j0)/(25*Z),0,1)[:,None];pr=1+(pr-1)*en;pr[int((cx-10)*Z):]=pr[int((cx-11)*Z)]
    O=O*(1+(pr[None]-1)*np.clip((cam+8-yy/Z)/8,0,1)[...,None])
    cc=cam;ff=np.where(yy<cc*Z,(cx-14)*Z,f);ee=np.where(yy<cc*Z,(cx-6)*Z,e);ff=nd.gaussian_filter1d(ff.astype(float),5,axis=0);ee=nd.gaussian_filter1d(ee.astype(float),5,axis=0);b=np.clip((xx-ff)/(ee-ff),0,1)[...,None];F=O*(1-b)+Q*b
    if logo:
        zo=nd.binary_dilation(g>.05,iterations=int(7*Z));zo=nd.gaussian_filter(zo.astype(float),4)[...,None];F=F*(1-zo)+Q*zo;F=F*(1-g[...,None]*(1-logo))
    r=Image.fromarray(np.dstack([np.clip(F,0,255),a*255]).astype('uint8'),'RGBA');r=r.crop(r.getbbox());u=1000/max(r.size);r=r.resize((round(r.width*u),round(r.height*u)),Image.LANCZOS);o=Image.new('RGBA',(1100,1100));o.paste(r,((1100-r.width)//2,(1100-r.height)//2));o.save(f'rec/{k}.png');R.append(o)
H=Image.new('RGB',(5*480,1020),(90,140,120))
for n,o in enumerate(R):y=o.crop((310,40,790,1060));H.paste(y,(n*480,0),y)
H.save('c5.png')
