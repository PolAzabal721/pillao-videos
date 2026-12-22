import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.02,.018,.016),1)
cubo((16,.3,10),(0,2.2,3),mat('#16312a',.45,capa=.3,ruido=(1.2,'#1d3d34',.3)),0); cubo((16,8,.2),(0,-1.6,-.1),madera('#3a2212','#5d3a20',.35,0,1.2,.5),0)
lat=mat('#c9963f',.18,metal=1); vid=vidrio('#ffffff',.2)
def poste():
    m=mat('#ffffff',.25,capa=.6); nt=m.node_tree; p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0])
    at=nt.nodes.new('ShaderNodeMath'); at.operation='ARCTAN2'; nt.links.new(sx.outputs[1],at.inputs[0]); nt.links.new(sx.outputs[0],at.inputs[1])
    d=nt.nodes.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=math.pi; nt.links.new(at.outputs[0],d.inputs[0])
    mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.15; nt.links.new(sx.outputs[2],mu.inputs[0]); ad=nt.nodes.new('ShaderNodeMath'); nt.links.new(d.outputs[0],ad.inputs[0]); nt.links.new(mu.outputs[0],ad.inputs[1])
    fr=nt.nodes.new('ShaderNodeMath'); fr.operation='FLOORED_MODULO'; fr.inputs[1].default_value=1; nt.links.new(ad.outputs[0],fr.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements; e[0].position=0; e[0].color=(*hexc('#f7f3ea'),1); e[1].position=.25; e[1].color=(*hexc('#b81a22'),1); k=e.new(.5); k.color=(*hexc('#f7f3ea'),1); k=e.new(.75); k.color=(*hexc('#173a7a'),1)
    nt.links.new(fr.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],p.inputs['Base Color']); nt.links.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.12; return m,p
mp,pp=poste(); X=(1.55,.9)
pal=cil(.36,2.7,(*X,2.35),mp,0,64); cil(.44,2.75,(*X,2.35),vid,0,64)
for z,sg in ((3.75,1),(.95,-1)): torno([(0,.45*sg),(.12,.42*sg),(.2,.3*sg),(.42,.22*sg),(.52,.12*sg),(.54,0),(.5,-.08*sg),(0,-.08*sg)],lat,(*X,z))
cil(.12,.5,(*X,.42),lat,.02); cil(.55,.1,(*X,.06),lat,.03)
esf(.16,(*X,4.28),lat,4)
# navaja
nv=bpy.data.objects.new('n',None); bpy.context.collection.objects.link(nv); ace=mat('#e9edf1',.27,metal=1); nac=mat('#2a120b',.25,capa=.9,ruido=(3,'#6b2f17',.12,(1,6,1)))
import bmesh
def placa(pts,g,m,bis=.012):
    bm=bmesh.new(); v=[bm.verts.new((x,y,-g/2)) for x,y in pts]; w=[bm.verts.new((x,y,g/2)) for x,y in pts]; bm.faces.new(v[::-1]); bm.faces.new(w); n=len(pts)
    for i in range(n): bm.faces.new((v[i],v[(i+1)%n],w[(i+1)%n],w[i]))
    me=bpy.data.meshes.new('p'); bm.to_mesh(me); o=obj(me,m,suave=False); k=o.modifiers.new('b','BEVEL'); k.width=bis; k.segments=3; return o
hoja=placa([(0,-.05),(.25,-.08),(.45,-.2),(.55,-.23),(1.95,-.23),(2.05,-.1),(2.0,.16),(1.9,.2),(.5,.2),(.3,.08),(0,.05),(-.35,.09),(-.5,.2),(-.55,.17),(-.4,.0)],.045,ace); hoja.parent=nv
for z in (-.05,.05): c=placa([(-.08,-.1),(.4,-.13),(1.2,-.17),(1.9,-.12),(2.25,.02),(2.3,.12),(2.2,.17),(1.8,.08),(1.1,.05),(.3,.1),(-.08,.1),(-.14,0)],.035,nac); c.location=(0,0,z); c.parent=nv
r=cil(.045,.17,(0,0,0),lat,.01,24); r.parent=nv
nv.location=(.1,-.95,.16)
# brocha
br=bpy.data.objects.new('b',None); bpy.context.collection.objects.link(br); o=torno([(0,0),(.2,0),(.22,.08),(.12,.25),(.17,.45),(.19,.52),(0,.52)],nac); o.parent=br; o=torno([(0,.52),(.19,.52),(.2,.6),(.18,.62),(0,.62)],lat); o.parent=br
pel=mat('#e6dccb',.8,ruido=(30,'#8d7b63',.25,(1,1,.05))); R.seed(3); ph=cil(.012,.62,(0,0,-9),pel,0,5,r2=.004)
for i in range(420): a=R.uniform(0,6.283); q=math.sqrt(R.random()); o=copia(ph,(.17*q*math.cos(a),.17*q*math.sin(a),.9),(-.42*q*math.sin(a),.42*q*math.cos(a),0)); o.parent=br
br.location=(-1.7,.65,0)
bol=torno([(0,.03),(.3,.03),(.52,.25),(.58,.5),(.55,.51),(.48,.27),(.28,.08),(0,.08)],lat,(-.45,.75,0)); es=mat('#ffffff',.6,sss=.5); ee=esf(.5,(-.45,.75,.42),es,5,(1,1,.5)); deforma(ee,.12,3)
l1=luz('AREA',(-3,-3,5),(0,0,1),900,1.6,'#ffdfb5'); luz('AREA',(4.5,-2,3),(1.5,.9,2.2),330,1.5,'#bcd2ff'); lz=luz('SPOT',(1.5,-3.5,5.5),(1.55,.9,2.2),1100,.4,'#fff0dc'); lz.data.spot_size=.8
cam=camara(45,4)
def f(t):
    pal.rotation_euler=(0,0,t*math.pi*3); u=sm(t); x=sm(tramo(t,.42,.8)); hoja.rotation_euler=(0,0,math.pi*x*.93); nv.rotation_euler=(math.pi*.03,0,.18+.12*x)
    pon_cam(cam,mez((.35,-4.9,2.7),(-.7,-5.6,3.0),u),mez((.95,.9,2.45),(-.05,-.2,.65),u),mez((1.55,.6,2.4),(-.3,-.9,.2),u))
corre('barbero',f)
