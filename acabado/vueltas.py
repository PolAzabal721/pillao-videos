# 36 fotogramas de cada modelo terminado (los que usa la web): vt/<id>/00..35.png
import subprocess,os,sys,glob
M='-768-int8_convrot-a'
Q={'buds-3-pro':('buds-3-pro-512-int8_convrot-d','frontal=1 cub=380 g=1.2 hincha=6 sua=20 pulir=500,.08 dorso=.26,.265,.28 corte=.05 tapa=1.1,.15'),
'ps4-slim':('ps4-slim-medidas',''),'new-2ds-xl':('new-2ds-xl-medidas','frontal=1'),
'airpods-4':('airpods-4-512-int8_convrot-d','sinrayas=1 frontal=1 cub=380 g=1.2 hincha=7 sua=12 pulir=500,.1'),'watch-10-46':('watch-10-46'+M,'lamina=1 luz=.75'),
'ps5-slim-disco':('ps5-slim-disco'+M,'sinrayas=1 sua=20 g=4.5 base=.05'),
'sony-xm5':('sony-xm5-claro'+M,'libre=1 tinte=.07,.07,.075'),
'iphone-14-128':('iphone-14-128-medidas','frontal=1 liso=0 pantalla=rec/iphone-14-128_pan.png'),
'iphone-15-128':('iphone-15-128-medidas','frontal=1 liso=0 pantalla=rec/iphone-15-128_pan.png'),
'iphone-15-pro-256':('iphone-15-pro-256-medidas','frontal=1 liso=0 pantalla=rec/iphone-15-pro-256_pan.png'),
'iphone-16-128':('iphone-16-128-medidas','frontal=1 liso=0 pantalla=rec/iphone-16-128_pan.png'),
'iphone-16-pro-256':('iphone-16-pro-256-medidas','frontal=1 liso=0 pantalla=rec/iphone-16-pro-256_pan.png'),
'iphone-17-256':('iphone-17-256-medidas','frontal=1 liso=0 pantalla=rec/iphone-17-256_pan.png'),
'iphone-17-pro-256':('iphone-17-pro-256-medidas','frontal=1 liso=0 pantalla=rec/iphone-17-pro-256_pan.png'),
'galaxy-s25-ultra-256':('galaxy-s25-ultra-256-medidas','frontal=1 liso=0 pantalla=rec/galaxy-s25-ultra-256_pan.png'),
'galaxy-s24-ultra-256':('galaxy-s24-ultra-256-medidas','frontal=1 liso=0 pantalla=rec/galaxy-s24-ultra-256_pan.png'),'galaxy-s26-ultra-256':('galaxy-s26-ultra-256-medidas','frontal=1 liso=0 pantalla=rec/galaxy-s26-ultra-256_pan.png'),
'pixel-9-128':('pixel-9-128-medidas','frontal=1 liso=0 pantalla=rec/pixel-9-128_pan.png'),
'pixel-9-pro-256':('pixel-9-pro-256-medidas','frontal=1 liso=0 pantalla=rec/pixel-9-pro-256_pan.png'),
'pixel-8-128':('pixel-8-128'+M,'pantalla=negra'),
'galaxy-s23-128':('galaxy-s23-128'+M,'pantalla=rec/galaxy-s23-128_pan.png'),'galaxy-s24-256':('galaxy-s24-256'+M,'frontal=1 pantalla=rec/galaxy-s24-256_pan.png'),'switch-2':('switch-2-1024-int8_convrot-r','frontal=1 plano=.38,.61,.2,.64'),'rog-ally':('rog-ally-1024-int8_convrot-t','limpio=.8'),'ps-portal':('ps-portal-1024-int8_convrot-t','negro=1'),
'galaxy-s25-256':('','frontal=1 pantalla=rec/galaxy-s25-256_pan.png'),
'garmin-fenix-7':('','frontal=1 disco=.075 ancho=.26 suelo=.03 claridad=.09'),'watch-ultra-2':('watch-ultra-2-1024-int8_convrot-t','sensor=.27,.3'),'wii-u':('wii-u-1024-int8_convrot-t',''),
'galaxy-watch-ultra':('',''),'bose-qc-ultra':('',''),'ps5-pro':('ps5-pro-512-bf16-d','sua=14 duo=.2 franja=.527,.602'),'watch-se-2-44':('',''),'galaxy-watch-7-44':('','')}
A=[str(-32+10*i) for i in range(36)]
for k in sys.argv[1:] or Q:
    g,o=Q[k];g=g or k+'-768-int8_convrot-m';d=f'vt/{k}';os.makedirs(d,exist_ok=True)
    if len(glob.glob(d+'/??.png'))==36 and not sys.argv[1:]:continue
    r=subprocess.run(['python3','final.py',os.path.abspath(g+'.glb'),f'rec/{k}.png',os.path.abspath(d)+'/a',','.join(A),'px=600','ms=28']+o.split(),capture_output=True,text=True)
    for i,a in enumerate(A):
        if os.path.exists(f'{d}/a_{a}.png'):os.replace(f'{d}/a_{a}.png',f'{d}/{i:02d}.png')
    print(k,len(glob.glob(d+'/??.png')),[l for l in r.stdout.splitlines() if 'encaje' in l],r.stderr[-200:] if r.returncode else '',flush=True)
