import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.55,.62,.6),.55)
cubo((16,16,.2),(0,0,-.1),mat('#f2b632',.6),0); cubo((16,.3,9),(0,4.2,4),mat('#f2b632',.7),0)
met=mat('#1f8a8a',.3,capa=.8); inx=mat('#d5d8da',.15,metal=1)
torno([(0,.05),(1.35,.0),(1.5,.03),(1.5,.08),(1.28,.62),(1.22,.7),(1.14,.66),(1.05,.6),(.95,.2),(0,.15)],met); torno([(0,.17),(.93,.17),(1.03,.55),(1.13,.68),(1.2,.72),(1.13,.7),(1.0,.55),(.9,.2),(0,.2)],inx)
R.seed(8); cs=[mat(c,.8,ruido=(9,d,.25),bump=(22,.8)) for c,d in (('#8a4a1e','#6b3513'),('#a8662c','#8a4d1c'),('#5f3216','#47230d'))]; K=[]
for i,m in enumerate(cs):
    k=cil(.1,.075,(0,0,-9),m,.02,20) if i else toro(.075,.036,(0,0,-9),m,(0,0,0),20,10); deforma(k,.012,12); K.append(k)
hu=[]
for c in ('#d9a45a','#c98a3c'):
    e=cil(.05,.3,(0,0,-9),mat(c,.7,bump=(20,.5)),.01,16,(0,math.pi/2,0)); 
    for a in (-1,1):
        for b_ in (-1,1): o=esf(.075,(a*.15,b_*.05,-9),e.data.materials[0],3); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); e.select_set(True); bpy.context.view_layer.objects.active=e; bpy.ops.object.join()
    hu.append(e)
IT=[]
for i in range(620):
    q=i/620; z=.24+.75*q; rm=min(.98,.86+.3*(z-.2)) if z<.72 else .98*math.sqrt(max(0,1-((z-.72)/.34)**2)); a=R.uniform(0,6.283); r=rm*math.sqrt(R.random()); IT.append((copia(R.choice(K),(0,0,-9),esc=R.uniform(.9,1.15)),(r*math.cos(a),r*math.sin(a),z-.0),.05+.55*q,(R.random()*6,R.random()*6,R.random()*6)))
for i,(x,y,z,g) in enumerate([(-.35,-.55,1.0,.4),(.4,-.35,1.06,2.0),(.05,.25,1.12,1.0),(1.75,-1.15,.07,.6),(-1.8,-.85,.07,2.3)]): IT.append((copia(hu[i%2],(0,0,-9),esc=1.5),(x,y,z),.66+.03*i,(.1,.15,g)))
for o,d,a,g in IT: o['r']=g
pel=esf(.42,(0,0,.42),mat('#d9352c',.55,bump=(40,.4),ruido=(2,'#e2483b',.2)),4); an=toro(.42,.03,(0,0,.42),mat('#ffffff',.5)); an.parent=pel; an.location=(0,0,0)
co=toro(.55,.055,(-2.5,.9,.06),mat('#2b2a6b',.5,bump=(30,.3))); ch=cil(.15,.03,(-2.5,.3,.05),mat('#d9a93a',.2,metal=1),.01,40)
luz('AREA',(-3.5,-2,5),(0,0,.4),520,1.6,'#fff2df'); luz('AREA',(4,1,3.5),(0,0,.4),200,3,'#dff3ff')
cam=camara(48,5)
def f(t):
    for o,d,a,g in IT: cae(o,d,t,a,a+.1,3.2,3)
    k=sal(tramo(t,.78,.98)); pel.location=(2.45+4*(1-k),.55,.42); pel.rotation_euler=(.5,-4/.42*(1-k)+.4,0); pel.hide_render=an.hide_render=k<=0
    u=sm(t); a=-1.35-.55*u; r=6.6-1.3*u; pon_cam(cam,(r*math.cos(a),r*math.sin(a),1.9+1.5*u),(-.1,0,.45),(0,-.6,.8))
corre('pienso',f)
