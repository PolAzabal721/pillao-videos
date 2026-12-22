import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); from b import *
s=nueva((.75,.68,.64),.45)
def tela(c1,c2,y,se):
    m=mat(c1,.34,sss=0,capa=.0); p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); p.inputs['Sheen Weight'].default_value=.5; p.inputs['Anisotropic'].default_value=.6; p.inputs['Metallic'].default_value=.12
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=640,y_subdivisions=430,size=1); o=bpy.context.object; o.data.materials.append(m)
    for q in o.data.polygons: q.use_smooth=True
    o['base']=[c for v in o.data.vertices for c in (v.co.x*22,v.co.y*15)]; o.location=(0,y,0); return o,p,c1,c2,se
T=[tela('#d9a79c','#1f5a56',3,0)]
luz('AREA',(-4,-2,5),(0,0,0),620,1.2,'#fff1e2'); luz('AREA',(5,2,2.6),(0,0,0),260,1.5,'#ffd3c4'); luz('AREA',(-5,3,1.2),(0,0,0),160,1,'#e8e4ff')
import numpy as np
cam=camara(50,4)
def f(t):
    for o,p,c1,c2,se in T:
        b=np.array(o['base'][:]).reshape(-1,2); x,y=b[:,0],b[:,1]; w=t*2.6+se
        z=.55*np.sin(x*.75+1.1*np.sin(y*.55+w)+w*1.2)+.28*np.sin(x*1.7-y*.9+w*1.7+se)+.13*np.sin(x*3.3+y*1.6+2*np.sin(y*.8+w)-w)+.05*np.sin(x*7+y*2.2+w*2)
        q=x*.9+y*.55+.9*np.sin(y*.5+w*.7)+.4*np.sin(x*.8-w); z=z*.45+.55*(1-np.sqrt(np.sin(q*1.05)**2+.05))+.22*(1-np.sqrt(np.sin(q*2.3+y*.7+w)**2+.06)); z+=(-.5 if se==0 else -.1); co=np.stack([x+.18*np.sin(y*1.3+w),y+.22*np.sin(x*.9+w),z],1).ravel(); o.data.vertices.foreach_set('co',co); o.data.update()
        k=sm(tramo(t,.42,.78)); p.inputs['Base Color'].default_value=(*mez(hexc(c1),hexc(c2),k),1)
    u=sm(t); pon_cam(cam,mez((-1.2,-5.2,2.6),(1.3,-4.4,3.4),u),mez((-.2,.3,0),(.2,.4,0),u),(0,-.6,.3))
corre('seda',f)
