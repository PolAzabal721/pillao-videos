# Trasera y pantalla de los Galaxy Ultra a partir de la foto oficial con los dos juntos: sfotos.py <foto> <id> <x0,y0,x1,y1> <alto> <ancho> <rc> [solo_pantalla]
import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
f,n,bx,al,an,rc=sys.argv[1:7];al,an,rc=float(al),float(an),float(rc);bx=[int(t) for t in bx.split(',')];solo=len(sys.argv)>7
i=Image.open(f).convert('RGBA');b0=Image.new('RGBA',i.size,(255,255,255,255));b0.alpha_composite(i);a=b0.convert('RGB').crop(bx);k=1580/a.height;a=a.resize((round(a.width*k),1580),Image.LANCZOS);x=np.asarray(a).astype(float);U=int(__import__("os").environ.get("U","240"));Q=float(__import__("os").environ.get("Q",".02"));d=x.min(2)<U
fr=np.where(d[int(x.shape[0]*.7)])[0];xi=fr[0];xd=fr[-1]+1;cy=np.where(d[:,int(xd-60*k)])[0];y0,y1=cy[0],cy[-1]+1;H0=y1-y0;W=round(H0*an/al);print(n,H0,W,xi,xd,'visible',round((xd-W-xi)/W,3))
def mas(W,H,r):
    X,Y=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5);qx=np.abs(X-W/2)-W/2+r;qy=np.abs(Y-H/2)-H/2+r;return np.minimum(np.maximum(qx,qy),0)+np.hypot(np.maximum(qx,0),np.maximum(qy,0))-r
sd=mas(W,H0,W*rc);p=x[y0:y1,xd-W:xd].copy();p[sd>-W*Q]=(4,4,5);Image.fromarray(p.astype('uint8')).resize((round(1200*W/H0),1200),Image.LANCZOS).save(f'rec/{n}_pan.png')
if solo:sys.exit()
b=x[y0:y1,xi:xi+W].copy();t=xd-W-xi-8;ba=np.median(b[:,t-26:t-10],1);Y=np.arange(H0);ok=np.ones(H0,bool);ok[:int(W*.05)]=False;ok[-int(W*.05):]=False;ok[int(W*1.55):int(W*1.8)]=False;ba=np.stack([nd.gaussian_filter1d(np.interp(Y,Y[ok],ba[ok,q]),15,mode='nearest') for q in range(3)],1)
X=np.arange(W)[None,:,None];pe=np.median((b[ok,t-20]-b[ok,t-90])/70,0);li=ba[:,None]+pe[None,None]*(X-(t-18));es=b[:,::-1];w=np.clip((sd+W*.03)/(W*.012),0,1)[...,None];li=li*(1-w)+es*w;v=np.clip((X-t+16)/14,0,1);b=b*(1-v)+li*v
i=Image.fromarray(np.dstack([b.clip(0,255),255*np.clip(.5-sd,0,1)]).astype('uint8'),'RGBA');i=i.resize((round(W*1040/H0),1040),Image.LANCZOS);H=Image.new('RGBA',(1100,1100),(0,0,0,0));H.paste(i,((1100-i.width)//2,30));H.save(f'rec/{n}.png')
