# modelos con la foto real puesta por delante: final.py los fotografía y se renombran las vistas
import subprocess,sys,os,glob
Q={'ps4-slim':('ps4-slim-medidas',''),'new-2ds-xl':('new-2ds-xl-medidas','frontal=1'),'wii-u':('wii-u-1024-int8_convrot-t',''),'watch-se-2-44':('watch-se-2-44-768-int8_convrot-m',''),'watch-10-46':('watch-10-46-768-int8_convrot-a','lamina=1 luz=.75')}
k=sys.argv[1];g,o=Q[k];os.chdir('/home/claude/pv/m3g_sal');A=sys.argv[3].strip();os.makedirs('/tmp/f3',exist_ok=True)
r=subprocess.run(['python','final.py',f'/home/claude/pv/m3g_sal/{g}.glb',f'rec/{k}.png','/tmp/f3/a',A,'px='+sys.argv[4],'ms=40']+o.split(),capture_output=True,text=True);print(r.stdout[-600:],r.stderr[-1200:])
for a in A.split(','):os.replace(f'/tmp/f3/a_{a}.png',f'/home/claude/pv/bl/s/{k}_{int(a):04d}.png')
