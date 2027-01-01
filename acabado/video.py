# vídeo para enseñar los modelos: páginas de 6, cada una da dos vueltas
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
N=dict(l.split('=') for l in open('nombres.txt').read().splitlines());K=sys.argv[2:];W,Hh=1080,1740;C=540
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{Hh}','-r','10','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
for a in range(0,len(K),6):
    G=K[a:a+6];F=[]
    for n in range(36):
        H=Image.new('RGB',(W,Hh),(30,60,150));d=ImageDraw.Draw(H)
        for i,k in enumerate(G):
            x=Image.open(f'vt/{k}/{n:02d}.png').resize((C,C),Image.LANCZOS);X,Y=i%2*C,i//2*580;H.paste(x,(X,Y),x);d.text((X+C/2,Y+556),N.get(k,k),font=ft,fill='white',anchor='mm')
        F.append(H.tobytes())
    for _ in range(2):
        for f in F:p.stdin.write(f)
p.stdin.close();p.wait()
