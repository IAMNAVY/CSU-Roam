"""Rasterize elevation and solid contact layers of street geometry, in 18 cm cells.
Values 0..250 indicate 0..7.5 m above the campus datum. 255 is impassable.
"""
from pathlib import Path
import struct,json,math,gzip,os
from PIL import Image,ImageDraw
import numpy as np
root=Path(__file__).resolve().parents[1];out=Path(os.environ.get('CSU_STAGE',root.parent/'docs'/'scene'))
src=json.loads((root.parent/'01_Campus'/'site.json').read_text(encoding='utf8'))
manifest=json.loads((out/'map.json').read_text(encoding='utf8'))
with (root/'Xiaoxiang.glb').open('rb') as f:
 f.seek(12);n,_=struct.unpack('<II',f.read(8));g=json.loads(f.read(n));f.seek(8,1);buf=f.read()
def array(i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']]
 return np.frombuffer(buf,{5126:'<f4',5125:'<u4',5123:'<u2'}[a['componentType']],count=a['count']*3 if a['type']=='VEC3' else a['count'],offset=v['byteOffset']).reshape(-1,3)
x0=-964;top=1288;step=.18;side=64
W=181*side;H=161*side
mask=Image.new('L',(W,H),255)
draw=ImageDraw.Draw(mask)
def xy(x,y):return (int((x-x0)/step),int((top-y)/step))
def poly(co,val):draw.polygon([xy(*p[:2]) for p in co],val)
def rect(x1,y1,x2,y2,h):
 p=xy(min(x1,x2),max(y1,y2));q=xy(max(x1,x2),min(y1,y2))
 draw.rectangle([p,q],min(250,round(h/.03)))
poly(src['edges']['campus'][0],0)
for key in ['water','work']:
 for tri in src['areas'][key]:poly(tri,255)
for reg in manifest['sites']:poly(reg[0],255)
for reg in manifest['bridges']:poly(reg[0],8)
walkable=np.asarray(mask)!=255
print('base',walkable.sum(),flush=True)
low=[[] for _ in range(29)];solid=[]
trees=[];park=[];slopes=[];cuts18=0
def clip_at(ring,bound,above):
 # Polygon clipping in world height before projection prevents a sloping
 # overhead member from casting its entire footprint into the street mask.
 result=[]
 for i,b in enumerate(ring):
  a=ring[i-1]
  ia=a[1]>=bound if above else a[1]<=bound
  ib=b[1]>=bound if above else b[1]<=bound
  if ia!=ib:
   t=(bound-a[1])/(b[1]-a[1])
   result.append((a[0]+t*(b[0]-a[0]),bound,a[2]+t*(b[2]-a[2])))
  if ib:result.append(b)
 return result
for node in g['nodes']:
 x,z,sy=node['matrix'][12:15];y=-sy
 if node['name'].startswith('停放车辆'):
  v=node['matrix'];park.append([xy(x+v[0]*u+v[8]*d,y-v[2]*u-v[10]*d) for u,d in [(-.29,-.79),(.29,-.79),(.29,.816),(-.29,.816)]]);continue
 if node['name'].startswith(('课桌','铭牌')):continue
 m=g['meshes'][node['mesh']];name=m['name']
 if name.startswith('树种'):
  # Low flowers, moss and clipped beds can be traversed. Full trunks cannot.
  scale=node['matrix'][5]
  if scale>.475:trees.append((x,y,max(.155,.213*scale)))
  continue
 if name.startswith(('外部道路','母树','湖畔垂柳','多孔石拱','岸外','正射')):continue
 pr=m['primitives'][0]
 pts=array(pr['attributes']['POSITION']);indices=np.concatenate([array(q['indices']) for q in m['primitives']])
 tri=pts[indices]
 yy=tri[:,:,1]+z
 hi=yy.max(axis=1);lo=yy.min(axis=1)
 up=(hi-lo<.009)&(lo>=.018)&(hi<.832)
 blocking=(lo<1.88)&(hi>.835)
 # Sample the sloped lawns of the fan entrances and the two underpass banks.
 # Keep the other triangles (walls, risers, beams) in the solid pass.
 if name.startswith(('D轴线','体育路 · 洞口翼墙','扇形','D座 ·','下穿 ·')):
  ids=np.flatnonzero((hi-lo>.061)&(hi<6.72)&(lo>=.02))
  tt=tri[ids];normal=np.cross(tt[:,1]-tt[:,0],tt[:,2]-tt[:,0])
  good=(abs(normal[:,1])>.44)&(abs(normal[:,1])>1.22*np.hypot(normal[:,0],normal[:,2]))
  blocking[ids[good]]=False
  for face in tt[good]:
   slopes.append(np.column_stack(((face[:,0]+x-x0)/step,(top+face[:,2]-y)/step,face[:,1]+z)))
 # Keep glass walls, railings, raised planters and pier sections. Decorative edges and overhead chords don't form a ground barrier.
 if name.startswith(('道路 ·','市政构件','场地配套','湖岸','草地','路网')):blocking[:]=False
 if name.startswith('图书馆东 ·'):blocking[:]=False
 # Preserve vertical walls, project only the lower section of inclined members.
 upper=np.flatnonzero(blocking & (hi>1.88))
 if upper.size:
  f=tri[upper]
  large=(np.ptp(f[:,:,0],axis=1)>.155)|(np.ptp(f[:,:,2],axis=1)>.155)
  cut=upper[large]
  for face in tri[cut].tolist():
   ring=clip_at(face,1.88-z,False)
   if len(ring)<3:continue
   solid.append([q for px,_,pz in ring for q in xy(px+x,y-pz)])
  cuts18+=len(cut)
  blocking[cut]=False
 use=up|blocking
 if not np.any(use):continue
 pp=tri[use]
 ax=(pp[:,:,0]+x-x0)/step;ay=(top+pp[:,:,2]-y)/step
 raster=np.stack([ax,ay],2).reshape(-1,6).astype(np.int32)
 nums=np.where(blocking[use],255,np.clip(np.rint(hi[use]/.03),0,28)).astype('i')
 for u in np.unique(nums):
  vals=raster[nums==u].tolist()
  if u==255:solid.extend(vals)
  else:low[u].extend(vals)
print('height-clipped triangles',cuts18,flush=True)
for h,rows in enumerate(low):
 for row in rows:draw.polygon(row,h)
# Fill the centre of each cell by planar interpolation. Never overwrite solids.
for v in slopes:
 (ax,ay,az),(bx,by,bz),(cx,cy,cz)=v.tolist()
 det=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
 for ix in range(max(0,int(min(ax,bx,cx))),min(W,1+int(max(ax,bx,cx)))):
  for iy in range(max(0,int(min(ay,by,cy))),min(H,1+int(max(ay,by,cy)))):
   u=((by-cy)*(ix+.5-cx)+(cx-bx)*(iy+.5-cy))/det
   v1=((cy-ay)*(ix+.5-cx)+(ax-cx)*(iy+.5-cy))/det
   if min(u,v1,1-u-v1)>=-.00001:
    h=round((az*u+bz*v1+cz*(1-u-v1))/.03)
    if mask.getpixel((ix,iy))<h:draw.point((ix,iy),h)
print('grade triangles',len(slopes))
# Street staircases are solids within the main mesh. Apply measured tread profiles after the wall pass.
for row in solid:draw.polygon(row,255)
del solid,low
for j in range(10):
 x=351.73+j*.548
 rect(x-.272,-119.93,x+.273,-83.57,.16*(j+1))
rect(356.95,-119.92,361.8,-83.57,1.61)
for j in range(7):
 y=-111.94+.53*j
 rect(104.88,y-.27,117.12,y+.27,.16*(j+1))
rect(104.89,-108.401,117.12,-105.29,1.2)
for j in range(24):
 y=358.52+j*.537
 rect(-383.91,y-.269,-358.75,y+.275,.16*(j+1))
rect(-437.05,371.15,-357.08,379.68,3.86)
for j in range(7):
 from math import sin,cos,radians
 v=38.9-j*.62;c=cos(radians(21.5));s=sin(radians(21.5))
 poly([(505+c*u-s*k,-310+s*u+c*k) for u,k in [(-9.67,v-.31),(9.67,v-.31),(9.67,v+.31),(-9.67,v+.31)]],round((.12+.16*(j+1))/.03))
# The door narrows between the two open leaves. Stay inside the arcade columns.
def medical_strip(a,b,z,w):
 poly([(505+c*u-s*k,-310+s*u+c*k) for u,k in [(-w,a),(w,a),(w,b),(-w,b)]],round(z/.03))
medical_strip(32.28,34.98,1.238,2.15)
medical_strip(30.22,32.51,1.238,1.445)
medical_strip(11.22,30.5,1.238,3.17)
for j in range(7):medical_strip(11.37-(j+1)*.412-.079,11.37-j*.412+.084,1.238-.148*(j+1),3.91)
medical_strip(-32.85,8.59,.21,3.95)
# Follow the actual entrance treads including the half landing in each D fan.
# Keep the edges, rail posts and door jambs solid.
for start,end,depth,width,rise,count in [(6.82,4.82,.4,11.64,.83,5),(-283.29,-276.89,.64,16.77,1.74,10)]:
 for i in range(count):
  y=start+(end-start)*(i+.5)/count
  rect(111-width/2+.12,y-depth/2,111+width/2-.12,y+depth/2,.156+(rise-.156)*(i+1)/count)
rect(105.59,2.21,116.41,4.825,.83)
rect(109.5,-2.12,112.5,2.39,.83)
rect(102.95,-276.895,119.05,-274.64,1.74)
rect(109.56,-274.7,112.44,-272.22,1.74)
rect(103,-272.28,119,-266.24,1.74)
for sg,cx,cy,r,n in [(1,150.96,-194.42,77.66,5),(-1,65.18,-225.96,56.73,4)]:
 a=math.pi*.5/n
 tread=.16*r/23.5
 def fan(u,v):
  return (cx+sg*(math.cos(a)*u+math.sin(a)*v),cy-math.sin(a)*u+math.cos(a)*v)
 def band(i,j,h):
  for side in (-1,1):
   poly([fan(.968*r+t*tread,v*side) for t,v in [(i,.14),(j,.14),(j,r*.079-.32),(i,r*.079-.32)]],round(h/.03))
 band(-.058*r/tread,-.5,3.754)
 for i in range(22):
  t=i+(1.5 if i>=11 else 0)
  band(t-.5,t+.5,.08+.167*(22-i))
 band(10.5,12,1.917)
 poly([fan(.968*r+t*tread,v) for t,v in [(-.5,-.07),(23,-.07),(23,.07),(-.5,.07)]],255)
for coords in park:draw.polygon(coords,255)
for x,y,r in trees:draw.ellipse([xy(x-r,y+r),xy(x+r,y-r)],255)
for x,y in [(273,-372),(294,-365),(338,-354),(356,-348)]:draw.ellipse([xy(x-.23,y+.23),xy(x+.23,y-.23)],255)
for x in (-383.82,-375.52,-367.14,-358.86):
 draw.line([xy(x,358.51),xy(x,371.04)],255,width=2)
draw.line([xy(-437.24,371.19),xy(-384.86,371.19)],255,width=2)
for sg in (-1,1):
 for j in range(9):
  x=-397+sg*(4.17+j*4.436)
  draw.rectangle([xy(x-.215,377.25),xy(x+.215,376.69)],255)
arr=np.array(mask);arr[~walkable]=255
del mask,draw,walkable
blocks=arr.reshape(H//side,side,W//side,side).transpose(0,2,1,3).reshape(-1,side*side)
same=blocks.min(axis=1)==blocks.max(axis=1)
desc=blocks[:,0].astype('<u4')
desc[~same]=np.arange((~same).sum())+256
outdata=struct.pack('<3i3f',W//side,H//side,side,x0,top,step)+desc.tobytes()+blocks[~same].tobytes()
(out/'ground.bin').write_bytes(gzip.compress(outdata,compresslevel=5,mtime=0))
print('bytes',len(outdata),(out/'ground.bin').stat().st_size,'trees',len(trees),'scooters',len(park))
def check(x,y,a):
 for dx in [-.66,-.33,0,.33,.66]:
  for dy in [-.28,0,.28]:
   xx=x+math.sin(a)*dx+math.cos(a)*dy;yy=y+math.cos(a)*dx-math.sin(a)*dy
   i,j=xy(xx,yy)
   if arr[j,i]==255:return False
 return True
for row in manifest['locations']:
 name,lx,ly,x,y,a=row
 if not check(x,y,a):
  for j in range(1,51):
   for k in range(16):
    t=math.tau*k/16
    xx=x+math.cos(t)*j*.3;yy=y+math.sin(t)*j*.3
    if check(xx,yy,a):row[3:5]=[round(xx,3),round(yy,3)];break
   else:continue
   break
  else:raise ValueError(row)
  print('adjust',name,row[3:5])
(out/'map.json').write_text(json.dumps(manifest,separators=(',',':'),ensure_ascii=False),encoding='utf8')
