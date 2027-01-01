# Modelo creado por TRELLIS.2 + la foto real puesta por delante. uso: python3 vuelta2.py <glb> <foto.png> <salida> <ángulos> [px] [muestras] [rugosidad]
import sys,math;sys.path.insert(0,'/home/claude/pv/m3')
import bpy,numpy as np,estudio2 as E
from mathutils import Vector,Matrix
from PIL import Image
from scipy import ndimage as nd
f,foto,sal,ang=sys.argv[1:5];r=sys.argv[5:];CUB=int(r[3]) if len(r)>3 else 420;px=int(r[0]) if r else 480;ms=int(r[1]) if len(r)>1 else 32;ru=float(r[2]) if len(r)>2 else .45
im=np.asarray(Image.open(foto).convert('RGBA')).astype(float);A=im[...,3]>200;y,x=np.where(A);c=im[y.min():y.max()+1,x.min():x.max()+1];m=nd.binary_erosion(c[...,3]>200,iterations=5)
i=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);c=c[i[0],i[1]][...,:3];Image.fromarray(c.astype('uint8')).save('/tmp/frente.png')
med=np.median(c[m],axis=0)/255;lin=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4);ml=lin(med)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f)
o=[x for x in bpy.data.objects if x.type=='MESH'][0];o.data.transform(o.matrix_world);o.parent=None;o.matrix_world=Matrix.Identity(4)
# superficie nueva sin grietas: malla de cubitos muy finos y el color de antes pasado por cercanía
from mathutils.kdtree import KDTree
nv=len(o.data.vertices);Q=np.empty(nv*3);o.data.vertices.foreach_get('co',Q);Q=Q.reshape(-1,3);ca=o.data.color_attributes[0];nc=ca.name;col=np.empty(len(ca.data)*4)
ca.data.foreach_get('color',col);col=col.reshape(-1,4)
if ca.domain=='CORNER':
    li=np.empty(len(o.data.loops),int);o.data.loops.foreach_get('vertex_index',li);t=np.zeros((nv,4));t[li]=col;col=t
from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/pv/m3g_sal');from cierra import cierra
nf=len(o.data.polygons);F=np.empty(nf*3,int);o.data.polygons.foreach_get('vertices',F);v,g=cierra(Q,F.reshape(-1,3),CUB)
nm=bpy.data.meshes.new('n');nm.from_pydata(v.tolist(),[],g.tolist());nm.update();o.data=nm;bpy.context.view_layer.update()
ix=cKDTree(Q).query(v)[1];ca=nm.color_attributes.new(nc,'FLOAT_COLOR','POINT');ca.data.foreach_set('color',col[ix].ravel().astype('f'))
n=len(o.data.vertices);P=np.empty(n*3);o.data.vertices.foreach_get('co',P);P=P.reshape(-1,3);lo,hi=P.min(0),P.max(0);z=2/max(hi-lo);T=Matrix.Scale(z,4)@Matrix.Translation(-Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2])));o.data.transform(T)
W,H=(hi-lo)[0]*z,(hi-lo)[2]*z;print('ancho/alto modelo %.3f foto %.3f'%(W/H,c.shape[1]/c.shape[0]),'mediana',ml.round(3))
sm=o.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=3
o.data.shade_smooth()
# vuelta de coordenadas: x,z del modelo -> foto
u=o.data.uv_layers.new(name='foto');P=np.empty(n*3);o.data.vertices.foreach_get('co',P);P=P.reshape(-1,3);L=np.empty(len(o.data.loops),int);o.data.loops.foreach_get('vertex_index',L);uv=np.stack([P[L,0]/W+.5,P[L,2]/H],1).clip(.002,.998);u.data.foreach_set('uv',uv.ravel().astype('f'))
mt=bpy.data.materials.new('c');mt.use_nodes=True;N=mt.node_tree.nodes;K=mt.node_tree.links.new;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=ru
a=N.new('ShaderNodeAttribute');a.attribute_name=o.data.color_attributes[0].name
def mix(t,fac,x,y):
    g=N.new('ShaderNodeMix');g.data_type='RGBA';g.blend_type=t
    for s,v in((g.inputs[0],fac),(g.inputs[6],x),(g.inputs[7],y)):
        if isinstance(v,bpy.types.NodeSocket):K(v,s)
        else:s.default_value=v
    return g.outputs[2]
tx=N.new('ShaderNodeTexImage');tx.image=bpy.data.images.load('/tmp/frente.png');tx.extension='EXTEND';um=N.new('ShaderNodeUVMap');um.uv_map='foto';K(um.outputs[0],tx.inputs[0])
ge=N.new('ShaderNodeNewGeometry');tr=N.new('ShaderNodeVectorTransform');tr.vector_type='NORMAL';tr.convert_from='WORLD';tr.convert_to='OBJECT';K(ge.outputs['Normal'],tr.inputs[0]);se=N.new('ShaderNodeSeparateXYZ');K(tr.outputs[0],se.inputs[0])
mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.02;mr.inputs[2].default_value=-.35;K(se.outputs['Y'],mr.inputs[0])
fondo=mix('LIGHTEN',1,a.outputs['Color'],[*(ml*.75),1]) if ml.mean()<.12 else a.outputs['Color']
K(mix('MIX',mr.outputs[0],fondo,tx.outputs[0]),b.inputs['Base Color'])
o.data.materials.clear();o.data.materials.append(mt);o.rotation_mode='XYZ'
an=2*np.hypot(P[:,0],P[:,1]).max();E.luces(H);s=E.camara(H,an,px,ms)
for l in bpy.data.lights:l.energy*=1.9 if ml.mean()<.08 else 1
bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value*=1.7 if ml.mean()<.08 else 1
for x in ang.split(','):
    o.rotation_euler=(0,0,math.radians(float(x)));s.render.filepath=f'{sal}_{x}.png';bpy.ops.render.render(write_still=True)
