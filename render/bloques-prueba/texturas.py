from PIL import Image, ImageDraw, ImageFont
import os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'bricolage.woff2')
def f(s): return ImageFont.truetype(B,s)
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')+'/'
os.makedirs(T,exist_ok=True)
# caras 512x512 transparente
def cara(nombre, cejas, ojos, boca):
    im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im);K=(25,18,10,255)
    # ojos
    for x in (176,336):
        if ojos=='abiertos': d.ellipse([x-22,190,x+22,262],fill=K);d.ellipse([x-8,202,x+6,218],fill='white')
        elif ojos=='feliz': d.arc([x-30,200,x+30,260],200,340,fill=K,width=16)
        else: d.ellipse([x-18,200,x+18,252],fill=K);d.ellipse([x-6,208,x+5,220],fill='white')
    # cejas
    for x,sg in ((176,-1),(336,1)):
        if cejas=='arriba': d.line([x-34,150,x+34,140 if sg<0 else 150],fill=K,width=14) if False else d.arc([x-36,128,x+36,170],200,340,fill=K,width=13)
        elif cejas=='enfado': d.line([x-34,(150 if sg<0 else 172),x+34,(172 if sg<0 else 150)],fill=K,width=14)
        else: d.line([x-32,165,x+32,160],fill=K,width=13)
    if boca=='sonrisa': d.arc([170,280,342,390],20,160,fill=K,width=16)
    elif boca=='o': d.ellipse([218,300,294,396],fill=K);d.ellipse([232,350,280,390],fill=(200,70,70,255))
    elif boca=='risa':
        d.chord([160,270,352,420],0,180,fill=K);d.rectangle([190,345,322,368],fill='white');d.chord([215,370,297,418],180,360,fill=(220,80,80,255))
    elif boca=='chulo': d.arc([190,300,340,370],10,150,fill=K,width=15)
    im.save(T+f'cara_{nombre}.png')
cara('normal','normal','normal','sonrisa')
cara('susto','arriba','abiertos','o')
cara('feliz','arriba','feliz','risa')
cara('chula','enfado','normal','chulo')
# cartel tienda
im=Image.new('RGB',(2048,400),(25,28,40));d=ImageDraw.Draw(im)
d.text((1024,200),'GAME ZONE',font=f(250),fill=(255,210,63),anchor='mm');im.save(T+'rotulo.png')
# póster precio
im=Image.new('RGB',(800,1100),(214,40,40));d=ImageDraw.Draw(im)
d.rectangle([40,40,760,640],fill=(40,30,26));d.text((400,330),'NUEVO\nJUEGO',font=f(140),fill='white',anchor='mm',align='center')
d.text((400,860),'59,99 €',font=f(190),fill='white',anchor='mm');im.save(T+'poster.png')
# pantalla móvil
im=Image.new('RGB',(600,1200),(255,210,63));d=ImageDraw.Draw(im)
d.rounded_rectangle([40,80,560,300],40,fill=(25,18,10));d.text((300,190),'Pillao',font=f(150),fill=(255,210,63),anchor='mm')
d.text((300,520),'Mejor precio',font=f(70),fill=(25,18,10),anchor='mm')
d.rounded_rectangle([50,620,550,880],40,fill='white');d.text((300,750),'12,18 €',font=f(150),fill=(25,18,10),anchor='mm')
d.text((300,1010),'pillaojuegos.com',font=f(50),fill=(25,18,10),anchor='mm');im.save(T+'movil.png')
# letreros edificios
for n,txt,c in (('banco','BANCO',(40,90,170)),('super','SÚPER',(40,140,70)),('cafe','CAFÉ',(150,80,40))):
    im=Image.new('RGB',(1024,256),c);d=ImageDraw.Draw(im);d.text((512,128),txt,font=f(150),fill='white',anchor='mm');im.save(T+f'letrero_{n}.png')
