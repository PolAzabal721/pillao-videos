import bpy, math, sys, os
from mathutils import Vector
D=os.path.dirname(os.path.abspath(__file__))+'/'; T=D+'tex/'
FPS=30; DUR=10
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=FPS*DUR
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=100
sc.render.engine='CYCLES'; sc.cycles.device='CPU'
sc.cycles.samples=int(os.environ.get('MUESTRAS','24')); sc.cycles.use_denoising=True
try: sc.cycles.denoiser='OPENIMAGEDENOISE'
except: pass
sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=2; sc.cycles.glossy_bounces=2; sc.cycles.transparent_max_bounces=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=94

def col(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]

MATS={}
def mat(nombre,h,rough=.45,spec=.5,metal=0):
    k=(nombre,h,rough)
    if k in MATS: return MATS[k]
    m=bpy.data.materials.new(nombre); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=col(h)
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    MATS[k]=m; return m
def mat_img(nombre,ruta,rough=.5,alfa=False,emis=0):
    m=bpy.data.materials.new(nombre); m.use_nodes=True; nt=m.node_tree
    b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(ruta)
    nt.links.new(t.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if alfa: nt.links.new(t.outputs['Alpha'],b.inputs['Alpha'])
    if emis:
        nt.links.new(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emis
    return m
def mat_proc(nombre,c1,c2,escala=40,rough=.85,bump=.15,tipo='noise'):
    m=bpy.data.materials.new(nombre); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord')
    if tipo=='noise':
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=escala; n.inputs['Detail'].default_value=8
    else:
        n=nt.nodes.new('ShaderNodeTexBrick'); n.inputs['Scale'].default_value=escala; n.inputs['Color1'].default_value=col(c1); n.inputs['Color2'].default_value=col(c2); n.inputs['Mortar'].default_value=col('#9a9a96'); n.inputs['Mortar Size'].default_value=.012
    nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=col(c1); r.color_ramp.elements[1].color=col(c2)
    nt.links.new(n.outputs['Fac'],r.inputs['Fac'])
    nt.links.new((n.outputs['Color'] if tipo!='noise' else r.outputs['Color']),b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; nt.links.new(n.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=rough; return m

def caja(nombre,dim,pos,m,bev=.04,padre=None,seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1,location=pos); o=bpy.context.object; o.name=nombre
    o.scale=dim; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=seg; md.limit_method='NONE'
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    if bev: o.modifiers.new('wn','WEIGHTED_NORMAL')
    if padre: o.parent=padre; o.location=pos
    return o
def plano(nombre,w,h,pos,rot,m,padre=None):
    bpy.ops.mesh.primitive_plane_add(size=1,location=pos,rotation=rot); o=bpy.context.object; o.name=nombre
    o.scale=(w,h,1); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    if padre: o.parent=padre; o.location=pos; o.rotation_euler=rot
    return o
def vacio(nombre,pos,padre=None):
    o=bpy.data.objects.new(nombre,None); bpy.context.collection.objects.link(o); o.location=pos
    if padre: o.parent=padre
    return o

# ---------- cielo y sol ----------
w=bpy.data.worlds.new('cielo'); sc.world=w; w.use_nodes=True; nt=w.node_tree
sky=nt.nodes.new('ShaderNodeTexSky'); sky.sky_type='MULTIPLE_SCATTERING'
try: sky.sun_elevation=math.radians(38); sky.sun_rotation=math.radians(150); sky.altitude=100
except: pass
nt.links.new(sky.outputs['Color'],nt.nodes['Background'].inputs['Color']); nt.nodes['Background'].inputs['Strength'].default_value=.22
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(52),0,math.radians(150-180+35)))
sol=bpy.context.object; sol.data.energy=4.2; sol.data.angle=math.radians(3); sol.data.color=(1,.95,.88)

# nubes
nube=mat('nube','#ffffff',.9)
for i,(x,y,z) in enumerate([(-14,-40,22),(6,-45,26),(20,-38,19),(-3,-50,30)]):
    for dx,dz,w in ((0,0,6),(3,1.2,4),(-3,.8,4),(1,2,3.5)):
        caja('nube',(w,3,1.8),(x+dx,y,z+dz),nube,bev=.6)
# ---------- calle ----------
asf=mat_proc('asfalto','#6a6866','#7d7a76',escala=60,rough=.9,bump=.25)
acera=mat_proc('acera','#c9c6bd','#bdb9ae',escala=3,rough=.8,tipo='brick')
caja('asfalto',(60,80,.2),(0,0,-.1),asf,bev=0)
caja('acera',(60,6,.3),(0,-5,.05),acera,bev=.02)          # acera delante de la tienda (y negativo = fondo)
caja('bordillo',(60,.35,.32),(0,-1.85,.06),mat('bordillo','#a9a69e',.7),bev=.03)
blanco=mat('linea','#f2f2ee',.6)
for i in range(-6,8): caja(f'linea{i}',(.25,2.2,.02),(0,i*4.5+5+ (0),.005) if False else (i*4.5,4.2,.005),blanco,bev=0)
caja('acera2',(60,5,.3),(0,13,.05),acera,bev=.02)

# ---------- edificios ----------
def edificio(x,ancho,alto,color,letrero=None,fondo=-8.5):
    g=vacio('ed',(x,fondo,0))
    caja('muro',(ancho,5,alto),(0,0,alto/2),mat('m'+color,color,.75),bev=.06,padre=g)
    vid=mat('vidrio','#9fc7e0',.08)
    pisos=int((alto-3.5)/2.6)
    for p in range(pisos):
        n=max(1,int(ancho/2.3))
        for k in range(n):
            xx=-ancho/2+ancho*(k+.5)/n
            caja('marco',(1.25,.12,1.45),(xx,2.53,4.6+p*2.6),mat('marco','#f1efe8',.5),bev=.02,padre=g)
            caja('vent',(1.05,.1,1.25),(xx,2.56,4.6+p*2.6),vid,bev=.01,padre=g)
    caja('cornisa',(ancho+.3,5.3,.35),(0,0,alto),mat('corn','#e9e6de',.6),bev=.05,padre=g)
    if letrero:
        plano('letr',ancho*.7,ancho*.7/4,(0,2.62,3.2),(math.radians(90),0,math.radians(180)),mat_img('l'+letrero,T+f'letrero_{letrero}.png',emis=.3),padre=g)
        vit=caja('escap',(ancho*.8,.1,2),(0,2.56,1.3),vid,bev=.02,padre=g)
    return g
edificio(-9.2,8,11,'#d9c9a8','banco'); edificio(9.3,8,13,'#b7c4cf','super'); edificio(17.5,7,9,'#e4b8a0','cafe')
edificio(-17,7,14,'#c9d2c0','cafe')
# tienda de juegos (centro)
g=vacio('tienda',(0,-8.5,0))
caja('muroT',(10,5,9),(0,0,4.5),mat('tiendaM','#3a3f52',.6),bev=.06,padre=g)
caja('cornT',(10.3,5.3,.35),(0,0,9),mat('cornT','#2a2e3c',.5),bev=.05,padre=g)
plano('rotulo',8,1.56,(0,2.62,6.9),(math.radians(90),0,math.radians(180)),mat_img('rot',T+'rotulo.png',emis=1.2),padre=g)
caja('marcoEsc',(8.4,.2,4.4),(0,2.5,2.6),mat('marcoE','#ffd23f',.35),bev=.04,padre=g)
caja('escaparate',(8,.2,4),(0,2.56,2.6),mat('vidrioT','#a6cde6',.05),bev=.02,padre=g)
plano('poster',2.2,3.0,(-2.2,2.68,2.6),(math.radians(90),0,math.radians(180)),mat_img('post',T+'poster.png',emis=.25),padre=g)
plano('poster2',2.2,3.0,(2.2,2.68,2.6),(math.radians(90),0,math.radians(180)),mat_img('post2',T+'poster.png',emis=.25),padre=g)
# árboles low poly y farolas
hoja=mat('hoja','#3f9d48',.6); tron=mat('tronco','#7a5232',.8)
def arbol(x,y,s=1):
    caja('tr',(.35*s,.35*s,2.2*s),(x,y,1.1*s),tron,bev=.03)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1.3*s,location=(x,y,2.9*s)); o=bpy.context.object; o.data.materials.append(hoja); o.scale.z=1.15
for x in (-7,7,-26,26): arbol(x,-4.3,1.1)
for x in (-9,9): arbol(x,13.5,1.2)
for x in (-4.5,4.5):
    caja('farola',(.15,.15,4.2),(x,-2.4,2.1),mat('faro','#2b2f38',.4,metal=.6),bev=.02)
# coche aparcado al fondo derecha
cc=mat('coche','#d8352b',.25)
caja('coche',(4.2,1.9,1.0),(9,-.2,.75),cc,bev=.25)
caja('cabina',(2.4,1.7,.75),(8.8,-.2,1.55),mat('cab','#202630',.1),bev=.22)
for dx in (-1.4,1.4):
    for dy in (-.95,.95):
        bpy.ops.mesh.primitive_cylinder_add(radius=.42,depth=.3,location=(9+dx,-.2+dy,.42),rotation=(math.radians(90),0,math.radians(180))); bpy.context.object.data.materials.append(mat('rueda','#1b1b1d',.7))

# ---------- personajes ----------
PIEL='#f5c936'
def personaje(nombre,pos,camisa,pantalon,pelo,estilo):
    raiz=vacio(nombre,pos)
    cad=vacio(nombre+'_cadera',(0,0,2.0),raiz)
    caja('torso',(2.0,1.0,2.0),(0,0,1.0),mat('c'+camisa,camisa,.5),bev=.07,padre=cad)
    if nombre=='lucas':
        plano('logo',.6,.6,(.5,.51,1.45),(math.radians(90),0,math.radians(180)),mat_img('logo',T+'../tex/logo.png',.4),padre=cad)
    cuello=vacio(nombre+'_cuello',(0,0,2.0),cad)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.62,depth=1.2,location=(0,0,0)); cab=bpy.context.object
    md=cab.modifiers.new('b','BEVEL'); md.width=.16; md.segments=4; md.limit_method='ANGLE'
    for p in cab.data.polygons: p.use_smooth=True
    cab.data.materials.append(mat('piel',PIEL,.42)); cab.parent=cuello; cab.location=(0,0,.68)
    caras={}
    for k in ('normal','susto','feliz','chula'):
        bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object
        # curvar la cara sobre el cilindro
        o.scale=(1.05,1.05,1); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=16); bpy.ops.object.mode_set(mode='OBJECT')
        for v in o.data.vertices:
            x,y=v.co.x,v.co.y; a=x/.625; v.co.x=.625*math.sin(a); v.co.z=y; v.co.y=.625*math.cos(a)
        o.data.materials.append(mat_img('cara_'+nombre+k,T+f'cara_{k}.png',.45,alfa=True))
        o.parent=cuello; o.location=(0,.003,.68); caras[k]=o
        for p in o.data.polygons: p.use_smooth=True
    # pelo
    pm=mat('pelo'+pelo,pelo,.55)
    if estilo=='pinchos':
        caja('pelo',(1.38,1.38,.42),(0,-.04,1.3),pm,bev=.16,padre=cuello)
        caja('nuca',(1.38,.35,.9),(0,-.55,.95),pm,bev=.14,padre=cuello)
        for x,r in ((-.42,18),(0,0),(.42,-18)):
            o=caja('pincho',(.42,.42,.62),(x,.1,1.62),pm,bev=.14,padre=cuello); o.rotation_euler=(math.radians(28),math.radians(r),0)
    else:
        caja('pelo',(1.4,1.4,.45),(0,-.05,1.3),pm,bev=.15,padre=cuello)
        caja('melena',(1.42,.5,1.3),(0,-.55,.75),pm,bev=.15,padre=cuello)
        caja('coleta',(.45,.45,1.0),(0,-.85,.6),pm,bev=.18,padre=cuello)
    brazos={}
    for lado,s in (('i',-1),('d',1)):
        h=vacio(f'{nombre}_hombro_{lado}',(s*1.5,0,1.75),cad)
        caja('brazo',(1.0,1.0,1.55),(0,0,-.62),mat('c'+camisa,camisa,.5),bev=.07,padre=h)
        caja('mano',(.96,.96,.55),(0,0,-1.62),mat('piel',PIEL,.42),bev=.1,padre=h)
        brazos[lado]=h
    piernas={}
    for lado,s in (('i',-1),('d',1)):
        p=vacio(f'{nombre}_pierna_{lado}',(s*.5,0,0),cad)
        caja('pierna',(.98,1.0,1.75),(0,0,-.88),mat('p'+pantalon,pantalon,.6),bev=.07,padre=p)
        caja('zapato',(1.0,1.15,.3),(0,.06,-1.85),mat('zap','#22232a',.4),bev=.08,padre=p)
        piernas[lado]=p
    return dict(raiz=raiz,cad=cad,cuello=cuello,caras=caras,b=brazos,p=piernas)

from PIL import Image, ImageDraw, ImageFont
im=Image.new('RGBA',(256,256),(255,210,63,255));d=ImageDraw.Draw(im);d.text((128,128),'€',font=ImageFont.truetype(D+'bricolage.woff2',200),fill=(25,18,10),anchor='mm');im.save(T+'logo.png')

L=personaje('lucas',(-1.6,-1.0,.2),'#e2432f','#2c3550','#3b2416','pinchos')
S=personaje('sara',(9.0,1.2,0),'#2f7fe0','#3b3b46','#6b3a1c','coleta')
# móvil de Sara (en la mano derecha)
mov=caja('movil',(1.0,1.85,.12),(0,0,-2.0),mat('movc','#15161a',.2),bev=.04,padre=S['b']['i'])
plano('pantalla',.9,1.75,(0,0,-2.07),(math.radians(180),0,math.radians(180)),mat_img('pant',T+'movil.png',emis=.8),padre=S['b']['i'])

# ---------- animación ----------
def K(o,prop,frame,val,interp='BEZIER',ease='AUTO'):
    setattr(o,prop,val) if not isinstance(val,tuple) else setattr(o,prop,val)
    o.keyframe_insert(prop,frame=frame)
def kf(o,prop,claves):
    for t,v in claves:
        setattr(o,prop,v); o.keyframe_insert(prop,frame=round(t*FPS)+1)
def rot(o,claves,eje=None):  # claves: (t,(x,y,z)) en grados
    kf(o,'rotation_euler',[(t,tuple(math.radians(a) for a in v)) for t,v in claves])
def cara(P,claves):
    for t,k in claves:
        f=round(t*FPS)+1
        for n,o in P['caras'].items():
            o.hide_render=(n!=k); o.keyframe_insert('hide_render',frame=f)
            o.hide_viewport=(n!=k); o.keyframe_insert('hide_viewport',frame=f)

# LUCAS: 0-2 mira escaparate chulo; 2 susto (manos a la cabeza); 5 se gira a Sara; 7.3 feliz salta
rot(L['raiz'],[(0,(0,0,160)),(1.55,(0,0,165)),(1.95,(0,0,12)),(4.6,(0,0,8)),(5.1,(0,0,-55)),(7.0,(0,0,-50)),(7.4,(0,0,5)),(10,(0,0,0))])
kf(L['raiz'],'location',[(0,(-1.6,-1.0,.2)),(7.3,(-1.6,-1.0,.2)),(7.65,(-1.6,-1.0,1.6)),(8.0,(-1.6,-1.0,.2)),(8.3,(-1.6,-1.0,1.0)),(8.6,(-1.6,-1.0,.2)),(10,(-1.6,-1.0,.2))])
rot(L['b']['i'],[(0,(0,0,-6)),(1.6,(0,0,-6)),(1.95,(-160,0,-30)),(2.2,(-150,0,-25)),(4.6,(-155,0,-28)),(5.1,(0,0,-8)),(7.2,(0,0,-8)),(7.4,(-170,0,-20)),(10,(-170,0,-20))])
rot(L['b']['d'],[(0,(-40,0,5)),(0.6,(-80,0,10)),(1.6,(-80,0,10)),(1.95,(-160,0,30)),(2.2,(-150,0,25)),(4.6,(-155,0,28)),(5.1,(0,0,8)),(7.2,(0,0,8)),(7.4,(-170,0,20)),(10,(-170,0,20))])
rot(L['cuello'],[(0,(0,0,0)),(1.9,(0,0,0)),(2.1,(10,0,0)),(3.3,(10,0,-8)),(4.4,(10,0,8)),(5.1,(0,0,0)),(6.2,(-5,0,10)),(7.3,(0,0,0)),(8.5,(0,0,-6)),(10,(0,0,6))])
rot(L['cad'],[(0,(0,0,0)),(1.9,(0,0,0)),(2.05,(-8,0,0)),(2.3,(0,0,0)),(10,(0,0,0))])
rot(L['p']['i'],[(0,(0,0,0)),(7.3,(0,0,0)),(7.5,(-25,0,0)),(7.8,(10,0,0)),(8.1,(0,0,0)),(10,(0,0,0))])
rot(L['p']['d'],[(0,(0,0,0)),(7.3,(0,0,0)),(7.5,(20,0,0)),(7.8,(-10,0,0)),(8.1,(0,0,0)),(10,(0,0,0))])
cara(L,[(0,'chula'),(1.9,'susto'),(5.0,'normal'),(6.6,'susto'),(7.25,'feliz')])
# SARA: entra andando desde la derecha (2.6-4.8), señala con el móvil (5.2), lo enseña a cámara
anda=[]
for i in range(0,14):
    t=2.6+i*.16; a=28*(1 if i%2==0 else -1)
    anda.append((t,a))
kf(S['raiz'],'location',[(0,(9.0,1.2,0)),(2.6,(9.0,1.2,0)),(4.8,(2.4,.4,0)),(10,(2.4,.4,0))])
rot(S['raiz'],[(0,(0,0,90)),(2.6,(0,0,90)),(4.6,(0,0,90)),(5.0,(0,0,25)),(7.2,(0,0,22)),(7.5,(0,0,8)),(10,(0,0,5))])
rot(S['p']['i'],[(0,(0,0,0)),(2.6,(0,0,0))]+[(t,(a,0,0)) for t,a in anda]+[(4.9,(0,0,0)),(10,(0,0,0))])
rot(S['p']['d'],[(0,(0,0,0)),(2.6,(0,0,0))]+[(t,(-a,0,0)) for t,a in anda]+[(4.9,(0,0,0)),(10,(0,0,0))])
rot(S['b']['i'],[(0,(0,0,-6)),(2.6,(0,0,-6))]+[(t,(-a*.8,0,-6)) for t,a in anda]+[(4.9,(0,0,-6)),(5.3,(78,0,-28)),(6.2,(82,0,-25)),(7.2,(80,0,-28)),(7.5,(-160,0,-8)),(10,(-160,0,-8))])
rot(S['b']['d'],[(0,(0,0,6)),(2.6,(0,0,6))]+[(t,(a*.8,0,6)) for t,a in anda]+[(4.9,(0,0,6)),(7.4,(0,0,6)),(7.6,(-150,0,15)),(10,(-150,0,15))])
rot(S['cuello'],[(0,(0,0,0)),(5.0,(0,0,0)),(5.3,(0,0,-25)),(6.4,(0,0,-22)),(7.0,(0,0,0)),(10,(0,0,-5))])
cara(S,[(0,'normal'),(5.0,'chula'),(7.4,'feliz')])
# respiración leve
for P,f0 in ((L,0),(S,.7)):
    kf(P['cad'],'scale',[(t,(1,1,1+(.012 if (i%2) else 0))) for i,t in enumerate([x*.8+f0 for x in range(14)])])

# todas las curvas con suavizado + un pelín de rebote en los golpes
for o in bpy.data.objects:
    ad=o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves if hasattr(ad.action,'fcurves') else []:
            for k in fc.keyframe_points:
                if fc.data_path.startswith('hide'): k.interpolation='CONSTANT'
                else: k.interpolation='BEZIER'; k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'

# ---------- cámara ----------
bpy.ops.object.camera_add(); cam=bpy.context.object; sc.camera=cam; cam.data.lens=26
cam.data.sensor_fit='VERTICAL'
foco=vacio('foco',(0,0,3))
c=cam.constraints.new('TRACK_TO'); c.target=foco; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'
kf(cam,'location',[(0,(-3.5,13,4.6)),(2.0,(-2.6,11.5,4.3)),(4.8,(.3,15.5,4.8)),(7.2,(.4,15.0,4.6)),(10,(.4,14.0,4.5))])
kf(foco,'location',[(0,(-1.2,-1,3.4)),(2.0,(-1.4,-1,3.5)),(4.8,(.2,-.4,3.3)),(7.2,(.4,-.4,3.5)),(10,(.4,-.4,3.6))])
bpy.ops.wm.save_as_mainfile(filepath=D+'escena.blend')
if os.environ.get('DESDE'):
    sc.render.resolution_percentage=int(os.environ.get('RES','100'))
    sc.cycles.use_adaptive_sampling=True
    for fr in range(int(os.environ['DESDE']),int(os.environ['HASTA'])+1):
        sc.frame_set(fr); sc.render.filepath=os.environ['SALIDA']+f'/{fr:04d}.jpg'; bpy.ops.render.render(write_still=True); print('fotograma',fr,flush=True)
print('ESCENA OK')
