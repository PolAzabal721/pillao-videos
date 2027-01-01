import sys
from PIL import Image
from rembg import remove,new_session
s=new_session('isnet-general-use')
for k,caja in [('ps5-pro',None),('ps4-slim',None),('rog-ally',None),('airpods-4',None),('sony-xm5',None),('bose-qc-ultra',None),('buds-3-pro',None),('watch-se-2-44',None),('watch-10-46',None),('watch-ultra-2',None),('galaxy-watch-7-44',None),('galaxy-watch-ultra',None),('garmin-fenix-7',None),('ps-portal',None),('new-2ds-xl',(0,0,.645,1)),('wii-u',None)]:
    i=Image.open(f'../w/fotos/consolas/{k}.webp').convert('RGBA');b=Image.new('RGBA',i.size,(255,255,255,255));b.alpha_composite(i);i2=b.convert('RGB')
    if caja:i=i.crop((0,0,int(i.width*caja[2]),i.height));i2=i2.crop((0,0,int(i2.width*caja[2]),i2.height))
    z=1000/max(i2.size);i2=i2.resize((round(i2.width*z),round(i2.height*z)),Image.LANCZOS)
    lib=i.getchannel('A').getextrema()[0]<10 and k not in('ps-portal',)
    c=remove(i2,session=s) if not lib else i.resize(i2.size,Image.LANCZOS)
    f=Image.new('RGBA',(1100,1100));f.paste(c,((1100-c.width)//2,(1100-c.height)//2));f.save(f'rec/{k}.png');print(k,'tenia fondo quitado' if lib else 'recortado',flush=True)
