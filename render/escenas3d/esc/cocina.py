import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.5,.6,.75),.45)
hor=mat('#8d8a85',.9,ruido=(2,'#a5a19b',.3),bump=(12,.5)); cubo((9,7,.2),(0,0,-.1),hor,0)
lad=mat('#a0583a',.9,ruido=(5,'#8a4529',.25),bump=(18,.6)); mor=mat('#b9b0a3',.95)
cubo((9,.2,4.2),(0,3.0,2.1),mor,0); cubo((.2,7,4.2),(-3.6,0,2.1),mor,0)
R.seed(1); LA=[]
lb=cubo((.44,.06,.17),(0,0,-9),lad,.01)
for j in range(21):
    for i in range(17): x=-3.4+i*.47+(.23 if j%2 else 0); LA.append((copia(lb,(x,2.89,.12+j*.2)),x,j)); 
lb2=cubo((.06,.44,.17),(0,0,-9),lad,.01)
for j in range(21):
    for i in range(14): copia(lb2,(-3.49,-3.2+i*.47+(.23 if j%2 else 0),.12+j*.2))
roble=madera('#b98a56','#d6ad78',.45,1,1.6,.15); tablas=[]
for i in range(20):
    for j in range(4): o=cubo((.42,1.72,.04),(-3.3+i*.43,-2.6+j*1.75+(.6 if i%2 else 0),.02),roble,.006); tablas.append((o,.04+.2*(i/20)+.02*j))
yeso=mat('#f0ece4',.8); pl=cubo((9,.05,4.2),(0,2.83,2.1),yeso,0); pl2=cubo((.05,7,4.2),(-3.43,0,2.1),yeso,0)
azu=mat('#e8efe9',.15,capa=.8,ruido=(.8,'#cfe0d6',.4)); aj=[]; ab=cubo((.19,.03,.19),(0,0,-9),azu,.012)
for i in range(27):
    for j in range(4): aj.append((copia(ab,(-2.35+i*.205,2.79,1.28+j*.205)),.52+.12*(i/27)+.01*j))
ver=mat('#2f5145',.4,capa=.3); lat=mat('#c89b4a',.2,metal=1); mar=mat('#f3f0ea',.12,capa=.8,ruido=(1.1,'#cfcac0',.05,(1,3,1))); neg=mat('#121314',.12,capa=1); acr=mat('#c9ccd0',.2,metal=1)
M=[]
def mueble(x,w,cj=1,y=2.45,z=.5,h=.86,p=.66):
    e=bpy.data.objects.new('m',None); bpy.context.collection.objects.link(e); o=cubo((w-.01,p,h),(0,0,0),ver,.008); o.parent=e
    for k in range(cj): hh=h/cj; q=cubo((w-.05,.03,hh-.04),(0,-p/2-.012,-h/2+hh*(k+.5)),ver,.01); q.parent=e; t=cil(.012,w*.45,(0,-p/2-.06,-h/2+hh*(k+1)-.09),lat,0,12,(0,math.pi/2,0)); t.parent=e
    e.location=(x,y,z); return e
for i,(x,w,c) in enumerate([(-2.0,.8,3),(-1.2,.8,1),(-.4,.8,1),(.5,1.0,0),(1.4,.8,3),(2.2,.8,1)]):
    e=mueble(x,w,c or 1); M.append((e,(x,2.45,.5),.26+.035*i))
ho=cubo((.86,.03,.62),(.5,2.09,.5),neg,.01); ho2=cil(.014,.7,(.5,2.04,.74),acr,0,12,(0,math.pi/2,0))
for i,(x,w) in enumerate([(-2.0,.8),(-1.2,.8),(1.4,.8),(2.2,.8)]): e=mueble(x,w,1,2.6,2.65,.95,.38); M.append((e,(x,2.6,2.65),.58+.03*i))
enc=cubo((5.1,.72,.06),(.1,2.43,.97),mar,.012); pla=cubo((.8,.5,.012),(.5,2.42,1.006),neg,.004); cam_=cubo((.9,.42,.2),(.5,2.58,2.1),acr,.02); cam2=cubo((.34,.34,1.4),(.5,2.62,2.9),acr,.02)
isla=bpy.data.objects.new('i',None); bpy.context.collection.objects.link(isla); o=cubo((2.5,.85,.9),(0,0,.47),madera('#b98a56','#d6ad78',.45,2,2.2,.15),.01); o.parent=isla; o=cubo((2.8,1.05,.07),(0,0,.96),mar,.015); o.parent=isla
fru=torno([(0,.0),(.2,0),(.36,.16),(.33,.17),(.18,.03),(0,.03)],mat('#c76b3b',.5),(.5,0,1.0)); fru.parent=isla
for i,(x,y,z,c) in enumerate([(.42,.03,1.11,'#e08a1c'),(.6,.05,1.11,'#e08a1c'),(.5,-.1,1.12,'#d9c021'),(.51,.02,1.24,'#e08a1c')]): o=esf(.1,(x,y,z),mat(c,.4,sss=.1,capa=.3,bump=(40,.2)),3); o.parent=isla
LP=[]
for x in (-.75,.0,.75):
    o=torno([(.03,.3),(.05,.28),(.24,.02),(.23,.0),(.02,.27)],lat,(x+.1,.25,2.15)); c=cil(.008,2.2,(0,0,1.35),neg,0,8); c.parent=o; b=esf(.06,(0,0,.07),mat('#fff2d0',.5,emi='#ffd79a',ef=6),3); b.parent=o; l=luz('POINT',(x+.1,.25,2.1),e=0,tam=.08,col='#ffcf8f'); LP.append((o,l))
sol=luz('SUN',(6,-5,6),(0,1,0),3.2,.03,'#ffe9cc'); luz('AREA',(3.5,-4,4.5),(-.5,2,1),260,3,'#eaf1ff'); luz('AREA',(-1,-3.5,3.8),(0,2,1),120,3)
cam=camara(33)
def f(t):
    for o,a in tablas: x=tramo(t,a,a+.08); o.hide_render=x<=0; o.location.z=.02+1.4*(1-sal(x))
    k=sm(tramo(t,.2,.34)); 
    for q in (pl,pl2): q.hide_render=k<=0; q.scale=(1,1,max(.001,k)); q.location.z=2.1*k
    for o,d,a in M: x=tramo(t,a,a+.12); o.location=(d[0],d[1]-2.2*(1-sal(x)),d[2]); [setattr(c,'hide_render',x<=0) for c in o.children]
    for o,a in aj: x=tramo(t,a,a+.05); o.hide_render=x<=0; o.location.y=2.79-.8*(1-sal(x))
    x=tramo(t,.44,.56); enc.hide_render=x<=0; enc.location.z=.97+2*(1-bote(x)) if x>0 else 3
    for o,z,a in ((pla,1.006,.54),(cam_,2.1,.66),(cam2,2.9,.66)): x=tramo(t,a,a+.1); o.hide_render=x<=0; o.location.z=z+1.6*(1-sal(x))
    for o in (ho,ho2): o.hide_render=tramo(t,.36,.46)<1
    x=sal(tramo(t,.68,.84)); isla.location=(.1+5*(1-x),.25,0); [setattr(c,'hide_render',x<=0) for c in isla.children]
    for i,(o,l) in enumerate(LP): x=sal(tramo(t,.8+.02*i,.9+.02*i)); o.location.z=2.15+2.4*(1-x); o.hide_render=x<=0; [setattr(c,'hide_render',x<=0) for c in o.children]; l.data.energy=34*sm(tramo(t,.9,1))
    u=sm(t); sol.data.energy=3.4-1.2*u; pon_cam(cam,mez((3.6,-5.6,2.4),(2.3,-4.7,2.1),u),mez((-.7,2,1.4),(-.25,2,1.35),u))
corre('cocina',f)
