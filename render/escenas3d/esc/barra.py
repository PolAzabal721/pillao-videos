import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.015,.016,.018),1)
gom=mat('#17181a',.75,ruido=(60,'#3b3d40',.06),bump=(50,.3)); cubo((20,14,.2),(0,0,-.1),gom,0); cubo((20,.3,8),(0,4,4),mat('#23262a',.8,bump=(3,.4),ruido=(1.2,'#2d3136',.3)),0)
cr=mat('#c9ccd1',.16,metal=1); am=mat('#f5c400',.45,capa=.2); nd=mat('#1d1e20',.5,capa=.15,bump=(40,.15))
eje=(0,math.pi/2,0); Z=1.13; cil(.07,7.4,(0,0,Z),cr,.01,32,eje)
for sg in (-1,1): cil(.115,1.7,(sg*2.95,0,Z),cr,.012,40,eje); cil(.15,.09,(sg*2.07,0,Z),cr,.02,40,eje)
def disco(r,g,m,x):
    o=torno([(.12,-g/2),(.42,-g/2),(.46,-g*.28),(r*.72,-g*.28),(r*.78,-g/2),(r*.97,-g/2),(r,-g*.35),(r,g*.35),(r*.97,g/2),(r*.78,g/2),(r*.72,g*.28),(.46,g*.28),(.42,g/2),(.12,g/2),(.12,-g/2)],m); o.rotation_euler=(0,math.pi/2,0)
    a=cil(.2,g*1.04,(0,0,0),cr,.01,40); a.parent=o
    for k in (0,1): t=toro(r*.6,.012,(0,0,(1 if k else -1)*g*.29),cr if m is nd else nd,(0,0,0),80,8); t.parent=o
    return o
PL=[]
for i,(r,g,m) in enumerate([(1.13,.3,nd),(1.13,.26,am),(1.13,.22,nd),(.85,.18,am)]):
    x=2.2+sum(q[1] for q in [(1.13,.3),(1.13,.26),(1.13,.22),(.85,.18)][:i])+g/2+.02*i
    for sg in (-1,1): PL.append((disco(r,g,m,x),sg,x,.06+.17*i))
cie=[]
for sg in (-1,1): o=torno([(.12,-.09),(.24,-.09),(.26,-.05),(.26,.05),(.24,.09),(.12,.09),(.12,-.09)],mat('#d3231c',.35,capa=.4)); o.rotation_euler=(0,math.pi/2,0); cie.append((o,sg))
# magnesio en el aire
pv=mat('#ffffff',.9); g0=esf(.012,(0,0,-9),pv,1); R.seed(1); PV=[(copia(g0,(0,0,-9),esc=R.uniform(.4,1.5)),R.uniform(-4,4),R.uniform(-1.6,1.2),R.random(),R.random()) for _ in range(420)]
luz('AREA',(-4,-2.5,5.5),(0,0,1),700,1.2,'#fff3dc'); a=luz('AREA',(5,2.6,3.5),(0,0,1.2),520,1.4,'#ffcf33'); luz('AREA',(-5,3,2.5),(0,0,1),260,1.5,'#9db9ff')
cam=camara(42,3.5)
def f(t):
    for o,sg,x,a in PL: k=sal(tramo(t,a,a+.16)); o.hide_render=tramo(t,a,a+.16)<=0; [setattr(c,'hide_render',o.hide_render) for c in o.children]; o.location=(sg*(x+3.6*(1-k)),0,Z); o.rotation_euler=(0,math.pi/2,0) ; o.rotation_euler.rotate_axis('Z',6*(1-k)*sg)
    k=sal(tramo(t,.76,.88))
    for o,sg in cie: o.location=(sg*(3.35+3*(1-k)),0,Z); o.hide_render=k<=0
    x=tramo(t,.86,1); dz=0
    for o,px,py,q,w in PV: o.hide_render=x<=0; o.location=(px+x*(w-.5),py,.05+(q*2.2)*math.sin(min(1,x*1.1)*1.6))
    u=sm(t); a=-2.35+1.15*u; r=6.6-.4*u; pon_cam(cam,(r*math.cos(a),r*math.sin(a),1.0+.9*u),mez((-1.6,0,1.0),(.5,0,.95),u),mez((-2.4,-.2,1.1),(1.6,-.6,1.1),u))
corre('barra',f)
