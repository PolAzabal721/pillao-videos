# Completa los móviles fotografiados de frente que salen tapados por la derecha: el color sigue igual y el borde es el izquierdo reflejado
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
D={ # archivo, recorte, z, izq, corte, arriba, abajo, ancho, radio, caída arriba, caída abajo, filas de texto
'galaxy-s24-ultra-256':('ori/galaxy-s24-ultra-256',(430,220,810,820),1.026,179,357,16,554,262,5,0,0,(425,462)),
'galaxy-s25-ultra-256':('ori/galaxy-s25-ultra-256',(280,20,420,365),2.786,46,290,29,883,407,26,0,0,(705,765)),
'galaxy-s23-128':('../w/fotos/consolas/galaxy-s23-128.webp',(330,0,460,400),2.5,28,309,2,958,455,62,.075,.075,(735,800)),
'galaxy-s24-256':('../w/fotos/consolas/galaxy-s24-256.webp',None,.878,2,157,1,489,235,31,0,0,(376,400)),
'galaxy-s25-256':('../w/fotos/consolas/galaxy-s25-256.webp',None,.842,1,163,1,470,226,31,0,0,(360,385)),
'pixel-9-128':('../w/fotos/consolas/pixel-9-128.webp',(330,0,500,361),2.294,40,326,10,814,379,56,0,0,None)}
R=[]
for k,(f,c,z,iz,co,ar,ab,an,ra,ca,cb,tx) in D.items():
    x=Image.open(f).convert('RGBA');b=Image.new('RGBA',x.size,(255,255,255,255));b.alpha_composite(x);x=b.convert('RGB');x=x.crop(c) if c else x
    q=1500/(ab-ar);I=np.asarray(x.resize((round(x.width*z*q),round(x.height*z*q)),Image.LANCZOS)).astype(float)
    W,H=int((an+8)*q),int((ab-ar+8)*q);O=np.zeros((H,W,3));oy,ox=int((ar-4)*q),int((iz-4)*q)
    yy,xx=np.mgrid[0:H,0:W];sy,sx=yy+oy,xx+ox;O=np.stack([nd.map_coordinates(I[...,i],[sy,sx],order=1,mode='nearest') for i in range(3)],2)
    C=int((co-iz+4)*q);m4=int(4*q);e=int(9*q)
    d=dict({'galaxy-s24-ultra-256':52,'galaxy-s23-128':95,'galaxy-s25-ultra-256':16,'pixel-9-128':22}).get(k,12)*q;p1=C-int(d);p0=p1-int(10*q)
    fila=np.median(O[:,p0:p1],1)
    if tx:
        a0,a1=[int((t-ar+4)*q) for t in tx];r=np.linspace(0,1,a1-a0)[:,None];fila[a0:a1]=fila[a0-8:a0].mean(0)*(1-r)+fila[a1:a1+8].mean(0)*r
    if 'ultra' in k and tx or 's23' in k:  # filas con flash o lente cerca del corte: se saltan
        t9=np.arange(H)/H;ok=np.ones(H,bool);ok[:int(.42*H)]=False;L0=np.median(O[int(.42*H):,p0:p1],1).mean(1);z0=np.median(O[:,p0-int(4*q):p1],1)
        for i in range(3):
            vv=(t9>.03)&(t9<.97)
            for _ in range(8):cc=np.polyfit(t9[vv],fila[vv,i],3);e9=fila[:,i]-np.polyval(cc,t9);s9=np.median(abs(e9[vv]))*1.5+.8;vv=(t9>.03)&(t9<.97)&(abs(e9)<2.5*s9)
            fila[:,i]=np.polyval(cc,t9)
    fila=nd.gaussian_filter1d(fila,1.5 if 'pixel' in k else 7,axis=0);fin=int((an+4)*q)
    b1=np.clip((xx-p0)/(p1-p0),0,1);base=np.repeat(fila[:,None],W,1);F=O*(1-b1[...,None])+base*b1[...,None]
    if tx:  # la palabra SAMSUNG se conserva encima
        lu=O[a0:a1].mean(2);h=a1-a0;j=max(3,h//9);r=np.linspace(0,1,h)[:,None];bg=lu[:j].mean(0)*(1-r)+lu[-j:].mean(0)*r;de=np.clip(lu/np.maximum(bg,1),.5,1.06);de=np.where(xx[a0:a1]<C-int(1.2*q),de,1);bo=np.clip(np.minimum(r,1-r)*8,0,1);de=1+(de-1)*bo;F[a0:a1]*=(1-b1[a0:a1,:,None])+b1[a0:a1,:,None]*de[...,None]
    esp=O[yy,np.clip(fin+m4-xx,0,W-1)];b2=np.clip((xx-(fin-int(6*q)))/(3*q),0,1)[...,None];F=F*(1-b2)+esp*b2
    # contorno: rectángulo redondeado, con la caída de la perspectiva
    G=Image.new('L',(W,H*2),0);ImageDraw.Draw(G).rounded_rectangle((m4+1,m4+1,fin-1,m4+(ab-ar)*q-1),ra*q,fill=255);G=np.asarray(G).astype(float)/255;al0=(ab-ar)*q;u=(xx-m4)/1.0;t=ca*u;bb=al0-cb*u;yn=(yy-m4-t)/np.maximum(bb-t,1)*al0+m4
    A=nd.map_coordinates(G,[yn,xx],order=1);A=np.clip((nd.gaussian_filter(A,2)-.5)*1.6+.4,0,1)
    r=Image.fromarray(np.dstack([np.clip(F,0,255),A*255]).astype('uint8'),'RGBA');r=r.crop(r.getbbox());u=1000/max(r.size);r=r.resize((round(r.width*u),round(r.height*u)),Image.LANCZOS);o=Image.new('RGBA',(1100,1100));o.paste(r,((1100-r.width)//2,(1100-r.height)//2));o.save(f'rec/{k}.png');R.append(o)
S=Image.new('RGB',(len(R)*430,1020),(90,140,120))
for n,o in enumerate(R):y=o.crop((290,40,810,1060)).resize((430,843));S.paste(y,(n*430,0),y)
S.save('c7.png')
