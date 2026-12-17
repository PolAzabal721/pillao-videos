import bpy, sys, json, os
a = sys.argv[sys.argv.index('--') + 1:]; P = a[0]
bpy.ops.wm.open_mainfile(filepath=os.path.join(P, 'bloques.blend')); sc = bpy.context.scene
sc.render.resolution_percentage = int(a[1]); sc.cycles.samples = int(a[2])
for i, t in enumerate(a[3:]):
    sc.frame_set(int(round(float(t) * 30)) + 1); sc.render.filepath = f'/tmp/mb{i}.jpg'; bpy.ops.render.render(write_still=True)
print('FOTOS OK')
