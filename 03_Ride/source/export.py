"""Run with Blender 5.3 -b ../01_Campus/Xiaoxiang-Detail.blend -P source/export.py.
GLB coordinates: east, up, south. Runtime has independent distance bands.
"""
from pathlib import Path
import bpy, json, struct, math, gzip, collections, numpy as np, re, time
from mathutils import Matrix
root=Path(__file__).resolve().parents[1]
import os
web=Path(os.environ.get('CSU_STAGE',root.parent/'docs'/'scene'))
web.mkdir(exist_ok=True,parents=True)
T=Matrix.Rotation(-math.pi/2,4,'X')
def convert(v):
 return np.ascontiguousarray(np.column_stack((v[:,0],v[:,2],-v[:,1])),np.float32)
g=dict(asset=dict(version='2.0',generator='Xiaoxiang · road edition',copyright='Map data © OpenStreetMap contributors (ODbL 1.0)'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],buffers=[],bufferViews=[],accessors=[],materials=[dict(name='Diffuse vertex colour',doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.72))])
binary=bytearray()
def acc(arr,kind,ty,target,unit=False,bbox=False):
 arr=np.ascontiguousarray(arr)
 uri=len(g['bufferViews']);g['bufferViews'].append(dict(buffer=0,byteOffset=len(binary),byteLength=arr.nbytes,target=target))
 binary.extend(arr.tobytes())
 binary.extend(bytes((-len(binary))%4))
 d=dict(bufferView=uri,componentType=ty,count=len(arr),type=kind)
 if bbox:d.update(min=arr.min(axis=0).tolist(),max=arr.max(axis=0).tolist())
 if unit:d['normalized']=True
 n=len(g['accessors']);g['accessors'].append(d);return n
def ground_code(n):
 if '水磨石' in n:return 13
 if any(k in n for k in ('不锈钢','黄铜','铝型材','防滑嵌条')):return 14
 if '面砖 · 银灰' in n:return 15
 if '沥青' in n or '便道' in n:return 1
 if any(k in n for k in ['灰石条','浅灰花岗','路缘石','广场石','深灰花岗','铺地砖']):return 2
 if '草坪' in n or '种植屋面' in n:return 3
 if '陶土' in n:return 4
 if any(k in n for k in ('玻璃','反光','蓝灰玻璃','窗玻璃','蓝灰窗','深青窗','门窗')):return 5
 if any(k in n for k in ('石材','砂岩','花岗','混凝土','砂浆','洞石','浅灰','石灰','外墙','粉刷')):return 6
 if '湖水' in n:return 7
 if '叶片' in n or '柳梢' in n:return 8
 if '灯' in n or '发光' in n:return 9
 if '白线' in n:return 10
 return 0
def palette(m):
 if m is None:return [125,125,125,0]
 c=(np.maximum(0,np.array(m.diffuse_color[:3]))**(1/2.2)*255+.5).clip(0,255).astype(int).tolist()
 k=12 if m.diffuse_color[3]<.95 and any(n.type=="BSDF_TRANSPARENT" for n in m.node_tree.nodes) else ground_code(m.name)
 if k==0 and any(z in m.name for z in ['面砖','铝板','瓷砖','灰白','粉刷','水泥','陶板','石板','灰褐','饰面','灰砖']):k=6
 if k==5 and min(c)>152:c=[104,140,161]
 if k==8:c=[min(255,int(x*1.11)) for x in c]
 return c+[k]
def getmesh(m):
 pts=np.empty((len(m.vertices),3),np.float32);m.vertices.foreach_get('co',pts.ravel())
 m.calc_loop_triangles()
 faces=np.empty((len(m.loop_triangles),3),np.int32);mi=np.empty(len(faces),np.int32)
 m.loop_triangles.foreach_get('vertices',faces.ravel())
 m.loop_triangles.foreach_get('material_index',mi)
 colors=np.array([palette(x) for x in m.materials] or [[148,148,148,0]],np.uint8)
 pc=np.zeros(len(pts),np.int32)
 for k in range(3):pc[faces[:,k]]=mi
 # Most meshes have per-solid materials. Split the rare seam.
 diff=pc[faces]!=mi[:,None]
 if diff.any():
  d=faces[diff];pts=np.concatenate([pts,pts[d]])
  faces[diff]=np.arange(len(d))+len(pc)
  pc=np.concatenate([pc,mi[np.nonzero(diff)[0]]])
 return convert(pts),faces,colors[pc]
def glbmesh(m,pts,tri,color):
 if not len(tri):return
 rgba=color.copy();rgba[:,3]=np.where(color[:,3]==12,68,255)
 lin=(rgba[:,:3].astype('f')/255)**2.2
 rgba[:,:3]=(lin*255+.5).astype('B')
 i=len(g['meshes'])
 pos=acc(pts,'VEC3',5126,34962,bbox=True);col=acc(rgba,'VEC4',5121,34962,True)
 glass=color[tri[:,0],3]==12
 if glass.any() and len(g['materials'])==1:g['materials'].append(dict(name='Laminated glass',alphaMode='BLEND',doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=.24,roughnessFactor=.11)))
 prim=[]
 for material,subset in enumerate([tri[~glass],tri[glass]]):
  if not len(subset):continue
  idx=acc(subset.astype('<u4' if len(pts)>65535 else '<u2').ravel(),'SCALAR',5125 if len(pts)>65535 else 5123,34963)
  prim.append(dict(attributes={'POSITION':pos,'COLOR_0':col},indices=idx,material=material))
 g['meshes'].append(dict(name=m.name,primitives=prim))
 return i
def glbnode(o,idx):
 mm=(T@o.matrix_world@T.inverted())
 g['scenes'][0]['nodes'].append(len(g['nodes']))
 g['nodes'].append(dict(mesh=idx,name=o.name,matrix=np.array(mm).T.ravel().round(7).tolist()))
def save_glb():
 g['buffers']=[dict(byteLength=len(binary))]
 header=json.dumps(g,ensure_ascii=False,separators=(',',':')).encode('utf8')
 header+=b' '*((-len(header))%4)
 with (root/'Xiaoxiang.glb').open('wb') as f:
  f.write(struct.pack('<4s4I',b'glTF',2,28+len(header)+len(binary),len(header),0x4E4F534A));f.write(header)
  f.write(struct.pack('<2I',len(binary),0x004E4942));f.write(binary)
 print('GLB',len(binary),len(g['meshes']),len(g['nodes']),flush=True)
meta={'blocks':[],'instances':[],'version':1}
bands=[bytearray(),bytearray(),bytearray()]
def pack(p,f,c,level,inst=False):
 if not len(f):return None
 used,new=np.unique(f.ravel(),return_inverse=True)
 p=p[used];c=c[used];lo=p.min(0);hi=p.max(0);mid=(hi+lo)*.5
 scale=np.maximum(hi-lo,.012)/65520
 pos=np.rint((p-mid)/scale).astype('<i2')
 index=new.astype('<u4' if len(used)>65535 else '<u2')
 buf=bands[level];off=len(buf)
 buf.extend(pos.tobytes());buf.extend(c.tobytes());buf.extend(bytes((-len(buf))%4))
 buf.extend(index.tobytes());buf.extend(bytes((-len(buf))%4))
 count=len(meta['blocks'])
 meta['blocks'].append([level,off,len(used),len(index),*mid.tolist(),*scale.tolist(),int(inst)])
 return count
tiles=collections.defaultdict(list)
objects=collections.defaultdict(list)
collectionByObject={obj.name:cc.name for cc in bpy.context.scene.collection.children for obj in cc.objects}
for o in bpy.context.scene.objects:
 if o.type=='MESH' and not o.hide_render and o.visible_camera:objects[o.data].append(o)
for idx,(m,obs) in enumerate(objects.items()):
 if not len(m.polygons):continue
 p,f,c=getmesh(m)
 mi=glbmesh(m,p,f,c)
 for o in obs:glbnode(o,mi)
 if idx%100==0:print('processed',idx,'of',len(objects),m.name,flush=True)
 name=m.name
 isTree=name.startswith('树种 ')
 if isTree or len(obs)>=4:
  if not obs:continue
  transforms=[]
  for o in obs:
   v=o.location;a=o.rotation_euler.z;s=o.scale
   if collectionByObject.get(o.name,'').startswith('80 ') and isTree:continue
   transforms.append([round(q,4) for q in (v.x,v.z,-v.y,a,s.x,s.z,s.y)])
  if not transforms:continue
  if isTree:
   # Downsample entire leaf blades. Keep fine twigs near the rider.
   verts=p[f];edges=verts[:,1:]-verts[:,:1]
   double=np.sqrt((np.cross(edges[:,0],edges[:,1])**2).sum(1))
   stems=(c[f[:,0],3]!=8)
   small=(double<.083)&~stems
   partial=np.arange(len(f))
   take=stems|~small|((partial//4)%16==0)
   mask=stems|(~small&(partial%2==0))
   far=pack(p,f[mask],c,0,True)
   near=pack(p,f[take],c,1,True)
   meta['instances'].append([far,near,1,transforms])
  else:
   near=pack(p,f,c,1,True)
   meta['instances'].append([None,near,0,transforms])
  continue
 for o in obs:
  mat=np.array(T@o.matrix_world@T.inverted(),np.float32)
  points=p@mat[:3,:3].T+mat[:3,3]
  # Keep city skyline, omit tiny off-site context.
  tri=points[f]
  area2=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)
  center=tri.mean(axis=1)
  terrain=collectionByObject.get(o.name,'').startswith('01 ')
  if terrain and not ('灯' in o.name or '桥' in o.name or '湖岸' in o.name):bandsel=np.zeros(len(f),dtype=int)
  else:
   bandsel=np.where(area2>.66,0,np.where(area2>.021,1,2))
   if name.startswith('铭牌'):bandsel[:]=1
   if '市政' in name:bandsel[:]=2
  gx=np.floor(center[:,0]/84).astype('i');gz=np.floor(center[:,2]/84).astype('i')
  ids=(gx+200)*2048+(gz+200)*4+bandsel
  order=np.argsort(ids)
  ix,lo=np.unique(ids[order],return_index=True)
  for j,t in enumerate(ix):
   use=order[lo[j]:lo[j+1] if j+1<len(ix) else None]
   use=use[area2[use]>.000064]
   if not len(use):continue
   if collectionByObject.get(o.name,'').startswith('80 ') and t%4>0:continue
   act,ind=np.unique(f[use].ravel(),return_inverse=True)
   tiles[int(t)].append((points[act],ind.astype('i').reshape(-1,3),c[act]))
save_glb()
del binary
for t,parts in sorted(tiles.items()):
 off=0;fs=[]
 for p,f,c in parts:
  fs.append(f+off);off+=len(p)
 pack(np.vstack([r[0] for r in parts]),np.vstack(fs),np.vstack([r[2] for r in parts]),t%4)
for idx,b in enumerate(bands):
 out=web/('tier%d.bin'%idx)
 out.write_bytes(gzip.compress(bytes(b),compresslevel=4,mtime=0))
 print(idx,len(b),out.stat().st_size,flush=True)
(web/'parts.bin').write_bytes(gzip.compress(json.dumps(meta,separators=(',',':')).encode(),compresslevel=6,mtime=0))
print('Web',len(meta['blocks']),len(meta['instances']),sum(len(t[-1]) for t in meta['instances']))
