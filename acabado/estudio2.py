# Estudio de fotos: carga un modelo libre, quita lo que sobra, lo pone recto y lo fotografía dando la vuelta
import bpy,sys,os,math,re,json
from mathutils import Vector,Matrix,Euler
C=json.load(open('/home/claude/pv/m3/conf.json'))
def monta(k):
    c=C[k];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f"/home/claude/pv/m3/g/{c['f']}.glb")
    for a in list(bpy.data.actions):bpy.data.actions.remove(a)
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        ms=' '.join(m.name for m in o.data.materials if m) if o.type=='MESH' else ''
        if o.type in('LIGHT','CAMERA') or (o.type=='MESH' and ((c.get('no') and re.search(c['no'],o.name+' '+ms)) or (c.get('solo') and not re.search(c['solo'],o.name+' '+ms)))):bpy.data.objects.remove(o)
    M=[o for o in bpy.data.objects if o.type=='MESH']
    # todo a una sola malla en coordenadas del mundo
    for o in M:
        m=o.matrix_world.copy();o.data=o.data.copy();o.data.transform(m);o.parent=None;o.matrix_world=Matrix.Identity(4)
        for md in list(o.modifiers):o.modifiers.remove(md)
    for o in list(bpy.data.objects):
        if o.type!='MESH':bpy.data.objects.remove(o)
    if c.get('pantalla'):
        ob,hx,hz=c['pantalla'];nm=bpy.data.materials.new('pantalla');nm.use_nodes=True;b=nm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.012,.012,.014,1);b.inputs['Roughness'].default_value=.12
        for o in M:
            if re.search(ob,o.name):
                o.data.materials.append(nm);j=len(o.data.materials)-1
                for q in o.data.polygons:
                    if abs(q.center.x)<hx and abs(q.center.z)<hz and q.normal.y<-.7:q.material_index=j
    R=Euler([math.radians(x) for x in c.get('r',(0,0,0))],'XYZ').to_matrix().to_4x4()
    for o in M:o.data.transform(R)
    P=[Vector(v) for o in M for v in o.bound_box] if False else [v.co for o in M for v in o.data.vertices]
    lo=Vector([min(p[i] for p in P) for i in range(3)]);hi=Vector([max(p[i] for p in P) for i in range(3)])
    z=2/max(hi-lo);T=Matrix.Scale(z,4)@Matrix.Translation(-Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z)))
    if c.get('i'):T=Matrix.Scale(c.get('ez',1),4)@T
    for p,(col,ru) in (c.get('pinta') or {}).items():
        nm=bpy.data.materials.new('pinta');nm.use_nodes=True;b=nm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=[*col,1];b.inputs['Roughness'].default_value=ru
        for o in M:
            if re.search(p,o.name):o.data.materials.clear();o.data.materials.append(nm);[setattr(q,'material_index',0) for q in o.data.polygons]
    e=bpy.data.objects.new('giro',None);bpy.context.collection.objects.link(e)
    for o in M:o.data.transform(T);o.parent=e;o.data.update()
    al=(hi-lo).z*z
    for m in bpy.data.materials:
        if not m.use_nodes:continue
        b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not b or m.name in('pantalla','pinta'):continue
        B=b.inputs['Base Color']
        if not B.is_linked:
            v=list(B.default_value)
            for p,col in (c.get('col') or {}).items():
                if re.search(p,m.name):v=[*col,1]
            v=[min(.82,x) for x in v[:3]];mn=c.get('min',.045);v=[mn]*3 if max(v)<mn else v;B.default_value=v+[1]
        if B.is_linked and c.get('sube'):
            nt=m.node_tree;L=B.links[0];src=L.from_socket;g=nt.nodes.new('ShaderNodeMix');g.data_type='RGBA';g.blend_type='SCREEN';g.inputs[0].default_value=1;nt.links.new(src,g.inputs[6]);u=c['sube'];g.inputs[7].default_value=(u,u,u*1.05,1);nt.links.new(g.outputs[2],B)
        Rg=b.inputs['Roughness']
        if not Rg.is_linked:Rg.default_value=max(c.get('ru',.28),Rg.default_value)
        for p,q in (c.get('mat') or {}).items():
            if re.search(p,m.name):
                for a,v in q.items():
                    I=b.inputs[a]
                    for l in list(I.links):m.node_tree.links.remove(l)
                    I.default_value=[*v,1] if isinstance(v,list) else v
        E=b.inputs.get('Emission Strength')
        if E and not c.get('luz'):
            E.default_value=min(E.default_value,.9)
    return e,al,2*max(math.hypot(v.co.x,v.co.y) for o in M for v in o.data.vertices)
def luces(al):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes['Background'];tc=n.nodes.new('ShaderNodeTexCoord');sp=n.nodes.new('ShaderNodeSeparateXYZ');rp=n.nodes.new('ShaderNodeValToRGB');n.links.new(tc.outputs['Generated'],sp.inputs[0]);mp=n.nodes.new('ShaderNodeMapRange');mp.inputs[1].default_value=-1;n.links.new(sp.outputs['Z'],mp.inputs[0]);n.links.new(mp.outputs[0],rp.inputs[0]);n.links.new(rp.outputs[0],bg.inputs[0]);rp.color_ramp.elements[0].color=(.10,.10,.12,1);rp.color_ramp.elements[1].color=(.62,.66,.75,1);bg.inputs[1].default_value=.62
    c=Vector((0,0,al/2))
    for p,e,sx,sy in(((-3.4,-3.6,3.6),190,2.6,2.6),((3.8,-2.6,2.2),70,1.2,3.4),((-3.2,3.0,2.6),330,1.2,3.4),((3.4,3.0,3.0),380,1.4,3.4),((0,-.4,5),90,3.2,2)):
        l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.energy=e;l.size=sx;l.size_y=sy;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(c-Vector(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
def camara(al,an,px,ms):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=ms;s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.02;s.cycles.max_bounces=6;s.render.resolution_x=s.render.resolution_y=px;s.render.film_transparent=True;s.view_settings.view_transform='Khronos PBR Neutral';s.view_settings.exposure=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.use_persistent_data=True
    c=bpy.data.cameras.new('c');c.lens=85;c.sensor_width=36;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);s.camera=o
    d=Vector((0,-1,.27)).normalized();r=max(an/2,al/2*1.0+an/2*.27);D=r/math.sin(math.atan(18/85))*1.06+an/2*.5;p=Vector((0,0,al/2));o.location=p+d*D;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();return s
if __name__=='__main__':
    modo=sys.argv[1]
    for k in sys.argv[2:]:
        try:
            e,al,an=monta(k);luces(al)
            if modo=='muestra':
                s=camara(al,an,360,24)
                for i,a in enumerate((-32,148)):
                    e.rotation_euler=(0,0,math.radians(a));s.render.filepath=f'/home/claude/pv/m3/e/{k}_{i}.png';bpy.ops.render.render(write_still=True)
            else:
                n=36;s=camara(al,an,int(os.environ.get('PX',640)),int(os.environ.get('MS',40)))
                os.makedirs(f'/home/claude/pv/m3/v/{k}',exist_ok=True)
                for i in range(n):
                    f=f'/home/claude/pv/m3/v/{k}/{i:02d}.png'
                    if os.path.exists(f):continue
                    e.rotation_euler=(0,0,math.radians(-32+i*360/n));s.render.filepath=f;bpy.ops.render.render(write_still=True)
            print('HECHO',k,round(al,2),flush=True)
        except Exception as x:print('MAL',k,repr(x)[:200],flush=True)
