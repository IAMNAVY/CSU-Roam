# coding: utf-8
"""CSU B, central teaching court. Units in metres. Fifth-floor finish level Z=0."""
import bpy as B, numpy as np, sys,os,math,random,time
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
from collections import defaultdict
sys.dont_write_bytecode=True
home=Path(__file__).resolve().parent
scratch=home.parent/'Agent'/'B19'
assets=home/'assets'
arg=sys.argv[sys.argv.index('--')+1:]
B.ops.wm.read_factory_settings(use_empty=True)
B.context.preferences.filepaths.save_version=0
s=B.context.scene
s.name='潇湘 | 总图'
s.render.engine='CYCLES'
def gpu():
 pref=B.context.preferences.addons['cycles'].preferences
 pref.compute_device_type='OPTIX';pref.refresh_devices()
 for d in pref.devices:d.use=(d.type=='OPTIX')
 s.cycles.device='GPU' if any(d.use for d in pref.devices) else 'CPU'
gpu()
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16';s.render.image_settings.compression=16
s.cycles.samples=96;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.016
s.cycles.max_bounces=8;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=4;s.cycles.transmission_bounces=6
s.cycles.transparent_max_bounces=12;s.cycles.sample_clamp_indirect=4.5
s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=.3
H=4.04;Y=13.66;X=-5.15;W=3.54;N=6;E=X+W*N
G=-4*H-2.02
V=Vector;pi2=tau
rng=random.Random(7631);R=rng.uniform;pick=rng.choice
def run(part):exec(compile((home/(part+'.py')).read_text(encoding='utf-8-sig'),part,'exec'),globals())
def group(name):
 global C
 C=B.data.collections.new(name);s.collection.children.link(C)
def obj(n,data,coll=None):
 o=B.data.objects.new(n,data);(C if coll is None else coll).objects.link(o);return o
def lin(x):
 f=x/255
 return f/12.92 if f<=.04045 else ((f+.055)/1.055)**2.4
def rgb(hex):return tuple(lin(x) for x in bytes.fromhex(hex))+(1.,)
def node(t,id,x,y):
 o=t.nodes.new(id);o.location=(x,y);return o
def link(t,a,ix,b,iy):t.links.new(a.outputs[ix],b.inputs[iy])
def mat(n,col,rough=.52,metal=0,light=None,power=0):
 m=B.data.materials.new(n);m.diffuse_color=rgb(col);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF')
 for k,value in [('Base Color',rgb(col)),('Roughness',rough),('Metallic',metal)]:p.inputs[k].default_value=value
 if light:
  p.inputs['Emission Color'].default_value=rgb(light);p.inputs['Emission Strength'].default_value=power
 return m
def surface(m):return m.node_tree,m.node_tree.nodes.get('Principled BSDF')
def mix(t,kind,f,x,y):
 m=node(t,'ShaderNodeMixRGB',x,y);m.blend_type=kind;m.inputs[0].default_value=f;return m
def tex(m,asset,scale,gain=.4,bump=.003,stretch=(1,1,1)):
 t,p=surface(m)
 uv=node(t,'ShaderNodeTexCoord',-1480,170);mult=node(t,'ShaderNodeVectorMath',-1260,170);mult.operation='MULTIPLY'
 mult.inputs[1].default_value=tuple(i/scale for i in stretch);link(t,uv,'Object',mult,0)
 for j,k in enumerate(('Diffuse','Rough','Displacement')):
  a=node(t,'ShaderNodeTexImage',-1000,450-330*j)
  a.image=B.data.images.load(str(assets/(asset+'_'+k+'.jpg')),check_existing=True)
  a.projection='BOX';a.projection_blend=.26;link(t,mult,0,a,0)
  if j:a.image.colorspace_settings.name='Non-Color'
  if j==0:
   g=mix(t,'OVERLAY',gain,-420,350);g.inputs[1].default_value=m.diffuse_color
   link(t,a,0,g,2);link(t,g,0,p,'Base Color')
  elif j==1:
   v=node(t,'ShaderNodeMapRange',-375,30);v.inputs[3].default_value=max(.05,p.inputs['Roughness'].default_value-.23)
   v.inputs[4].default_value=p.inputs['Roughness'].default_value+.08;link(t,a,0,v,0);link(t,v,0,p,'Roughness')
  else:
   b=node(t,'ShaderNodeBump',-340,-250);b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=bump
   link(t,a,0,b,'Height');link(t,b,0,p,'Normal')
 return m
def grain(m,scale,depth=.001,frac=.2,stretch=(1,1,1)):
 t,p=surface(m);uv=node(t,'ShaderNodeTexCoord',-1200,0)
 mult=node(t,'ShaderNodeVectorMath',-975,70);mult.operation='MULTIPLY';mult.inputs[1].default_value=stretch;link(t,uv,'Object',mult,0)
 a=node(t,'ShaderNodeTexNoise',-735,120);a.inputs['Scale'].default_value=scale;a.inputs['Detail'].default_value=4.7;link(t,mult,0,a,0)
 g=mix(t,'OVERLAY',frac,-375,330);g.inputs[1].default_value=m.diffuse_color;link(t,a,0,g,2);link(t,g,0,p,'Base Color')
 b=node(t,'ShaderNodeBump',-295,-140);b.inputs['Strength'].default_value=.32;b.inputs['Distance'].default_value=depth
 link(t,a,0,b,'Height');link(t,b,0,p,'Normal')
 r=node(t,'ShaderNodeMapRange',-390,65);r.inputs[1].default_value=.27;r.inputs[2].default_value=.74
 r.inputs[3].default_value=max(.035,p.inputs['Roughness'].default_value-.09);r.inputs[4].default_value=p.inputs['Roughness'].default_value+.11
 link(t,a,0,r,0);link(t,r,0,p,'Roughness')
 return m
def pane(n,tint,reflect=.2,rough=.09):
 m=mat(n,'e4edf4',rough,.95);t,p=surface(m)
 trans=node(t,'ShaderNodeBsdfTransparent',0,-340);trans.inputs[0].default_value=rgb(tint)
 fres=node(t,'ShaderNodeFresnel',-420,460);fres.inputs['IOR'].default_value=1.5
 r=node(t,'ShaderNodeMapRange',-175,510);r.inputs[3].default_value=reflect;r.inputs[4].default_value=.92;link(t,fres,0,r,0)
 g=node(t,'ShaderNodeMixShader',390,225);link(t,r,0,g,0);link(t,trans,0,g,1);link(t,p,0,g,2)
 out=t.nodes.get('Material Output');out.location=(680,225);link(t,g,0,out,0)
 m.diffuse_color=(*rgb(tint)[:3],.23)
 return m
buf=defaultdict(lambda:[[],[],[],[]])
def mesh(v,fs,m,be=0,smooth=False):
 pts,faces,mats,sh=buf[be];n=len(pts);pts.extend(v)
 faces.extend(tuple(n+j for j in f) for f in fs);mats.extend([m]*len(fs));sh.extend([smooth]*len(fs))
def finish(label,coll=None):
 batch=[]
 for be,(v,fs,mats,sh) in buf.items():
  if not v:continue
  me=B.data.meshes.new(label);me.from_pydata(v,[],fs)
  mids=dict.fromkeys(mats)
  for i,m in enumerate(mids):me.materials.append(m);mids[m]=i
  me.polygons.foreach_set('material_index',np.asarray([mids[m] for m in mats],'i'))
  me.polygons.foreach_set('use_smooth',np.asarray(sh,'?'))
  me.update()
  o=obj(label,me,coll);batch.append(o)
  if be:
   b=o.modifiers.new('边缘半径','BEVEL');b.width=be;b.segments=2 if be<.0029 else 3;b.limit_method='ANGLE';b.harden_normals=True;b.use_clamp_overlap=False
   w=o.modifiers.new('面法线','WEIGHTED_NORMAL');w.keep_sharp=True
 buf.clear()
 return batch
faces6=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x,y,z,w,d,h,m,be=0,az=0):
 # XY centre, Z at bottom
 co=cos(az);si=sin(az)
 mesh([(x+i*w*co-j*d*si,y+i*w*si+j*d*co,z+h*k) for k in (0,1) for i,j in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))],faces6,m,be)
def loft(v,n,m,caps=True):
 fs=[(i,i-i%n+(i+1)%n,i-i%n+(i+1)%n+n,i+n) for i in range(len(v)-n)]
 if caps:fs.extend([tuple(range(n-1,-1,-1)),tuple(range(len(v)-n,len(v)))])
 mesh(v,fs,m,0,True)
def pipe(a,b,r,m,n=12,r2=None):
 a=V(a);b=V(b);z=(b-a).normalized();x=z.orthogonal().normalized();y=z.cross(x)
 step=tau/n
 loft([p+(x*cos(i*step)+y*sin(i*step))*rr for p,rr in [(a,r),(b,r if r2 is None else r2)] for i in range(n)],n,m)
def path(points,r,m,n=10):
 ps=[V(a) for a in points];rings=[];x=(ps[1]-ps[0]).orthogonal().normalized()
 for i,p in enumerate(ps):
  z=(ps[min(len(ps)-1,i+1)]-ps[max(0,i-1)]).normalized();y=z.cross(x).normalized();x=y.cross(z).normalized()
  rr=r if isinstance(r,(float,int)) else r[i]
  rings.extend(p+(cos(tau*j/n)*x+sin(tau*j/n)*y)*rr for j in range(n))
 loft(rings,n,m)
def drop(x,y,z,rx,ry,rz,m,n=8,k=5):
 v=[]
 for j in range(k+1):
  a=(j/k-.5)*pi*.988;ca=cos(a)
  v.extend((x+rx*ca*cos(i*tau/n),y+ry*ca*sin(i*tau/n),z+rz*sin(a)) for i in range(n))
 loft(v,n,m)
def ring(x,y,z,rad,r,m,n=40):
 path([(x+cos(tau*i/n)*rad,y,z+sin(tau*i/n)*rad) for i in range(n+1)],r,m,6)
def stamp(t):
 print(t,len(B.data.objects),sum(len(m.polygons) for m in B.data.meshes),flush=True)

