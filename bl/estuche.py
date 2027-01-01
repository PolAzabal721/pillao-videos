import sys;sys.path.insert(0,'/home/claude/pv/bl')
from lib import *
k=sys.argv[1];nuevo();P2=k=='airpods-pro-2';AP=k=='airpods-4' or P2
if P2:W,HH,T,ZC,RE,RF=60.6,45.2,21.7,30.0,20.5,8.8
elif AP:W,HH,T,ZC,RE,RF=50.1,46.2,21.2,28.6,19.5,8.6
else:W,HH,T,ZC,RE,RF=58.9,48.7,24.4,27.0,20.5,9.5
if AP:C1=mat('blanco',(.80,.80,.81),.16,capa=.6);C2=mat('dentro',(.74,.74,.76),.30);C3=mat('auric',(.84,.84,.85),.13,capa=.7);TA=C1
else:C1=mat('plata',(.50,.51,.53),.34,.6);C2=mat('dentro',(.022,.022,.025),.33);C3=mat('auric',(.60,.61,.63),.24,.85);TA=mat('tapa',(.36,.365,.38),.22,.6,capa=.6)
NG=mat('negro',(.010,.010,.011),.45);SI=mat('silicona',(.015,.015,.017),.5);ME=mat('bisagra',(.55,.55,.57),.25,1);SU=mat('surco',(.01,.01,.01),.7);GR=mat('gris',(.45,.45,.47),.5)
PE=Sdf2(np.array(rr(W,HH,RE,60))+np.array([0,HH/2]),h=.2,suave=.4)
def red(d,y,hy,R):a=d+R;c=np.abs(y)-(hy-R);return np.sqrt(np.maximum(a,0)**2+np.maximum(c,0)**2)+np.minimum(np.maximum(a,c),0)-R
def cas(x,y,z,o=0):return red(PE(x,z)+o,y,T/2-o,max(RF-o*.6,1))
def borde(a,c,r):return np.sqrt(np.maximum(a+r,0)**2+np.maximum(c+r,0)**2)+np.minimum(np.maximum(a+r,c+r),0)-r   # intersección con canto redondo
G=1.5
def base(x,y,z):
    o=borde(cas(x,y,z),z-ZC,.55);i=borde(cas(x,y,z,G),(ZC-6)-z,.01);return -sm(-o,i,.0001) if 0 else np.maximum(o,-i)
implic('base',base,(-W/2-1,-T/2-1,-1),(W/2+1,T/2+1,ZC+1),.22,C1,40)
# tapa: se hace cerrada y se gira hacia atrás por la bisagra
def tapa(x,y,z):
    o=borde(cas(x,y,z),ZC+.15-z,.55);i=cas(x,y,z,G);return np.maximum(o,-i)
t=implic('tapa',tapa,(-W/2-1,-T/2-1,ZC-1),(W/2+1,T/2+1,HH+1),.22,C1 if AP else TA,40)
def dentro(x,y,z):   # forro de la tapa con los huecos de los auriculares
    o=np.maximum(cas(x,y,z,G-.15),ZC+2.2-z)
    c=-99
    hu=[np.sqrt(((x-s*(W*.235))/(W*.19))**2+((y+1.2)/(T*.36))**2+((z-ZC)/((HH-ZC)*.80))**2)-1 for s in(-1,1)];h=np.minimum(*hu)*6
    return np.maximum(o,-h)
li=implic('forro',dentro,(-W/2,-T/2,ZC),(W/2,T/2,HH),.25,C2 if AP else mat('forro',(.085,.087,.093),.25,.2),50)
AB=-math.radians(99);py,pz=T/2-1.6,ZC+.3
for o in(t,li):
    me=o.data;
    for v in me.vertices:
        y,z=v.co.y-py,v.co.z-pz;v.co.y=py+y*math.cos(AB)-z*math.sin(AB);v.co.z=pz+y*math.sin(AB)+z*math.cos(AB)
caja('bis',(0,T/2-2.2,ZC+.2),(9 if AP else 8,2.2,2.2),ME,.6,3)
def disco(c,R,d,u0,a,b,m,n='p',sube=1.006,nr=8,nt=48):   # parche ovalado sobre un elipsoide
    d=np.array(d,float)/np.linalg.norm(d);u=np.array(u0,float);u-=d*u.dot(d);u/=np.linalg.norm(u);v=np.cross(d,u);V=[];F=[];c=np.array(c);R=np.array(R)
    for j in range(nr+1):
        for i in range(nt):
            q=2*math.pi*i/nt;e=j/nr;w=d+(u*a*math.cos(q)+v*b*math.sin(q))*e;w=w/np.linalg.norm(w/1)
            l=1/np.linalg.norm(w/R);V.append(c+w*l*(sube+(.0 if j<nr else -.012)))
    for j in range(nr):
        for i in range(nt):F.append((j*nt+i,j*nt+(i+1)%nt,(j+1)*nt+(i+1)%nt,(j+1)*nt+i))
    return obj(n,V,F,m,ang=60)
if P2:
    def ban(x,y,z):
        o=borde(cas(x,y,z,G-.1),z-(ZC-1.0),.3);h=9
        for s in(-1,1):h=np.minimum(h,(np.sqrt(((x-s*15.5)/11.2)**2+((y+.2)/8.3)**2+((z-ZC-2.5)/8.5)**2)-1)*7);h=np.minimum(h,np.maximum(np.hypot(x-s*8.0,y-.3)-3.8,ZC-20-z))
        return np.maximum(np.maximum(o,ZC-14-z),-h)
    implic('ban',ban,(-W/2,-T/2,ZC-15),(W/2,T/2,ZC+.5),.25,C2,45);SB=mat('silicona2',(.66,.66,.68),.42)
    for s in(-1,1):
        c0=(s*14.6,-.3,ZC+4.4);R=(8.0,7.4,7.3)
        def bud(x,y,z):   # cabeza, cuello y tallo metido en el estuche
            e=(np.sqrt(((x-c0[0])/R[0])**2+((y-c0[1])/R[1])**2+((z-c0[2])/R[2])**2)-1)*7.2;st=np.sqrt(np.maximum(np.hypot(x-s*8.0,y-.3)-1.4,0)**2+np.maximum(z-(ZC+4.8),0)**2)-1.6;n=np.sqrt((x-s*20.0)**2+(y+.6)**2+(z-ZC-3.0)**2)-4.6
            return sm(sm(e,st,2.4),n,3.0)
        implic('bud',bud,(min(s*1,s*27),-9,ZC-13),(max(s*1,s*27),9,ZC+14),.25,C3,180)
        def pu(x,y,z):   # almohadilla de silicona hacia fuera
            a=s*x-23.4;b=z-(ZC+1.9);u=a*.93-b*.36;v=a*.36+b*.93;r=np.hypot(v,y+.5);return np.maximum((np.sqrt((np.maximum(u,0)/4.6)**2+(r/5.9)**2+(np.minimum(u,0)/3.2)**2)-1)*4.6,-(r-2.2+np.where(u>2.5,0,9)))
        implic('punta',pu,(min(s*17,s*30),-8,ZC-6),(max(s*17,s*30),8,ZC+10),.22,SB,60)
        disco(c0,R,(s*-.10,-.80,.62),(1,0,s*.28),.42,.15,GR,sube=1.008);disco(c0,R,(s*-.10,-.80,.62),(1,0,s*.28),.395,.125,NG,sube=1.014);disco(c0,R,(s*-.75,-.45,.62),(.3,0,1),.16,.16,NG,sube=1.012)
    rev('led',[(0,-.02),(.62,0),(.75,.1)],mat('led',(.12,.85,.25),.3,luz=1.2),(0,-T/2-.005,ZC-4.6))
    for i in range(5):rev('al',[(0,-.02),(.62,-.01)],SU,((i-2)*2.2+17,0,0),'z',24) if 0 else None
    # enganche del cordón, a la derecha
    o=prisma('enc',rr(6.6,8.6,2.2,10),0,.9,mat('ace',(.55,.55,.57),.22,1),.3,3,'x',(W/2-.72,0,17));prisma('enh',rr(3.8,1.8,.85,8),.3,1.02,NG,0,2,'x',(W/2-.72,0,18.4));prisma('enh',rr(3.8,1.8,.85,8),.3,1.02,NG,0,2,'x',(W/2-.72,0,15.4))
elif AP:
    def ban(x,y,z):   # bandeja blanca con dos hoyos
        o=borde(cas(x,y,z,G-.1),z-(ZC-1.0),.3);h=9
        for s in(-1,1):h=np.minimum(h,(np.sqrt(((x-s*13.2)/10.6)**2+((y+.3)/8.0)**2+((z-ZC-3.5)/10.5)**2)-1)*7);h=np.minimum(h,np.maximum(np.hypot(x-s*4.9,y-.3)-3.6,ZC-20-z))
        return np.maximum(np.maximum(o,ZC-14-z),-h)
    implic('ban',ban,(-W/2,-T/2,ZC-15),(W/2,T/2,ZC+.5),.25,C2,45)
    for s in(-1,1):
        c=(s*12.6,-.2,ZC+4.6);R=(9.6,7.5,9.2)
        def bud(x,y,z):
            e=(np.sqrt(((x-c[0])/R[0])**2+((y-c[1])/R[1])**2+((z-c[2])/R[2])**2)-1)*7.6;st=np.maximum(np.hypot(x-s*4.9,(y-.3)*1.0)-2.75,z-(ZC+6.5));n=np.sqrt((x-s*17.5)**2+(y+1)**2+(z-ZC-1)**2)-6.2
            st=np.sqrt(np.maximum(np.hypot(x-s*4.9,y-.3)-1.2,0)**2+np.maximum(z-(ZC+6.2),0)**2)-1.55;return sm(sm(e,st,2.2),n,3)
        implic('bud',bud,(min(s*1,s*25),-9,ZC-13),(max(s*1,s*25),9,ZC+15),.25,C3,180)
        disco(c,R,(s*-.12,-.66,.78),(1,0,s*.25),.40,.15,GR,sube=1.008);disco(c,R,(s*-.12,-.66,.78),(1,0,s*.25),.375,.125,NG,sube=1.014)     # rejilla de arriba
        disco(c,R,(s*-.42,-1,.16),(s*.35,0,1),.30,.20,GR,sube=1.010);disco(c,R,(s*-.42,-1,.16),(s*.35,0,1),.275,.175,NG,sube=1.016)
    rev('led',[(0,-.02),(.62,0),(.75,.1)],mat('led',(.12,.85,.25),.3,luz=1.2),(0,-T/2-.005,ZC-4.3))
else:
    def ban(x,y,z):   # bandeja negra que sobresale, con canal en medio
        o=borde(cas(x,y,z,G+.05),z-(ZC+4.6-np.clip(y+2,0,9)*.25),1.0);ca=red(np.abs(x)-4.4,y-1,40,.8);ca=np.maximum(ca,(ZC-7)-z)
        h=9
        for s in(-1,1):
            h=np.minimum(h,(np.sqrt(((x-s*14.2)/8.4)**2+((y-.6)/8.2)**2+((z-ZC-9.0)/9.5)**2)-1)*7);h=np.minimum(h,np.maximum(np.abs(x-s*8.2)-5.6,np.maximum(np.abs(y)-6.6,ZC-12-z)))
        return np.maximum(np.maximum(o,ZC-14-z),-np.minimum(ca,h))
    implic('ban',ban,(-W/2,-T/2,ZC-15),(W/2,T/2,ZC+6),.25,C2,45)
    for s in(-1,1):
        def bud(x,y,z):   # cabeza y tallo en forma de hoja
            a=s*x
            cb=(np.sqrt(((a-13.8)/8.0)**2+((y-.4)/7.0)**2+((z-ZC-9.6)/8.2)**2)-1)*6.6
            w=3.9+np.clip((z-ZC)*.16,-1,2.2);ho=(np.abs(a-8.2)/w+np.abs(y+.2)/4.6-1)*3.0;ho=np.maximum(ho,z-(ZC+9.5))
            return sm(cb,ho,4.5)
        implic('bud',bud,(min(s*1,s*25),-9,ZC-11),(max(s*1,s*25),9,ZC+19),.22,C3,48)
        def pu(x,y,z):   # almohadilla de silicona, hacia fuera y abajo
            a=s*x-20.6;b=z-(ZC+6.6);u=a*.90-b*.44;v=a*.44+b*.90;r=np.hypot(v,y+.2);return np.minimum((np.sqrt((np.maximum(u-1,0)/5.8)**2+(r/6.1)**2+(np.minimum(u-1,0)/3.4)**2)-1)*5,9)
        implic('punta',pu,(min(s*13,s*28.5),-8,ZC-2),(max(s*13,s*28.5),8,ZC+15),.22,SI,60)
        c=(s*13.8,.4,ZC+9.6);R=(8.0,7.0,8.2);disco(c,R,(s*.25,-.35,.95),(1,0,0),.17,.10,SU,sube=1.012)
        yf=-T/2+G+.1;o=prisma('luz',rr(5.6,1.15,.56,8),0,.9,mat('lz',(.10,.28,.95) if s<0 else (1,.20,.02),.35,luz=.9),.2,3);o.location=(s*13.2,yf-.3,ZC+2.3)
    rev('led',[(0,-.02),(.45,0),(.5,.1)],SU,(0,-T/2-.01,ZC-7))
    texto('sam','SAMSUNG',lambda u,v:(-u,T/2+.01,13+v),mat('ls',(.12,.12,.13),.3),2.6,'/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',espacio=1.22)
if sys.argv[2]=='ver':fotos(k,[int(a) for a in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]))
