import bpy, math, random, sys, time, os
from mathutils import Vector, noise
R=random.Random(7)
W,H=int(os.environ.get('ANCHO',1280)),int(os.environ.get('ALTO',720)); BASE=os.path.dirname(os.path.abspath(__file__)); NN=int(os.environ.get('N',72)); PARTE=int(os.environ.get('PARTE',0)); DE=int(os.environ.get('DE',1)); MU=int(os.environ.get('MUESTRAS',14)); HI=int(os.environ.get('HILOS',2))
def nueva(fondo=(.02,.02,.02), fuerza=1, muestras=14):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=MU; c.use_adaptive_sampling=True; c.adaptive_threshold=.09
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=12; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.threads_mode='FIXED'; s.render.threads=HI; s.render.use_persistent_data=True
    s.render.resolution_x=W; s.render.resolution_y=H; s.render.image_settings.file_format='PNG'
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(*fondo,1); bg.inputs[1].default_value=fuerza
    return s
def mundo(col,f=1):
    bg=next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'); bg.inputs[0].default_value=(*col,1); bg.inputs[1].default_value=f
def hexc(h):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)
def mat(col='#ffffff',rug=.5,metal=0,sss=0,capa=0,trans=0,emi=None,ef=0,nombre='m',ruido=None,bump=None,ior=1.45):
    """ruido=(escala,color2,contraste,estirar) mezcla dos colores; bump=(escala,fuerza)"""
    m=bpy.data.materials.new(nombre); m.use_nodes=True; nt=m.node_tree
    p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    I=p.inputs; I['Base Color'].default_value=(*hexc(col),1); I['Roughness'].default_value=rug; I['Metallic'].default_value=metal
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.1,.05,.03); I['Coat Weight'].default_value=capa; I['Coat Roughness'].default_value=.08
    I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior
    if emi: I['Emission Color'].default_value=(*hexc(emi),1); I['Emission Strength'].default_value=ef
    if ruido or bump:
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'],mp.inputs[0])
    if ruido:
        e,c2,k,est=(list(ruido)+[(1,1,1)])[:4]; mp.inputs['Scale'].default_value=est
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=e; n.inputs['Detail'].default_value=6; nt.links.new(mp.outputs[0],n.inputs['Vector'])
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.5-k; r.color_ramp.elements[1].position=.5+k
        r.color_ramp.elements[0].color=(*hexc(col),1); r.color_ramp.elements[1].color=(*hexc(c2),1)
        nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],I['Base Color'])
    if bump:
        n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=bump[0]; n2.inputs['Detail'].default_value=4; nt.links.new(mp.outputs[0],n2.inputs['Vector'])
        b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump[1]; b.inputs['Distance'].default_value=.02; nt.links.new(n2.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],I['Normal'])
    return m
def madera(c1='#5a3218',c2='#8d5a30',rug=.45,eje=0,esc=3,capa=.15):
    est=[14,14,14]; est[eje]=.9
    return mat(c1,rug,capa=capa,ruido=(esc,c2,.16,tuple(est)),bump=(esc*1.5,.25),nombre='madera')
def obj(me,m=None,loc=(0,0,0),nom='o',suave=True):
    o=bpy.data.objects.new(nom,me); bpy.context.collection.objects.link(o); o.location=loc
    if m: 
        if not me.materials: me.materials.append(m)
    if suave: 
        for f in me.polygons: f.use_smooth=True
    return o
def _ult(m,suave,bis=0,seg=3):
    o=bpy.context.object
    if m: o.data.materials.append(m)
    if bis:
        k=o.modifiers.new('b','BEVEL'); k.width=bis; k.segments=seg; k.limit_method='ANGLE'
    if suave:
        for f in o.data.polygons: f.use_smooth=True
    return o
def cubo(d,loc,m,bis=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=d; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return _ult(m,False,bis)
def cil(r,h,loc,m,bis=.01,v=64,rot=(0,0,0),r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,vertices=v,rotation=rot)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=loc,vertices=v,rotation=rot)
    o=_ult(m,True,bis); 
    o.modifiers.new('n','WEIGHTED_NORMAL') if bis else None
    return o
def esf(r,loc,m,sub=3,esc=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=r,subdivisions=sub,location=loc,rotation=rot); o=_ult(m,True); o.scale=esc; return o
def toro(R_,r,loc,m,rot=(0,0,0),a=64,b=16):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r,location=loc,rotation=rot,major_segments=a,minor_segments=b); return _ult(m,True)
def torno(perfil,m,loc=(0,0,0),n=96):
    """perfil: lista (r,z) girada alrededor de Z"""
    vs=[];fs=[];k=len(perfil)
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in perfil: vs.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(n):
        for j in range(k-1):
            a,b=i*k+j,((i+1)%n)*k+j; fs.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('t'); me.from_pydata(vs,[],fs); o=obj(me,m,loc); return o
def deforma(o,f,e,semilla=0):
    for v in o.data.vertices:
        n=noise.noise(v.co*e+Vector((semilla,semilla*.7,0))); v.co+=v.co.normalized()*n*f
def copia(o,loc,rot=(0,0,0),esc=1):
    c=o.copy(); bpy.context.collection.objects.link(c); c.location=loc; c.rotation_euler=rot; c.scale=(esc,)*3 if isinstance(esc,(int,float)) else esc; return c
def luz(tipo,loc,mira=(0,0,0),e=100,tam=1,col='#ffffff'):
    l=bpy.data.lights.new('l',tipo); l.energy=e; l.color=hexc(col)
    if tipo=='AREA': l.size=tam
    elif tipo=='SUN': l.angle=tam
    else: l.shadow_soft_size=tam
    o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc; apunta(o,mira); return o
def apunta(o,p): o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def camara(lente=50,dof=None):
    c=bpy.data.cameras.new('c'); c.lens=lente; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); bpy.context.scene.camera=o
    if dof: c.dof.use_dof=True; c.dof.aperture_fstop=dof
    return o
def pon_cam(o,loc,mira,foco=None):
    o.location=loc; apunta(o,mira)
    if o.data.dof.use_dof: o.data.dof.focus_distance=(Vector(foco or mira)-Vector(loc)).length
cl=lambda x:max(0,min(1,x))
def tramo(t,a,b): return cl((t-a)/(b-a))
sm=lambda x:x*x*(3-2*x)
def sal(x): return 1-(1-x)**3
def bote(x):
    if x<.7: return (x/.7)**2
    y=(x-.7)/.3; return 1-.07*math.sin(math.pi*y)*(1-y)
mez=lambda a,b,t:tuple(p+(q-p)*t for p,q in zip(a,b))
def cae(o,dst,t,a,b,alto=3,giro=2):
    """o cae hasta dst entre a y b"""
    x=tramo(t,a,b); o.hide_render=x<=0; k=bote(x); o.location=(dst[0],dst[1],dst[2]+alto*(1-k)); r=o['r'] if 'r' in o else (0,0,0)
    o.rotation_euler=(r[0]+giro*(1-k),r[1]+giro*.7*(1-k),r[2])
def corre(nombre,fn,N=None):
    N=N or NN
    s=bpy.context.scene; d=f'{BASE}/out/{nombre}'; os.makedirs(d,exist_ok=True)
    a=sys.argv[1:]; ts=[float(x) for x in a[0].split(',')] if a else None
    if ts:
        os.makedirs(BASE+"/pru",exist_ok=True)
        s.render.resolution_percentage=int(a[1]) if len(a)>1 else 60
        for t in ts:
            t0=time.time(); fn(t); s.render.filepath=f'{BASE}/pru/{nombre}_{t:.2f}.png'; bpy.ops.render.render(write_still=True); print('PRUEBA',nombre,t,round(time.time()-t0,1),flush=True)
        return
    for i in range(PARTE,N,DE):
        f=f'{d}/{i+1:03d}.png'
        if os.path.exists(f): continue
        fn(i/(N-1)); s.render.filepath=f; bpy.ops.render.render(write_still=True)
    print('LISTO',nombre,flush=True)

def vidrio(tinte='#ffffff',brillo=.12):
    """cristal fino sin refracción (rápido y limpio)"""
    m=bpy.data.materials.new('v'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*hexc(tinte),1)
    g=nt.nodes.new('ShaderNodeBsdfAnisotropic') if False else nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.02; f=nt.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=brillo; x=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(f.outputs['Facing'],x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(g.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0]); return m
