import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.1,.13,.2),.6)
mar=mat('#e9e4dc',.2,capa=.5,ruido=(.9,'#d3ccc2',.35,(1,3,1))); cubo((14,14,.2),(0,0,-.1),mar,0)
loza=mat('#fbf8f2',.18,capa=.8)
T=(-1.35,.35)
torno([(0,.03),(.45,.03),(.78,.13),(.8,.16),(.76,.17),(.42,.07),(0,.07)],loza,(*T,0))
torno([(0,.08),(.27,.08),(.3,.12),(.42,.32),(.47,.6),(.455,.61),(.43,.58),(.38,.33),(.24,.16),(0,.15)],loza,(*T,0))
o=toro(.17,.04,(T[0]+.5,T[1],.38),loza,(math.pi/2,0,0),32,12)
caf=mat('#2a1208',.08,capa=1); crema=mat('#8a5326',.4,ruido=(9,'#5a2f12',.25)); c1=cil(1,.01,(*T,.2),caf,0,64); c2=cil(1,.012,(*T,.2),crema,0,64); hilo=cil(.03,2.4,(*T,1.5),caf,0,16)
cu=mat('#cfcfcf',.18,metal=1); e=esf(.09,(T[0]-.2,T[1]-.72,.17),cu,3,(1.5,1,.3),(0,0,.3)); cil(.018,.7,(T[0]+.3,T[1]-.58,.17),cu,0,12,(0,math.pi/2,.3))
# plato de huevos rotos con jamón
P=(1.0,-.15); pl=[]
pl.append(torno([(0,.03),(.8,.03),(1.25,.14),(1.28,.17),(1.22,.18),(.78,.08),(0,.08)],loza,(0,0,0)))
pat=mat('#e2a83a',.5,sss=.15,capa=.2,ruido=(5,'#c67f22',.2),bump=(16,.4)); R.seed(5); pb=cubo((.62,.095,.095),(0,0,-6),pat,.015)
for i in range(70):
    a=R.uniform(0,6.283); r=.68*math.sqrt(R.random()); pl.append(copia(pb,(r*math.cos(a),r*math.sin(a),.14+.26*(1-r)*R.random()+.03),(R.uniform(-.2,.2),R.uniform(-.25,.25),R.random()*6)))
cla=mat('#fdfaf3',.25,sss=.3,capa=.6,bump=(7,.35)); yem=mat('#f59a0c',.08,sss=.4,capa=1); pun=mat('#a8662a',.5)
def huevo(x,y,z,se):
    o=esf(1,(x,y,z),cla,5)
    for v in o.data.vertices:
        a=math.atan2(v.co.y,v.co.x); r=.42*(1+.13*math.sin(3*a+se)+.08*math.sin(5*a+se*3)); d=math.hypot(v.co.x,v.co.y); v.co=Vector((v.co.x*r,v.co.y*r,max(-.02,v.co.z*.05)+.02*noise.noise(v.co*3+Vector((se,0,0)))-.10*d*d))
    y1=esf(.165,(x+.03,y-.02,z+.045),yem,4,(1,1,.62)); return [o,y1]
HV=huevo(-.28,.12,.52,1)+huevo(.36,-.2,.5,4)
jam=mat('#a3202a',.28,sss=.25,capa=.6,ruido=(3,'#e9a79a',.07,(1,5,1))); JM=[]
for i,(x,y,g) in enumerate([(.45,.42,.4),(-.55,-.42,1.2),(.05,-.55,-.3),(-.1,.6,2.2),(.8,.1,1)]):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=24,y_subdivisions=14,size=1); o=_u=bpy.context.object; o.data.materials.append(jam)
    for v in o.data.vertices: x0,y0=v.co.x,v.co.y; v.co=Vector((x0*.62,y0*.34,.07*math.sin(x0*9+i)+.05*math.sin(y0*8+i*2)))
    for q in o.data.polygons: q.use_smooth=True
    k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.012; o.location=(x,y,.5); o.rotation_euler=(R.uniform(-.2,.2),R.uniform(-.2,.2),g); JM.append(o)
emp=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(emp)
for o in pl+HV+JM: o.parent=emp
pos={o:tuple(o.location) for o in HV+JM}
sol=luz('SUN',(5,3,1),(0,0,0),3,.03); ar=luz('AREA',(-3,-3,4),(0,0,0),70,3,'#dfe9ff')
# persiana: sombras alargadas
som=mat('#111111',.9)
for i in range(7): cubo((.05,6,.32),(6.5,0,.5+i*.62),som,0)
cam=camara(48,5)
def f(t):
    k=sm(t); az=.25+1.1*k; el=.16+.75*k; sol.location=(9*math.cos(az)*math.cos(el),9*math.sin(az)*math.cos(el),9*math.sin(el)); apunta(sol,(0,0,0))
    c=mez(hexc('#ff8a4a'),hexc('#fff1dc'),k); sol.data.color=c; sol.data.energy=2.2+2.2*k; mundo(mez((.05,.08,.2),(.5,.58,.7),k),.55+.35*k)
    x=sm(tramo(t,.04,.34)); z=.17+.36*x; r=.25+.165*min(1,x*1.1); c1.location.z=z; c1.scale=(r,r,1); c2.location.z=z+.002; q=sm(tramo(t,.26,.4)); c2.scale=(r*q+.001,r*q+.001,1); hilo.hide_render=not(.03<t<.32)
    e=sal(tramo(t,.42,.62)); emp.location=(P[0]+6*(1-e),P[1]-1.5*(1-e),0); emp.rotation_euler=(0,0,.9*(1-e)+.2)
    for i,o in enumerate(HV): a=.6+.06*(i//2); y=tramo(t,a,a+.1); o.hide_render=y<=0; p=pos[o]; o.location=(p[0],p[1],p[2]+2*(1-bote(y)))
    for i,o in enumerate(JM): a=.72+.035*i; y=tramo(t,a,a+.1); o.hide_render=y<=0; p=pos[o]; o.location=(p[0],p[1],p[2]+2*(1-bote(y)))
    u=sm(t); pon_cam(cam,mez((-1.8,-3.6,1.7),(-.2,-4.6,3.3),u),mez((-1.1,.3,.3),(.05,-.05,.15),u),mez((T[0],T[1]-.2,.5),(.7,-.4,.4),u))
corre('desayuno',f)
