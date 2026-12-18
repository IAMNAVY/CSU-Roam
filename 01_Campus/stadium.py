limit=1.014
group('33 · 体育场 / 环廊立面、斜梯及南北入口')
poolseat=mat('露天看台蓝','36829f',.39,.15)
tealpanel=mat('校名檐牌','245978',.33,.22)
turf9=grain(mat('草皮边带','657743'),4.1,.003,.7)
def radial9(a):return atan2(56.15*sin(a),95.56*cos(a))
def bowlwall(t,u,d,z,w,h,m):wall(bowl(t,d),bowl(u,d),z,w,h,m)
for j in range(144):
 a=tau*j/144;b=tau*(j+1)/144
 an=radial9(a)
 for depth,z,h,m in [(6.61,3.19,.87,con),(6.7,4.06,.15,walkedge),(1.56,2.96,.41,stone),(.51,.02,.36,con)]:
  bowlwall(a,b,depth,z,.21,h,m)
 if j%18 not in (0,1,17):
  bowlwall(a,b,1.29,.29,.18,2.77,blue)
  for r in range(4):
   t=a+(b-a)*r/4
   deck(*bowl(t,1.44),.07,.34,.151,3.11,zinc,radial9(t))
  bowlwall(a,b,1.43,2.36,.14,.11,pewter)
  if j%4==0:bowlwall(a,b,1.58,2.37,.12,.48,tealpanel)
 else:
  bowlwall(a,b,1.13,2.81,.951,.36,stone)
  if j%18==0:
   deck(*bowl(a,6.19),3.673,4.09,10,.43,con,an)
   deck(*bowl(a,8.15),3.726,.41,9.69,.62,stone,an)
   for sg in (-1,1):
    deck(*coords2(*bowl(a,7.36),an,0,sg*4.17),.07,.39,.48,3.69,con,an)
    for v in (-.99,.99):deck(*coords2(*bowl(a,2.4),an,0,sg*2.73+v),.09,.253,.27,1.1,pewter,an)
 if j%2==0:
  deck(*bowl(a,6.12),.045,.65,.65,3.416,con,an)
  for k in range(2):deck(*bowl(a,6.12),3.01+.12*k,1.004+k*.193,.84+.16*k,.139,stone,an)
 if j%2==0:
  p=bowl(a,6.74);q=bowl(a+tau/72,6.74)
  rail(p,q,4.16,.77,1.61)
 for k in range(3):
  t=a+(b-a)*k/3
  deck(*bowl(t,6.76),3.73,.129,.044,.44,pewter,radial9(t))
# Parallel outer stairs climb toward the entrance beam. Intermediate landings stay flat.
for end in [-1,1]:
 axis=pi/2*end
 for sg in [-1,1]:
  xyz=[]
  for i in range(31):
   t=axis+sg*(.123+i*.0112)
   x,y=bowl(t,8.61);ang=radial9(t)
   z=.134+.162*(min(i+1,12)+max(0,i-18))
   deck(x,y,z-.38,3.56,.82,.406,con,ang)
   deck(x,y,z+.023,3.6,.761,.048,pathstone,ang)
   for k in [-1,1]:
    Xs,Ys=bowl(t,8.61+1.67*k)
    deck(Xs,Ys,z-.641,.206,.842,1.041,con,ang)
    if i%2==0:pipe((Xs,Ys,z+.36),(Xs,Ys,z+1.17),.041,net,6)
    if i:
     xx,yy=bowl(prevT,8.61+1.67*k)
     for dz in [.73,1.17]:pipe((xx,yy,prevZ+dz),(Xs,Ys,z+dz),.036,net,6)
   prevZ=z;prevT=t
  deck(*bowl(prevT,7.41),3.621,6,2.9,.51,stone,radial9(prevT))
# Stadium forecourt uses brick pavers with a pale stone grid.
for x,y,w,d in [(-623,189,216,22),(-623,427,215,22),(-534,302,24,210),(-717,304,21,213)]:
 deck(x,y,.061,w,d,.033,rustbrick)
 for k in range(int(w/4.84)):deck(x-w/2+k*4.84,y,.097,.227,d,.015,pathstone)
 for k in range(int(d/4.84)):deck(x,y-d/2+k*4.84,.097,w,.226,.015,pathstone)
for end in [-1,1]:
 y=306+end*104.8
 for j in (-1,1):
  for k in range(4):
   x=-623+j*(5.21+k*2.83)
   deck(x,y,.107,.137,.14,.79,rubber)
   deck(x,y,.814,.161,.161,.081,pewter)
finish('沿弧幕墙、环廊、雨棚、分段外梯和场外红砖')
group('34 · 鸟巢 / 入口通道、环向桁架及看台中部')
for wallj in range(2):
 for k in range(22):
  x=-699.76+wallj*1.76
  deck(x,294.8+k*1.065,13.86,.93,.79,1.83,pewter)
deck(-698.25,306,14.72,3.61,24.83,1.47,blue)
deck(-697.48,306,16.142,3.74,25.21,3.12,tealpanel)
deck(-697.47,306,19.29,4.04,25.49,.223,zinc)
for i,ch in enumerate('中南大学'):text3(ch,-695.47,297.3+5.8*i,17.76,2.51,letter,pi/2,2)
for j in range(9):deck(-696.19,295.18+j*2.69,14.28,.166,.111,1.92,zinc)
# Additional longitudinal trusses under the roof, following the same doubly curved surface.
for row in (.17,.345,.517,.706,.929):
 for j in range(48):
  t=-1.014+j*2.028/48;u=t+2.028/48
  p=V(canopy(t,row));q=V(canopy(u,row))
  depth=V((0,0,1.16+row*1.12))
  for A0,A1,rad in [(p,q,.092),(p-depth,q-depth,.081),(p-depth if j%2 else p,q if j%2 else q-depth,.059)]:
   pipe(A0,A1,rad,rim,7)
  if j%4==0:
   pt9=p-depth
   pipe(pt9,pt9-V((0,0,.36)),.038,pewter,7)
   deck(pt9.x,pt9.y,pt9.z-.48,.56,.81,.167,pewter,t)
   deck(pt9.x,pt9.y,pt9.z-.5,.51,.739,.042,lampmat,t)
for t in [-.78,-.492,-.235,.235,.492,.78]:
 for sg in [-1,1]:
  a=pi+t+sg*.018
  def aislePt(i):
   k=1-.36*(t/1.014)**2
   return (*bowl(a,1+i*.89*k),3.46+i*.444*k)
  for k in range(1,11):
   p,q=aislePt(k),aislePt(k+1)
   wall(p[:2],q[:2],p[2]-.16,.188,1.48,con)
   pipe((*p[:2],p[2]+1.335),(*q[:2],q[2]+1.335),.052,pewter,8)
  for k in range(13,25,2):
   p,q=aislePt(k),aislePt(k+2)
   pipe((*p[:2],p[2]),(*p[:2],p[2]+.97),.033,nickel,7)
   pipe((*p[:2],p[2]+.97),(*q[:2],q[2]+.97),.031,nickel,7)
 p,q=bowl(pi+t-.017,1.7),bowl(pi+t+.017,1.7)
 wall(p,q,3.41,.26,1.32,under)
for k in range(6):
 for j in range(26):
  deck(-685.44-k*.822,298.31+j*.611,5.97+.443*k,.55,.552,.172,scarlet)
  deck(-685.7-k*.822,298.31+j*.611,6.01+.443*k,.122,.529,.473,scarlet)
deck(-684.49,306,5.41,.54,16.86,1.21,deepred)
for k in range(3):
 for j in range(29):deck(-681.3-.94*k,297.91+j*.558,3.94+.44*k,.676,.533,.139,tile)
for j in range(14):
 a=-.923+j*1.846/14
 for k in range(9):
  if k==0:continue
  for i in range(16):
   t=a+(i+1)*1.846/(14*17)
   sf=1-.36*(t/.923)**2
   x,y=bowl(t,1+(k+.51)*.89*sf);z=3.467+(k+.72)*.444*sf
   deck(x,y,z,.43,.52,.211,poolseat,radial9(t))
   deck(*coords2(x,y,radial9(t),.161,0),z+.155,.116,.52,.249,poolseat,radial9(t))
finish('场名牌、灯具、钢结构和分区看台')

group('35 · 竞赛细部 / 网、跑道、替补席')
# Net cords and goal returns, not textured planes.
for cx,cy,rot,scl in [(-623,306,0,1),(-751,706,.337,.958)]:
 def sportPt(u,v,z):return (*coords2(cx,cy,rot,u*scl,v*scl),z)
 for sg in (-1,1):
  for u in (-3.66,3.66):
   path([sportPt(u,sg*52.5,2.62),sportPt(u,53.195*sg,2.59),sportPt(u,54.21*sg,.24),sportPt(u,52.5*sg,.24)],.034,rim,8)
  for j in range(38):
   u=-3.66+j*7.32/37
   path([sportPt(u,sg*52.5,2.62),sportPt(u,53.195*sg,2.59),sportPt(u,54.21*sg,.24)],.0077,zinc,4)
  for k in range(13):
   z=.24+k*.192;v=sg*(54.21-k*.083)
   path([sportPt(-3.66,sg*52.5,z),sportPt(-3.66,v,z),sportPt(3.66,v,z),sportPt(3.66,sg*52.5,z)],.0076,zinc,4)
  for j in [-1,1]:pipe(sportPt(j*34,sg*52.5,.227),sportPt(j*34,sg*52.5,1.626),.021,safety,7)
  arc=[sportPt(9.15*sin(t),sg*(41.5-9.15*cos(t)),.237) for t in np.linspace(-.911,.911,22)]
  along([q[:2] for q in arc],.237,.095,.015,stripe)
  for j in range(8):
   u=sg*(37.29+1.21*j)
   span(cx,cy,rot,u*scl,37.61*sg*scl,.231,1.11,.105,.012,stripe)
   for k in range(3):span(cx,cy,rot,u*scl,(35.28+k*.28)*sg*scl,.229,.07,.151,.015,safety)
for sign in (-1,1):
 # Covered team bench, aligned with the straight portion of the track.
 for j in range(8):
  y=306+sign*14.7+(j-3.5)*1.49
  path([(-675.73,y,.235),(-675.73,y,1.96),(-675.42,y,2.48),(-673.86,y,2.518)],.055,pewter,7)
  if j<7:
   deck(-674.77,y+.745,2.469,1.79,1.48,.042,skyglass)
   deck(-675.74,y+.745,.217,.048,1.481,1.77,skyglass)
 for k in range(16):
  y=306+sign*14.7+(k-7.5)*.63
  deck(-675,y,.215,.411,.404,.434,zinc)
  deck(-674.91,y,.65,.513,.552,.12,blue)
  deck(-675.12,y,.721,.08,.542,.529,blue)
for j in range(8):
 for row in range(3):
  x=-763+18.56*j+row*4;y=561-32*row
  for sg in (-1,1):
   cy=y+sg*13.71
   path([(x+.236*cos(t),cy+.236*sin(t),3.05) for t in np.linspace(0,tau,22)],.023,scarlet,6)
   for l in range(12):
    t=l*tau/12
    pipe((x+.226*cos(t),cy+.226*sin(t),3.05),(x+.145*cos(t+.22),cy+.145*sin(t+.22),2.641),.006,rim,4)
   along([(x+6.68*cos(k),cy-sg*6.68*sin(k)) for k in np.linspace(0,pi,29)],.335,.064,.011,stripe)
  along([(x+1.75*cos(k),y+1.75*sin(k)) for k in np.linspace(0,tau,25)],.335,.061,.014,stripe)
for y in (445,578.4,624):
 for k in range(47):
  x=-788+k*3.28
  pipe((x,y,.22),(x,y,3.82),.054,net,6)
  for z in [.51,1.51,2.61,3.73]:deck(x+1.64,y,z,3.28,.039,.038,net)
finish('体育设施 · 球门、候场棚、场地标线')

group('36 · 体育馆 / 门廊、旗台与立面')
for i in range(-9,10):
 x=-397+i*2.53
 deck(x,380.37,3.791,2.507,.123,2.879,blue)
 for sg in (-1,1):
  deck(x+sg*1.211,380.21,3.787,.087,.171,2.92,rim)
  deck(x+sg*.133,380.219,4.522,.068,.135,.804,nickel)
 deck(x,380.158,6.02,2.542,.188,.095,nickel)
 deck(x,380.171,4.974,2.49,.151,.073,rim)
for sg in [-1,1]:
 for off in (6,19,26):
  pipe((-397+sg*off,365,1.19),(-397+sg*off,377.58,4.71),.049,nickel,8)
  for j in range(12):deck(-397+sg*off,365.39+1.08*j,.281+.318*j,.054,.055,1.093,nickel)
 for j in range(7):
  x=-397+sg*(4.17+j*4.436)
  deck(x,376.97,3.86,.266,.274,2.964,pewter)
  deck(x,378,6.373,.088,6.326,.387,zinc)
deck(-397,377.757,6.699,61.862,6.202,.181,skyglass)
deck(-397,374.658,6.326,62,.257,.651,zinc)
for j in range(64):deck(-426.94+j*.952,377.77,6.592,.056,6.105,.143,nickel)
finish('体育馆 · 入口雨棚和双扇门')

