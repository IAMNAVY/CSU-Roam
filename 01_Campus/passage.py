# Riding survey, elapsed times in the user's 304.6 s sports gate to teaching area clip.
# All positions are in the campus frame. Measurements between cuts are estimates.
group('70 · 体育区进校 / 隔离栏、横道及下穿')
amber=mat('道路黄线','ebb650',.61)
oxred=mat('廊柱 · 栗红','5b352d')
tileRoof=mat('廊瓦 · 炭灰','3d4347')
cyan11=mat('单车 · 湖蓝','139cd6',.3,.2)
def fence11(p,q,z=.164,low=False):
 # Repeated white hoops on dark removable feet.
 L=math.dist(p,q);a=atan2(q[1]-p[1],q[0]-p[0]);n=max(1,round(L/3.06))
 def at(u,h):return (*coords2(*p,a,u,0),z+h)
 h=.412 if low else 1.021
 for u in (0,n):span(*p,a,u*L/n,0,z,.362,.429,.068,under)
 for i in range(n):
  u=i*L/n;w=L/n
  span(*p,a,u,0,z,.322,.453,.052,rubber)
  span(*p,a,u,0,z,.082,.078,h+.018,rim)
  if not low:span(*p,a,u,0,z+h*.825,.099,.083,.096,safety)
  for r in (.138,h-.19):
   span(*p,a,u+w/2,0,z+r,w,.034,.041,rim)
  for k in range(7):
   mid=u+(k+.5)*w/7;rad=.36*w/7
   for t in (-rad,rad):span(*p,a,mid+t,0,z+.13,.029,.035,h-.13-rad,rim)
   vs=[at(mid+rad*cos(m*pi/5),h-rad+rad*sin(m*pi/5)) for m in range(6)]
   # folded tube, rectangular cross section
   for c,d in zip(vs,vs[1:]):pipe(c,d,.017,rim,4)
def bars11(x,y,a,w,z=.16,count=3):
 for j in range(count):deck(*coords2(x,y,a,(j-(count-1)*.5)*.718,0),z,.264,w,.012,stripe,a)
def zebra11(x,y,a,w,z=.169):
 for j in range(round(w/.86)):
  deck(*coords2(x,y,a,0,.43+j*.86-w/2),z,3.71,.393,.012,stripe,a)
def barrel11(x,y):
 pipe((x,y,.133),(x,y,.89),.343,safety,12,.297)
 for j in range(3):
  for i in range(10):
   a=i*tau/10;span(x,y,a,0,.327,.35+.154*j,.211,.035,.154,rim if (j+i)%2 else scarlet)
# Northern entrance, the service road alignment opens onto the sports boulevard.
# Use a continuous fitted centre spline and two setbacks for the high white rails.
def centre11(y):
 def val(i):
  for (x,t),(u,v) in zip(plan['lanes'][i][0],plan['lanes'][i][0][1:]):
   if t!=v and min(t,v)<=y<=max(t,v):return x+(u-x)*(y-t)/(v-t)
 if y>=125:return (val(46)+val(49))/2
 if y<=73:return (val(50)+val(51))/2
 return centre11(73)+(y-73)*(centre11(125)-centre11(73))/52
def pos11(y,offset=0):return (centre11(y)+offset,y)
def yaw11(y):return atan2(-2,centre11(y-1)-centre11(y+1))
# White rails, tree supports, banner poles and painted deceleration bars.
for hi,lo in [(740,688),(678,619),(602,534),(509,437),(414,360),(339,297),(286,221),(211,178),(157,122),(70,15),(4,-57),(-65,-112)]:
 for t in range(hi,lo,-12):fence11(pos11(t),pos11(max(t-12,lo)),.158)
 for t in (hi,lo):barrel11(*pos11(t))
for y in (728,604,517,361,331,180,152,133,67,-12,-108):
 for sg in (-1,1):
  x,v=pos11(y,sg*3.13);bars11(x,v,yaw11(y),5,.221)
for y in (613,426,351,168,-119):zebra11(*pos11(y),yaw11(y),11.6,.224)
for j,y in enumerate(range(727,-109,-14)):
 if any(abs(y-t)<11 for t in (605,516,426,351,168,98,117,78,0)):continue
 a=yaw11(y)
 for sg in (-1,1):
  x,v=coords2(*pos11(y),a,0,sg*8.67)
  planting(x,v,8.8+(j%4)*.77,2+(j*7)%11,.768)
  tube(x,v,.09,1.32,.178,rim)
  for k in range(3):
   t=k*tau/3
   pipe((x+1.08*cos(t),v+1.08*sin(t),.127),(x+.095*cos(t),v+.095*sin(t),2.33),.049,fence,6)
  if j%2==1 and sg==1:
   X,Y=coords2(x,v,a,1.991,-.64)
   tube(X,Y,.04,7.03,.083,rim)
   for q in (-1,1):
    span(X,Y,a,q*.49,0,3.97,.896,.044,1.82,scarlet if q>0 else cyan11)
    for m in range(3):span(X,Y,a,q*.49,-.024,4.23+.137*m,.547,.01,.034,rim)
   pipe((X,Y,6.9),(*coords2(X,Y,a,0,-1.44),7.44),.041,pewter)
   span(X,Y,a,0,-1.502,7.39,.355,.786,.126,rim)
# 01:57–02:05. Split-bore underpass. The cross street is above, campus routes below.
for y in (72,125):
 x=centre11(y)
 for q in (-1,1):
  for j in range(9):deck(x+q*6.7,y,.138+.47*j,.194,.206,.479,amber if j%2 else rubber)
 deck(x,y,4.19,13.75,.19,.15,pewter)
 deck(x,y,4.81,13.75,.19,.15,pewter)
 for j in range(17):
  pipe((x-6.72+j*.79,y,4.29+.54*(j%2)),(x-6.72+(j+1)*.79,y,4.29+.54*((j+1)%2)),.05,safety,6)
x,y=pos11(98);a=yaw11(y)
for sg in [-1,1]:
 span(x,y,a,0,sg*7.32,-.12,44.2,.713,5.363,con)
 span(x,y,a,0,sg*6.69,.021,44.2,.987,.294,stone)
 span(x,y,a,0,sg*6.26,.31,44.2,.11,.13,amber)
 span(x,y,a,0,sg*3.12,.141,53.612,6.41,.035,asphalt)
 span(x,y,a,0,sg*3.18,5.181,44.477,6.418,.719,con)
 for i in range(7):
  span(x,y,a,-19.82+6.51*i,sg*1.44,5.047,1.62,.287,.164,cold)
  span(x,y,a,-19.82+6.51*i,sg*6.8,3.92,1.086,.49,.164,cold)
for j in range(12):
 tube(*coords2(x,y,a,-21.44+j*3.898,0),.15,5.19,.415,con)
 span(x,y,a,-21.44+j*3.898,0,4.875,1.12,.936,.34,stone)
span(x,y,a,0,0,4.93,44.11,.942,.381,con)
span(x,y,a,0,0,.133,44.11,.994,.221,walkedge)
for k in (-1,1):
 span(x,y,a,k*21.99,0,4.92,.56,16.061,1.392,stone)
 span(x,y,a,k*22,0,6.292,.42,16.122,.351,grass)
finish('体育路 · 白色活动栏、树撑、限高架及下穿中柱')
group('71 · 一食堂方向 / 两幅桥、廊亭及树池')
def cy11(x):return -125.53+.00884*(x+306)
def way11(p,q,v,z,d,h,m):
 x=(p+q)*.5;deck(x,cy11(x)+v,z,q-p,d,h,m,.00884)
# The previously empty strip between the two decks has paved crossings, beds and seats.
way11(-558,-99,-7.12,.073,23.372,.176,asphalt)
way11(-398.3,-211.35,-7.12,-.716,23.366,.803,con)
for sg in [-1,1]:
 w=-7.12+sg*11.551
 way11(-398.31,-211.35,w,.234,.38,.453,stone)
 for j in range(76):
  x=-398.25+j*2.487
  deck(x,cy11(x)+w,.683,.082,.108,.817,rim)
  if j%4==0:deck(x,cy11(x)+w,.626,.174,.19,.987,cream)
 for j in range(611):
  x=-398.25+j*.30548
  deck(x,cy11(x)+w,.733,.035,.035,.591,rim)
 for z in [.71,1.315,1.468]:way11(-398.31,-211.35,w,z,.099,.069,cream)
 for k in range(7):
  x=-386+27.82*k
  tube(x,cy11(x)-7.12+sg*7.66,-4.97,-.77,.761,con)
  if sg==1:deck(x,cy11(x)-7.12,-1.277,1.827,22.72,.733,con,.00884)
 for x in [-395,-339,-294,-230,-213]:
  way11(x-.071,x+.071,-7.12+sg*7.15,.249,8.636,.011,grate)
for i,(l,r) in enumerate([(-552,-497),(-489,-428),(-423,-380),(-367,-327),(-288,-249),(-239,-209),(-202,-161),(-149,-107)]):
 v=-7.117
 way11(l,r,v,.217,5.298,.299,kerb10)
 way11(l+.232,r-.232,v,.516,4.836,.066,grass)
 for side in [-1,1]:
  way11(l,r,v+side*2.534,.512,.369,.096,walkedge)
  for j in range(1,int(r-l)):
   x=l+j;deck(x,cy11(x)+v+side*2.653,.265,.019,.026,.305,con)
 for j in range(round((r-l)/7.81)):
  x=l+3.82+j*7.81;y=cy11(x)+v
  planting(x,y,R(8.82,13.5),2+(i*7+j*3)%12,.881)
  tube(x,y,.49,1.683,.199,chalk)
 for j in range(0,int(r-l)-2,3):
  x=l+1.31+j
  for k in range(4):
   deck(x+R(-1.31,1.31),cy11(x)+v+R(-1.92,1.92),.589,.14,.069,.014,pick(leaves[7:]),R(0,pi))
for x in (-493,-373,-244,-205.5,-155):
 y=cy11(x)-7.12
 deck(x,y,.246,7.3,5.67,.038,plaza,.00884)
 deck(x,y,.279,3.01,3.04,.271,stone)
 deck(x,y,.55,2.99,2.99,.063,soil)
 planting(x,y,9.574,int(-x)%8+1)
 for j in range(4):
  deck(x,y+1.38-j*.091,.567,3.28,.084,.071,benchWood)
  deck(x,y-1.38+j*.091,.567,3.28,.084,.071,benchWood)
# The temporary low splitter is inside the open carriageway.
for l,r in [(-550,-498),(-493,-435),(-427,-381),(-374,-331),(-288,-261),(-252,-214),(-207,-171),(-147,-112)]:
 fence11((l,cy11(l)),(r,cy11(r)),.253,True)
for x in (-542,-412,-359,-218):bars11(x,cy11(x),.00884,8.528,.254)
# 02:49. Overhead service walkway with closely spaced parapets.
x=-489;y=cy11(x)-7.12
deck(x,y,5.694,4.338,33.813,.73,pewter)
for k in (-1,1):
 deck(x+k*1.919,y,5.334,.254,33.812,.472,under)
 deck(x+k*2.077,y,7.489,.097,33.8,.082,rubber)
 for j in range(147):deck(x+k*2.057,y-16.79+j*.23,6.219,.045,.041,1.287,rubber)
 for g in (-1,1):deck(x+k*1.84,y+g*15.487,.15,.459,.619,5.612,stone)
deck(x-2.131,y+6.92,6.584,.02,12.65,.742,scarlet)
# 03:23. A bay of tiled shelters in the central strip. Curved eave lines and a raised centre roof.
for j in range(7):
 x=-323.69+j*5.12;y=cy11(x)-7.12
 deck(x,y,.233,5.13,5.204,.391,stone)
 deck(x,y,.614,5.147,5.261,.075,slab10)
 for sg in (-1,1):
  for t in [0,1]:deck(x,y+sg*(2.797+.284*t),.241,5.107,.291,.295-.144*t,stone)
  for u in (-2.294,2.294):
   tube(x+u,y+sg*1.77,.691,3.921,.113,oxred)
   tube(x+u,y+sg*1.77,.69,.968,.182,stone)
  for z in (1.045,3.631):deck(x,y+sg*1.77,z,4.58,.317,.124,oxred)
  deck(x,y+sg*2.51,3.697,5.208,.216,.157,oxred)
  for k in range(4):
   a0=k*.632;a1=(k+1)*.632
   def z11(t):return 4.933-.632*t+.082*t*t
   mesh([(x+u,y+sg*v,z11(v)) for u,v in [(-2.56,a0),(2.56,a0),(2.56,a1),(-2.56,a1)]],[(0,1,2,3)],tileRoof)
   for i in range(23):pipe((x-2.5+i*.226,y+sg*a0,z11(a0)),(x-2.5+i*.226,y+sg*a1,z11(a1)),.049,under,6)
 deck(x,y,4.903,5.16,.23,.191,tileRoof)
 if j==3:
  for sx in (-1,1):
   for sy in (-1,1):tube(x+2.201*sx,y+1.77*sy,3.687,5.384,.135,oxred)
   deck(x,y+sx*2.604,5.11,6.541,.28,.193,oxred)
   mesh([(x+u,y+v*sx,z)for u,v,z in [(-3.38,2.81,5.253),(3.38,2.81,5.253),(1.99,0,6.697),(-1.99,0,6.697)]],[(0,1,2,3)],tileRoof)
   mesh([(x+u*sx,y+v,z)for u,v,z in [(3.38,-2.81,5.253),(3.38,2.81,5.253),(1.99,0,6.697)]],[(0,1,2)],tileRoof)
  deck(x,y,6.654,4.49,.227,.208,under)
finish('食堂桥 · 双幅桥、石砌间断树池、亭廊和低隔离栏')
# Keep the southern deck in the permanent geometry. Only temporary gates and sheeting here.
group('72 · 食堂桥南幅临时封闭 / 可单独隐藏')
for l,r in [(-552,-498),(-482,-379),(-368,-328),(-288,-250),(-240,-110)]:
 way11(l,r,-9.556,.257,.139,2.573,pewter)
 for j in range(0,int(r-l),3):
  x=l+j+.71
  deck(x,cy11(x)-9.556,.253,.162,.238,2.689,frameBlack9)
for x in (-550,-397,-212,-108):
 y=cy11(x)-14.525
 for i in range(-4,5):
  deck(x,y+i*.95,.25,.499,.963,.962,scarlet if i%2 else rim)
  deck(x,y+i*.95,1.17,.15,.967,.237,safety)
for x in (-552,-479,-420,-349,-266,-214,-116):
 for k in (-1,1):barrel11(x,cy11(x)-14.526+k*3.38)
finish('施工期 · 南幅灰色围挡与红白水马')
group('73 · 一食堂、B–C / 车行沥青与停车岛')
def sharedCycle11():
 # A bicycle wheel is a hollow rim, not a solid scooter tyre.
 for t in (-.529,.529):
  for rad,sec,m in [(.307,.023,rubber),(.28,.012,cyan11)]:
   pts=[(0,t+rad*cos(a),.329+rad*sin(a)) for a in np.linspace(0,tau,19)]
   path(pts,sec,m,5)
  for a in np.linspace(0,pi,6,endpoint=False):
   pipe((0,t-.273*cos(a),.329-.273*sin(a)),(0,t+.273*cos(a),.329+.273*sin(a)),.004,zinc,4)
 for p,q in [((.54,.32),(.24,.766)),((.24,.766),(.14,.262)),((.14,.262),(-.48,.718)),((.14,.262),(.529,.326)),((-.528,.326),(-.434,1.036)),((.24,.766),(.316,.892))]:
  pipe((0,*p),(0,*q),.032,cyan11,6)
 deck(0,.27,.857,.163,.26,.076,under)
 deck(0,-.44,1.016,.626,.042,.046,rubber)
 basket17(-.627,.703,cyan11)
 for sg in [-1,1]:
  dx=.104*sg
  pipe((dx,.14,.269),(dx,.14+sg*.122,.261),.013,pewter,5)
  deck(dx,.14+sg*.122,.256,.121,.074,.027,under)
  pipe((sg*.039,.187,.26),(sg*.147,.301,.018),.014,under,5)
 pipe((-.061,.14,.266),(.068,.14,.266),.079,pewter,12)
 for z in (.19,.33):pipe((.055,.14,z),(.055,.536,.33+(z-.26)*.53),.012,under,4)
 return finish('共享单车 · 青蓝',B.data.collections.new('单车原型'))[0].data
cycle11=sharedCycle11()
def park11(x,y,z,a,bike=False):
 ob=obj('停放车辆 · 单车' if bike else '停放车辆 · 电动车',cycle11 if bike else pick(scoot))
 ob.location=x,y,z;ob.rotation_euler.z=a+R(-.23,.23)
for i in range(5):park11(-156.42+i*.728,cy11(-155)-5.136,.288,pi,True)
# Open junction. The approach passes between green islands and rows of scooters.
deck(-91.5,-130.32,.186,26.98,27.423,.059,asphalt)
deck(-38.3,-129.86,.176,87.01,24.061,.065,asphalt)
for x in (-96,-84,-6):
 manhole(x,-128,.246)
for l,r,bed in [(-84,-73,False),(-73,-60,True),(-60,-48,False),(-48,-34,True),(-34,-20,False),(-20,-9,True)]:
 y=-129.45
 deck((l+r)/2,y,.24,r-l-.18,12.83,.068,walkedge)
 deck((l+r)/2,y,.307,r-l-.47,12.55,.041,grass if bed else rustbrick)
 for sg in (-1,1):
  fence11((l+.92,y+sg*6.264),(r-1.18,y+sg*6.264),.343,True)
  if bed:
   deck((l+r)/2,y+sg*2.95,.332,r-l-.86,.862,.533,leaves[3])
   planting((l+r)/2,y+sg*4.34,9.14,5+int(-l)%7)
  else:
   for j in range(int((r-l)/.888)-1):
    if R(0,1)<.152:continue
    park11(l+1+j*.888,y+sg*5.168,.347,0 if sg>0 else pi,j%4==1)
for y in [-121.39,-137.06]:
 sg=1 if y>-130 else -1
 deck(124.85,y,.201,240.618,6.194,.074,asphalt)
 for u in [-3.038,3.038]:deck(124.85,y+u,.275,240.631,.123,.012,stripe)
 for j in range(29):
  deck(21.81+7.61*j,y,.275,3.176,.115,.011,amber)
 for x in (-41,62,153,207):
  manhole(x,y+.82,.276 if x>0 else .242,.311)
 zebra11(10.637,y,0,6.038,.276)
 for dx in [-2.81,2.81]:deck(10.64+dx,y,.275,.132,6.19,.011,stripe)
 for v in (-2.312,0,2.312):
  tube(7,y+v,.268,.456,.221,amber)
  drop(7,y+v,.578,.298,.298,.298,amber,16,9)
 for x in [51,93.36,128.64,179,226]:
  inlet(x,y-2.762,0,.278)
 for a0,a1 in [(17,79),(141,217)]:
  deck((a0+a1)/2,y+sg*4.19,.176,a1-a0,2.131,.044,rustbrick)
  for x in range(a0,a1,8):
   if x in [49,165]:continue
   for k in range(6):
    if R(0,1)<.133:continue
    park11(x+.871*k,y-sg*4.479,.288,pi if sg>0 else 0,k<4 and x in (17,25,41,65,73,141,157,181,205))
 for x in (83,88,98,123,133,138):
  for j in range(4):
   park11(x+.811*j,y+sg*4.33,.219,pi if sg<0 else 0,j!=2)
for k in (-1,1):
 for x in [27,59,75,149,181,212]:
  for j in range(3):
   ob=obj('花圃 · 灌木',variants[(j+2+k)%8+3])
   ob.location=x+j*.901,-129.24+k*1.647,.19;ob.scale=(.187,.173,.12)
for x in (93.36,128.64):
 for j in range(36):
  y=-151.79+j*1.299
  deck(x,y,5.573,4.4,.093,.134,frameBlack9)
  if j%2==0:deck(x,y,9.989,4.331,.127,.21,pewter)
 for sg in (-1,1):
  deck(x+sg*2.012,-128.77,5.532,.188,47.69,.396,frameBlack9)
  for j in range(16):deck(x+sg*2.031,-151.085+j*2.98,7.27,.052,2.912,2.38,skyglass)
finish('教学组团 · 沥青、黄虚线、隔车球、绿岛和双廊底梁')
