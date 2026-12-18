"""Roadmap and named starting positions. Contact grid is built in ground.py."""
import os,json, math, gzip
from pathlib import Path
import shapely as sh
from shapely.geometry import Polygon,box,Point,LineString
root=Path(__file__).resolve().parents[1]
data=json.loads((root.parent/'01_Campus'/'site.json').read_text(encoding='utf8'))
def area(tag):
 return sh.union_all([Polygon([v[:2] for v in t]) for t in data['areas'][tag]])
boundary=Polygon(data['edges']['campus'][0]).buffer(0)
roads=(area('road')|area('under'))&boundary.buffer(-.5)
bridge=sh.union_all([LineString(l).buffer((16.42 if i==21 else w)/2,cap_style='flat') for i,l,w,walk in data['bridges']]+[LineString([(368.455,-203.855),(422.61,-276.735)]).buffer(5.36,cap_style='flat')])
import numpy as np,struct
extras=[box(13,-147.6,246.12,-111.3),box(4.42,-181.32,247,-171.08)]
# Both carriageways and the gaps in the centre strip are supported over water.
food_bridge=LineString([(-398.3,-133.466),(-211.35,-131.816)]).buffer(11.68,cap_style='flat')
bridge=bridge|food_bridge
extras.extend([box(-99,-141.9,13,-118.4),box(-557,-145,-99,-122)])
roads=roads|sh.union_all(extras)|bridge
closed=[]
# Use the actual exported vehicle footprint, planter walls, railings, piers and poles.
with (root/'Xiaoxiang.glb').open('rb') as f:
 f.seek(12);n,ty=struct.unpack('<II',f.read(8));g=json.loads(f.read(n));f.seek(8,1)
 buf=f.read()
def array(i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']]
 return np.frombuffer(buf,{5126:'<f4',5125:'<u4',5123:'<u2'}[a['componentType']],count=a['count']*(3 if a['type']=='VEC3' else 1),offset=v['byteOffset']).reshape(-1,3)
sh.prepare(roads)
pieces3=[]
for node in g['nodes']:
 x,z,sy=node['matrix'][12:15];y=-sy
 if node['name'].startswith('停放车辆'):
  v=node['matrix'];closed.append(Polygon([(x+v[0]*u+v[8]*d,y-v[2]*u-v[10]*d) for u,d in [(-.34,-.83),(.34,-.83),(.34,.87),(-.34,.87)]]));continue
 if node['name'].startswith(('课桌','铭牌')):continue
 m=g['meshes'][node['mesh']]
 if m['name'].startswith('树种'):
  if roads.distance(Point(x,y))<.7:closed.append(Point(x,y).buffer(.205))
  continue
 if m['name'].startswith(('市政构件','道路 · 标线','lawn','桥面与栏杆','湖岸','草地','湖水','外部道路')):continue
 pr=m['primitives'][0]
 pts=array(pr['attributes']['POSITION']);indices=array(pr['indices'])
 tri=pts[indices]
 yy=tri[:,:,1]
 mask=(yy.min(axis=1)<2.07)&(yy.max(axis=1)>.34)
 tri=tri[mask]
 if len(tri)==0:continue
 ax=tri[:,:,0]+x;ay=-tri[:,:,2]+y
 use=sh.intersects_xy(roads,ax.mean(1),ay.mean(1))|sh.intersects_xy(roads,ax[:,0],ay[:,0])
 projected=np.stack([ax[use],ay[use]],2)
 if not len(projected):continue
 pieces3.append(sh.convex_hull(sh.multipoints(projected)))
if pieces3:
 pp=sh.union_all(sh.buffer(np.concatenate(pieces3),.028,quad_segs=1),grid_size=.01)
 closed.append(pp.simplify(.042))
prohibit=sh.union_all([area('work'),area('water')-bridge,box(0,-171.2,218,-151),*closed])
roads=roads-prohibit
# Identify disconnected fragments and narrow slivers. Only navigable road components with both widths get used.
def pieces(b):return [g for g in sh.get_parts(sh.make_valid(b)) if g.geom_type=='Polygon' and g.area>7]
def serialize(b):
 return [[[list(map(lambda v:round(v,3),p)) for p in r.coords] for r in [g.exterior,*g.interiors]] for g in pieces(b)]
surface=sh.union_all(pieces(roads)).simplify(.009,preserve_topology=True)
lanes=pieces(surface.buffer(-.51,quad_segs=5).simplify(.015,preserve_topology=True))
valid=sh.union_all(lanes)
print('surface',round(roads.area),'inside',round(valid.area),'parts',[(round(q.area),list(map(round,q.bounds))) for q in lanes][:16])
# Landmarks are paired with a safe stopping place. Y is north. Heading is clockwise from north.
index=[
 ('图书馆',367,-103,3,325,-126,1),
 ('东大门',996,27,48,989,22,1),
 ('教学楼 A 座',113,-24,53,42,25,1),
 ('教学楼 B 座',109,-83,8,245,-98,-1),
 ('教学楼 C 座',112,-164,8,244,-139,1),
 ('教学楼 D 座',106,-243,7,221,-256,-1),
 ('中南讲堂',399,-167,74,345,-169,-1),
 ('潇湘一食堂',-47,-173,15,-84,-122,-1),
 ('宿舍区',-439,-64,36,-386,-126,1),
 ('西南角工地',-546,-257,51,-488,-247,-1),
 ('体育场',-625,306,46,-506,398,1),
 ('体育馆',-398,438,91,-435,349,1),
 ('北区运动场',-749,711,46,-617,740,1),
 ('商学院',838,-53,34,926,-99,-1),
 ('生命科学大楼',506,-310,1,448,-290,1),
 ('计算机与自动化学院',311,-441,52,352,-373,1),
 ('建筑与艺术学院',581,-206,24,558,-163,-1)]
spawns=[]
big=max(lanes,key=lambda q:q.area)
for name,lx,ly,idx,xx,yy,d in index:
 line=LineString(data['lanes'][idx][0])
 t=line.project(Point(xx,yy))
 for ds in [0]+[j*sign for j in range(1,62) for sign in (-1,1)]:
  u=max(1,min(t+ds,line.length-1))
  p=line.interpolate(u);q=line.interpolate(u+d*.96)
  a=math.atan2(q.x-p.x,q.y-p.y)
  if valid.contains(p.buffer(.69)):break
 else:raise ValueError(name)
 spawns.append([name,lx,ly,round(p.x,3),round(p.y,3),round(a,6)])
 print(name,spawns[-1][3:])
for name,lx,ly,x,y,a in [('教学楼间林荫道',112,-129,145,-121.39,math.pi/2),('C–D 连廊下',111,-179,110,-179,-math.pi/2)]:
 print('courts',name,big.contains(Point(x,y).buffer(.72)))
 assert big.contains(Point(x,y).buffer(.66)),name
 spawns.append([name,lx,ly,x,y,a])
spawns.extend([['中南讲堂车桥',397,-238,420.31,-271.36,math.atan2(-54,73)],['图书馆东桥',554,-73,569.7,-71.71,math.atan2(-181.41,-35.56)]])
spawns.extend([['体育区北端',-624,757,-618.23,735.54,-2.851],
 ['体育区下穿',-554,99,-539.28,143.1,-2.8504],
 ['一食堂桥',-309,-132,-343,-127.71,1.561956],
 ['食堂旁停车带',-30,-127,-47,-121.31,1.57]])
spawns[7][3:]=[-87,-121.51,1.568]
spawns[8][3:]=[-402,-128.46,1.562]
spawns[17][3:]=[17.42,-122.81,1.570796]
showroads=serialize((roads-prohibit).simplify(.1))
footprints=[]
for i,label,poly,*_ in data['buildings']:
 for rings in poly:
  footprints.extend(serialize(Polygon(rings[0],rings[1:]).simplify(.6)))
for x,y,w,h in [(111,-244,192,67),(-623,306,130,193),(-395,436,102,115)]:
 footprints.extend(serialize(box(x-w/2,y-h/2,x+w/2,y+h/2)))
obj=dict(asphalt=showroads,bridges=serialize(bridge),outline=serialize(boundary.simplify(1)),water=serialize(area('water').simplify(.65)),sites=serialize(area('work').simplify(.4))+[[[[-616,-193],[-578,-193],[-542,-236],[-500,-271],[-450,-302],[-466,-336],[-573,-332],[-616,-193]]]],buildings=footprints,locations=spawns,course=json.loads((root/'source'/'course.json').read_text(encoding='utf8')))
(Path(os.environ.get('CSU_STAGE',root.parent/'docs'/'scene'))/'map.json').write_text(json.dumps(obj,separators=(',',':'),ensure_ascii=False),encoding='utf8')
