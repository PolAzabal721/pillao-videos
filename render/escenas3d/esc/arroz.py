import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.07,.075,.08),1)
modo=os.environ.get('MODO','arroz')
if modo=='arroz': cubo((16,16,.2),(0,0,-.1),mat('#1f3b4d',.55,ruido=(2,'#2b5068',.2),bump=(30,.15)),0)
else: cubo((16,16,.2),(0,0,-.1),madera('#c9a677','#e2c79c',.6,0,1.2,0),0)
hie=mat('#1c1b1a',.38,metal=1,ruido=(6,'#3a3836',.2)) if modo=='arroz' else mat('#b9bcc0',.25,metal=1)
torno([(0,.05),(1.5,.05),(1.72,.3),(1.78,.32),(1.76,.35),(1.7,.33),(1.46,.09),(0,.09)],hie)
asa=mat('#b3261e',.4) if modo=='arroz' else hie
for a in (.7,.7+math.pi): o=toro(.24,.05,(1.86*math.cos(a),1.86*math.sin(a),.34),asa,(0,0,a),32,12)
cal=mat('#c4641c',.15,capa=.9,ruido=(3,'#8f3c0e',.25)) if modo=='arroz' else mat('#7a4014',.2,capa=.8,ruido=(3,'#4d230a',.25))
caldo=cil(1,.02,(0,0,.1),cal,0,96)
R.seed(6); G=[]
if modo=='arroz':
    ga=[mat(c,.35,sss=.3,capa=.35) for c in ('#eebb4e','#e6a23a','#f3cf7c')]; gr=[esf(.03,(0,0,-6),m,2,(2.1,.85,.8)) for m in ga]; n=8500
    for i in range(n):
        a=R.uniform(0,6.283); r=1.56*math.sqrt(R.random()); o=R.choice(gr).copy(); bpy.context.collection.objects.link(o); o.rotation_euler=(R.uniform(-.5,.5),R.uniform(-.5,.5),R.random()*6); G.append((o,(r*math.cos(a),r*math.sin(a),R.uniform(.2,.335)),R.random()))
else:
    ga=[mat(c,.35,sss=.2,capa=.35) for c in ('#b8691f','#9c4f14','#d08a35')]; base=[]
    for m in ga:
        cu=bpy.data.curves.new('f','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.017; cu.bevel_resolution=2; sp=cu.splines.new('POLY'); sp.points.add(6)
        for i in range(7): x=i/6-.5; sp.points[i].co=(x*.3,.13*x*x,.03*math.sin(i),1)
        cu.materials.append(m); o=bpy.data.objects.new('f',cu); bpy.context.collection.objects.link(o); o.location=(0,0,-6); base.append(o)
    for i in range(2600):
        a=R.uniform(0,6.283); r=1.52*math.sqrt(R.random()); o=R.choice(base).copy(); bpy.context.collection.objects.link(o); o.rotation_euler=(R.uniform(-.9,.9),R.uniform(-.9,.9),R.random()*6); G.append((o,(r*math.cos(a),r*math.sin(a),R.uniform(.2,.36)),R.random()))
# mejillones
neg=mat('#11131c',.2,capa=.9,ruido=(4,'#2b2f45',.2,(1,5,1))); nac=mat('#cfd3e2',.2,capa=1); car=mat('#e8812a',.35,sss=.4,capa=.7)
def valva():
    o=esf(1,(0,0,0),neg,4)
    for v in o.data.vertices: x,y,z=v.co; k=.62+.38*x; v.co=Vector((x*.3,y*.155*k,(z*.1 if z<0 else z*.02)))
    n=esf(1,(0,0,.006),nac,3)
    for v in n.data.vertices: x,y,z=v.co; k=.62+.38*x; v.co=Vector((x*.27,y*.13*k,z*.012))
    n.parent=o; return o
def mejillon(carne=True):
    e=bpy.data.objects.new('m',None); bpy.context.collection.objects.link(e); a=valva(); a.parent=e; a.rotation_euler=(-.35,0,0); b=valva(); b.parent=e; b.location=(0,.13,.09); b.rotation_euler=(1.0,0,0)
    c=esf(.12,(.03,0,.045),car,3,(1.35,.62,.4)); deforma(c,.02,8); c.parent=e; return e
IT=[]
N=9 if modo=='arroz' else 8
for i in range(N): a=6.283*i/N+.2; r=1.18; e=mejillon(); IT.append((e,(r*math.cos(a),r*math.sin(a),.4),.5+.025*i,(0,0,a+R.uniform(-.4,.4))))
rojo=mat('#c4311a',.28,sss=.15,capa=.7,ruido=(5,'#e2592e',.25),bump=(18,.35))
def pinza(sg):
    e=bpy.data.objects.new('p',None); bpy.context.collection.objects.link(e)
    a=esf(1,(0,0,0),rojo,4)
    for v in a.data.vertices: x,y,z=v.co; k=1 if x<0 else 1-.62*x; v.co=Vector((x*.42,y*.2*k-.03*max(0,x)*sg,z*.13*k))
    b=esf(1,(.2,.17*sg,0),rojo,4)
    for v in b.data.vertices: x,y,z=v.co; k=1-.45*max(0,x); v.co=Vector((x*.26,y*.075*k-.11*x*x*sg,z*.08*k))
    c=cil(.075,.34,(-.52,-.02,0),rojo,.02,20,(0,math.pi/2,0)); d=esf(.1,(-.72,-.03,0),rojo,3,(1.1,1,.9))
    for o in (a,b,c,d): o.parent=e
    return e
def cola():
    e=bpy.data.objects.new('c',None); bpy.context.collection.objects.link(e)
    for k in range(6): o=esf(.2-.018*k,(.15*k,0,.03),rojo,3,(.62,1,.72)); o.parent=e
    for k in (-1,0,1): o=esf(.14,(.98,.13*k,.0),rojo,3,(1.2,.55,.16),(0,0,.45*k)); o.parent=e
    bl=mat('#fbe9dd',.3,sss=.4,capa=.6); o=esf(.16,(-.1,0,.03),bl,3,(.5,1,.7)); o.parent=e; return e
if modo=='arroz':
    IT+=[(pinza(1),(.15,.28,.47),.72,(0,.05,.5)),(pinza(-1),(-.35,-.25,.47),.76,(0,.05,3.5)),(cola(),(-.55,.5,.44),.8,(0,0,2.4))]
else:
    gam=mat('#e2714a',.3,sss=.3,capa=.6,ruido=(4,'#f2a07a',.2))
    for i,(x,y,g) in enumerate([(.0,.35,.4),(.45,-.2,2.6),(-.45,-.15,4.4),(.05,-.55,1.2)]):
        e=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(e)
        for k in range(9): a=k*.3; o=esf(.115-.007*k,(.23*math.cos(a),.23*math.sin(a),0),gam,3,(1,.95,.85)); o.parent=e
        for k in (-.3,.3): o=esf(.09,(.26*math.cos(3.3+.1)+.0,.26*math.sin(3.3)-.05,0),gam,2,(.5,1.4,.2),(0,0,k)); o.parent=e
        IT.append((e,(x,y,.45),.72+.04*i,(.1,.1,g)))
gui=mat('#5fa02c',.4,sss=.2,capa=.4); gg=esf(.05,(0,0,-6),gui,2); pim=mat('#b81f12',.3,sss=.2,capa=.5); pp=cubo((.5,.1,.03),(0,0,-6),pim,.012)
if modo=='arroz':
    for i in range(34): a=R.uniform(0,6.283); r=1.4*math.sqrt(R.random()); IT.append((copia(gg,(0,0,-6)),(r*math.cos(a),r*math.sin(a),.36),.42+.004*i,(0,0,0)))
    for i in range(9): a=R.uniform(0,6.283); r=.35+.7*R.random(); IT.append((copia(pp,(0,0,-6)),(r*math.cos(a),r*math.sin(a),.365),.45+.01*i,(0,0,R.random()*6)))
else:
    al=mat('#f6efce',.3,sss=.4,capa=.5); torno([(0,.02),(.3,.02),(.36,.2),(.33,.2),(.28,.06),(0,.06)],mat('#26455c',.2,capa=.8),(2.35,-.9,0)); o=esf(.3,(2.35,-.9,.13),al,4,(1,1,.4)); deforma(o,.05,4)
lim=mat('#f2c81e',.35,sss=.25,capa=.4,bump=(40,.3)); pul=mat('#f7e27a',.2,sss=.5,capa=.6,ruido=(9,'#fff3b0',.2))
for i,(x,y,g) in enumerate([(1.28,-.75,.6),(-1.15,1.0,2.6)]):
    e=bpy.data.objects.new('l',None); bpy.context.collection.objects.link(e); o=esf(.24,(0,0,0),lim,4,(1.25,1,1))
    for v in o.data.vertices: v.co.z=min(v.co.z,.0)
    k=cil(.225,.012,(0,0,.002),pul,0,40); k.scale=(1.25,1,1); o.parent=e; k.parent=e; IT.append((e,(x,y,.52),.86+.04*i,(.5,.35,g)))
for o,d,a,g in IT: o['r']=g
def oculta(o,h):
    o.hide_render=h
    for c in o.children: oculta(c,h)
luz('AREA',(-3.2,2.8,4),(0,0,.3),520,1.8,'#ffe9cc'); luz('AREA',(4,1.5,2.6),(0,0,.3),110,3,'#cfe0ff'); luz('AREA',(0,-4.5,3),(0,0,.3),80,3)
cam=camara(52,4.5)
def f(t):
    z=.1+.17*sm(tramo(t,0,.35)); caldo.location.z=z; r=1.47+.2*(z-.1)/.17; caldo.scale=(r,r,1)
    for o,d,q in G:
        a=.05+.38*q; x=tramo(t,a,a+.07); o.hide_render=x<=0; o.location=(d[0],d[1],d[2]+2.2*(1-x*x))
    for o,d,a,g in IT: cae(o,d,t,a,a+.12,3); oculta(o,o.hide_render)
    u=sm(t); a=-1.2-.9*u if modo=='arroz' else -2.2+1.0*u; r=5.9-1.6*u; h=2.3+1.7*u if modo=='arroz' else 4.6-1.0*u; pon_cam(cam,(r*math.cos(a),r*math.sin(a),h),(-.35,0,.2),(0,-.3,.35))
corre(modo if modo=='arroz' else 'fideua',f)
