import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.6,.6,.62),.5)
par=mat('#5f6f62',.8,ruido=(1,'#66776a',.4)); cubo((18,.2,8),(0,1.6,4),par,0); cubo((18,9,.2),(0,-2.8,-.1),madera('#b08a60','#cfab7f',.4,0,1,.2),0); cubo((18,.06,.2),(0,1.47,.1),mat('#f0ede6',.5),.01)
ro=madera('#c18f55','#ddb27a',.42,0,1.8,.2); rv=madera('#c18f55','#ddb27a',.42,2,1.8,.2); osc=mat('#33403a',.45,capa=.2); lat=mat('#c89b4a',.2,metal=1)
W_,H_,P=4.2,3.0,.5; X0=.7; Y=1.2; P1=[]
def pz(d,loc,m,de,a,rot=(0,0,0)): P1.append((cubo(d,loc,m,.008),loc,de,a,rot))
for i,x in enumerate((-2.1,-.7,.7,2.1)): pz((.05,P,H_),(X0+x,Y,H_/2+.1),rv,(x*1.2,-3.6,0),.03+.03*i,(0,0,.8*(1 if x>0 else -1)))
pz((W_+.05,P,.05),(X0,Y,.125),ro,(0,-3,0),.0); pz((W_+.05,P,.05),(X0,Y,H_+.12),ro,(0,0,2.6),.2)
bald=[(-1.4,.95),(-1.4,1.65),(-1.4,2.35),(0,1.3),(0,2.05),(1.4,.95),(1.4,1.95),(1.4,2.5)]
for i,(x,z) in enumerate(bald): pz((1.35,P-.03,.04),(X0+x,Y,z),ro,(0,-3.2,.4),.24+.025*i,(.7,0,0))
pz((W_,.02,H_),(X0,Y+.24,H_/2+.1),mat('#d9b98c',.6),(0,0,3.4),.46)
for i,(x,z,w,h) in enumerate([(-1.4,.55,1.33,.74),(1.4,.35,1.33,.36),(1.4,.73,1.33,.36),(0,.68,1.33,1.1)]): 
    pz((w,.03,h),(X0+x,Y-P/2-.005,z),osc,(0,-2.6,0),.52+.035*i,(-.5,0,0)); pz((.3,.03,.025),(X0+x,Y-P/2-.04,z+h/2-.09),lat,(0,-2.6,0),.6+.03*i)
# objetos
R.seed(12); cols=['#b5533a','#26455c','#e0c9a0','#6d7f5a','#8c2f39','#d9a441','#efe9dc','#30302e']; OB=[]
def libros(x0,z,n,a):
    x=x0
    for i in range(n): w=R.uniform(.05,.1); h=R.uniform(.3,.46); o=cubo((w,.28,h),(0,0,0),mat(R.choice(cols),.7),.006); OB.append((o,(x+w/2,Y-.02,z+h/2+.025),a+.008*i)); x+=w+.004
libros(X0-2.0,1.67,10,.7); libros(X0+.85,.97,11,.74); libros(X0-.6,2.07,7,.78)
cer=[mat(c,.5) for c in ('#e9e3d8','#c76b3b','#7d9a91')]
for i,(x,z,k) in enumerate([(X0-.95,.97,0),(X0+1.7,2.52,1),(X0+.35,2.07,2),(X0-1.2,2.37,1),(X0+1.05,1.97,0)]):
    e=[.9,1.1,.8,1,1.2][i]; o=torno([(0,0),(.1*e,0),(.17*e,.12*e),(.14*e,.26*e),(.06*e,.34*e),(.07*e,.4*e),(.05*e,.4*e),(0,.3*e)],cer[k]); OB.append((o,(x,Y,z),.8+.02*i))
o=esf(.2,(0,0,0),lat,3); OB.append((o,(X0+0,Y,1.52),.88))
# banco con virutas
vir=mat('#e6c28f',.6); R.seed(4)
for i in range(46):
    x=R.uniform(-3.6,2.6); y=R.uniform(-1.9,.2); cu=bpy.data.curves.new('v','CURVE'); cu.dimensions='3D'; cu.extrude=.035; cu.bevel_depth=.003; sp=cu.splines.new('POLY'); n=22; sp.points.add(n-1); r0=R.uniform(.04,.09)
    for k in range(n): a=k*.42; sp.points[k].co=(r0*(1-.02*k)*math.cos(a),k*.004,r0*(1-.02*k)*math.sin(a)+r0,1)
    cu.materials.append(vir); o=bpy.data.objects.new('v',cu); bpy.context.collection.objects.link(o); o.location=(x,y,.01); o.rotation_euler=(0,0,R.random()*6)
luz('AREA',(-4.5,-3.5,4.8),(.5,1,1.4),620,1.6,'#ffeccf'); luz('AREA',(5,-3.5,3.2),(.7,1,1.4),240,2.5,'#dfe9ff')
cam=camara(38)
def f(t):
    for o,l,d,a,r in P1: k=sal(tramo(t,a,a+.17)); q=1-k; o.location=(l[0]+d[0]*q,l[1]+d[1]*q,l[2]+d[2]*q); o.rotation_euler=(r[0]*q,r[1]*q,r[2]*q)
    for o,l,a in OB: x=tramo(t,a,a+.09); o.hide_render=x<=0; o.location=(l[0],l[1]-1.2*(1-sal(x)),l[2])
    u=sm(t); pon_cam(cam,mez((-3.2,-6.9,2.7),(-.6,-6.5,2.1),u),mez((.1,.6,1.3),(-.05,1,1.55),u))
corre('mueble',f)
