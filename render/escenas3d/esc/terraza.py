import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.55,.68,.85),.55)
cubo((60,60,.2),(0,0,-3),mat('#c9d6e2',.9),0)
L,A=5.2,3.8
hor=mat('#9a968f',.9,ruido=(3,'#807c75',.25),bump=(14,.6)); inc=mat('#c9b79c',.9,bump=(40,.4)); xps=mat('#e88fa2',.7,bump=(30,.15)); lam=mat('#1d1f22',.45,capa=.3,bump=(70,.35)); geo=mat('#e8e6df',.95,bump=(80,.5)); mo=mat('#b0a698',.95,ruido=(12,'#958b7d',.25),bump=(30,.6)); por=mat('#cdbba2',.4,capa=.25,ruido=(2,'#b9a589',.3)); 
C=[]
def capa(h,z,m,a,o=None): C.append(((o or cubo((L,A,h),(0,0,0),m,.012)),z,a))
capa(.42,0,hor,-1); capa(.12,.27,inc,.06); 
def grupo(): e=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(e); return e
e=grupo()
for i in range(4):
    for j in range(2): q=cubo((L/4-.012,A/2-.012,.22),(-L/2+L/4*(i+.5),-A/2+A/2*(j+.5),0),xps,.01); q.parent=e
capa(0,.45,None,.2,e)
e=grupo()
for i in range(4): q=cubo((L/4+.06,A,.028),(-L/2+L/4*(i+.5),0,.006*i),lam,.006); q.parent=e
capa(0,.585,None,.34,e); capa(.02,.62,geo,.47); capa(.14,.705,mo,.58)
e=grupo(); T=[]
for i in range(6):
    for j in range(4): q=cubo((L/6-.022,A/4-.022,.07),(-L/2+L/6*(i+.5),-A/2+A/4*(j+.5),0),por,.012); q.parent=e; T.append((q,i,j))
capa(0,.815,None,.7,e)
pet=[cubo((L+.3,.16,.9),(0,A/2+.1,.9),mat('#f3f0ea',.8),.01),cubo((.16,A+.3,.9),(L/2+.1,0,.9),mat('#f3f0ea',.8),.01)]
mac=mat('#c66d3f',.7); ver=mat('#4d8a4a',.6,ruido=(6,'#6aa35a',.3)); lil=mat('#8a6fc2',.7); pl=grupo(); R.seed(2)
for x,y in ((-2.0,1.35),(2.0,1.35)):
    o=cil(.26,.5,(x,y,.25),mac,.03,32,r2=.33); o.parent=pl
    for k in range(70): a=R.random()*6.28; r=R.random()*.28; o=cil(.012,.7,(x+r*math.cos(a),y+r*math.sin(a),.8),ver,0,5,(-.7*r*math.sin(a)*2,.7*r*math.cos(a)*2,0),r2=.006); o.parent=pl; o=esf(.035,(x+1.75*r*math.cos(a),y+1.75*r*math.sin(a),1.17),lil,2,(1,1,2.4)); o.parent=pl
agua=vidrio('#dcebf2',.45); g0=esf(.05,(0,0,-20),agua,3); GT=[(copia(g0,(0,0,-20),esc=R.uniform(.5,1.2)),R.uniform(-2.3,2.1),R.uniform(-1.7,1.2),R.random()) for _ in range(150)]
luz('SUN',(-5,-5,8),(0,0,0),3.6,.03,'#fff0db'); luz('AREA',(6,-3,5),(0,0,0),260,3,'#dfeaff')
cam=camara(48)
def f(t):
    ex=1-sm(tramo(t,.76,.9))
    for i,(o,z,a) in enumerate(C):
        x=1 if a<0 else tramo(t,a,a+.13); k=sal(x); o.location=(0,0,z+ex*.42*i-ex*1.0+3.2*(1-k)); h=x<=0; o.hide_render=h; [setattr(c,'hide_render',h) for c in o.children]
    for q,i,j in T: x=tramo(t,.7+.012*(i+j),.79+.012*(i+j)); q.location.z=1.8*(1-sal(x)); q.hide_render=x<=0
    x=sal(tramo(t,.86,.95)); 
    for q in pet: q.hide_render=x<=0; q.scale=(1,1,max(.001,x)); q.location.z=.45+.45*x
    pl.location=(0,0,.85+1.5*(1-x)); [setattr(c,'hide_render',x<=0) for c in pl.children]
    for o,px,py,q in GT: y=tramo(t,.9+.06*q,.94+.06*q); o.hide_render=y<=0; o.location=(px,py,.86+2.5*(1-y)); e=1 if y<1 else .8; b_=o['e'] if 'e' in o else o.scale[0]; o['e']=b_; o.scale=(b_*(1 if y<1 else 1.5),b_*(1 if y<1 else 1.5),b_*(1.5 if y<1 else .4))
    u=sm(t); a=-2.05+.75*u; r=9.4-1.2*u; pon_cam(cam,(r*math.cos(a),r*math.sin(a),4.0+1.0*u),mez((-.5,0,.5),(-.55,0,.6),u))
corre('terraza',f)
