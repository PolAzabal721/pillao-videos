import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.78,.8,.84),.55)
cubo((60,60,.2),(0,0,-.5),mat('#dfe3e8',.9),0)
cubo((8.4,6.4,.3),(0,0,-.15),mat('#8f8b86',.9,bump=(8,.4)),.02)
par=madera('#c0905c','#ddb583',.45,1,1.5,.1); bal=mat('#e9e7e2',.2,capa=.5); balo=mat('#50646e',.25,capa=.5); TB=[]
for i in range(26):
    for j in range(5):
        x=-4.0+i*.31; y=-2.4+j*1.22+(.4 if i%2 else 0)
        if x>1.35 and y>-.1: continue
        if y>2.55: continue
        TB.append((cubo((.3,1.2,.04),(x,y,.02),par,.004),.02+.18*(i/26)))
for i in range(6):
    for j in range(7): TB.append((cubo((.42,.42,.04),(1.62+i*.43,.25+j*.43,.022),bal if (i+j)%2 else balo,.004),.14+.01*(i+j)))
pared=mat('#f6f3ee',.75); PW=[]
def muro(x,y,w,p,h=2.5,a=.2): PW.append((cubo((w,p,1),(x,y,.5),pared,.004),h,a))
muro(0,3.1,8.4,.16,2.5,.2); muro(-4.12,0,.16,6.4,2.5,.23); muro(1.4,1.65,.12,2.9,2.5,.28); muro(2.3,.12,1.7,.12,2.5,.31); muro(-1.3,2.2,.12,1.8,2.5,.34); muro(4.12,1.6,.16,3.1,1.1,.3); muro(4.12,-1.6,.16,3.0,.5,.33); muro(-1.5,-3.12,5.2,.16,.5,.36)
F=[]
def g(ps,dst,a):
    e=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(e)
    for o in ps: o.parent=e
    F.append((e,dst,a))
tel=mat('#3f6f8f',.9,bump=(50,.3)); cre=mat('#ece4d6',.9,bump=(50,.3)); nog=madera('#6b4022','#8f5a34',.45,0,3); bl=mat('#fafafa',.3,capa=.4); neg=mat('#1b1c1e',.4); pla=mat('#4d8a4a',.6); lat=mat('#c89b4a',.25,metal=1); mos=mat('#d99a2b',.85,bump=(50,.3))
g([cubo((2.1,.85,.32),(0,0,.28),tel,.06),cubo((2.1,.24,.6),(0,.36,.52),tel,.08),cubo((.24,.85,.45),(-1.05,0,.4),tel,.07),cubo((.24,.85,.45),(1.05,0,.4),tel,.07),cubo((.45,.18,.4),(-.6,.18,.62),mos,.08,(.3,0,.2)),cubo((.45,.18,.4),(.55,.18,.62),cre,.08,(.3,0,-.2))],(-2.7,-.1,.04),.44)
g([cubo((2.9,2.0,.02),(0,0,.01),cre,.004)],(-2.6,-1.35,.045),.42)
g([cil(.5,.05,(0,0,.38),nog,.01),cil(.03,.38,(.25,.2,.19),neg,0,12),cil(.03,.38,(-.25,.2,.19),neg,0,12),cil(.03,.38,(0,-.3,.19),neg,0,12)],(-2.6,-1.35,.06),.48)
g([cubo((1.9,.4,.42),(0,0,.3),nog,.01),cubo((1.35,.04,.78),(0,0,.95),neg,.01)],(-2.6,-2.75,.04),.51)
g([cubo((1.9,2.05,.3),(0,0,.22),nog,.03),cubo((1.8,1.95,.22),(0,0,.45),bl,.07),cubo((1.84,1.3,.12),(0,-.34,.54),tel,.05),cubo((.7,.42,.16),(-.44,.72,.62),bl,.07),cubo((.7,.42,.16),(.44,.72,.62),bl,.07),cubo((1.95,.1,.95),(0,1.03,.5),cre,.04)],(-2.75,1.85,.04),.55)
g([cubo((.7,.6,2.0),(0,0,1.0),bl,.01),cubo((.7,.62,.9),(.75,0,.45),bl,.01),cubo((.7,.62,.9),(1.5,0,.45),bl,.01),cubo((1.5,.66,.05),(1.12,0,.93),nog,.01),cubo((.5,.4,.02),(1.45,0,.965),neg,.003)],(-.55,2.68,.04),.6)
g([cil(.62,.06,(0,0,.74),nog,.015),cil(.07,.72,(0,0,.37),neg,0,20),cil(.35,.03,(0,0,.02),neg,0)]+[o for a in range(4) for o in (cil(.23,.06,(.95*math.cos(a*1.57+.5),.95*math.sin(a*1.57+.5),.44),mos if a%2 else cre,.02),cil(.03,.42,(.95*math.cos(a*1.57+.5),.95*math.sin(a*1.57+.5),.21),neg,0,10))],(1.2,-1.6,.04),.66)
g([cubo((.8,1.65,.5),(0,0,.25),bl,.12),cubo((.62,1.42,.05),(0,0,.49),mat('#8fc3cf',.05,capa=1),.05)],(3.55,2.05,.05),.7)
g([cubo((.9,.45,.5),(0,0,.62),nog,.01),cubo((.94,.48,.04),(0,0,.89),bl,.01),cil(.2,.1,(0,0,.95),bl,.03),cil(.34,.02,(0,.2,1.55),mat('#dfe8ee',.02,metal=1),0,48,(math.pi/2,0,0))],(2.25,2.8,.05),.73)
g([cil(.2,.38,(0,0,.2),bl,.05),cubo((.42,.2,.72),(0,.28,.36),bl,.04)],(1.85,1.05,.05),.76)
def planta():
    p=[cil(.17,.32,(0,0,.16),mat('#c66d3f',.7),.02,24,r2=.21)]
    for k in range(11): a=k*2.4; o=esf(.3,(.2*math.cos(a),.2*math.sin(a),.55+.055*k),pla,2,(1,.32,.07),(0,-.75,a)); p.append(o)
    return p
g(planta(),(-3.75,-2.55,.04),.8); g(planta(),(3.65,-2.6,.04),.83)
sol=luz('SUN',(-5,-6,9),(0,0,0),3.4,.04,'#fff0db'); luz('AREA',(6,-3,7),(0,0,0),260,4,'#e3ecff')
cam=camara(62)
def f(t):
    for o,a in TB: x=tramo(t,a,a+.07); o.hide_render=x<=0; o.location.z=(.02)+1.5*(1-sal(x))
    for o,h,a in PW: k=sal(tramo(t,a,a+.16)); o.hide_render=k<=0; o.scale=(1,1,max(.001,h*k)); o.location.z=h*k/2
    for e,d,a in F: x=tramo(t,a,a+.12); e.location=(d[0],d[1],d[2]+3*(1-bote(x))); [setattr(c,'hide_render',x<=0) for c in e.children]
    u=sm(t); a=-1.05-.7*u; r=20.5-1.7*u; pon_cam(cam,(r*math.cos(a)*.78,r*math.sin(a)*.78,12.0+1.0*u),(-.9,-.3,.2))
corre('piso',f)
