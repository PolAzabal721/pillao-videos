# uso: python3 vuelta.py <glb> <salida> <ángulos,...> [px] [muestras]
import sys,math;sys.path.insert(0,'/home/claude/pv/m3')
import bpy,estudio2 as E
from mathutils import Vector,Matrix
f,sal,ang=sys.argv[1:4];px=int((sys.argv+['480'])[4]);ms=int((sys.argv+['','32'])[5]) if len(sys.argv)>5 else 32
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f)
o=[x for x in bpy.data.objects if x.type=='MESH'][0];o.data.transform(o.matrix_world);o.parent=None;o.matrix_world=Matrix.Identity(4)
P=[v.co for v in o.data.vertices];lo=Vector([min(p[i] for p in P) for i in range(3)]);hi=Vector([max(p[i] for p in P) for i in range(3)]);z=2/max(hi-lo)
o.data.transform(Matrix.Scale(z,4)@Matrix.Translation(-Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))));al=(hi-lo).z*z
o.data.shade_smooth();print('atributos',[a.name for a in o.data.color_attributes],[round(x*z,2) for x in hi-lo])
m=bpy.data.materials.new('c');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];a=n.nodes.new('ShaderNodeAttribute');a.attribute_name=o.data.color_attributes[0].name;n.links.new(a.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42
o.data.materials.clear();o.data.materials.append(m)
o.rotation_mode='XYZ'
# el color sale muy oscuro: se aclaran los negros como en el resto de modelos (mínimo ,045 en luz)
g=n.nodes.new('ShaderNodeMix');g.data_type='RGBA';g.blend_type='SCREEN';g.inputs[0].default_value=1;n.links.new(a.outputs['Color'],g.inputs[6]);g.inputs[7].default_value=(.035,.036,.04,1);n.links.new(g.outputs[2],b.inputs['Base Color'])
an=2*max(math.hypot(v.co.x,v.co.y) for v in o.data.vertices);E.luces(al);s=E.camara(al,an,px,ms)
for x in ang.split(','):
    o.rotation_euler=(0,0,math.radians(float(x)));s.render.filepath=f'{sal}_{x}.png';bpy.ops.render.render(write_still=True)
