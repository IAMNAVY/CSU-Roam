# Common lake level below the multi-span bridge. Outer rails only on the single road deck.
group('02 · 玉带河 / 桥身、望柱与岸边')
slab10=tex(mat('浅色细凿麻石','c7c1b4',.71),'granite_tile_03',2.32,.302,.006)
kerb10=tex(mat('麻石栏板','a39e93',.5),'concrete_wall_004',2.61,.415,.002)
A10=(368.455,-203.855);E10=(422.61,-276.735)
a=atan2(E10[1]-A10[1],E10[0]-A10[0]);L=math.dist(A10,E10)
def bridgePoint(u,v):return coords2(*A10,a,u,v)
def part(u,v,z,w,d,h,m):span(*A10,a,u,v,z,w,d,h,m)
part(L*.5,0,-.67,L,10.72,.825,con)
part(L*.5,0,.155,L,8.2,.089,asphalt)
for k in (-1,1):
 part(L*.5,4.68*k,.14,L,1.285,.161,pathstone)
 part(L*.5,3.982*k,.244,L,.127,.008,stripe)
 part(L*.5,k*5.17,.303,L,.23,.16,rim)
 for z,r in [(.512,.048),(1.424,.071),(1.284,.047)]:
  pipe((*bridgePoint(0,k*5.14),z),(*bridgePoint(L,k*5.14),z),r,rim,9)
 for j in range(311):
  u=L*j/310
  part(u,5.145*k,.487,.041,.047,.821,rim)
  if j%10==0:
   part(u,5.15*k,.29,.159,.17,1.126,rim)
   part(u,5.15*k,.288,.261,.301,.192,kerb10)
for k in range(4):
 u=L*(k+1)/5
 for v in [-3.47,0,3.47]:pipe((*bridgePoint(u,v),-4.87),(*bridgePoint(u,v),-.59),.471,con,12)
 part(u,0,-1.35,1.15,10.12,.69,stone)
for j in range(12):part(3.27+j*7.51,0,.247,3.53,.112,.006,stripe)
finish('中南讲堂南侧 · 单幅沥青桥、分道虚线及白色竖杆栏')
A10=(488.26,-87.69);E10=(669.67,-52.13)
a=atan2(35.56,181.41);L=math.dist(A10,E10)
W=16.42
part(L/2,0,-.43,L,W,.685,slab10)
part(-10.9,0,.071,22,W,.184,slab10)
for k in range(1,179):
 u=k*L/179
 part(u,0,.254,.017,W-.08,.006,kerb10)
 if k%12==0:part(u,0,.254,.172,W-.08,.01,kerb10)
for j in range(-6,7):part(.5*L,1.177*j,.254,L,.019,.006,kerb10)
count=11;pitch=(L-14)/count
for j in range(count):
 center=7+pitch*(.5+j);half=pitch/2-.457
 for k in range(20):
  t=k*pi/20;b=t+pi/20
  x1=center-half*cos(t);x2=center-half*cos(b)
  z1=-3.725+3.18*sin(t);z2=-3.725+3.18*sin(b)
  pts=[(*bridgePoint(x,sg*(W/2-.1)),z) for sg in [-1,1] for x,z in [(x1,z1),(x2,z2),(x2,-.397),(x1,-.397)]]
  mesh(pts,[(0,1,2,3),(4,7,6,5),(0,4,5,1)],kerb10)
  for sg in [-1,1]:
   p=[(*bridgePoint(center-(half+dr)*cos(v),sg*(W/2-.033)),-3.731+(3.18+dr)*sin(v)) for v,dr in [(t,0),(b,0),(b,.38),(t,.38)]]
   mesh(p,[(0,1,2,3)],slab10 if k%2 else stone)
for j in range(count+1):
 u=7+pitch*j
 part(u,0,-4.61,1.031,W-.05,4.27,stone)
 for sg in (-1,1):
  pipe((*bridgePoint(u,sg*(W/2-.32)),-4.421),(*bridgePoint(u,sg*(W/2-.32)),-.781),.66,kerb10,12,.49)
for sg in [-1,1]:
 y=sg*(W/2-.26)
 part(L/2,y,.251,L,.396,.184,kerb10)
 for z in [.446,1.235]:part(L/2,y,z,L,.253,.123,slab10)
 for j in range(78):
  u=L*j/77
  part(u,y,.41,.3,.334,1.153,slab10)
  part(u,y,1.521,.353,.384,.112,kerb10)
  part(u,y,1.633,.279,.267,.083,slab10)
  if j<77:
   part(u+L/154,y,.551,L/77-.3,.16,.69,kerb10)
   for k in [-1,1]:part(u+L/154,y+k*.093,.655,L/77-.59,.042,.469,stone)
  if j%11==0:
   part(u,y,1.626,.148,.164,2.773,pewter)
   part(u,y,4.393,.269,.346,.308,lampmat)
for j in range(3):
 part(-7.89-j*5.42,0,.255,.143,W,.01,kerb10)
pipe((455,-94,-.073),(455,-94,.146),24.741,pathstone,90)
for r in (5.95,12.12,18.39,24.62):
 along([(455+r*cos(t),-94+r*sin(t))for t in np.linspace(0,tau,91)],.148,.203,.021,kerb10)
for j in range(16):
 t=j*tau/16
 span(455,-94,t,15.186,0,.141,18.612,.126,.024,kerb10)
finish('图书馆东 · 多孔石拱、浅色桥面与圆形前坪')
