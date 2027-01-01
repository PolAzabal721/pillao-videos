# Trasera entera y pantalla de cada iPhone a partir de las fotos oficiales de frente (lo que tapa el otro móvil es liso y se rellena con el mismo color y el borde del otro lado)
import numpy as np
from PIL import Image
from scipy import ndimage as nd
MM={'s17_lav':(149.6,71.5,'iphone-17-256'),'s14_blue':(146.7,71.5,'iphone-14-128'),'s15_pink':(147.6,71.6,'iphone-15-128'),'s15p_nat':(146.6,70.6,'iphone-15-pro-256'),'s16_ult':(147.6,71.6,'iphone-16-128'),'s16p_des':(149.6,71.5,'iphone-16-pro-256'),'s17p_blue':(150,71.9,'iphone-17-pro-256')}
def mas(W,H,r):
    X,Y=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5);qx=np.abs(X-W/2)-W/2+r;qy=np.abs(Y-H/2)-H/2+r;return np.minimum(np.maximum(qx,qy),0)+np.hypot(np.maximum(qx,0),np.maximum(qy,0))-r
def guarda(a,sd,n):
    i=Image.fromarray(np.dstack([a.clip(0,255),255*np.clip(.5-sd,0,1)]).astype('uint8'),'RGBA');z=1040/i.height;i=i.resize((round(i.width*z),1040),Image.LANCZOS);H=Image.new('RGBA',(1100,1100),(0,0,0,0));H.paste(i,((1100-i.width)//2,30));H.save(n)
LG=None;rng9=np.random.default_rng(0)
for n in('s16_ult','s17_lav','s16p_des','s15p_nat','s14_blue','s15_pink','s17p_blue'):
    al,an,k=MM[n];a=np.asarray(Image.open(f'/tmp/c_{n}.png').convert('RGB')).astype(float);bg=np.array([245,245,247.]);m=np.abs(a-bg).max(2)>12;f=m[int(a.shape[0]*.8)];x=np.where(f)[0];xi,xd=x[0],x[-1]+1;c=m[:,(xi+xd)//2];y=np.where(c)[0];y0,y1=y[0],y[-1]+1;H=y1-y0;W=round(H*an/al);r=round(W*.19);sd=mas(W,H,r);print(n,'alto',H,'ancho',W,'total',xd-xi)
    # pantalla (móvil de delante, a la derecha)
    if n!='s17p_blue':
        p=a[y0:y1,xd-W:xd].copy();p[sd>-W*.022]=(4,4,5);Image.fromarray(p.astype('uint8')).resize((round(1200*W/H),1200),Image.LANCZOS).save(f'rec/{k}_pan.png')
    b=a[y0:y1,xi:xi+W].copy()
    if n!='s17p_blue':
        t=xd-W-xi-14;Y=np.arange(H);l0,l1=int(W*.86),int(W*1.36);ok=np.ones(H,bool);ok[l0:l1]=False;ok[:int(W*.68)]=False;ok[-int(W*.05):]=False
        ba=np.median(b[:,t-135:t-112],1);pr=np.stack([np.median(b[ok,x]/ba[ok],0) for x in range(t-112,t+14)]);pr=nd.gaussian_filter1d(pr,3,axis=0);b[:,t-112:t+14]/=pr[None]
        ba=np.stack([nd.gaussian_filter1d(np.interp(Y,Y[ok],ba[ok,q]),25,mode='nearest') for q in range(3)],1);gr=rng9.normal(0,1,(H,W,1))*(b[int(W*1.5):int(W*1.7),t-120:t-60].std(0).mean()*.8)
        es=b[:,::-1].copy();li=ba[:,None]+gr;w=np.clip((sd+W*.055)/(W*.02),0,1)[...,None];li=li*(1-w)+es*w
        X=np.arange(W)[None,:,None];v=np.clip((X-t+10)/10,0,1);b=b*(1-v)+li*v
        g=np.abs(a[y0:y1,xi:xi+W]-ba[:,None]).max(2);zo=np.zeros((H,W),bool);zo[l0:l1,int(W*.3):int(W*.72)]=True
        if n=='s16_ult':
            d=((ba[:,None]-b).max(2)*zo);al9=np.clip(d/np.percentile(d[d>8],60),0,1)*(d>4);yy,xx=np.where(al9>.5);LG=(al9[yy.min()-2:yy.max()+3,xx.min()-2:xx.max()+3],W);print('logo',xx.min()/W,xx.max()/W,yy.min()/W,yy.max()/W)
        if n in('s14_blue','s15_pink'):
            vi=zo&(np.arange(W)[None]<t-4)&(g>6);yy,xx=np.where(nd.binary_opening(vi,iterations=2));L=np.asarray(Image.fromarray((LG[0]*255).astype('uint8')).resize((round(LG[0].shape[1]*W/LG[1]),round(LG[0].shape[0]*W/LG[1])),Image.LANCZOS))/255.;X0=round(W*.3885);Y1=round(W*(1.129 if n=='s14_blue' else 1.1405))+3;Y0=Y1-L.shape[0];print(n,'logo',X0/W,(X0+L.shape[1])/W,Y0/W,Y1/W)
            or9=a[y0:y1,xi:xi+W];cf=np.array([np.median(or9[q][vi[q]],0) if vi[q].sum()>6 else [np.nan]*3 for q in range(H)]);ok=~np.isnan(cf[:,0]);cf=np.stack([nd.gaussian_filter1d(np.interp(Y,Y[ok],cf[ok,q]),6) for q in range(3)],1)
            li2=ba[:,None]+gr;zz=slice(Y0-3,Y1+3),slice(X0-3,X0+L.shape[1]+3);b[zz]=li2[zz];b[Y0:Y1,X0:X0+L.shape[1]]=b[Y0:Y1,X0:X0+L.shape[1]]*(1-L[...,None])+cf[Y0:Y1,None]*L[...,None]
    guarda(b,sd,f'rec/{k}.png')
