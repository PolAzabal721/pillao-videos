# Encuentra desde dónde se hizo la foto: gira el modelo hasta que su silueta y sus bordes coinciden con los de la foto
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.optimize import minimize
def proy(P,p):
    g,e,r,f=p[:4];cg,sg,ce,se,cr,sr=np.cos(g),np.sin(g),np.cos(e),np.sin(e),np.cos(r),np.sin(r)
    x=P[:,0]*cg-P[:,1]*sg;y=P[:,0]*sg+P[:,1]*cg;z=P[:,2]                # giro del modelo
    y2=y*ce-z*se;z2=y*se+z*ce                                            # cámara más alta o más baja
    k=1/(1+f*y2)                                                         # perspectiva (f = 1/distancia)
    u=x*k;v=-z2*k;return u*cr-v*sr,u*sr+v*cr,y2
def caja(u,v,S,m=.04):
    a,b,c,d=u.min(),u.max(),v.min(),v.max();z=(1-2*m)*S/max(b-a,d-c);return z,S/2-(a+b)/2*z,S/2-(c+d)/2*z
def silueta(P,p,S):
    u,v,_=proy(P,p);z,ox,oy=caja(u,v,S);M=np.zeros((S,S),bool);M[np.clip((v*z+oy).astype(int),0,S-1),np.clip((u*z+ox).astype(int),0,S-1)]=True
    return nd.binary_fill_holes(nd.binary_closing(M,iterations=2)) if False else nd.binary_closing(np.pad(M,3),iterations=2)[3:-3,3:-3]
def foto(f,S,m=.04):
    i=Image.open(f).convert('RGBA');A=np.asarray(i)[...,3]>128;y,x=np.where(A);i=i.crop((x.min(),y.min(),x.max()+1,y.max()+1));z=(1-2*m)*S/max(i.size);i=i.resize((max(1,round(i.width*z)),max(1,round(i.height*z))),Image.LANCZOS);o=Image.new('RGBA',(S,S));o.paste(i,((S-i.width)//2,(S-i.height)//2));return o
def ajusta(P,f,S=150,n=60000,rng=np.random.default_rng(0),giros=(-75,76,7.5),alt=(-20,46,8),pen=0):
    c=(P.max(0)+P.min(0))/2;P=(P-c)/((P.max(0)-P.min(0)).max()/2);Q=P[rng.choice(len(P),min(n,len(P)),replace=False)]
    T=np.asarray(foto(f,S))[...,3]>128;D=nd.distance_transform_edt(~T)+nd.distance_transform_edt(T)
    def malo(p,Q=Q):
        M=silueta(Q,p,S);x=M^T;return x.sum()/T.sum()+.02*(D[x].sum()/T.sum())+.3*max(0,abs(p[2])-.35)+pen*abs(np.degrees(p[1]))+pen*abs(np.degrees(p[0]))+.0004*abs(np.degrees(p[1]))+.0002*abs(np.degrees(p[0]))+(1 if p[3]<0 or p[3]>.42 else 0)
    q=Q[:14000];C=[]
    for g in np.radians(np.arange(*giros)):
        for e in np.radians(np.arange(*alt)):
            for r in (0,) :
                C.append((malo((g,e,r,.12),q),g,e,r,.12))
    C.sort();B=[]
    for c0 in C[:6]:
        s=minimize(malo,c0[1:],method='Nelder-Mead',options=dict(initial_simplex=[c0[1:]]+[tuple(np.add(c0[1:],d)) for d in((.09,0,0,0),(0,.09,0,0),(0,0,.06,0),(0,0,0,.08))],maxiter=160,xatol=1e-3,fatol=1e-4));B.append((s.fun,tuple(s.x)))
    B.sort(key=lambda t:t[0]);return B
if __name__=='__main__':
    import sys,struct,json
    b=open(sys.argv[1],'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);V=j['bufferViews'][j['accessors'][0]['bufferView']];v=np.frombuffer(b,np.float32,j['accessors'][0]['count']*3,28+n+V.get('byteOffset',0)).reshape(-1,3)
    P=np.stack([v[:,0],-v[:,2],v[:,1]],1);R=ajusta(P,sys.argv[2])
    for e,p in R[:4]:print(round(e,4),[round(float(np.degrees(x)),1) for x in p[:3]],round(p[3],3))
    S=500;c=(P.max(0)+P.min(0))/2;N=(P-c)/((P.max(0)-P.min(0)).max()/2);M=silueta(N,R[0][1],S);F=foto(sys.argv[2],S);o=np.zeros((S,S,3),'uint8');o[...,0]=M*200;o[...,1]=np.asarray(F)[...,3]*.8;Image.fromarray(np.hstack([o,np.asarray(F.convert('RGB'))])).save(sys.argv[3])
