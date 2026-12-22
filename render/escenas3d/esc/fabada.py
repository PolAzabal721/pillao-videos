import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.05,.04,.035),1)
cubo((14,14,.2),(0,0,-.1),madera('#3b2414','#6a4426',.55,0,1.6),0)
tela=mat('#2f5a7a',.9,bump=(60,.5),ruido=(40,'#3d6c8f',.3)); cubo((3.9,3.9,.03),(.1,-.1,.012),tela,.01,(0,0,.5))
bar=mat('#8a3a1d',.32,capa=.7,ruido=(3,'#a14a25',.25)); den=bar
torno([(0,.06),(1.0,.06),(1.28,.2),(1.46,.55),(1.5,.8),(1.56,.86),(1.52,.9),(1.42,.84),(1.36,.55),(1.18,.27),(.95,.16),(0,.14)],bar)
for a in (.4,.4+math.pi): 
    o=toro(.24,.075,(1.55*math.cos(a),1.55*math.sin(a),.66),bar,(0,0,a),32,12); o.scale=(1,1,.8)
cal=mat('#c96a1e',.12,trans=.25,sss=.2,capa=.9,ruido=(2.5,'#a84a12',.25)); caldo=cil(1,.02,(0,0,.2),cal,0,96)
fab=mat('#efe0c2',.35,sss=.35,capa=.35,ruido=(3,'#e4c99c',.25)); 
def faba():
    o=esf(1,(0,0,-6),fab,4)
    for v in o.data.vertices:
        x,y,z=v.co; v.co=Vector((x*.17,y*.092+.05*(x*x)-.02,z*.075))
    return o
fb=[faba()]
def rod(c1,c2,esc,r,h,cap=.45):
    m=mat(c1,.35,sss=.08,capa=cap,ruido=(esc,c2,.05),bump=(18,.5)); o=cil(r,h,(0,0,-6),m,.03,48); deforma(o,.02,5); return o
ch=rod('#a3200f','#e07a50',7,.2,.1); mo=rod('#1c1210','#5a4034',9,.21,.12); toc=cubo((.42,.26,.15),(0,0,-6),mat('#f1d3b4',.3,sss=.4,capa=.6,ruido=(3,'#d98f78',.08,(1,1,7))),.05)
R.seed(4); IT=[]
for i in range(330):
    a=R.uniform(0,6.283); r=1.24*math.sqrt(R.random()); IT.append((copia(fb[0],(0,0,-6),esc=R.uniform(.9,1.2)),(r*math.cos(a),r*math.sin(a),R.uniform(.72,.86)-.05*(r>1.1)),.12+.45*i/330,(R.uniform(-.5,.5),R.uniform(-.5,.5),R.random()*6)))
for i,(o,x,y,g) in enumerate([(ch,-.5,.35,.3),(ch,.45,.55,1),(ch,-.15,-.55,2),(ch,.75,-.1,0),(mo,-.75,-.25,.5),(mo,.15,.1,1.5),(mo,.35,-.75,.2),(toc,-.2,.8,.4),(toc,.8,-.55,2)]):
    IT.append((copia(o,(0,0,-6)),(x,y,.9),.58+.03*i,(R.uniform(-.25,.25),R.uniform(-.25,.25),g)))
for o,d,a,g in IT: o['r']=g
per=mat('#3f7a2a',.6); hoj=cubo((.05,.03,.004),(0,0,-6),per,0); PE=[]
for i in range(90): a=R.uniform(0,6.283); r=1.1*math.sqrt(R.random()); PE.append((copia(hoj,(0,0,-6),(R.random(),R.random(),R.random()*6),R.uniform(.5,1.2)),(r*math.cos(a),r*math.sin(a),R.uniform(.88,.95)),R.random()))
# vapor suave
luz('AREA',(-3,2.6,4),(0,0,.5),430,2,'#ffe2bf'); luz('AREA',(4,1.5,2.5),(0,0,.4),90,3,'#c9dcff'); luz('AREA',(0,-4,2.6),(0,0,.5),70,3,'#ffe9d5')
cam=camara(55,4)
def f(t):
    k=sm(tramo(t,.0,.5)); z=.17+.62*k; r=.97+.42*min(1,(z-.17)/.45); caldo.location.z=z; caldo.scale=(r,r,1)
    for o,d,a,g in IT: cae(o,d,t,a,a+.12,3)
    for o,d,q in PE:
        a=.86+.08*q; x=tramo(t,a,a+.06); o.hide_render=x<=0; o.location=(d[0],d[1],d[2]+1.5*(1-x))
    u=sm(t); a=-1.9+.8*u; r=5.6-1.5*u; pon_cam(cam,(r*math.cos(a),r*math.sin(a),2.7+1.0*u),(-.3,0,.55),(0,-.3,.8))
corre('fabada',f)
