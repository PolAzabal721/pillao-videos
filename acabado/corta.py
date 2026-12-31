import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
G=9999
def haz(k,f,c,z,pol,u=246,ext=4,solo=False):
    x=Image.open(f).convert('RGB').crop(c);E=max(1,round(1400/max(x.size)));E=1400/max(x.size);x=x.resize((round(x.width*E),round(x.height*E)),Image.LANCZOS)
    m=Image.new('L',x.size,0);ImageDraw.Draw(m).polygon([(a/z*E,b/z*E) for a,b in pol],fill=255);m=np.asarray(m)>0
    if not solo:
        a=np.asarray(x).astype(int);B=a.min(2)>u;L,n=nd.label(B|~m);bo=set(np.concatenate([L[0],L[-1],L[:,0],L[:,-1]]))-{0};m&=~np.isin(L,list(bo))
    m=nd.binary_opening(m,iterations=2);l,n=nd.label(m);m=l==np.argmax(nd.sum(m,l,range(1,n+1)))+1;m=nd.binary_fill_holes(m);al=np.clip((nd.gaussian_filter(m.astype(float),1.6)-.5)*2.6+.35,0,1)
    r=Image.fromarray(np.dstack([np.asarray(x),al*255]).astype('uint8'),'RGBA');r=r.crop(r.getbbox());q=1000/max(r.size);r=r.resize((round(r.width*q),round(r.height*q)),Image.LANCZOS);o=Image.new('RGBA',(1100,1100));o.paste(r,((1100-r.width)//2,(1100-r.height)//2));o.save(f'rec/{k}.png');return o
R=[haz('iphone-17-256','ori/iphone-17-256',(1420,240,1890,1540),.669,[(75,28),(52,34),(34,48),(22,70),(15,100),(13,140),(13,790),(16,815),(24,838),(38,852),(58,862),(400,900),(400,0),(90,0)]),
haz('iphone-17-pro-256','ori/iphone-17-pro-256',(610,0,900,766),1.136,[(83,14),(60,19),(42,31),(28,51),(20,80),(17,115),(17,780),(22,805),(33,826),(50,838),(75,850),(400,900),(400,0),(100,0)]),
haz('galaxy-s26-ultra-256','ori/galaxy-s26-ultra-256',(470,210,680,660),1.571,[(48,45),(268,22),(290,22),(302,28),(306,45),(306,655),(299,676),(285,686),(270,686),(50,662),(36,653),(30,636),(30,75),(36,55)],solo=True),
haz('pixel-8-128','../w/fotos/consolas/pixel-8-128.webp',(480,40,640,505),1.871,[(38,36),(22,42),(10,58),(5,85),(4,110),(4,835),(8,850),(18,860),(35,870),(400,900),(400,0),(60,0)])]
H=Image.new('RGB',(5*500,1000),(230,90,160))
for n,o in enumerate(R):y=o.crop((300,40,800,1060)).resize((490,1000));H.paste(y,(n*500,0),y)
x=Image.open('ori/pixel-9-pro-256').convert('RGB').crop((640,150,880,740));x=x.resize((400,983));H.paste(x,(2000,0));H.save('c3.png')
