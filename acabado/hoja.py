import sys
from PIL import Image
P=sys.argv[2].split(',');A=sys.argv[3].split(',');T=int(sys.argv[4]) if len(sys.argv)>4 else 520
H=Image.new('RGB',(T*len(A),T*len(P)),(30,60,150))
for j,p in enumerate(P):
    for i,a in enumerate(A):x=Image.open(f'v/{p}_{a}.png').resize((T,T));H.paste(x,(i*T,j*T),x)
H.save(sys.argv[1])
