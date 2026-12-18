# Street audit 01:12, 01:56–02:05 and 04:31–04:42
def details17():
 group('75 · 体育场东弧 / 挑臂与外廊')
 weather=tex(mat('灰色挂板 · 清水混凝土','aaa69c'), 'concrete_wall_004',3,.57,.012)
 patina=tex(mat('挡墙 · 深色片石','59564e'), 'concrete_wall_004',2,.48,.016)
 def beam(p,q,w,d,m):
  e=(V(q)-V(p)).normalized()
  u=V((-e.y,e.x,0)).normalized()*w*.5
  v=e.cross(u.normalized())*d*.5
  mesh([V(r)+u*i+v*j for r in (p,q) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],faces6,m)
 def edge(t,d=0,h=0):
  k=1-.36*(t/.923)**2
  return (*bowl(t,1+12*.89*k+d),3.46+12*.444*k+h)
 for j in range(73):
  t=(j-36)*.923/36;u=t+.923/36;a=radial9(t)
  if j<72:
   for d,z,b,h,m in [(.36,-2.49,.244,3.46,weather),(.522,.86,.38,.179,stone),(.48,-2.73,.38,.31,patina)]:
    mesh([edge(r,d+dx,z+dz) for dz in [0,h] for r,dx in [(t,-b/2),(t,b/2),(u,b/2),(u,-b/2)]],faces6,m)
   for z in [-2.14,-1.68,-1.22]:
    pipe(edge(t,.81,z),edge(u,.81,z),.076,pewter,8)
   X,Y,H=edge(t,1)
   # Public concourse outside the upper tier.
   mesh([(*bowl(r,d),z) for z in (3.54,3.97) for r,d in [(t,6.3),(t,15.8),(u,15.8),(u,6.3)]],faces6,con)
   bowlwall(t,u,15.8,3.48,.36,.696,weather)
   rail(bowl(t,15.81),bowl(u,15.81),4.16,1.04,1.17)
  if j%3==0:
   p=edge(t,.794,-2.818);q=edge(t,2.65,2.25)
   beam(p,q,.467,.57,weather)
   beam(edge(t,.927,-2.79),edge(t,2.827,2.36),.219,.451,patina)
   x,y,z=edge(t,.723,-2.67)
   deck(x,y,3.91,.58,.56,max(.16,z-3.68),weather,a)
   deck(*bowl(t,15.12),.05,.69,.57,3.62,weather,a)
   deck(*bowl(t,15.12),3.14,1.14,.742,.42,weather,a)
   wall(bowl(t,6),bowl(t,15.72),3.08,.451,.56,con)
   pipe((*bowl(t,15.57),.165),(*bowl(t,15.57),3.51),.078,pewter,8)
   if j%18==9:
    for side in (-1,1):
     pts=[]
     for k in range(32):
      xx,yy=coords2(*bowl(t,13+k*.346),t,0,side*1.56)
      zz=edge(t)[2]*(1-k/32)
      if k%3==0:tube(xx,yy,zz,zz+1.08,.043,net)
      pts.append((xx,yy,zz+1.08))
     path(pts,.044,net,7)
 finish('东看台 · 弧面梁板、斜挑肋、步道与扶手')
 group('76 · 体育路 / 洞口护坡与照明')
 x,y=pos11(98);a=yaw11(98)
 P=lambda u,v,z:(*coords2(x,y,a,u,v),z)
 D=lambda u,v,z,w,d,h,m:span(x,y,a,u,v,z,w,d,h,m)
 D(0,0,5.87,44.22,15.4,.243,con)
 D(0,0,6.116,43.98,15.51,.133,grass)
 for sg in (-1,1):
  D(0,sg*6.743,5.14,44.3,1.11,.85,con)
  D(0,sg*6.774,3.32,44.02,.271,.133,stone)
  for j in range(3):pipe(P(-22,sg*(5.17+j*.187),5.062),P(22,sg*(5.17+j*.187),5.062),.046,pewter,8)
  for j in range(12):
   u=-21.41+j*3.893
   D(u,sg*5.38,4.98,.102,1.04,.068,anod17)
   D(u,sg*6.953,.345,.081,.121,4.72,stone)
   if j%2==0:
    bounceB('通道壁灯',*P(u,sg*3.64,4.82),213,3.19,2.19,'ffe7c5')
  for j in range(15):
   u=-20.98+j*3
   D(u,sg*5.936,.179,.754,.273,.014,grate)
   for k in range(8):D(u-.327+.09*k,sg*5.936,.195,.024,.26,.012,nickel)
  for end in (-1,1):
   D(end*22.138,0,5.214,.532,16.23,1.116,patina)
   D(end*22.18,0,6.313,.64,16.41,.166,stone)
   for k in range(4):D(end*22.411,0,5.272+.254*k,.033,16.24,.028,under)
   for j in range(17):
    pt=lambda k:(end*(22.077+3.74*k/17),sg*(7.44+16.29*k/17),6.32-6.22*k/17)
    l,r=pt(j),pt(j+1)
    mesh([P(u+end*du,v,h if top else .03) for top in [False,True] for (u,v,h),du in [(l,-.64),(l,0),(r,0),(r,-.64)]],faces6,weather)
    mesh([P(u*factor,v,h) for (u,v,h),factor in [(l,0),(l,1),(r,1),(r,0)]],[(0,1,2,3),(3,2,1,0)],grass)
    beam(P(*l),P(*r),.44,.224,stone)
    if j%3==0:
     o=obj('下穿 · 坡地灌木',variants[20+j%2]);o.location=P(l[0]*.91,l[1],l[2]-.05);o.scale=(.29,.26,.16)
  for j in range(10):
   u=-19.5+j*4.28
   o=obj('下穿 · 坡顶树',variants[4+j%8]);o.location=P(u,sg*9.26,5.5);o.scale=(.69,.63,.61)
 finish('体育路 · 洞口翼墙、绿坡、管线支吊架与排水')
 group('77 · 教学区 / 过街钢廊节点')
 for x in [93.36,128.64]:
  for sg in (-1,1):
   xx=x+sg*1.989
   for z in [5.475,5.885,9.71]:deck(xx,-128.74,z,.354,47.72,.069,rubber)
   for j in range(17):
    y=-152.6+j*2.9825
    deck(xx+sg*.125,y,5.702,.06,.464,.68,rubber)
    for k in (-1,1):
     for n in range(3):
      z=5.824+n*.209
      pipe((xx+sg*.138,y+k*.156,z),(xx+sg*.194,y+k*.156,z),.039,nickel,6)
    if sg==1:
     deck(x,y,5.498,4.231,.122,.223,rubber)
     if j%2==1:deck(x,y,5.472,1.322,.163,.071,cold)
   for y in (-142.8,-116.0):
    tube(xx,y,.215,.514,.286,con)
    deck(xx,y,.5,.59,.59,.068,rubber)
    for k in (-1,1):
     for v in (-1,1):tube(xx+.193*k,y+.193*v,.56,.64,.042,nickel)
    path([(xx+.172*sg,y+.26,.279),(xx+.172*sg,y+.26,5.28),(xx+.181*sg,y+.46,5.534),(xx+.181*sg,y+.46,9.986)],.069,pewter,8)
 # Parked bikes on the refectory apron leave both pedestrian approaches open.
 for i in range(62):
  if 20<=i<=25 or 44<=i<=48 or i%11==1:continue
  o=obj('停放车辆 · 一食堂',scoot[(i*7+i//4)%6] if i%5 else cycle11)
  o.location=(-73.5+i*.96,-143.5+.128*sin(i),.299)
  o.rotation_euler.z=.3*sin(i*4)+(pi if i%3 else 0)
 finish('过街钢廊 · 下翼缘、连接板、六角螺栓与排水')
anod17=mat('镀锌吊杆','676761',.33,.52)
details17()
