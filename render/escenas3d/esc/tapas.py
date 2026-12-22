import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.05,.045,.04),1)
cubo((16,16,.2),(0,0,-.1),mat('#17332b',.4,capa=.3,ruido=(1.5,'#1f4438',.25)),0)
R.seed(9)
def grupo(): e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); return e
def plato(r,c,e):
    o=torno([(0,.02),(r*.62,.02),(r*.95,.12),(r,.15),(r*.95,.16),(r*.6,.06),(0,.06)],mat(c,.25,capa=.7,ruido=(9,c,.2),bump=(30,.08))); o.parent=e
def rand(rm): a=R.uniform(0,6.283); r=rm*math.sqrt(R.random()); return r*math.cos(a),r*math.sin(a),r
br=grupo(); plato(1.0,'#e9e2d3',br); pt=mat('#dfa03a',.5,sss=.15,capa=.15,ruido=(5,'#b96a1c',.2),bump=(14,.5)); pc=cubo((.27,.25,.24),(0,0,-9),pt,.04); deforma(pc,.02,4)
for i in range(30):
    x,y,r=rand(.62); o=copia(pc,(x,y,.2+.33*(1-r/.62)*R.random()),(R.random()*6,R.random()*6,R.random()*6),R.uniform(.85,1.1)); o.parent=br
sb=mat('#c0280d',.15,capa=1,sss=.1); al=mat('#fbf3da',.25,sss=.4,capa=.7)
def salsa(m,x,y,z,r,se,par):
    o=esf(1,(x,y,z),m,5)
    for v in o.data.vertices:
        a=math.atan2(v.co.y,v.co.x); d=math.hypot(v.co.x,v.co.y); k=r*(1+.22*math.sin(3*a+se)+.12*math.sin(5*a+se)); v.co=Vector((v.co.x*k,v.co.y*k,v.co.z*.07-.24*d**2+.02*noise.noise(v.co*4)))
    o.parent=par
salsa(sb,.0,.02,.63,.55,1,br); salsa(al,.12,-.05,.69,.3,3,br)
ca=grupo(); plato(1.12,'#33485c',ca); reb=mat('#d9963a',.65,ruido=(9,'#b06a1f',.22),bump=(26,1.2)); A=[]
for k in range(5):
    o=toro(R.uniform(.2,.3),R.uniform(.06,.075),(0,0,-9),reb,(0,0,0),40,14); 
    for v in o.data.vertices: v.co+=v.co.normalized()*noise.noise(v.co*9+Vector((k,0,0)))*.035
    A.append(o)
for i in range(26):
    x,y,r=rand(.7); o=copia(R.choice(A),(x,y,.15+.4*(1-r/.7)*R.random()),(R.uniform(-.8,.8),R.uniform(-.8,.8),R.random()*6)); o.parent=ca
lim=mat('#f0c419',.35,capa=.4,bump=(40,.3)); pul=mat('#f9e88a',.2,sss=.5,capa=.6)
o=esf(.26,(.82,-.32,.3),lim,4,(1.2,1,1),(.6,.5,0)); 
for v in o.data.vertices: v.co.z=min(v.co.z,0)
k=cil(.243,.012,(0,0,.002),pul,0,40); k.parent=o; o.parent=ca
cq=grupo(); plato(.95,'#e9e2d3',cq); rb=mat('#b9742b',.75,ruido=(14,'#8a4d17',.25),bump=(34,1.4)); c0=esf(.2,(0,0,-9),rb,4,(1.75,1,1)); deforma(c0,.02,9)
for i,(x,y,g,z) in enumerate([(-.38,.0,1.5,.22),(0,.05,1.4,.22),(.38,0,1.7,.22),(-.2,.02,1.55,.52),(.2,0,1.5,.52),(0,0,1.6,.82)]): o=copia(c0,(x,y,z),(0,0,g),(1.75,1,1)); o.parent=cq
ol=grupo(); plato(.62,'#c9552f',ol); ov=mat('#6c7a24',.2,capa=.8,ruido=(4,'#8c9a3a',.25)); on=mat('#2a1a24',.18,capa=.9); a1=esf(.105,(0,0,-9),ov,3,(1.25,1,1)); a2=esf(.1,(0,0,-9),on,3,(1.25,1,1))
for i in range(30): x,y,r=rand(.42); o=copia(R.choice((a1,a1,a2)),(x,y,.13+.18*(1-r/.42)*R.random()),(R.random()*6,R.random()*6,R.random()*6),(1.25,1,1)); o.parent=ol
vi=grupo(); vid=vidrio(); vn=mat('#4a0414',.03,capa=1)
o=torno([(0,.0),(.42,.0),(.43,.03),(.06,.06),(.04,.1),(.04,.9),(.1,.98),(.42,1.25),(.5,1.6),(.44,2.05),(.42,2.05),(.48,1.6),(.4,1.27),(.09,1.01),(0,.99)],vid); o.parent=vi
o=torno([(0,1.0),(.09,1.02),(.39,1.28),(.462,1.5),(0,1.5)],vn); o.parent=vi
D=[(br,(-1.15,.15,0),.02),(ca,(1.15,-.55,0),.2),(ol,(.1,1.35,0),.38),(cq,(1.75,1.45,0),.52),(vi,(-1.0,1.75,0),.7)]
def oculta(o,h):
    o.hide_render=h
    for c in o.children: oculta(c,h)
luz('AREA',(-3.5,3,4.2),(0,0,.2),560,1.6,'#ffe3bd'); luz('AREA',(4,2,2.5),(0,0,.3),120,3,'#c6e2dc'); luz('AREA',(0,-5,3),(0,0,.3),80,3)
cam=camara(46,5)
def f(t):
    for o,d,a in D: x=tramo(t,a,a+.17); k=sal(x); oculta(o,x<=0); g=1.6*(1-k); o.rotation_euler=(0,0,g+.2); o.location=(d[0]*(1+1.6*(1-k)),d[1]*(1+1.6*(1-k)),1.2*(1-k)**2)
    u=sm(t); a=-1.85+.6*u; r=5.0+1.9*u; pon_cam(cam,(r*math.cos(a),r*math.sin(a),2.2+2.6*u),mez((-1.1,.1,.3),(0,.35,.42),u),mez((-1.1,-.3,.4),(.2,-.3,.3),u))
corre('tapas',f)
