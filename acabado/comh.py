import json,urllib.request,io,concurrent.futures as c
from PIL import Image,ImageDraw
UA={'User-Agent':'PillaoJuegos/1.0 (https://pillaojuegos.com; pillaoavisos@gmail.com)'}
R=json.load(open('com/r.json'));T=170
def g(u):
    import time
    for i in range(3):
        try:return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read())).convert('RGBA')
        except Exception:time.sleep(4)
ks=list(R);T=150
for h in range(3):
    K=[k for k in ks if R[k]][h*7:h*7+7];H=Image.new('RGB',(T*12,(T+14)*14),(210,215,225));D=ImageDraw.Draw(H)
    for j,k in enumerate(K):
        D.text((2,j*2*(T+14)),k,fill=(200,0,0));I=list(c.ThreadPoolExecutor(3).map(lambda x:g(x['m']),R[k][:24]))
        for i,im in enumerate(I):
            if im:im.thumbnail((T-4,T-4));H.paste(im,(i%12*T,(j*2+i//12)*(T+14)+12),im);D.text((i%12*T+90,(j*2+i//12)*(T+14)),f"{i} {(R[k][i]['l'] or '')[:9]}",fill=0)
    H.save(f'com/h{h}.png')
