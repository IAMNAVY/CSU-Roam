"""Generate optional full-resolution foliage and a static ground occlusion field.
Run after export.py and ground.py. The default three web bands are unchanged."""
from pathlib import Path
import numpy as np, gzip, json, struct, os
from PIL import Image, ImageFilter
r=Path(__file__).resolve().parents[1]; out=Path(os.environ.get('CSU_STAGE',r.parent/'docs/scene'))
pack=lambda x:gzip.compress(x,compresslevel=6,mtime=0)
with (r/'Xiaoxiang.glb').open('rb') as f:
 f.seek(12);n,_=struct.unpack('<II',f.read(8));g=json.loads(f.read(n));f.seek(8,1);buf=f.read()
def arr(i,d):
 a=g['accessors'][i]
 return np.frombuffer(buf,d,offset=g['bufferViews'][a['bufferView']]['byteOffset'],count=a['count']*({'VEC3':3,'VEC4':4,'SCALAR':1}[a['type']]))
meta=json.loads(gzip.decompress((out/'parts.bin').read_bytes()))
groups=[e for e in meta['instances'] if e[2]==1]
data=bytearray()
counts=[]
for ix,m in enumerate(g['meshes']):
 if not m['name'].startswith('树种 '):continue
 entry=groups[len(counts)]
 assert any(np.allclose(np.array(node['matrix'][12:15]),entry[3][0][:3],atol=.0002) for node in g['nodes'] if node['mesh']==ix)
 v=m['primitives'][0];i=v['indices']
 ids=arr(i,'<u4' if g['accessors'][i]['componentType']==5125 else '<u2').reshape(-1,3)
 col=arr(v['attributes']['COLOR_0'],'B').reshape(-1,4)
 pts=arr(v['attributes']['POSITION'],'<f4').reshape(-1,3)
 # Each faceted leaf has four triangles around a shared, raised centre.
 a=np.where((ids[:,1]==ids[:,0]+1)&(ids[:,2]==ids[:,0]+4))[0]
 a=a[a<len(ids)-3]
 sel=a[(ids[a+3,0]==ids[a,0]+3)&(ids[a+3,1]==ids[a,0])&(ids[a+3,2]==ids[a,0]+4)]
 start=ids[sel,0]
 counts.append(len(sel))
 assert len(sel)>9000
 xyz=pts[start+4]
 centre=xyz-np.array((.014,.047,.012))
 u=pts[start+2]-centre;w=pts[start+1]-centre
 # 15 bytes per leaf. Encode shared midpoint and two direction vectors.
 color=col[start,:3]
 data.extend(np.hstack([np.rint(centre*1000).astype('<i2').view('B'),np.rint(np.hstack([u,w])*850).clip(-127,127).astype('i1').view('B'),color]).tobytes())
assert len(counts)==len(groups)
(out/'grove.bin').write_bytes(pack(struct.pack('<%dI'%len(counts),*counts)+data))
print('foliage',sum(counts),(out/'grove.bin').stat().st_size,flush=True)
# Average solid coverage over a metre-scale neighbourhood, in a world-anchored field.
raw=gzip.decompress((out/'ground.bin').read_bytes())
w,h,z,x,y,dx=struct.unpack_from('<3i3f',raw)
ids=np.frombuffer(raw,'<u4',w*h,offset=24)
tiles=np.frombuffer(raw,'B',offset=24+w*h*4).reshape(-1,z,z)
table=np.empty((256+len(tiles),z,z),np.uint8)
table[:256]=np.arange(256,dtype='B')[:,None,None]
table[256:]=tiles
rows=table[ids].reshape(h,w,z,z).transpose(0,2,1,3).reshape(h*z,w*z)
contact=Image.fromarray(np.where(rows==255,255,np.minimum(rows.astype('i')*3,89)).astype('B'))
size=(w*z//3,h*z//3)
near=contact.filter(ImageFilter.GaussianBlur(1.9)).resize(size,Image.Resampling.BILINEAR)
far=contact.resize(size,Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(3.8))
pix=np.clip(np.array(near,dtype='f')*.68+np.array(far,dtype='f')*.32-15,0,225).astype('B')
(out/'contact.bin').write_bytes(pack(struct.pack('<2I4f',*size,x,y,w*z*dx,h*z*dx)+pix.tobytes()))
print('occlusion',size,(out/'contact.bin').stat().st_size,flush=True)
