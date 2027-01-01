# Cierra las grietas de un modelo: superficie exterior a una distancia mínima de la original, sin huecos ni piezas sueltas por dentro
import numpy as np
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
def cierra(V,F,N=460,g=1.15,hincha=0,migas=True):  # hincha: rellena surcos de hasta el doble de ese grosor (en cuadritos) hinchando y deshinchando
    g0=g;g=g+hincha
    to=max(5.,g+3.5);h=(V.max(0)-V.min(0)).max()/N;A,B,C=V[F[:,0]],V[F[:,1]],V[F[:,2]];ar=np.linalg.norm(np.cross(B-A,C-A),axis=1)/2
    rng=np.random.default_rng(1);k=np.maximum(1,np.ceil(ar/(h*h)*5)).astype(int);t=np.repeat(np.arange(len(F)),k);r=rng.random((len(t),2));s=np.sqrt(r[:,:1]);r=r[:,1:]
    P=np.concatenate([V,A[t]*(1-s)+B[t]*s*(1-r)+C[t]*s*r]);m0=max(6,int(g)+6);o=V.min(0)-m0*h;D=np.ceil((V.max(0)-V.min(0))/h).astype(int)+2*m0+1
    O=np.zeros(D,bool);O[tuple(np.floor((P-o)/h).astype(int).T)]=True;c=nd.binary_dilation(O,np.ones((3,3,3)),iterations=max(3,int(np.ceil(g))+2))
    I=np.argwhere(c);d,_=cKDTree(P,balanced_tree=False,compact_nodes=False).query(o+(I+.5)*h,distance_upper_bound=to*h,workers=-1);G=np.full(D,to,np.float32);G[tuple(I.T)]=np.minimum(d/h,to)
    L,_=nd.label(G>g);G[(L!=L[0,0,0])&(L>0)]=0
    if migas:  # trocitos sueltos, fuera
        S=G<=g;Lm,nm=nd.label(S)
        if nm>1:
            ta=np.bincount(Lm.ravel());ta[0]=0;G[S&(ta[Lm]<ta.max()*.002)]=to
    if hincha:
        S=G<=g;E9=nd.distance_transform_edt(S);G=np.where(S,g0+hincha-E9+.5,g0+.5).astype(np.float32);G=nd.gaussian_filter(G,2.4);g=g0
    G=nd.gaussian_filter(G,.6);v,f,_,_=marching_cubes(G,g);v=o+(v+.5)*h
    L2=None;print('cerrado',len(v),'puntos');return v,f[:,::-1]
