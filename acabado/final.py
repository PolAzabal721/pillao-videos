# Modelo de TRELLIS.2 -> cerrado, con la foto real pegada desde el punto en que se hizo -> vuelta
# uso: python3 final.py <glb> <foto.png> <salida> <ángulos> [px=520] [ms=28] [ru=.42] [cub=520] [espejo=y|x|no] [luz=1] [atras=foto.png]
import os,sys,math,struct,json;PID=os.getpid();sys.path[:0]=['/home/claude/pv/m3','/home/claude/pv/m3g_sal']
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
if O.get('lamina'):  # fuera la plancha que el programa se inventa cruzando el modelo
    n9=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);a9=np.linalg.norm(n9,axis=1)+1e-15;pl=np.abs(n9[:,1])/a9>.97;c9=V[F].mean(1)[:,1];hh,bb=np.histogram(c9[pl],bins=400,weights=a9[pl]);y9=bb[hh.argmax()]+(bb[1]-bb[0])/2;q=pl&(np.abs(c9-y9)<.02);print('lamina',y9.round(3),q.sum(),len(F));F=F[~q];us=np.unique(F);m9=-np.ones(len(V),int);m9[us]=np.arange(len(us));V,C=V[us],C[us];F=m9[F]
    lo,hi=V.min(0),V.max(0);z=2/(hi-lo).max();V=(V-[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])*z;H=(hi-lo)[2]*z
v,f=cierra(V,F,int(O['cub']),float(O['g']),float(O.get('hincha','0')))
if O.get('disco'):  # quita la sombra del suelo que el programa convirtió en un disco claro
    lc=C[cKDTree(V).query(v,workers=-1)[1]].mean(1);ma=(v[:,2]<float(O['disco']))&((lc>float(O.get('claridad','.12')))|(np.abs(v[:,0]-v[:,0].mean())>float(O.get('ancho','9')))|(v[:,2]<float(O.get('suelo','-1'))));fv=ma[f].any(1);f=f[~fv];us=np.unique(f);mp9=-np.ones(len(v),int);mp9[us]=np.arange(len(us));v=v[us];f=mp9[f];v[:,2]-=v[:,2].min()
# color del modelo sin motas: mediana de los puntos cercanos
ix=cKDTree(V).query(v,k=9,workers=-1)[1];col=np.median(C[ix],axis=1)
# normales por punto
fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);N=np.zeros_like(v)
for i in range(3):np.add.at(N,f[:,i],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
if (N*(v-v.mean(0))).sum()<0:N=-N;f=f[:,::-1]
if O.get('pulir'):  # pulir=veces,y: alisa a fondo lo que mira hacia atrás (surcos inventados) por detrás de ese punto
    from scipy import sparse as sp
    q7,y7=[float(t) for t in O['pulir'].split(',')];e7=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);W7=sp.coo_matrix((np.ones(len(e7)),(e7[:,0],e7[:,1])),(len(v),)*2).tocsr();W7=((W7+W7.T)>0).astype(float);W7=sp.diags(1/np.maximum(np.asarray(W7.sum(1)).ravel(),1))@W7
    m7=np.clip((v[:,1]-y7)/.03,0,1)*(N[:,1]>-.35)
    for _ in range(25):m7=W7@m7
    m7=m7[:,None]
    for _ in range(int(q7)):v+=m7*(W7@v-v)*.9
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);N=np.zeros_like(v)
    for i in range(3):np.add.at(N,f[:,i],fn)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;print('pulido',(m7>.5).sum())
# plano=x0,x1,z0,z1 (en partes de 0 a 1): alisa el relieve de un logotipo de la cara de delante; el dibujo ya lo pone la foto
if O.get('plano'):
    q0,q1,q2,q3=[float(t) for t in O['plano'].split(',')];e0=(v[:,0]-v[:,0].min())/np.ptp(v[:,0]);e2=(v[:,2]-v[:,2].min())/np.ptp(v[:,2]);h9=.006
    en=(e0>q0-.03)&(e0<q1+.03)&(e2>q2-.05)&(e2<q3+.05);ii=np.where(en)[0];gx,gz=((v[ii,0]-v[ii,0].min())/h9).astype(int),((v[ii,2]-v[ii,2].min())/h9).astype(int);YM=np.full((gx.max()+1,gz.max()+1),9.);np.minimum.at(YM,(gx,gz),v[ii,1])
    fu=v[ii,1]<YM[gx,gz]+.03;ii=ii[fu];de=(e0[ii]>q0)&(e0[ii]<q1)&(e2[ii]>q2)&(e2[ii]<q3);B9=lambda t:np.c_[np.ones(len(t)),t[:,0],t[:,2],t[:,0]**2,t[:,2]**2];ex=ii[~de&(N[ii,1]<-.8)];co=np.linalg.lstsq(B9(v[ex]),v[ex,1],rcond=None)[0];su=v[ii,1]-B9(v[ii])@co;print('relieve',np.percentile(su[de],[1,10,50,90,99]).round(4));fuera=su<float(O.get('hondo','.012'));v[ii[de],1]=B9(v[ii[de]])@co+np.where(fuera[de],0,np.maximum(su[de],.02));print('plano',de.sum())
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);N=np.zeros_like(v)
    for i in range(3):np.add.at(N,f[:,i],fn)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
# móviles: la cara de la pantalla se hace plana (el programa se inventa piezas) y se le pone la pantalla real; la trasera, lisa
PAN=None
if O.get('pantalla'):
    h9=.004;nx,nz=int((v[:,0].max()-v[:,0].min())/h9)+9,int((v[:,2].max()-v[:,2].min())/h9)+9;ax,az=((v[:,0]-v[:,0].min())/h9).astype(int)+4,((v[:,2]-v[:,2].min())/h9).astype(int)+4
    M=np.zeros((nx,nz),bool);M[ax,az]=True;M=nd.binary_fill_holes(nd.binary_closing(M,iterations=2));d=nd.distance_transform_edt(M)*h9
    d=nd.map_coordinates(d,[(v[:,0]-v[:,0].min())/h9+4,(v[:,2]-v[:,2].min())/h9+4],order=1)
    q9=v[(N[:,1]>.8)&(d>.03),1];yt=np.percentile(q9,98.5);print('fondo',np.percentile(q9,[5,20,35,50,65,80,90,95,98.5]).round(3));h0,b0=np.histogram(q9,bins=np.arange(q9.min()-.002,q9.max()+.008,.004));h0=h0+np.r_[h0[1:],0];u0=np.where(h0>.1*len(q9))[0];yt=b0[u0[-1]]+.004 if len(u0) else yt;YM=np.full((nx,nz),9.);np.minimum.at(YM,(ax,az),v[:,1]);dz=(d>.08)&(v[:,2]<.5*v[:,2].max());yd=np.median(YM[ax[dz],az[dz]]);print('grosor',round(yt-yd,3))
    # trasera lisa: fuera el relieve del texto; las lentes sobresalen más y no se tocan
    del_=(v[:,1]<(yt+yd)/2)&(d>.04);cerca=del_&(v[:,1]<yd+.014)&(v[:,1]<nd.minimum_filter(YM,3)[ax,az]+np.where(v[:,2]<float(O.get('liso','.6'))*v[:,2].max(),.008,.0045))&(N[:,1]<.1)&((v[:,1]>yd-.009)|(v[:,2]<float(O.get('liso','.6'))*v[:,2].max()));print('relieve',np.percentile(v[cerca,1]-yd,[1,50,99]).round(4));v[cerca,1]=yd;v[(v[:,2]<float(O.get('liso','.6'))*v[:,2].max())&(d>.04)&(v[:,1]<yd),1]=yd;v[:,1]=np.minimum(v[:,1],yt)
    fx=np.where(M[:,int(nz*.12)])[0];fz=np.where(M[nx//2])[0];x0,x1=[v[:,0].min()+(q-4)*h9 for q in(fx[0],fx[-1]+1)];z0,z1=[v[:,2].min()+(q-4)*h9 for q in(fz[0],fz[-1]+1)]
    G9=nd.distance_transform_edt(M)>0;ar9=G9[fx[0]:fx[-1]+1,fz[0]:fz[-1]+1];ra=float(O.get('radio',np.sqrt(max((~ar9).sum()*h9*h9,1e-6)/(4-np.pi))));print('radio',round(ra,3),'cara',round((x1-x0)/(z1-z0),3));PAN=(x0,x1,z0,z1,ra,yt)
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);N=np.zeros_like(v)
    for i in range(3):np.add.at(N,f[:,i],fn)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def pega(ruta,vv,NN,giros,nombre):
    c=(vv.max(0)+vv.min(0))/2;s=(vv.max(0)-vv.min(0)).max()/2;P=(vv-c)/s;R=ajusta(P,ruta,giros=(-4,5,4),alt=(-4,5,4),pen=.02) if O.get('frontal') else ajusta(P,ruta,giros=(-180,180,10) if O.get('libre') else giros,alt=(-30,31,10) if O.get('libre') else (-20,46,8));e,p=R[0];S=1400;u,w,d=proy(P,p);zz,ox,oy=caja(u,w,S);X=u*zz+ox;Y=w*zz+oy
    print(nombre,'encaje',round(e,4),[round(float(np.degrees(a)),1) for a in p[:3]],round(p[3],2))
    q=4;B=np.full((S//q+2,S//q+2),9.);xi,yi=(X/q).astype(int),(Y/q).astype(int);np.minimum.at(B,(yi,xi),d);B=nd.minimum_filter(B,3)
    vis=np.clip(1-(d-B[yi,xi]-.03)/.03,0,1)
    g,el=p[0],p[1];ny=NN[:,0]*np.sin(g)+NN[:,1]*np.cos(g);ny=ny*np.cos(el)-NN[:,2]*np.sin(el);cara=np.clip((-ny-.12)/.3,0,1)
    im=np.asarray(foto(ruta,S)).astype(float);m=nd.binary_erosion(im[...,3]>225,iterations=7);k=nd.distance_transform_edt(~m,return_distances=False,return_indices=True);fi=im[k[0],k[1]][...,:3];dentro=np.clip(1-nd.distance_transform_edt(~m)/14,0,1)
    Image.fromarray(fi.astype('uint8')).save(f'/tmp/{nombre}_{PID}.png');Xi,Yi=np.clip(X.astype(int),0,S-1),np.clip(Y.astype(int),0,S-1)
    return np.stack([X/S,1-Y/S],1),vis*cara*cara*(3-2*cara)*dentro[Yi,Xi],lin(fi[Yi,Xi]/255)
K=[pega(ft,v,N,(-75,76,7.5),'frente')]
if O['espejo'] in 'xy':
    s=np.array([-1,1,1]) if O['espejo']=='x' else np.array([1,-1,1]);K.append(pega(ft,v*s,N*s,(-75,76,7.5),'espejo'))
if O['atras']:
    s=np.array([-1,-1,1]);K.insert(1,pega(O['atras'],v*s,N*s,(-75,76,7.5),'atras'))
if O.get('tinte'):col=col*np.array([float(t) for t in O['tinte'].split(',')])
if O.get('sinrayas'):  # plástico blanco: fuera el tono azulado y las rayas negras finas que se inventa el programa
    lu=col.mean(1);rs=np.random.default_rng(0);mu=rs.choice(len(v),min(60000,len(v)),False);q=cKDTree(np.c_[v[mu],N[mu]*.25]).query(np.c_[v,N*.25],k=81,workers=-1)[1];me9=np.median(lu[mu][q],1);fx=(me9>.3)&(lu<me9*.75);lu=np.where(fx,me9,lu);cl9=np.clip((lu-.15)/.1,0,1)[:,None];col=np.where(fx[:,None],me9[:,None],col);col=col*(1-cl9)+lu[:,None]*np.array([1,1,1.02])*cl9
# el color inventado se iguala al de la foto donde coinciden
w=K[0][1]>.9;a,c2=col[w],K[0][2][w]
cl=np.median(a,0).mean()>.12;t=a.mean(1)>(np.median(a.mean(1))*.6 if cl else -1);g=np.clip(np.median(c2[t],0)/np.maximum(np.median(a[t],0),.02),.55,1.7) if cl else np.ones(3)
ig=np.clip(col*g+(0 if cl else np.clip(np.median(c2,0)-np.median(a,0),0,.12)),.004,.9)
print('igualado',g.round(2).tolist())
# retoques del lado que no sale en la foto: dorso=r,g,b pinta lo que mira hacia atrás y sale de color raro; negro=1 pasa a negro lo morado o azul; limpio=1 quita manchas del dorso plano
sin=1-np.max([k[1] for k in K],axis=0)
if O.get('negro'):
    w2=(ig.max(1)-ig.min(1)>.25*ig.max(1)+.004)&(sin>.5)&(ig.mean(1)<.35);ig[w2]=np.clip(ig[w2].mean(1,keepdims=True)*.35,.006,.03)
if O.get('limpio'):
    w2=(N[:,1]>float(O['limpio']))&(sin>.5);ig[w2]=np.median(ig[w2],0) if O.get('claro') is None else np.percentile(ig[w2],float(O['claro']),axis=0)
if O.get('dorso'):
    w2=(N[:,1]>float(O.get('corte','.3')))&(sin>.5);ig[w2]=[float(t) for t in O['dorso'].split(',')]
if O.get('tapa'):  # interior de la tapa que queda tapado en la foto: del mismo color que el que sí se ve cerca
    z9,y9b=[float(t) for t in O['tapa'].split(',')];zo=(v[:,2]>z9)&(v[:,1]>y9b)&(N[:,1]<-.2);ve=np.where(zo&(K[0][1]>.85))[0];oc=np.where(zo&(K[0][1]<.85))[0];ve=np.random.default_rng(0).choice(ve,min(len(ve),40000),False);ig[oc]=np.median(K[0][2][ve][cKDTree(v[ve]).query(v[oc],k=300,workers=-1)[1]],1);print('tapa',len(oc),len(ve))
if O.get('base'):  # peana de metal oscuro, sin restos de la foto
    w2=v[:,2]<float(O['base']);ig[w2]=(.06,.06,.065)
    for k9 in K:k9[1][w2]=0
if O.get('duo'):  # dorso de dos tonos (PS5 Pro): cada zona toma el claro o el oscuro que más se repite alrededor
    u9,cla,osc9=float(O['duo']),[.62,.64,.68],[.012,.012,.014];h9=.01;gx,gz=((v[:,0]-v[:,0].min())/h9).astype(int),((v[:,2]-v[:,2].min())/h9).astype(int);YM=np.full((gx.max()+1,gz.max()+1),-9.);np.maximum.at(YM,(gx,gz),v[:,1]);bk=np.where((N[:,1]>.2)&(v[:,1]>nd.maximum_filter(YM,3)[gx,gz]-.06))[0];rs=np.random.default_rng(0);mu=rs.choice(bk,min(40000,len(bk)),False);lu=(ig[mu].mean(1)>u9).astype(float);fj=[float(t) for t in O.get('franja','0,0').split(',')];zz9=(v[bk,2]-v[:,2].min())/np.ptp(v[:,2]);fr=(1-np.clip((zz9-fj[0])/.004,0,1)*np.clip((fj[1]-zz9)/.004,0,1))[:,None];ig[bk]=fr*np.array(cla)+(1-fr)*np.array(osc9);print('duo',fr.mean().round(2))
if O.get('sensor'):  # parte de atrás de un reloj: cerámica oscura con aro claro, sin los dibujos inventados
    r1,r2=[float(t) for t in O['sensor'].split(',')];bk=(N[:,1]>.5)&(v[:,1]<np.percentile(v[:,1],45))&(sin>.5);cx,cz=[(np.percentile(v[bk,i],2)+np.percentile(v[bk,i],98))/2 for i in(0,2)];rr=np.hypot(v[:,0]-cx,v[:,2]-cz);ce=np.median(ig[bk&(rr>r2)],0);a9=np.clip((rr-r1)/.012,0,1)[:,None];ig[bk]=((1-a9)*np.array([.014,.014,.016])+a9*ce)[bk];print('sensor',bk.sum(),cx.round(3),cz.round(3),ce.round(2))
bpy.ops.wm.read_factory_settings(use_empty=True);me=bpy.data.meshes.new('m');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype('i'));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'));me.update(calc_edges=True);me.validate();
o=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(o);me.shade_smooth();sm=o.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=int(O.get('sua','3'))
L=np.empty(len(me.loops),'i');me.loops.foreach_get('vertex_index',L)
mt=bpy.data.materials.new('c');mt.use_nodes=True;NN=mt.node_tree.nodes;ln=mt.node_tree.links.new;bs=NN['Principled BSDF'];bs.inputs['Roughness'].default_value=float(O['ru'])
def punto(nom,datos):
    q=me.attributes.new(nom,'FLOAT_COLOR','POINT');q.data.foreach_set('color',np.c_[datos,np.ones(len(v))].ravel().astype('f'));nn=NN.new('ShaderNodeAttribute');nn.attribute_name=nom;return nn.outputs['Color']
act=punto('base',ig)
for i,(uv,pe,_) in reversed(list(enumerate(K))):
    l=me.uv_layers.new(name=f'u{i}');l.data.foreach_set('uv',uv[L].ravel().astype('f'));nom=['frente']+(['atras'] if O['atras'] else [])+(['espejo'] if O['espejo'] in 'xy' else [])
    t=NN.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/tmp/{nom[i]}_{PID}.png');t.extension='EXTEND';t.interpolation='Cubic';u=NN.new('ShaderNodeUVMap');u.uv_map=f'u{i}';ln(u.outputs[0],t.inputs[0])
    m=NN.new('ShaderNodeMix');m.data_type='RGBA';ln(punto(f'p{i}',np.repeat(pe[:,None],3,1)),m.inputs[0]);ln(act,m.inputs[6]);ln(t.outputs[0],m.inputs[7]);act=m.outputs[2]
ln(act,bs.inputs['Base Color']);me.materials.append(mt)
if PAN is not None:
    x0,x1,z0,z1,ra,yt=PAN
    def aro(i,y):
        r=max(ra-i,.004);P=[]
        for cx,cz,a0 in((x1-i-r,z1-i-r,0),(x0+i+r,z1-i-r,90),(x0+i+r,z0+i+r,180),(x1-i-r,z0+i+r,270)):
            for k in range(25):t=math.radians(a0+k*3.75);P.append((cx+r*math.cos(t),y,cz+r*math.sin(t)))
        return P
    A9=[aro(.0005,yt-.02)]+[aro(.0005+.009*(1-math.cos(math.radians(q))),yt+.0035-.009*(1-math.sin(math.radians(q)))) for q in(0,22,45,67,90)];n9=100;V9=[p for r in A9 for p in r];F9=[]
    for j in range(len(A9)-1):
        for k in range(n9):F9.append((j*n9+k,j*n9+(k+1)%n9,(j+1)*n9+(k+1)%n9,(j+1)*n9+k))
    F9.append(tuple((len(A9)-1)*n9+k for k in range(n9)));mp=bpy.data.meshes.new('pan');mp.from_pydata(V9,[],F9);mp.update();l=mp.uv_layers.new(name='u')
    for lo9 in mp.loops:
        c9=mp.vertices[lo9.vertex_index].co;l.data[lo9.index].uv=(1-(c9.x-x0)/(x1-x0),(c9.z-z0)/(z1-z0))
    op=bpy.data.objects.new('pan',mp);bpy.context.collection.objects.link(op);op.parent=o
    for p in mp.polygons[:-1]:p.use_smooth=True
    m9=bpy.data.materials.new('pan');m9.use_nodes=True;n8=m9.node_tree.nodes;b9=n8['Principled BSDF'];b9.inputs['Roughness'].default_value=.18;b9.inputs['Base Color'].default_value=(.006,.006,.007,1)
    if O['pantalla']!='negra':
        t=n8.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/home/claude/pv/m3g_sal/'+O['pantalla']);t.extension='EXTEND';t.interpolation='Cubic';m9.node_tree.links.new(t.outputs[0],b9.inputs['Base Color']);m9.node_tree.links.new(t.outputs[0],b9.inputs['Emission Color']);b9.inputs['Emission Strength'].default_value=.3
    mp.materials.append(m9);m10=bpy.data.materials.new('aro');m10.use_nodes=True;q9=m10.node_tree.nodes['Principled BSDF'];q9.inputs['Base Color'].default_value=(.01,.01,.012,1);q9.inputs['Roughness'].default_value=.3;mp.materials.append(m10)
    for p in mp.polygons[:-1]:p.material_index=1
    bm=__import__('bmesh').new();bm.from_mesh(mp);__import__('bmesh').ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(mp);bm.free()
an=2*np.hypot(v[:,0],v[:,1]).max();E.luces(H);s=E.camara(H,an,int(O['px']),int(O['ms']));osc=1.8 if K[0][2][w].mean()<.08 else 1;osc*=float(O['luz'])
for l in bpy.data.lights:l.energy*=osc
bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value*=osc**.8;o.rotation_mode='XYZ'
for x in ang.split(','):
    o.rotation_euler=(0,0,math.radians(float(x)));s.render.filepath=f'{sal}_{x}.png';bpy.ops.render.render(write_still=True)
