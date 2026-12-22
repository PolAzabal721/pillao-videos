import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
import bmesh
s=nueva((.35,.36,.4),.4)
cubo((24,18,.2),(0,0,-.1),mat('#8c8a86',.55,ruido=(.8,'#9b9894',.4),bump=(10,.1)),0); cubo((24,.2,9),(0,5.5,4.4),mat('#d8d2c6',.9,bump=(5,.2)),0)
TB=[]; vs=[('#5b3520','#7f5133'),('#6a3f26','#8b5a3a'),('#523020','#75492e'),('#62391f','#875436'),('#5a3723','#7a4e33')]
for i in range(5):
    m=madera(*vs[i],.36,0,1.3+.15*i,.35); o=cubo((5.2,.41,.13),(0,0,0),m,.01); TB.append((o,(.55,-.84+i*.42,1.86)))
nog=madera('#5b3520','#7f5133',.36,2,1.6,.35); nx=madera('#5b3520','#7f5133',.36,0,1.6,.35); ny=madera('#5b3520','#7f5133',.36,1,1.6,.35)
def pata(sx,sy):
    bm=bmesh.new(); r=bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: k=1 if v.co.z>0 else .55; v.co=Vector((v.co.x*.2*k+(0 if v.co.z>0 else sx*.1),v.co.y*.2*k+(0 if v.co.z>0 else sy*.05),v.co.z*1.78))
    me=bpy.data.meshes.new('p'); bm.to_mesh(me); o=obj(me,nog,suave=False); k=o.modifiers.new('b','BEVEL'); k.width=.018; k.segments=3; return o
PT=[(pata(sx,sy),(.55+sx*2.2,sy*.78,.9),(sx,sy)) for sx in (-1,1) for sy in (-1,1)]
FA=[(cubo((4.2,.06,.2),(0,0,0),nx,.008),(.55,sy*.8,1.68),(0,sy)) for sy in (-1,1)]+[(cubo((.06,1.4,.2),(0,0,0),ny,.008),(.55+sx*2.2,0,1.68),(sx,0)) for sx in (-1,1)]
# mariposas de unión
cla=madera('#d8b07a','#edcf9f',.4,1,3,.3)
def mari():
    p=[(-.1,-.13),(.1,-.13),(.035,0),(.1,.13),(-.1,.13),(-.035,0)]; bm=bmesh.new(); a=[bm.verts.new((x,y,-.03)) for x,y in p]; b_=[bm.verts.new((x,y,.03)) for x,y in p]; bm.faces.new(a[::-1]); bm.faces.new(b_)
    for i in range(6): bm.faces.new((a[i],a[(i+1)%6],b_[(i+1)%6],b_[i]))
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); return obj(me,cla,suave=False)
MA=[(mari(),(.55+x,y,1.897)) for x,y in ((-1.7,-.63),(-.9,-.21),(.0,.21),(.9,-.21),(1.7,.63))]
# silla sencilla y jarrón
jar=torno([(0,0),(.16,0),(.27,.2),(.2,.48),(.08,.62),(.1,.7),(.07,.7),(0,.5)],mat('#e9e4da',.6,bump=(20,.2))); ram=[]
ra=mat('#6b5136',.8); fl=mat('#efe6d6',.8); R.seed(5)
for k in range(7):
    a=k*.9; o=cil(.008,.9,(.16*math.cos(a),.16*math.sin(a),1.05),ra,0,6,(-.38*math.sin(a),.38*math.cos(a),0)); o.parent=jar
    for j in range(7): q=.35+.09*j; o=esf(.034,(.16*math.cos(a)*(q*2.2),.16*math.sin(a)*(q*2.2),.72+q*.8),fl,2); o.parent=jar
pol=mat('#d9b07c',.9); g0=esf(.01,(0,0,-9),pol,1); R.seed(3); SE=[(copia(g0,(0,0,-9),esc=R.uniform(.4,1.6)),R.uniform(-2,3.2),R.uniform(-1.6,1.4),R.random()) for _ in range(420)]
luz('AREA',(-5,-3.5,6),(.5,0,1.3),900,1.6,'#ffe9cc'); luz('AREA',(6,-2,3.2),(.5,0,1.3),260,2.5,'#d7e4ff'); luz('AREA',(0,4.5,5),(.5,0,1.6),260,2,'#fff3e2')
cam=camara(46)
def f(t):
    for i,(o,l) in enumerate(TB): k=sal(tramo(t,.02+.035*i,.24+.03*i)); q=1-k; g=(i-2)*.75*(1-sm(tramo(t,.24,.4))); o.location=(l[0]+(-6 if i%2 else 6)*q,l[1]+g,l[2]+.6*(1-sm(tramo(t,.62,.76)))); o.rotation_euler=(1.2*q,0,.3*q)
    for i,(o,l) in enumerate(MA): x=tramo(t,.4+.025*i,.5+.025*i); o.hide_render=x<=0; o.location=(l[0],l[1],l[2]+.6*(1-sm(tramo(t,.62,.76)))+1.4*(1-sal(x)))
    for i,(o,l,d) in enumerate(PT): x=tramo(t,.5+.025*i,.64+.025*i); k=1-sal(x); o.hide_render=x<=0; o.location=(l[0]+d[0]*3*k,l[1]+d[1]*2.4*k,l[2]); o.rotation_euler=(d[1]*-1.0*k,d[0]*1.0*k,0)
    for i,(o,l,d) in enumerate(FA): x=tramo(t,.56+.02*i,.68+.02*i); k=1-sal(x); o.hide_render=x<=0; o.location=(l[0]+d[0]*3*k,l[1]+d[1]*3*k,l[2])
    for o,x,y,q in SE: k=tramo(t,.36+.2*q,.5+.25*q); o.hide_render=not(0<k<1); o.location=(x,y-.6*k,2.0+.5*math.sin(k*3.1)-1.9*k*k)
    x=tramo(t,.86,.97); jar.location=(1.35,.1,1.93+1.5*(1-bote(x))); jar.hide_render=x<=0; [setattr(c,'hide_render',x<=0) for c in jar.children]
    u=sm(t); pon_cam(cam,mez((-2.6,-5.0,5.0),(-1.6,-8.0,3.1),u),mez((.2,0,2.0),(-.1,0,1.15),u))
corre('mesa',f)
