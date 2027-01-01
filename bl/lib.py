import sys,os,math,importlib.util
from types import SimpleNamespace as NS
import bpy,bmesh,numpy as np
from mathutils import Vector
sp=importlib.util.spec_from_file_location('est','/home/claude/pv/m3/estudio2.py');est=importlib.util.module_from_spec(sp);sp.loader.exec_module(est)
def nuevo():bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(n,c,ru=.4,me=0,luz=0,capa=0,alfa=1,grano=0,ior=1.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=ru;I['Metallic'].default_value=me;I['IOR'].default_value=ior;I['Coat Weight'].default_value=capa;I['Coat Roughness'].default_value=.04;I['Alpha'].default_value=alfa
    if luz:I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=luz
    if grano:
        t=m.node_tree;x=t.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=grano;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.06;bu.inputs['Distance'].default_value=.4;g=t.nodes.new('ShaderNodeTexCoord');t.links.new(g.outputs['Object'],x.inputs['Vector']);t.links.new(x.outputs['Fac'],bu.inputs['Height']);t.links.new(bu.outputs[0],I['Normal'])
    return m
def obj(n,V,F,m,suave=True,ang=35):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,v)) for v in V],[],F);me.validate();me.update();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    if suave:
        for p in me.polygons:p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(ang))
    return o
def bisel(o,r,seg=3,ang=40):
    d=o.modifiers.new('b','BEVEL');d.width=r;d.segments=seg;d.limit_method='ANGLE';d.angle_limit=math.radians(ang);d.harden_normals=False
    for p in o.data.polygons:p.use_smooth=True
    return o
def rejilla(nu,nv,f,cu=False):
    V=[f(u/(nu-1),v/(nv-1)) for v in range(nv) for u in range(nu)];F=[(v*nu+u,v*nu+u+1,(v+1)*nu+u+1,(v+1)*nu+u) for v in range(nv-1) for u in range(nu-1)];return V,F
def chapa(n,nu,nv,f,g,m,r=.6):
    """pieza cerrada entre dos superficies f (fuera) y g (dentro) con la misma rejilla"""
    A,F=rejilla(nu,nv,f);B,_=rejilla(nu,nv,g);k=len(A);Fs=list(F)+[tuple(reversed([i+k for i in q])) for q in F]
    bor=[*range(nu-1),*[(v+1)*nu-1 for v in range(nv-1)],*[nv*nu-1-u for u in range(nu-1)],*[(nv-1-v)*nu for v in range(nv-1)]]
    Fs+=[(bor[i],bor[(i+1)%len(bor)],bor[(i+1)%len(bor)]+k,bor[i]+k) for i in range(len(bor))]
    o=obj(n,A+B,Fs,m);bisel(o,r,3,50);return o
def caja(n,c,t,m,r=0,seg=4,rot=None):
    x,y,z=[a/2 for a in t];o=obj(n,[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m);o.location=c
    if r:bisel(o,r,seg)
    if rot:o.rotation_euler=rot
    return o
def rr(w,h,r,n=12):
    """contorno de rectángulo redondeado centrado"""
    P=[];r=min(r,w/2-1e-3,h/2-1e-3)
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):t=math.radians(a+90*i/n);P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
def circ(r,n=64):return [(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)]
def prisma(n,P,y0,y1,m,r=0,seg=4,eje='y',en=(0,0,0)):
    """extrusión de un contorno (x,z) a lo largo de y"""
    k=len(P);e=(lambda p,t:(p[0],t,p[1])) if eje=='y' else (lambda p,t:(t,p[0],p[1])) if eje=='x' else (lambda p,t:(p[0],p[1],t))
    o=obj(n,[e(p,y0) for p in P]+[e(p,y1) for p in P],[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)],m,ang=30);o.location=en
    if r:bisel(o,r,seg,50)
    return o
def rev(n,perf,m,en=(0,0,0),eje='y',k=96,ang=30):
    """torno: perfil [(radio, altura)]"""
    V=[];F=[];q=len(perf)
    for i in range(k):
        a=2*math.pi*i/k
        for r,h in perf:V.append((r*math.cos(a),h,r*math.sin(a)) if eje=='y' else (r*math.cos(a),r*math.sin(a),h) if eje=='z' else (h,r*math.cos(a),r*math.sin(a)))
    for i in range(k):
        for j in range(q-1):F.append((i*q+j,((i+1)%k)*q+j,((i+1)%k)*q+j+1,i*q+j+1))
    o=obj(n,V,F,m,ang=ang);b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();o.location=en;return o
def quita(o,c,ex=True):
    d=o.modifiers.new('q','BOOLEAN');d.object=c;d.operation='DIFFERENCE';d.solver='EXACT';c.hide_render=True;c.hide_viewport=True;c['corte']=1
    return o
def calco(n,ruta,f,m,niv=.5,inv=False,alto=1,paso=1.2,canal=None):
    """dibujo de una imagen convertido en malla; f(u,v) con u,v en unidades de alto, centrado"""
    from PIL import Image
    from skimage.measure import find_contours,approximate_polygon
    a=Image.open(ruta).convert('RGBA');A=np.asarray(a).astype(float)/255;g=A[...,3] if canal=='alfa' else A[...,:3].mean(2)*A[...,3]+(1-A[...,3]);g=1-g if not inv and canal!='alfa' else g
    ys,xs=np.where(g>niv);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();h=y1-y0;g=np.pad(g,2)
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH'
    for c in find_contours(g,niv):
        c=approximate_polygon(c-2,paso*.4)
        if len(c)<4:continue
        s=cu.splines.new('POLY');s.points.add(len(c)-2);s.use_cyclic_u=True
        for i,(y,x) in enumerate(c[:-1]):s.points[i].co=((x-(x0+x1)/2)/h*alto,-(y-(y0+y1)/2)/h*alto,0,1)
    return tela(cu,f,m,alto/14)
def texto(n,t,f,m,alto=1,fuente=None,cerca=.05,espacio=1):
    cu=bpy.data.curves.new(n,'FONT');cu.body=t;cu.size=alto;cu.align_x='CENTER';cu.align_y='CENTER';cu.space_character=espacio
    if fuente:cu.font=bpy.data.fonts.load(fuente)
    return tela(cu,f,m,alto/10)
def tela(cu,f,m,paso):
    o=bpy.data.objects.new(cu.name,cu);bpy.context.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    b=bmesh.new();b.from_mesh(me);bmesh.ops.triangulate(b,faces=b.faces)
    for _ in range(4):
        E=[e for e in b.edges if e.calc_length()>paso]
        if not E:break
        bmesh.ops.subdivide_edges(b,edges=E,cuts=1);bmesh.ops.triangulate(b,faces=b.faces)
    for v in b.verts:v.co=Vector(f(v.co.x,v.co.y))
    b.to_mesh(me);b.free();me.materials.clear();me.materials.append(m);q=bpy.data.objects.new(me.name,me);bpy.context.collection.objects.link(q)
    for p in me.polygons:p.use_smooth=True
    return q
def pchip(X,Y):
    from scipy.interpolate import PchipInterpolator as P
    p=P(X,Y);return lambda t:float(p(min(max(t,X[0]),X[-1])))
def junta():
    """aplica modificadores, centra, escala a 2 y cuelga todo de un eje de giro"""
    dg=bpy.context.evaluated_depsgraph_get();L=[o for o in bpy.data.objects if o.type=='MESH' and not o.get('corte')];N=[]
    bpy.context.view_layer.update()
    for o in L:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_world);N.append((o.name,me))
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    P=np.concatenate([np.array([v.co for v in m.vertices]).reshape(-1,3) for _,m in N]);lo,hi=P.min(0),P.max(0);z=2/max(hi-lo);c=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])
    from mathutils import Matrix
    T=Matrix.Scale(z,4)@Matrix.Translation(-Vector(c));e=bpy.data.objects.new('giro',None);bpy.context.collection.objects.link(e)
    for n,m in N:m.transform(T);o=bpy.data.objects.new(n,m);bpy.context.collection.objects.link(o);o.parent=e
    Q=(P-c)*z;print('medidas',(hi-lo).round(1),'caras',sum(len(m.polygons) for _,m in N));return e,float((hi-lo)[2]*z),float(2*np.hypot(Q[:,0],Q[:,1]).max())
def fotos(k,angs,px,ms,sal='/home/claude/pv/bl/s',zoom=None):
    e,al,an=junta();est.luces(al);s=est.camara(al,an,px,ms);s.render.use_persistent_data=True
    for a in angs:e.rotation_euler=(0,0,math.radians(a));s.render.filepath=f'{sal}/{k}_{a:04d}.png';bpy.ops.render.render(write_still=True)
    return e,al,an
def chaikin(P,k=2):
    P=np.array(P,float)
    for _ in range(k):Q=np.roll(P,-1,0);P=np.stack([.75*P+.25*Q,.25*P+.75*Q],1).reshape(-1,2)
    return P
class Sdf2:
    """distancia con signo a un contorno (negativa dentro), suavizada"""
    def __init__(s,P,h=.25,m=14,suave=0):
        from PIL import Image,ImageDraw
        from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G
        P=np.array(P,float);s.o=P.min(0)-m;s.h=h;n=np.ceil((P.max(0)+m-s.o)/h).astype(int)+1;k=3
        I=Image.new('L',(int(n[0]*k),int(n[1]*k)),0);ImageDraw.Draw(I).polygon([tuple(((p-s.o)/h+.5)*k) for p in P],fill=255)
        a=np.asarray(I)>0;d=(E(~a)-E(a))*h/k;d=d.reshape(n[1],k,n[0],k).mean((1,3));s.d=G(d,suave/h) if suave else d
    def __call__(s,x,z):
        from scipy.ndimage import map_coordinates as C
        x,z=np.broadcast_arrays(x,z);return C(s.d,[(z-s.o[1])/s.h,(x-s.o[0])/s.h],order=1,mode='nearest')
def sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)   # unión suave
def implic(n,f,lo,hi,h,m,ang=60,alisa=0):
    """malla de una función (negativa dentro) por cubos"""
    from skimage.measure import marching_cubes
    A=[np.arange(lo[i],hi[i]+h,h,dtype=np.float32) for i in range(3)];X,Y,Z=np.meshgrid(*A,indexing='ij');d=f(X,Y,Z).astype(np.float32);d=np.pad(d,1,constant_values=9)
    v,F,_,_=marching_cubes(d,0);v=(v-1)*h+np.array(lo)
    me=bpy.data.meshes.new(n);me.vertices.add(len(v));me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.loops.add(len(F)*3);me.loops.foreach_set('vertex_index',F[:,::-1].astype(np.int32).ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*3,3,dtype=np.int32));me.update();me.validate()
    o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    for p in me.polygons:p.use_smooth=True
    if alisa:d=o.modifiers.new('s','SMOOTH');d.factor=.5;d.iterations=alisa
    me.set_sharp_from_angle(angle=math.radians(ang)) if ang<180 else None
    return o
def pantalla(n,w,h,r,ruta,en,ru=.12,luz=.9):
    """plano con una imagen encendida; w×h en mm, mirando a -y"""
    P=rr(w,h,r,8);o=obj(n,[(x,0,z) for x,z in P],[tuple(range(len(P)))],None or bpy.data.materials.new(n),suave=False);me=o.data;u=me.uv_layers.new(name='uv')
    for l in me.loops:c=me.vertices[l.vertex_index].co;u.data[l.index].uv=(c.x/w+.5,c.z/h+.5)
    m=me.materials[0];m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(ruta);i.interpolation='Cubic';t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=luz;b.inputs['Base Color'].default_value=(.004,.004,.005,1);b.inputs['Roughness'].default_value=ru;o.location=en
    if me.polygons[0].normal.y>0:me.flip_normals()
    return o
