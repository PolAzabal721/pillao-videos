# Endereza la pantalla real de cada móvil a partir de su foto oficial
import numpy as np
from PIL import Image
e=1.0248
D={'iphone-14-128':('ori/iphone-14-128',(630,150),1.204,0,[(41,35),(238,93),(238,667),(41,664)],70.5,145.7),
'iphone-15-128':('ori/iphone-15-128',(620,190),1.161,1,[(356,49),(525,97),(525,592),(356,589)],70.6,146.6),
'iphone-15-pro-256':('ori/iphone-15-pro-256',(630,150),1.204,2,[(679,48),(869,104),(869,660),(679,659)],70.0,146),
'iphone-16-128':('ori/iphone-16-128',(660,0),1.354,3,[(1012,33),(1249,105),(1249,800),(1012,798)],70.6,146.6),
'iphone-16-pro-256':('ori/iphone-16-pro-256',(850,0),1.300,4,[(1338,12),(1650,106),(1650,1018),(1338,1012)],70.8,149),
'pixel-9-128':('../w/fotos/consolas/pixel-9-128.webp',(440,0),1.625,6,[(1987,40),(2241,40),(2241,588),(1987,588)],71.5,152.3),
'galaxy-s23-128':('../w/fotos/consolas/galaxy-s23-128.webp',(410,0),1.413,7,[(2316,24),(2563,27),(2563,550),(2316,549)],70.5,146),
'galaxy-s24-256':('../w/fotos/consolas/galaxy-s24-256.webp',None,0,0,[(179.5,0),(442,0),(442,556),(179.5,556)],70.6,147),
'galaxy-s25-256':('../w/fotos/consolas/galaxy-s25-256.webp',None,0,0,[(195,2),(461,2),(461,558),(195,558)],70.5,147)}
R=[]
for k,(f,o,z,n,Q,w,h) in D.items():
    if o:Q=[((x*e-n*330)/z+o[0],(y*e-25)/z+o[1]) for x,y in Q]
    i=Image.open(f).convert('RGBA');b=Image.new('RGBA',i.size,(255,255,255,255));b.alpha_composite(i);i=b.convert('RGB');m=4;i=i.resize((i.width*m,i.height*m),Image.LANCZOS);H=1200;W=round(H*w/h)
    d=[(0,0),(W,0),(W,H),(0,H)];A=[];B=[]
    for (u,v),(x,y) in zip(d,Q):x*=m;y*=m;A+=[[u,v,1,0,0,0,-x*u,-x*v],[0,0,0,u,v,1,-y*u,-y*v]];B+=[x,y]
    c=np.linalg.solve(np.array(A,float),np.array(B,float));t=i.transform((W,H),Image.PERSPECTIVE,c,Image.BICUBIC);t.save(f'rec/{k}_pan.png');R.append(t)
S=Image.new('RGB',(len(R)*300,620),(90,140,120))
for n,t in enumerate(R):S.paste(t.resize((290,600)),(n*300+5,10))
S.save('c11.png')
