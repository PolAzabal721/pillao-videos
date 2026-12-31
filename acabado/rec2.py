import numpy as np
from PIL import Image
from scipy import ndimage as nd
for k,u in [('airpods-4',251),('bose-qc-ultra',243),('watch-se-2-44',243),('watch-10-46',243),('watch-ultra-2',243),('galaxy-watch-7-44',243),('galaxy-watch-ultra',243),('garmin-fenix-7',205),('ps-portal',0),('buds-3-pro',-1)]:
    i=Image.open(f'../w/fotos/consolas/{k}.webp').convert('RGBA')
    if u>0:
        a=np.asarray(i.convert('RGB')).astype(int);B=a.min(2)>u
        if k=='garmin-fenix-7':B&=(a.max(2)-a.min(2))<14
        L,n=nd.label(B);borde=set(np.concatenate([L[0],L[-1],L[:,0],L[:,-1]]))-{0};q=np.isin(L,list(borde))
        if k!='airpods-4' :
            t=nd.sum(B,L,range(1,n+1));cen=nd.center_of_mass(B,L,range(1,n+1))
            for j,(s,c) in enumerate(zip(t,cen),1):
                if s>(900 if k=='watch-se-2-44' else 25) and c[1]>i.width*(.2 if k=='bose-qc-ultra' else .5 if k!='garmin-fenix-7' else 2) and a[L==j].min()>u:q|=L==j
        if k=='garmin-fenix-7':q[int(i.height*.915):]=True
        m=nd.binary_opening(~q,iterations=1);l,n=nd.label(m);m=l==(np.argmax(nd.sum(m,l,range(1,n+1)))+1);al=nd.gaussian_filter(m.astype(float),.7);al=np.clip((al-.45)/.5,0,1);i=Image.fromarray(np.dstack([a,al*255]).astype('uint8'),'RGBA')
    if u==-1:  # sin la sombra de abajo
        a=np.asarray(i).copy();g=np.asarray(Image.alpha_composite(Image.new('RGBA',i.size,(255,255,255,255)),i)).copy();a[...,:3]=g[...,:3];a[...,3]=np.where(a[...,3]>70,255,0);a[int(a.shape[0]*.952):,:,3]=0;i=Image.fromarray(a)
    i=i.crop(i.getbbox());z=1000/max(i.size);c=i.resize((round(i.width*z),round(i.height*z)),Image.LANCZOS);f=Image.new('RGBA',(1100,1100));f.paste(c,((1100-c.width)//2,(1100-c.height)//2));f.save(f'rec/{k}.png')
import glob
F=['airpods-4','bose-qc-ultra','watch-se-2-44','watch-10-46','watch-ultra-2','galaxy-watch-7-44','galaxy-watch-ultra','garmin-fenix-7','ps-portal','buds-3-pro']
H=Image.new('RGB',(5*360,2*360),(230,90,160))
for n,k in enumerate(F):x=Image.open(f'rec/{k}.png').resize((360,360));H.paste(x,(n%5*360,n//5*360),x)
H.save('rec.png')
