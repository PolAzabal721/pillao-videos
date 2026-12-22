import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
import bmesh
s=nueva((.035,.045,.05),1)
cubo((14,14,.2),(0,0,-.1),madera('#2c1a10','#4a2e1b',.5,0,2),0)
plato=torno([(0,0),(1.5,0),(1.62,.05),(1.66,.17),(1.6,.19),(1.52,.11),(0,.1)],madera('#a8713f','#c99a62',.55,0,3,0)); 
# patata
pat=mat('#e8c56a',.45,sss=.25,capa=.25,ruido=(6,'#f1d88c',.2),bump=(14,.3))
P=[];R.seed(3)
def sitio(rmax,mind,L):
    for _ in range(4000):
        a=R.uniform(0,6.283); r=rmax*math.sqrt(R.random()); p=(r*math.cos(a),r*math.sin(a))
        if all((p[0]-q[0])**2+(p[1]-q[1])**2>mind**2 for q in L): L.append(p); return p
L=[]
for i in range(17):
    p=sitio(1.22,.44,L)
    if not p: break
    o=cil(R.uniform(.25,.31),.09,(0,0,0),pat,.025,40); o['r']=(R.uniform(-.09,.09),R.uniform(-.09,.09),R.uniform(0,6)); P.append((o,(p[0],p[1],.16+R.uniform(0,.03))))
# rodaja de pulpo: centro blanco, piel granate, ventosas
def matp():
    m=mat('#ffffff',.32,sss=.18,capa=.55,bump=(22,.25)); nt=m.node_tree; p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0])
    cx=nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(sx.outputs[0],cx.inputs[0]); nt.links.new(sx.outputs[1],cx.inputs[1])
    ln=nt.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; nt.links.new(cx.outputs[0],ln.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(*hexc('#f7ece2'),1); e[1].position=.235; e[1].color=(*hexc('#6b1f2e'),1)
    k=e.new(.165); k.color=(*hexc('#f0dcd2'),1); k=e.new(.2); k.color=(*hexc('#b5545c'),1)
    nt.links.new(ln.outputs['Value'],r.inputs[0]); nt.links.new(r.outputs[0],p.inputs['Base Color']); return m
mp=matp(); vent=mat('#e9c6bd',.4,sss=.2,capa=.4)
def rodaja():
    bm=bmesh.new(); n=36; ang=[2*math.pi*i/n for i in range(n)]; f=[1+.05*math.sin(3*a+R.random()*6)+.03*math.sin(7*a) for a in ang]
    capas=[(.0,.86),(.02,.98),(.07,1.0),(.12,.98),(.145,.88)]; vs=[]
    for z,k in capas: vs.append([bm.verts.new((.215*k*f[i]*math.cos(a),.215*k*f[i]*math.sin(a),z)) for i,a in enumerate(ang)])
    for q in range(len(capas)-1):
        for i in range(n): bm.faces.new((vs[q][i],vs[q][(i+1)%n],vs[q+1][(i+1)%n],vs[q+1][i]))
    c=bm.verts.new((0,0,.15)); [bm.faces.new((vs[-1][i],vs[-1][(i+1)%n],c)) for i in range(n)]
    me=bpy.data.meshes.new('p'); bm.to_mesh(me); o=obj(me,mp); 
    for k in range(4):
        a=-.55+k*.36; v=toro(.036,.017,(.222*math.cos(a),.222*math.sin(a),.075),vent,(0,math.pi/2,a),18,8); v.rotation_euler=(math.pi/2,0,a+math.pi/2); v.parent=o
    return o
Q=[];L2=[]
for i in range(30):
    p=sitio(1.16,.36,L2)
    if not p: break
    o=rodaja(); e=R.uniform(.85,1.15); o.scale=(e,e,e); o['r']=(R.uniform(-.28,.28),R.uniform(-.28,.28),R.uniform(0,6)); Q.append((o,(p[0],p[1],.235+R.uniform(0,.05))))
# pimentón y sal
pm=mat('#a3210f',.8); sl=mat('#ffffff',.2,trans=.4); gran=esf(.0055,(0,0,-5),pm,1); cris=cubo((.028,.028,.024),(0,0,-5),sl,.003)
Z=[]
for i in range(4200):
    a=R.uniform(0,6.283); r=1.25*math.sqrt(R.random()); Z.append((copia(gran,(0,0,-5),esc=R.uniform(.6,1.7)),(r*math.cos(a),r*math.sin(a),R.uniform(.375,.4)),R.random()))
for i in range(130):
    a=R.uniform(0,6.283); r=1.2*math.sqrt(R.random()); Z.append((copia(cris,(0,0,-5),(R.random()*3,R.random()*3,0)),(r*math.cos(a),r*math.sin(a),R.uniform(.4,.43)),R.random()))
# aceite: hilo que cae
ac=mat('#d9a514',.02,trans=.85,ior=1.47,capa=1); hilo=cil(.022,3,(0,0,1.9),ac,0,16)
gota=[esf(.045,(0,0,-5),ac,3,(1,1,.25)) for _ in range(26)]; GP=[]
for g in gota:
    a=R.uniform(0,6.283); r=1.3*math.sqrt(R.random()); GP.append((r*math.cos(a),r*math.sin(a),.385 if r<1.1 else .13))
luz('AREA',(-3,3,4),(0,0,0),420,2.2,'#ffe9cf'); luz('AREA',(4,1,2.4),(0,0,0),120,3,'#bcd7ff'); luz('AREA',(0,-4,3),(0,0,0),60,3)
cam=camara(55,4)
def f(t):
    for i,(o,d) in enumerate(P): a=.0+.16*i/17; cae(o,d,t,a-.08,a+.1,2.6)
    for i,(o,d) in enumerate(Q): a=.2+.34*i/len(Q); cae(o,d,t,a,a+.13,3)
    for o,d,k in Z:
        a=.6+.2*k; x=tramo(t,a,a+.08); o.hide_render=x<=0; o.location=(d[0],d[1],d[2]+1.6*(1-x))
    x=tramo(t,.8,.96); hilo.hide_render=not(0<x<1); hilo.location=(.85*math.cos(x*9),.75*math.sin(x*9),1.9)
    for i,g in enumerate(gota): g.location=GP[i]; k=tramo(t,.8+.006*i,.86+.006*i); g.hide_render=k<=0; g.scale=(k,k,k*.22)
    u=sm(t); a=-1.75+u*.75; r=5.6-1.7*u; pon_cam(cam,(r*math.cos(a),r*math.sin(a),2.5+1.1*u),(-.35,0,.25),(0,-.2,.3))
corre('pulpo',f)
