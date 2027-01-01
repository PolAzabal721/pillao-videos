# Añade a la web los modelos 3D nuevos (m3g_sal/vt): _e, _g, _3 y, en los de la lista F, también la foto suelta
import json,glob,sys,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
W='/home/claude/pv/w/';O=W+'fotos/consolas/';V='/home/claude/pv/m3g_sal/vt/'
K=sys.argv[1].split(',');F=sys.argv[2].split(',') if len(sys.argv)>2 else []
def g(i,f,q): i.save(O+f,'WEBP',quality=q,alpha_quality=88,method=6)
def caja(a): y=np.where(a.any(1))[0];x=np.where(a.any(0))[0];return int(x[0]),int(y[0]),int(x[-1]+1),int(y[-1]+1)
def uno(k):
    P=[Image.open(f).convert('RGBA') for f in sorted(glob.glob(V+k+'/??.png'))];assert len(P)==36,k
    A=[np.asarray(p.getchannel('A'))>24 for p in P];x0,y0,x1,y1=caja(np.any(A,0));w=P[0].width;x0,x1=min(x0,w-x1),max(x1,w-x0);P=[p.crop((x0,y0,x1,y1)) for p in P]
    b=P[0].crop(caja(np.asarray(P[0].getchannel('A'))>24));e=b.copy();e.thumbnail((300,300),Image.LANCZOS);g(e,k+'_e.webp',84);r={'e':list(e.size),'g':list(P[0].size),'s':k};g(P[0],k+'_g.webp',86)
    a=min(1,(200000/(P[0].width*P[0].height))**.5);c=(round(P[0].width*a),round(P[0].height*a));S=Image.new('RGBA',(c[0]*6,c[1]*6))
    for i,p in enumerate(P):S.paste(p.resize(c,Image.LANCZOS),(i%6*c[0],i//6*c[1]))
    g(S,k+'_3.webp',76)
    if k in F:
        f=b.copy();f.thumbnail((640,560),Image.LANCZOS);g(f,k+'.webp',86);f=b.copy();f.thumbnail((300,300),Image.LANCZOS);g(f,k+'_p.webp',82)
    return k,r
with ProcessPoolExecutor(2) as X:R=dict(X.map(uno,K))
D=json.load(open(W+'config/consolas_3d.json'))
for k,r in R.items():D[k].update(r)
open(W+'config/consolas_3d.json','w').write('{\n'+',\n'.join(json.dumps(k)+': '+json.dumps(v,ensure_ascii=False) for k,v in D.items())+'\n}\n');print(len(R))
