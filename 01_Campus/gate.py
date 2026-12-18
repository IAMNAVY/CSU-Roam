group('24b · 东门 / 十根门柱、折线石屏、岗亭')
ga=atan2(15.87,79.94)
def gp(u,v):return coords2(992,17.95,ga,u,v)
def gbox(u,v,z,w,d,h,m):span(992,17.95,ga,u,v,z,w,d,h,m)
def gatepoint(v):return -9.76*(abs(v)/74)**2
def garc(v0,v1,offset,z,w,h,m):
 p=gp(gatepoint(v0)+offset,v0);q=gp(gatepoint(v1)+offset,v1)
 wall(p,q,z,w,h,m)
def panel(v,sg,pts):
 for (u,z),(u1,z1) in zip(pts,pts[1:]):
  a,b=v+sg*u,v+sg*u1
  x1,y1=gp(gatepoint(a)-.66,a);x2,y2=gp(gatepoint(b)-.66,b)
  dz=z1-z;ds=u1-u;L=hypot(ds,dz)
  verts=[(*gp(gatepoint(c)+dx,c+sg*k*(-dz/L)),h+k*(ds/L)) for c,h in [(a,z),(b,z1)] for dx,k in [(-1.04,-.49),(.04,-.49),(.04,.49),(-1.04,.49)]]
  mesh(verts,faces6,bronze)
bronze=mat('折线门屏 · 黄铜色','bda16c',.46,.33)
vermilion=grain(mat('红花檵木','542f39'),5,.03,.79)
gbox(4.6,0,.139,49,161,.052,pathstone)
for i in range(17):
 for side in [-1,1]:gbox(-17.6+2.84*i,side*45,.191,.04,67.1,.009,con)
for side in [-1,1]:
 for i in range(33):gbox(4.67,side*(11.09+2.07*i),.19,48.9,.044,.01,con)
 for j in range(5):
  v=side*(15.23+13.52*j);u=gatepoint(v)
  # Ten stone-clad piers on an arc, tapering terraces in front.
  gbox(u,v,.18,2.67,4.41,8.85,sandstone)
  gbox(u,v,9.03,2.72,4.46,.17,stone)
  for i in range(10):gbox(u,v,.22+.901*i,2.692,4.46,.044,enamel)
  for i in range(5):gbox(u+1.34,v+.745*(i-2),.2,.022,.022,8.81,enamel)
  gbox(u,v,.18,2.95,4.58,.97,stone)
  gbox(u,v,1.13,2.81,4.53,.23,con)
  if side==1 and not j:
   gbox(u+1.39,v,3.23,.164,1.522,5.58,rim)
   for i,ch in enumerate('中南大学'):text3(ch,*gp(u+1.502,v),8.02-1.356*i,1.43,under,ga+pi/2,2)
  if j<4:
   v1=v+13.52*side
   garc(v,v1,0,.14,1.62,1.29,stone);garc(v,v1,.05,1.42,1.71,.14,con)
   # Folded metal emblem repeats between piers, no continuous lintel.
   for coords in [[(1.51,1.53),(2.24,4.73),(3.51,4.73),(2.94,1.65)],[(4.21,1.56),(5.11,4.68),(8.19,4.68),(7.47,2.93),(6.68,3.59)],[(7.67,1.67),(9.53,4.67),(11.7,4.67),(10.49,1.65)]]:
    panel(v,side,coords)
   y=side*(21.94+13.52*j)
   u=gatepoint(y)
   gbox(u+4.44,y,.19,6.53,9.85,.29,stone)
   gbox(u+4.43,y,.48,6.19,9.46,.1,grass)
   for l in range(6):
    ob=obj('门前绿篱',variants[(l+j)%6+2]);ob.location=(*gp(u+7.01,y+1.33*(l-2.5)),.39);ob.scale=(.26,.29,.171)
   for k in [-1,0,1]:
    ob=obj("门区小乔木",variants[j+4]);ob.location=(*gp(u+3.75,y+3.15*k),.41);ob.scale=(.322,.33,.21)
    tube(*gp(u+3.75,y+3.15*k),.31,1.42,.053,wood)
    tube(*gp(u+3.75,y+3.15*k),.46,1.48,.047,wood)
  else:garc(v,v+side*9,0,.18,1.51,1.32,stone);panel(v,side,[(1.4,1.67),(2.39,4.7),(5.51,4.7),(4.2,1.66)])
 gbox(15,side*44.71,.19,8.73,64.82,.24,stone)
 gbox(15,side*44.71,.43,8.31,64.51,.09,grass)
 for j in range(121):
  vv=14+j*.5
  if j%29>26:continue
  uu=15+1.12*sin(vv*.355)+.35*sin(vv*.77)
  drop(*gp(uu,side*vv),1.01,1.42,.86,.31,vermilion,11,5)
  if j%2==0:
   ob=obj('红叶檵木',variants[20+j%2]);ob.location=(*gp(uu,side*vv),.625);ob.scale=(.6,.41,.164)
  for k in range(23):
   drop(*gp(uu+R(-1.3,1.3),side*vv+R(-.39,.41)),R(1.09,1.294),.16,.18,.16,vermilion,6,4)
 for j in range(19):
  v=side*(10.83+j*.011)
  tube(*gp(-15.85+j*2.02,v),.19,1.07,.126,pewter)
  tube(*gp(-15.85+j*2.02,v),.88,.999,.13,safety)
 gbox(1.4,side*5.55,.205,48.8,9.87,.046,asphalt)
 for d in (-1,1):gbox(1.4,side*5.55+d*4.54,.257,48.42,.118,.013,stripe)
 for i in range(6):
  gbox(15.37,side*(2.22+i*1.46),.257,2.78,.48,.017,stripe)
 for j in range(14):
  yy=side*(2.07+j*.589)
  gbox(8.81,yy,1.02,.099,.62,.11,rim if j%2 else scarlet)
 gbox(8.81,side*9.98,.23,.6,.63,1.15,safety)
 for i in range(2):
  gbox(6.1,side*(2.22+7.2*i),.18,4.58,.45,.46,con)
 for i in range(5):lamp(*gp(-2+i*4.79,side*12.33),ga,5.4)
gbox(5.57,0,.18,15.41,3.54,.21,stone)
gbox(5.14,0,.39,7.53,2.98,.81,chalk)
gbox(5.14,0,1.2,7.53,2.98,1.74,azure)
for i in range(6):
 for j in [-1,1]:gbox(1.43+1.49*i,1.48*j,.38,.095,.126,2.69,rim)
gbox(5.14,0,2.96,8.57,3.93,.26,rim)
for i in range(18):gbox(1.14+i*.47,0,3.23,.066,3.74,.068,pewter)
gbox(9.02,0,.39,.16,1.13,2.52,navy)
text3('保卫处',*gp(9.148,0),2.02,.298,letter,ga+pi/2,1)
finish('东大门 · 石柱、双侧金属透空屏、门卫与绿篱')

# Join divided road aprons to the road outside the boundary at the same elevation.
gbox(57,0,-1.55,35.3,263,1.719,asphalt)
gbox(79,0,-1.55,9.56,268,1.68,stone)
gbox(66,0,-1.55,15.58,54.63,1.792,asphalt)
for i in range(33):planting(*gp(78.81,-115+i*7),R(5,7.2),int(R(0,11)))
gbox(34.4,0,-1.47,19.75,22.61,1.584,asphalt)
for side in [-1,1]:
 gbox(35,side*5.37,.12,20.8,9.87,.078,asphalt)
 for j in range(6):
  gbox(54,side*(15.15+j*.91),.254,19,.44,.009,stripe)
 gbox(41.76,side*59,-1.55,1.87,90.63,1.735,pathstone)
 for i in range(12):
  vv=side*(18.36+i*6.91)
  if i>7:planting(*gp(35.78,vv),R(5.7,8.1),int(R(2,13)))
  planting(*gp(-17.18,vv),R(8.74,14.22),int(R(1,14)))
  if i%3==1:lamp(*gp(40.87,vv),ga,10)
 for j in range(5):
  gbox(24.53+j*2.91,side*5.46,.21,.47,8.16,.015,stripe)
 for j in range(27):
  gbox(53,side*(2+j*4.4),.259,.14,2.33,.01,stripe)
 for i in range(28):
  planting(*gp(R(-75,-42),R(24,91)*side),R(8.12,14.97),int(R(1,14)))
finish('门前道路衔接及树列')

