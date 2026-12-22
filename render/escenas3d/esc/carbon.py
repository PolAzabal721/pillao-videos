import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.012,.008,.006),1)
def matc():
    m=mat('#120f0e',.9,ruido=(5,'#3a3532',.2),bump=(9,.9)); nt=m.node_tree; p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.3; n.inputs['Detail'].default_value=5; n.noise_dimensions='4D'
    oi=nt.nodes.new('ShaderNodeObjectInfo'); ad=nt.nodes.new('ShaderNodeVectorMath'); nt.links.new(tc.outputs['Object'],ad.inputs[0]); nt.links.new(oi.outputs['Location'],ad.inputs[1]); nt.links.new(ad.outputs[0],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.48; e[0].color=(0,0,0,1); e[1].position=.72; e[1].color=(*hexc('#ff9a2e'),1); k=e.new(.57); k.color=(*hexc('#d62a04'),1)
    nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],p.inputs['Emission Color']); return m,p,n,r
mc,pc,nc,rc=matc()
base=[]
for k in range(6):
    o=esf(.3,(0,0,-9),mc,4); deforma(o,.13,3.2,k*5); deforma(o,.03,11,k); o.data.update(); base.append(o)
R.seed(2)
for i in range(230):
    x=R.uniform(-3.4,3.4); y=R.uniform(-2.3,2.6); copia(R.choice(base),(x,y,R.uniform(-.35,.05)),(R.random()*6,R.random()*6,R.random()*6),(R.uniform(.7,1.25),R.uniform(.6,1),R.uniform(.55,.95)))
hie=mat('#2a2826',.35,metal=1,ruido=(8,'#4a4540',.2),bump=(20,.3))
for i in range(23): cil(.035,7,(-3.3+i*.3,0,.75),hie,0,20,(math.pi/2,0,0))
for y in (-2.4,0,2.4): cil(.05,8,(0,y,.69),hie,0,20,(0,math.pi/2,0))
# entrecots
def filete(se,sx,sy):
    c=mat('#3d180d',.5,capa=.3,ruido=(4.5,'#7c3b1c',.22),bump=(11,1.4)); o=esf(1,(0,0,0),c,5,(1,1,1))
    for v in o.data.vertices:
        a=math.atan2(v.co.y,v.co.x); r=1+.16*math.sin(a*2+se)+.09*math.sin(a*3+se*2); z=v.co.z; z=math.copysign(abs(z)**.45,z)
        v.co=Vector((v.co.x*sx*r,v.co.y*sy*r,z*.15+.03*noise.noise(v.co*4)))
    nt=c.node_tree; pr=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); ent=pr.inputs['Base Color'].links[0].from_socket
    tc=nt.nodes.new('ShaderNodeTexCoord'); wv=nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value=1.25; wv.inputs['Distortion'].default_value=.35; nt.links.new(tc.outputs['Object'],wv.inputs[0])
    rr=nt.nodes.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position=.1; rr.color_ramp.elements[0].color=(.02,.02,.02,1); rr.color_ramp.elements[1].position=.24
    mx=nt.nodes.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; nt.links.new(wv.outputs[0],rr.inputs[0]); nt.links.new(ent,mx.inputs[1]); nt.links.new(rr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],pr.inputs['Base Color'])
    g=mat('#e9cf9d',.35,sss=.3,capa=.5,bump=(12,.5)); 
    pts=[]; cu=bpy.data.curves.new('g','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.065; sp=cu.splines.new('POLY'); n=26; sp.points.add(n-1)
    for i in range(n):
        a=.5+2.0*i/(n-1); r=1+.16*math.sin(a*2+se)+.09*math.sin(a*3+se*2); sp.points[i].co=(math.cos(a)*sx*r*.98,math.sin(a)*sy*r*.98,.03,1)
    cu.use_fill_caps=True; go=bpy.data.objects.new('g',cu); bpy.context.collection.objects.link(go); cu.materials.append(g); go.parent=o
    return o
F=[(filete(1,.95,.62),(.35,-.35,.97),.35),(filete(3,.8,.55),(-1.45,.75,.95),-.5)]
rom=mat('#46602b',.6)
chis=[]; em=mat('#ff8a2a',.5,emi='#ff7a1e',ef=14); ch=esf(.013,(0,0,-9),em,1)
for i in range(110): chis.append((copia(ch,(0,0,-9),esc=R.uniform(.5,1.6)),R.uniform(-3,3),R.uniform(-1.5,2.4),R.random(),R.uniform(.5,1.2),R.random()*6))
calor=luz('AREA',(0,0,.3),(0,0,5),0,5,'#ff6a1c'); calor.data.size=6
cl_=luz('AREA',(-3,-1,4.5),(0,0,.8),160,1.6,'#ffd9b0'); luz('AREA',(4,3,2.5),(0,0,.8),70,2,'#ff9a5a')
cam=camara(48,3.2)
def f(t):
    enc=sm(tramo(t,.02,.45)); pc.inputs['Emission Strength'].default_value=.1+2.6*enc; nc.inputs['W'].default_value=t*1.3
    e=rc.color_ramp.elements; e[0].position=.62-.2*enc; e[1].position=.68-.18*enc; e[2].position=.86-.18*enc
    calor.data.energy=4+260*enc; cl_.data.energy=60+190*sm(tramo(t,.4,.8))
    for i,(o,d,g) in enumerate(F): o['r']=(0,0,g); a=.45+.13*i; cae(o,d,t,a,a+.13,3,.5)
    for o,x,y,fa,v,q in chis:
        k=(fa+t*3.2*v)%1; o.hide_render=enc<.15 or R.random()<0; o.location=(x+.25*math.sin(k*6+q),y+.2*math.cos(k*5+q),.1+k*3.6)
        z=(1-k)*min(1,enc*1.2); o.scale=(z,z,z*2.2)
    u=sm(t); pon_cam(cam,mez((-1.2,-4.2,1.6),(.6,-5.2,3.3),u),mez((0,.3,.15),(-.15,.1,.75),u),mez((0,-.6,.1),(.3,-.5,1),u))
corre('carbon',f)
