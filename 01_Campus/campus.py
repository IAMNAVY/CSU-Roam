from pathlib import Path
home=Path(__file__).resolve().parent
def run(part):exec(compile((home/(part+'.py')).read_text(encoding='utf-8-sig'),part,'exec'),globals())
import json
run('core')
plan=json.loads((home/'site.json').read_text(encoding='utf8'))
stone=tex(mat('米灰洞石','b9afa1'), 'concrete_wall_004',5,.24,.004)
chalk=tex(mat('浅灰白外墙','d9d7cf'), 'white_plaster_02',3,.24,.002)
tile=grain(mat('灰褐色砖','a59990'),6,.004,.51,(1,1,8))
con=tex(mat('现浇混凝土','9c9b94'), 'concrete_wall_004',4,.42,.007)
ochre=grain(mat('红砖','985d4e'),6,.004,.53,(1,1,8))
rim=mat('象牙白铝板','ebeae4',.27,.16)
pewter=mat('钛锌板','989fa1',.36,.53)
zinc=mat('立边咬合屋面','ced0cb',.38,.4)
nickel=mat('不锈钢','b4b7b1',.24,.77)
rubber=mat('竖挺 · 氧化层','41494b',.34,.31)
under=mat('遮阳下衬','333538')
blue=mat('低辐射玻璃','3a5560',.153,.46)
dark=mat('青灰玻璃','233b47',.137,.41)
slate=mat('百叶反光','617984',.2,.48)
milk=mat('丝印玻璃','597580',.135,.54)
night=mat('室内映光','957e5e',.26,.25,'ffcb78',.46)
window=[dark,blue,blue,blue,slate,dark,blue,milk,slate,dark,blue]
cap=grain(mat('屋顶砂浆','979894',.72),1.55,.028,.51)
greenroof=grain(mat('种植屋面','828953'),1.05,.011,.44)
grass=grain(mat('草坪','788748',.76),.31,.064,.88)
green=grain(mat('草地球场','41714b',.72),1.6,.007,.48)
court=mat('网球场','557a85');red=grain(mat('塑胶跑道','ad5340'),5,.007,.33)
pathstone=grain(mat('灰麻花岗岩','b1aba2'),1.7,.003,.35)
plaza=grain(mat('广场石材','c3bcb0'),3.1,.004,.46)
asphalt=grain(mat('道路沥青','4b5056'),3.8,.012,.57)
lake=grain(mat('湖水 | 波纹','365e57',.159,.22),.7,.058,.21,(.51,2,1))
surface(lake)[1].inputs['Coat Weight'].default_value=.68
soil=grain(mat('施工红土','976c4e'),1.3,.031,.68)
fence=mat('工地防护网','356860')
stripe=mat('交通白线','ebe7d6');gold=mat('铜金','bd803e',.33,.41);safety=mat('安全色','df9a24',.34,.05)
scarlet=mat('旗帜','a52121')
lampmat=mat('灯罩','fbf2dc',.23,0,'fff1cd',2.3)
snow=tex(mat('新雪','e7eff6',.79),'snow_02',3.7,.15,.007)
run('surfaces')
def deck(x,y,z,w,d,h,m=con,a=0):
 box(x,y,z,w,d,h,m,0,a)
def wall(A,B,z,t,h,m):
 x,y=A;u,v=B
 deck((x+u)/2,(y+v)/2,z,hypot(x-u,y-v)+.016,t,h,m,atan2(v-y,u-x))
def along(points,z,t,h,m):
 for a,b in zip(points,points[1:]):wall(a,b,z,t,h,m)
def chunk(poly,z0,z1,m,top=None):
 from mathutils.geometry import tessellate_polygon
 loops=[[V((x,y,z1)) for x,y in loop[:-1]] for loop in poly if len(loop)>3]
 if not loops:return
 flat=[p for loop in loops for p in loop]
 fs=tessellate_polygon(loops)
 if fs:
  faces=[]
  for a,b,c in fs:
   if (flat[b]-flat[a]).cross(flat[c]-flat[a]).z<0:b,c=c,b
   faces.append((a,b,c))
  mesh(flat,faces,top or m)
  if z0>.01:mesh([(x,y,z0) for x,y,z in flat],[(c,b,a) for a,b,c in faces],m)
 for j,vs in enumerate(loops):
  n=len(vs)
  if (sum(b.x*a.y-b.y*a.x for a,b in zip(vs,vs[1:]+vs[:1]))>0)==(j==0):vs=list(reversed(vs))
  mesh([(x,y,z0) for x,y,z in vs]+vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def lamp(x,y,a,h=6.8):
 pipe((x,y,0),(x,y,.66),.146,rubber,8)
 pipe((x,y,.65),(x,y,h),.084,pewter,9,.043)
 xx=x-.92*sin(a);yy=y+.92*cos(a)
 pipe((x,y,h-.31),(xx,yy,h),.045,rubber,7)
 deck(xx,yy,h-.11,.26,.75,.12,rubber,a);deck(xx,yy,h-.13,.24,.71,.05,lampmat,a)
def rail(p,q,z,h=1.1,step=2):
 x,y=p;u,v=q;N=max(1,round(hypot(x-u,y-v)/step))
 wall(p,q,z+h,.066,.073,nickel);wall(p,q,z+h*.38,.041,.048,pewter)
 for i in range(N+1):deck(x+(u-x)*i/N,y+(v-y)*i/N,z,.062,.062,h,pewter)
def coords2(x,y,a,u,v):return (x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v)
def rows(x,y,w,d,pitch,z,a=0):
 for j in range(-int(w/2/pitch),int(w/2/pitch)+1):deck(*coords2(x,y,a,j*pitch,0),z,.072,d,.018,con,a)
 for j in range(-int(d/2/pitch),int(d/2/pitch)+1):deck(*coords2(x,y,a,0,j*pitch),z,w,.072,.018,con,a)
group('01 · 地貌  /  水系与道路')
for name,m in dict(lawn=grass,water=lake,bank=stone,road=asphalt,under=asphalt,crossing=asphalt,paving=plaza,medical=plaza,path=pathstone,curb=chalk,verge=pathstone,work=soil).items():
 for tri in plan['areas'][name]:
  if (V(tri[1])-V(tri[0])).cross(V(tri[2])-V(tri[0])).z<0:tri.reverse()
  if name=='water':tri=[(x,y,-3.63) for x,y,z in tri]
  mesh(tri,[(0,1,2)],m)
 finish(name)
for l in plan['edges']['lake']:
 along(l,-4.04,.48,4.16,stone);along(l,.12,.56,.09,con)
for l in plan['edges']['campus']:along(l,-1.35,.46,1.39,con)
finish('湖岸 · 驳岸压顶与园界')
for l,w in plan['lanes']:
 for p,q in zip(l,l[1:]):
  x,y=p;u,v=q;L=hypot(u-x,v-y);a=atan2(v-y,u-x)
  if L<2.9:continue
  for side in [-1,1]:
   deck(*coords2(x,y,a,L/2,side*(w/2-.21)),.137,L,.088,.007,stripe,a)
  if w>=6:
   for i in range(round(L/8)):deck(*coords2(x,y,a,3+i*8,0),.14,2.8,.12,.007,stripe,a)
finish('道路 · 标线')
for i,l,w,walk in plan['bridges']:
 if i in (18,219,21,121,124):continue
 for p,q in zip(l,l[1:]):
  x,y=p;u,v=q;L=hypot(u-x,v-y);a=atan2(v-y,u-x)
  if L<.25:continue
  wall(p,q,-.49,w,.66,con)
  if walk:wall(p,q,.195,w,.04,pathstone)
  for j in (-1,1):
   f=coords2(x,y,a,0,j*w*.5);b=coords2(x,y,a,L,j*w*.5)
   wall(f,b,.19,.35,.27,chalk);rail(f,b,.45,.92,2.5)
   for k in range(1,ceil(L/18)):
    deck(*coords2(x,y,a,L*k/ceil(L/18),0),-4.01,1.3,w-.34,3.54,con,a)
 finish('桥面与栏杆 · '+str(i))
for x,y,a in plan['lamp']:
 if -559<x<-7 and -145<y<-115:continue
 if 8<x<236 and -181.86<y<-175.8:continue
 if 965<x<1060 and -19<y<57:continue
 lamp(x,y,a)
finish('照明 · 道路挑臂灯')
stamp('Roads')
run('architecture');run('bridges');stamp('Architecture')
run('landmarks');stamp('Landmarks')
run('sports');stamp('Sports')
run('forest');stamp('Landscape')
run('study');stamp('ABCD')
run('library');run('gate');stamp('West & East')
run('extras');run('fine');run('stadium');run('residence');run('faculties');run('gallery');run('streets');run('fabric');run('passage');run('dining');run('streetdetail');run('passages18');run('refinements');stamp('Ground')
run('horizon');run('light')
