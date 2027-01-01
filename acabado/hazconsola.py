# Consolas de forma sencilla construidas con sus medidas reales (en mm): PS4 Slim y New 2DS XL. Deja un GLB para final.py
import sys,json,struct,numpy as np
from skimage.measure import marching_cubes
k=sys.argv[1]
def rejilla(W,H,y0,y1,h):
    m=6*h;X=np.arange(-W/2-m,W/2+m,h);Y=np.arange(y0-m,y1+m,h);Z=np.arange(-m,H+m,h);return X,Y,Z
class M:
    def __init__(s,W,H,y0,y1,h):s.h=h;s.X,s.Y,s.Z=rejilla(W,H,y0,y1,h);s.XX,s.ZZ=np.meshgrid(s.X,s.Z,indexing='ij');s.d=np.full((len(s.X),len(s.Y),len(s.Z)),99,np.float32);s.c=np.zeros(s.d.shape,np.uint8);s.T=[]
    def caja2(s,cx,cz,a,b,r):qx=np.abs(s.XX-cx)-a+r;qz=np.abs(s.ZZ-cz)-b+r;return np.minimum(np.maximum(qx,qz),0)+np.hypot(np.maximum(qx,0),np.maximum(qz,0))-r
    def ext(s,d2,y0,y1,re):q1=d2[:,None,:]+re;q2=(np.abs(s.Y-(y0+y1)/2)-(y1-y0)/2+re)[None,:,None];return np.minimum(np.maximum(q1,q2),0)+np.sqrt(np.maximum(q1,0)**2+np.maximum(q2,0)**2)-re
    def mas(s,e,col):s.T.append(col);i=len(s.T);s.c[e<s.d]=i;s.d=np.minimum(s.d,e)
    def quita(s,e,col):s.T.append(col);i=len(s.T);s.c[-e>s.d]=i;s.d=np.maximum(s.d,-e)
    def lado(s,lx,y,z,ay,az,f):  # hueco en un costado: caja pequeña centrada en x=lx
        q=np.stack([np.broadcast_to((np.abs(s.X-lx)-f)[:,None,None],s.d.shape),np.broadcast_to((np.abs(s.Y-y)-ay)[None,:,None],s.d.shape),np.broadcast_to((np.abs(s.Z-z)-az)[None,None,:],s.d.shape)]);return q.max(0)
if k=='ps4-slim':
    W,H,G=288,265,39;m=M(W,H,-G/2,G/2+1,.8);g=(.045,.046,.05);o=(.012,.012,.013);P=m.caja2(0,H/2,W/2,H/2,13);Q=m.caja2(0,H/2,W/2-3.5,H/2-3.5,11)
    m.mas(m.ext(P,-G/2,-2.5,1.6),g);m.mas(m.ext(P,2.5,G/2,1.6),g);m.mas(m.ext(Q,-6,6,.5),o)
    for x in(-112,112):
        for z in(28,H-28):m.mas(m.ext(np.hypot(m.XX-x,m.ZZ-z)-8,G/2-2,G/2+1,.5),o)
    for z,a in((40,12),(78,8),(104,6),(128,8)):m.quita(m.lado(W/2,11,z,4,a,3),o)   # conexiones de atrás
    for z in np.arange(150,250,6):m.quita(m.lado(W/2,11,z,5,1.6,2),o)            # rejilla
elif k=='new-2ds-xl':
    W=160.2;u=W;H=1.022*u;m=M(W,H,-4,14,.45);g=(.038,.036,.038);o=(.01,.01,.011);t=(0,.33,.5);zz=lambda y:H-y*u;xx=lambda x:(x-.5)*W
    m.mas(m.ext(m.caja2(0,zz(.245),W*.4955,.245*u,11),0,8,2.2),g);m.mas(m.ext(m.caja2(0,zz(.765),W*.4955,.257*u,11),0,12.8,2.4),g)
    cy=np.sqrt((m.Y[None,:,None]-2.2)**2+(m.Z[None,None,:]-zz(.507))**2)-5.1;cy=np.broadcast_to(cy,m.d.shape);m.mas(np.maximum(cy,(np.abs(m.X-xx(.4935))-.367*W)[:,None,None]),g)
    m.quita(m.ext(m.caja2(xx(.495),zz(.7775),.281*W,.2075*u,2),-3,.7,.2),o)
    cir=lambda x,y,r:np.hypot(m.XX-xx(x),m.ZZ-zz(y))-r*W
    m.quita(m.ext(cir(.105,.638,.067),-3,1.3,.2),o);m.mas(m.ext(cir(.105,.638,.046),-2.2,3,.9),(.35,.35,.35))
    cr=np.minimum(m.caja2(xx(.103),zz(.815),.06*W,.0215*W,1),m.caja2(xx(.103),zz(.815),.0215*W,.06*W,1));m.mas(m.ext(cr,-1.7,2,.5),t)
    for x,y in((.886,.675),(.833,.727),(.942,.727),(.886,.779)):m.mas(m.ext(cir(x,y,.026),-1.7,2,.6),t)
    m.mas(m.ext(cir(.838,.613,.021),-1.8,2,.7),(.35,.35,.35))
    for x,y,r in((.832,.889,.016),(.832,.952,.016),(.145,.952,.022)):m.mas(m.ext(cir(x,y,r),-.7,2,.3),g)
    # por detrás: surcos de la tapa y tornillos
    for y in np.arange(.11,.45,.022):m.quita(m.ext(m.caja2(0,zz(y),W*.44,.9,.8),7.5,10,.2),g)
    for x in(-.36,.36):m.quita(m.ext(cir(.5+x,.7,.012),12.2,16,.1),o);m.quita(m.ext(cir(.5+x,.93,.012),12.2,16,.1),o)
h=m.h;v,f,n,_=marching_cubes(m.d.astype(np.float32),0,spacing=(h,)*3);ij=np.clip((v/h).round().astype(int),0,np.array(m.d.shape)-1);q=m.c[ij[:,0],ij[:,1],ij[:,2]];col=np.array([(.04,.04,.04)]+[tuple(c) for c in m.T])[q]
v+=[m.X[0],m.Y[0],m.Z[0]];v/=max(W,H)/2
P=np.stack([v[:,0],v[:,2],-v[:,1]],1).astype('<f4');co=col.astype('<f4');f=f.astype('<u4').ravel();B=P.tobytes()+co.tobytes()+f.tobytes();o1=P.nbytes
J=json.dumps(dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0)],meshes=[dict(primitives=[dict(attributes=dict(POSITION=0,COLOR_0=1),indices=2)])],buffers=[dict(byteLength=len(B))],bufferViews=[dict(buffer=0,byteOffset=0,byteLength=o1),dict(buffer=0,byteOffset=o1,byteLength=co.nbytes),dict(buffer=0,byteOffset=2*o1,byteLength=f.nbytes)],accessors=[dict(bufferView=0,componentType=5126,count=len(P),type='VEC3',min=P.min(0).tolist(),max=P.max(0).tolist()),dict(bufferView=1,componentType=5126,count=len(P),type='VEC3'),dict(bufferView=2,componentType=5125,count=len(f),type='SCALAR')])).encode();J+=b' '*(-len(J)%4)
open(f'{k}-medidas.glb','wb').write(struct.pack('<III',0x46546C67,2,12+8+len(J)+8+len(B))+struct.pack('<II',len(J),0x4E4F534A)+J+struct.pack('<II',len(B),0x004E4942)+B);print(k,len(P))
