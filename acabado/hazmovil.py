# Móvil exacto a partir de sus medidas reales y de una foto de frente de la trasera (sin inventar nada): cuerpo redondeado, cámaras y botones. Deja un GLB como los de TRELLIS para final.py
import sys,json,struct,numpy as np
from PIL import Image
from skimage.measure import marching_cubes
# mm: alto, ancho, grosor; rc radio de esquina y re redondeo del canto (en anchos); bultos: (forma, x0,x1,y,radio, lo que sobresale en mm, color); todo en anchos desde arriba a la izquierda
T=(.035,.035,.037)
D={'galaxy-s25-ultra-256':dict(mm=(162.8,77.6,8.2),rc=.085,re=.016,can=(.10,.10,.11),b=[('c',.17,.17,.17,.112,2.4,T),('c',.17,.17,.41,.112,2.4,T),('c',.17,.17,.648,.112,2.4,T),('c',.39,.39,.17,.07,1.3,T),('c',.39,.39,.41,.07,1.3,T)],bot=[(-1,.42,.62),(-1,.70,.80)]),
'galaxy-s24-ultra-256':dict(mm=(162.3,79,8.6),rc=.03,re=.03,can=(.42,.40,.37),b=[('c',.178,.178,.17,.1,2.4,T),('c',.178,.178,.404,.1,2.4,T),('c',.178,.178,.638,.1,2.4,T),('c',.394,.394,.17,.06,1.3,T),('c',.394,.394,.404,.06,1.3,T)],bot=[(-1,.42,.62),(-1,.70,.80)]),
'pixel-9-128':dict(mm=(152.8,72,8.5),rc=.2,re=.02,can=(.62,.25,.30),b=[('p',.195,.805,.338,.148,3.3,(.55,.25,.29))],bot=[]),
'pixel-9-pro-256':dict(mm=(152.8,72,8.5),rc=.2,re=.02,can=(.40,.42,.41),b=[('p',.195,.805,.338,.147,3.3,(.36,.38,.37))],bot=[])}
k=sys.argv[1];c=D[k];al,an,gr=c['mm'];im=Image.open(f'rec/{k}.png');A=np.asarray(im.getchannel('A'))>128;y,x=np.where(A);H0,W0=y.max()-y.min()+1,x.max()-x.min()+1
fo=np.asarray(im)[...,:3][A];base=(np.median(fo,0)/255)**2.2
S=2/al;W=an*S;G=gr*S;h=.0052;mar=.03;sal=max(b[5] for b in c['b'])*S
X=np.arange(-W/2-mar,W/2+mar,h);Y=np.arange(-G/2-sal-mar,G/2+mar,h);Z=np.arange(-mar,2+mar,h);XX,ZZ=np.meshgrid(X,Z,indexing='ij')
def extr(d2,y0,y1,re):  # de y0 a y1, con canto redondeado
    q1=d2[:,None,:]+re;q2=(np.abs(Y-(y0+y1)/2)-(y1-y0)/2+re)[None,:,None];return np.minimum(np.maximum(q1,q2),0)+np.sqrt(np.maximum(q1,0)**2+np.maximum(q2,0)**2)-re
def caja(cx,cz,a,b,r):qx=np.abs(XX-cx)-a+r;qz=np.abs(ZZ-cz)-b+r;return np.minimum(np.maximum(qx,qz),0)+np.hypot(np.maximum(qx,0),np.maximum(qz,0))-r
d=extr(caja(0,1,W/2,1,c['rc']*W),-G/2,G/2,c['re']*W);cu=np.zeros(d.shape,np.uint8)
for i,(t,x0,x1,yy,r,s,_) in enumerate(c['b']):
    a,b=(x0-.5)*W,(x1-.5)*W;cz=2-yy*W;px=np.clip(XX,a,b);e=extr(np.hypot(XX-px,ZZ-cz)-r*W,-G/2-s*S,0,.007);cu[e<d]=i+1;d=np.minimum(d,e)
# botones: donde la silueta de la foto sobresale por el lado, o los de la lista
bo=list(c['bot'])
if not bo:
    for la in(-1,1):
        e=np.array([(np.where(f)[0][0 if la<0 else -1] if f.any() else 0) for f in A[y.min():y.max()+1]]);m=np.median(e[H0//5:-H0//5]);o=np.where((e-m)*la>=1.5)[0];o=o[(o>H0*.12)&(o<H0*.85)]
        if len(o):
            for g in np.split(o,np.where(np.diff(o)>4)[0]+1):
                if len(g)>H0*.03:bo.append((la,g[0]/W0,g[-1]/W0))
print(k,'botones',[(a,round(b,2),round(e,2)) for a,b,e in bo])
for la,a,b in bo:
    q=np.maximum(np.abs(XX-la*W/2)-.008,np.abs(ZZ-(2-(a+b)/2*W))-(b-a)/2*W);e=extr(q,-.018,.018,.004);cu[e<d]=99;d=np.minimum(d,e)
v,f,n,_=marching_cubes(d.astype(np.float32),0,spacing=(h,h,h));ij=np.clip((v/h).round().astype(int),0,np.array(d.shape)-1);q=cu[ij[:,0],ij[:,1],ij[:,2]];v+=[X[0],Y[0],Z[0]]
can=np.array(c['can']);col=np.where((np.abs(n[:,1])>.7)[:,None],base,can)
for i,b in enumerate(c['b']):col[q==i+1]=b[6]
col[q==99]=can
P=np.stack([v[:,0],v[:,2],-v[:,1]],1).astype('<f4');co=col.astype('<f4');f=f.astype('<u4').ravel();B=P.tobytes()+co.tobytes()+f.tobytes();o1,o2=P.nbytes,P.nbytes+co.nbytes
J=json.dumps(dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0)],meshes=[dict(primitives=[dict(attributes=dict(POSITION=0,COLOR_0=1),indices=2)])],buffers=[dict(byteLength=len(B))],bufferViews=[dict(buffer=0,byteOffset=0,byteLength=o1),dict(buffer=0,byteOffset=o1,byteLength=co.nbytes),dict(buffer=0,byteOffset=o2,byteLength=f.nbytes)],accessors=[dict(bufferView=0,componentType=5126,count=len(P),type='VEC3',min=P.min(0).tolist(),max=P.max(0).tolist()),dict(bufferView=1,componentType=5126,count=len(P),type='VEC3'),dict(bufferView=2,componentType=5125,count=len(f),type='SCALAR')])).encode();J+=b' '*(-len(J)%4)
open(f'{k}-medidas.glb','wb').write(struct.pack('<III',0x46546C67,2,12+8+len(J)+8+len(B))+struct.pack('<II',len(J),0x4E4F534A)+J+struct.pack('<II',len(B),0x004E4942)+B);print(len(P),len(f)//3)
