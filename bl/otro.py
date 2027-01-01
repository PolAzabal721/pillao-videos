# modelos de otros autores (CC BY): los monta el estudio y los fotografía dando la vuelta
import sys,math;sys.path.insert(0,'/home/claude/pv/m3')
import bpy,estudio2 as E
k=sys.argv[1];e,al,an=E.monta(k);E.luces(al);s=E.camara(al,an,int(sys.argv[4]),int(sys.argv[5]));s.render.use_persistent_data=True
for a in sys.argv[3].split(','):
    a=int(a);e.rotation_euler=(0,0,math.radians(a));s.render.filepath=f'/home/claude/pv/bl/s/{k}_{a:04d}.png';bpy.ops.render.render(write_still=True)
