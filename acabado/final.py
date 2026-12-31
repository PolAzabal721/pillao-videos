# Modelo de TRELLIS.2 -> cerrado, con la foto real pegada desde el punto en que se hizo -> vuelta
# uso: python3 final.py <glb> <foto.png> <salida> <ángulos> [px=520] [ms=28] [ru=.42] [cub=520] [espejo=y|x|no] [luz=1] [atras=foto.png]
import sys,math,struct,json;sys.path[:0]=['/home/claude/pv/m3','/home/claude/pv/m3g_sal']
import numpy as np,bpy,estudio2 as E
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from cierra import cierra
from camara import ajusta,proy,caja,foto
glb,ft,sal,ang=sys.argv[1:5];O=dict(px='520',ms='28',ru='.42',cub='520',espejo='no',luz='1',atras='',g='1.15');O.update(a.split('=') for a in sys.argv[5:])
b=open(glb,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);A=j['accessors']
def acc(i,t,k):V=j['bufferViews'][A[i]['bufferView']];return np.frombuffer(b,t,A[i]['count']*k,28+n+V.get('byteOffset',0)+A[i].get('byteOffset',0))
at=j['meshes'][0]['primitives'][0];V=acc(at['attributes']['POSITION'],np.float32,3).reshape(-1,3).astype(float);V=np.stack([V[:,0],-V[:,2],V[:,1]],1);C=acc(at['attributes']['COLOR_0'],np.float32,3).reshape(-1,3);F=acc(at['indices'],np.uint32,1).reshape(-1,3)
lo,hi=V.min(0),V.max(0);z=2/(hi-lo).max();V=(V-[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])*z;H=(hi-lo)[2]*z
v,f=cierra(V,F,int(O['cub']),float(O['g']))
# color del modelo sin motas: mediana de los puntos cercanos
ix=cKDTree(V).query(v,k=9,workers=-1)[1];col=np.median(C[ix],axis=1)
# normales por punto
fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);N=np.zeros_like(v)
for i in range(3):np.add.at(N,f[:,i],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
if (N*(v-v.mean(0))).sum()<0:N=-N;f=f[:,::-1]
lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def pega(ruta,vv,NN,giros,nombre):
    c=(vv.max(0)+vv.min(0))/2;s=(vv.max(0)-vv.min(0)).max()/2;P=(vv-c)/s;R=ajusta(P,ruta,giros=(-4,5,4),alt=(-4,5,4),pen=.02) if O.get('frontal') else ajusta(P,ruta,giros=giros);e,p=R[0];S=1400;u,w,d=proy(P,p);zz,ox,oy=caja(u,w,S);X=u*zz+ox;Y=w*zz+oy
    print(nombre,'encaje',round(e,4),[round(float(np.degrees(a)),1) for a in p[:3]],round(p[3],2))
    q=4;B=np.full((S//q+2,S//q+2),9.);xi,yi=(X/q).astype(int),(Y/q).astype(int);np.minimum.at(B,(yi,xi),d);B=nd.minimum_filter(B,3)
    vis=np.clip(1-(d-B[yi,xi]-.03)/.03,0,1)
    g,el=p[0],p[1];ny=NN[:,0]*np.sin(g)+NN[:,1]*np.cos(g);ny=ny*np.cos(el)-NN[:,2]*np.sin(el);cara=np.clip((-ny-.12)/.3,0,1)
    im=np.asarray(foto(ruta,S)).astype(float);m=nd.binary_erosion(im[...,3]>225,iterations=7);k=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);fi=im[k[0],k[1]][...,:3];dentro=np.clip(1-nd.distance_transform_edt(~m)/14,0,1)
    Image.fromarray(fi.astype('uint8')).save(f'/tmp/{nombre}.png');Xi,Yi=np.clip(X.astype(int),0,S-1),np.clip(Y.astype(int),0,S-1)
    return np.stack([X/S,1-Y/S],1),vis*cara*cara*(3-2*cara)*dentro[Yi,Xi],lin(fi[Yi,Xi]/255)
K=[pega(ft,v,N,(-75,76,7.5),'frente')]
if O['espejo'] in 'xy':
    s=np.array([-1,1,1]) if O['espejo']=='x' else np.array([1,-1,1]);K.append(pega(ft,v*s,N*s,(-75,76,7.5),'espejo'))
if O['atras']:
    s=np.array([-1,-1,1]);K.insert(1,pega(O['atras'],v*s,N*s,(-75,76,7.5),'atras'))
# el color inventado se iguala al de la foto donde coinciden
w=K[0][1]>.9;a,c2=col[w],K[0][2][w]
cl=np.median(a,0).mean()>.12;t=a.mean(1)>(np.median(a.mean(1))*.6 if cl else -1);g=np.clip(np.median(c2[t],0)/np.maximum(np.median(a[t],0),.02),.55,1.7) if cl else np.ones(3)
ig=np.clip(col*g+(0 if cl else np.clip(np.median(c2,0)-np.median(a,0),0,.12)),.004,.9)
print('igualado',g.round(2).tolist())
bpy.ops.wm.read_factory_settings(use_empty=True);me=bpy.data.meshes.new('m');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype('i'));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'));me.update(calc_edges=True);me.validate()
o=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(o);me.shade_smooth();sm=o.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=int(O.get('sua','3'))
L=np.empty(len(me.loops),'i');me.loops.foreach_get('vertex_index',L)
mt=bpy.data.materials.new('c');mt.use_nodes=True;NN=mt.node_tree.nodes;ln=mt.node_tree.links.new;bs=NN['Principled BSDF'];bs.inputs['Roughness'].default_value=float(O['ru'])
def punto(nom,datos):
    q=me.attributes.new(nom,'FLOAT_COLOR','POINT');q.data.foreach_set('color',np.c_[datos,np.ones(len(v))].ravel().astype('f'));nn=NN.new('ShaderNodeAttribute');nn.attribute_name=nom;return nn.outputs['Color']
act=punto('base',ig)
for i,(uv,pe,_) in reversed(list(enumerate(K))):
    l=me.uv_layers.new(name=f'u{i}');l.data.foreach_set('uv',uv[L].ravel().astype('f'));nom=['frente']+(['atras'] if O['atras'] else [])+(['espejo'] if O['espejo'] in 'xy' else [])
    t=NN.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/tmp/{nom[i]}.png');t.extension='EXTEND';t.interpolation='Cubic';u=NN.new('ShaderNodeUVMap');u.uv_map=f'u{i}';ln(u.outputs[0],t.inputs[0])
    m=NN.new('ShaderNodeMix');m.data_type='RGBA';ln(punto(f'p{i}',np.repeat(pe[:,None],3,1)),m.inputs[0]);ln(act,m.inputs[6]);ln(t.outputs[0],m.inputs[7]);act=m.outputs[2]
ln(act,bs.inputs['Base Color']);me.materials.append(mt)
an=2*np.hypot(v[:,0],v[:,1]).max();E.luces(H);s=E.camara(H,an,int(O['px']),int(O['ms']));osc=1.8 if K[0][2][w].mean()<.08 else 1;osc*=float(O['luz'])
for l in bpy.data.lights:l.energy*=osc
bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value*=osc**.8;o.rotation_mode='XYZ'
for x in ang.split(','):
    o.rotation_euler=(0,0,math.radians(float(x)));s.render.filepath=f'{sal}_{x}.png';bpy.ops.render.render(write_still=True)
