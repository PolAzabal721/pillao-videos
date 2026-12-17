# Pone encima de cada fotograma: subtítulo blanco con borde y la palabra clave en etiqueta roja, y un icono que salta.
import sys, os, math
from PIL import Image, ImageDraw, ImageFont
AQUI=os.path.dirname(os.path.abspath(__file__))
ENT, SAL = sys.argv[1], sys.argv[2]
FPS=30
FUENTE=ImageFont.truetype(os.path.join(AQUI,'bricolage.woff2'),78)
EMOJI=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109) if os.path.exists('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf') else None
# (inicio, fin, [palabras], índice de la palabra clave, icono)
FRASES=[
 (0.3,1.8,['¿Un','juego','nuevo?'],1,'🎮'),
 (1.95,3.4,['¿¡59,99 €!?'],0,'💸'),
 (3.5,4.9,['Me','va','a dar','algo'],3,'⚠️'),
 (5.1,6.5,['Míralo','en','Pillao'],2,'📱'),
 (6.6,7.3,['¿Cuánto?'],0,'❓'),
 (7.35,9.9,['¡Solo','12,18 €!'],1,'🔥'),
]
def icono(e):
    if not EMOJI: return None
    im=Image.new('RGBA',(160,160),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((80,80),e,font=EMOJI,embedded_color=True,anchor='mm'); return im
ICON={f[4]:icono(f[4]) for f in FRASES}
def eob(x):  # salto con rebote
    x=max(0,min(1,x)); c=1.70158*1.4; return 1+(c+1)*(x-1)**3+c*(x-1)**2
archivos=sorted(f for f in os.listdir(ENT) if f.endswith('.jpg'))
os.makedirs(SAL,exist_ok=True)
for n,f in enumerate(archivos):
    t=n/FPS; im=Image.open(os.path.join(ENT,f)).convert('RGBA')
    W,H=im.size; s=W/1080
    capa=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(capa)
    for (a,b,pal,k,ic) in FRASES:
        if not (a<=t<b): continue
        aparece=eob((t-a)/.18)
        # medidas
        esp=22*s; anchos=[d.textlength(p,font=FUENTE)*s for p in pal]; total=sum(anchos)+esp*(len(pal)-1)+40*s
        x=W/2-total/2; y=H*0.64
        fnt=FUENTE.font_variant(size=int(78*s))
        for i,p in enumerate(pal):
            w=d.textlength(p,font=fnt)
            if i==k:
                pad=18*s; d.rounded_rectangle([x-pad*.4,y-52*s,x+w+pad,y+48*s],radius=22*s,fill=(232,48,52,255))
                x+=pad*.3
            d.text((x,y),p,font=fnt,fill='white',stroke_width=int(7*s),stroke_fill=(20,14,10),anchor='lm')
            x+=w+esp+(pad*.7 if i==k else 0)
        # icono
        ico=ICON.get(ic)
        if ico:
            sz=int(190*s*aparece);
            if sz>4:
                giro=math.sin((t-a)*6)*6
                i2=ico.resize((sz,sz),Image.LANCZOS).rotate(giro,resample=Image.BICUBIC,expand=True)
                capa.alpha_composite(i2,(int(W/2-i2.width/2),int(H*0.64-170*s-i2.height/2)))
        # aplicar escala de aparición a todo: fundido rápido
        if aparece<1:
            al=capa.getchannel('A').point(lambda v:int(v*min(1,aparece*1.3))); capa.putalpha(al)
    # marca de cierre
    if t>=8.4:
        k=eob((t-8.4)/.3); fnt=FUENTE.font_variant(size=int(64*s))
        txt='pillaojuegos.com'; w=d.textlength(txt,font=fnt); cx=W/2; cy=H*0.80
        ww=(w+70*s)*k; hh=110*s*k
        if ww>10:
            d.rounded_rectangle([cx-ww/2,cy-hh/2,cx+ww/2,cy+hh/2],radius=28*s,fill=(255,210,63,255),outline=(20,14,10),width=int(6*s))
            if k>.8: d.text((cx,cy),txt,font=fnt,fill=(20,14,10),anchor='mm')
    im.alpha_composite(capa); im.convert('RGB').save(os.path.join(SAL,f),quality=93)
print('subtítulos:',len(archivos),'fotogramas')
