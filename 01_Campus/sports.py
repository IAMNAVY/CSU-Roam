fieldcut=grain(mat('球场修剪带','628154',.82),56,.005,.74)
group('30 · 鸟巢田径场 / 西看台与单侧挑棚')
sand=mat('阶梯看台','c4b199')
deepred=mat('桁架涂层','864844',.37,.35)
net=mat('球网','364944',.54,.4)
def stadtrack(x,y,a,rad,straight,m,z):
 seq=[]
 for t,sign in [(0,1),(pi,-1)]:
  for v in np.linspace(t,t+pi,61):seq.append(coords2(x,y,a,rad*cos(v),straight*.5*sign+rad*sin(v)))
 poly=seq+[seq[0]]
 if m:chunk([poly],.015,z,m)
 else:along(poly,z,.085,.012,stripe)
def field(x,y,a,scale):
 def loc(u,v):return coords2(x,y,a,u*scale,v*scale)
 stadtrack(x,y,a,47*scale,85*scale,red,.185)
 stadtrack(x,y,a,36.5*scale,85*scale,green,.22)
 for r in range(9):stadtrack(x,y,a,(36.68+r*1.21)*scale,85*scale,None,.212)
 for j in range(-5,5):
  if j%2==0:span(x,y,a,0,(j+.5)*10.5*scale,.221,68*scale,10.5*scale,.008,fieldcut)
 for t in [-1,1]:
  for pt,dep in [(34,105),(20.15,16.5),(9.15,5.5)]:
   for sign in (-1,1):wall(loc(pt*sign,52.5*t),loc(pt*sign,t*(52.5-dep)),.231,.133,.016,stripe)
   wall(loc(-pt,t*(52.5-dep)),loc(pt,t*(52.5-dep)),.231,.133,.016,stripe)
  for u in [-3.66,3.66]:
   pipe((*loc(u,52.5*t),.22),(*loc(u,52.5*t),2.62),.085,rim)
  pipe((*loc(-3.66,52.5*t),2.62),(*loc(3.66,52.5*t),2.62),.085,rim)
  for j in range(14):wall(loc(-46,t*(27+j*.8)),loc(-36.7,t*(27+j*.8)),.226,.1,.026,stripe)
 wall(loc(-34,0),loc(34,0),.231,.127,.016,stripe)
 along([loc(9.15*cos(a),9.15*sin(a)) for a in np.linspace(0,tau,60)],.232,.119,.017,stripe)
field(-623,306,0,1);field(-751,706,.337,.958)
finish('两处跑道 · 八道、分线、球门')
def bowl(a,d=0):return (-623+(56.15+d)*cos(a),306+(95.56+d)*sin(a))
for i in range(128):
 a=tau*i/128;b=tau*(i+1)/128
 wall(bowl(a,2),bowl(b,2),3,.49,1.21,con)
 wall(bowl(a,2.7),bowl(b,2.7),3,8,.4,stone)
 if i%2==0:deck(*bowl(a,5),.06,.51,.51,3.12,con,a)
 if i%5==0:
  xy=bowl(a,4.7)
  pipe((*xy,3.2),(*xy,7.6),.06,nickel,7);deck(*xy,6.16,1.12,.05,1.4,scarlet,a)
for west in [False,True]:
 count=72;lo=pi if west else 0;limit=1.014 if west else .923
 nrow=26 if west else 12
 def pt(t,r):
  k=1-.36*(t/limit)**2
  return (*bowl(lo+t,1+r*.89*k),3.46+r*.444*k)
 for j in range(count):
  t=limit*(2*j/count-1);u=t+2*limit/count
  for i in range(nrow):
   a,b,c,d=pt(t,i),pt(u,i),pt(u,i+1),pt(t,i+1)
   m1=sand if west else slate
   mesh([a,b,(c[0],c[1],b[2]),(d[0],d[1],a[2]),c,d],[(0,1,2,3),(3,2,4,5)],con if j%9==0 else m1)
   if j%9 and i in range(3,nrow-2) and j>2 and j<69:
    wall(a[:2],b[:2],a[2]+.012,.43,.104,scarlet if west and 32<=j<=39 and 8<=i<=12 else m1)
  a,b=pt(t,nrow),pt(u,nrow)
  wall(a[:2],b[:2],a[2]-.35,.55,1.02,con)
  if j%3==0:
   deck(*a[:2],0,.84,.84,a[2],con,lo+t)
   pipe(pt(t,1),a,.31,con,8)
  if j%9==0:rail(pt(t,1)[:2],pt(u,1)[:2],3.47)
  if not west and j%18==9:
   for b1 in range(32):
    x,y=bowl(t,13+b1*.346);deck(x,y,0,.44,3.4,max(.13,a[2]*(1-b1/32)),stone,atan2(y-306,x+623))
  if not west:continue
  def canopy(t,j):
   w=1-.46*(t/limit)**2
   return (*bowl(pi+t,(-9+38*j)*w),16.6+10.65*w-3.15*j+1.38*sin(j*pi)-4.21*(t/limit)**2)
  for k in range(8):
   b0=k/8;b1=(k+1)/8
   corners=[canopy(t,b0),canopy(u,b0),canopy(u,b1),canopy(t,b1)]
   mesh(corners,[(0,1,2,3)],zinc if k!=6 else rim)
   pipe(corners[0],corners[3],.066,pewter,6)
  if j%3==0:
   hi=canopy(t,.867)
   pipe(a,hi,.36,deepred,12)
   pipe(pt(t,nrow-3),canopy(t,.54),.205,deepred,10)
   for k in range(9):
    p0=V(canopy(t,k/9));p1=V(canopy(t,(k+1)/9))
    b0=p0-V((0,0,1.13+1.11*k/9));b1=p1-V((0,0,1.13+1.11*(k+1)/9))
    pipe(p0,p1,.14,rim,7);pipe(b0,b1,.116,deepred,7);pipe(p0 if k%2 else b0,b1 if k%2 else p1,.082,rim,6)
  f0=V(canopy(t,0));f1=V(canopy(u,0));d=V((0,0,1.18))
  for p,q in [(f0,f1),(f0-d,f1-d),(f0,f1-d),(f0-d,f1)]:pipe(p,q,.099,rim,7)
 finish('西侧 · 弓形网架与阶梯' if west else '东侧 · 露天看台与疏散梯')
for sign in [-1,1]:
 for sd in [-1,1]:
  x=-623+sign*56;y=306+sd*74
  pipe((x,y,0),(x,y,29),.344,zinc,12,.136)
  for j in range(5):
   for k in range(3):deck(x+j-.5*4,y,27.86+k*.77,.87,.39,.64,lampmat)
deck(-562,306,7,1.37,21,9.3,rubber)
deck(-562.81,306,7.34,.35,20.4,8.6,blue)
rows(-623,309,245,229,12,.081)
finish('显示屏、泛光灯塔与场外铺装')
group('31 · 新体育馆 / 主体、游泳馆、平台')
def arena(x,y,w,d,a,h,big):
 def P(u,v,z):return (*coords2(x,y,a,u,v),z)
 span(x,y,a,0,0,0,w*.85,d*.88,6.84,dark)
 for j in range(-14,15):
  for k in [-1,1]:span(x,y,a,j*w*.0288,k*d*.44,0,.32,.77,6.95,pewter)
 for j in [-1,1]:
  for i in range(12):
   lo=(i/12-.5);hi=lo+1/12
   p,q,r,t=P(j*w*.425,lo*d*.95,6.55),P(j*w*.425,hi*d*.95,6.55),P(j*w*.5,hi*d,h),P(j*w*.5,lo*d,h)
   mesh([p,q,r,t],[(0,1,2,3)],chalk if i%3 else zinc)
   pipe(p,t,.159,rubber,7)
   for rib in range(1,15):
    u=rib/15
    v0=V(p).lerp(V(t),u);v1=V(q).lerp(V(r),u)
    pipe(v0,v1,.033,pewter,5)
   for frac in [.008,.992]:pipe(V(p).lerp(V(q),frac),V(t).lerp(V(r),frac),.145,zinc,6)
   for k in range(1,5):pipe(V(p).lerp(V(q),k/5),V(t).lerp(V(r),k/5),.046,stone,5)
  # North and south glazing is set back behind the raking outer frame.
  fx=w*.417
  span(x,y,a,0,j*d*.448,6.23,w*.839,1.553,h-6.25,under)
  for i in range(48):
   u=fx*(2*i/48-1);v=u+2*fx/48
   span(x,y,a,(u+v)*.5,j*d*.466,6.37,v-u,.27,h-7.236,pick([blue,blue,dark,milk]))
   span(x,y,a,u,j*(d*.466+.235),6.38,.097,.33,h-7.207,rubber)
   for k in range(1,7):
    span(x,y,a,(u+v)*.5,j*(d*.466+.178),6.32+(h-7.32)*k/7,v-u,.23,.105,pewter)
   if big:
    for k in range(6):
     start=6.55+(h-7.44)*k/6
     for sg in (-1,1):
      pipe(P(u if sg<0 else v,j*(d*.466+.45),start),P(v if sg<0 else u,j*(d*.466+.45),start+(h-7.44)/6),.031,zinc,5)
  span(x,y,a,0,j*d*.476,h-1.06,w-1.24,d*.061,1.262,stone)
  span(x,y,a,0,j*d*.5,h-.484,w+.176,.573,.785,zinc)
  span(x,y,a,0,j*d*.474,6.01,w*.869,d*.041,.767,zinc)
  for sg in [-1,1]:
   def edge10(t,dv):return P(sg*w*(.425+.075*t),j*d*dv,6.42+(h-6.42)*t)
   mesh([edge10(0,.454),edge10(0,.5),edge10(1,.5),edge10(1,.454)],[(0,1,2,3)],zinc)
   pipe(edge10(0,.5),edge10(1,.5),.453,rim,8)
   span(x,y,a,sg*w*.422,j*d*.462,6.17,.626,2.481,h-6.27,stone)
   if big:
    for t in np.linspace(0,1,10):
     xx=sg*w*(.424+.075*t)
     mesh([P(xx,j*d*.5,6.5+(h-6.5)*t),P(xx,j*d*.454,6.5+(h-6.5)*t),P(sg*w*.416,j*d*.454,6.5+(h-6.5)*t)],[(0,1,2)],zinc)
    pipe(P(sg*w*.415,j*d*.494,6.52),P(sg*w*.496,j*d*.494,h),.71,rim,7)
  if big:
   span(x,y,a,0,j*(d*.466+.422),9.562,w*.827,.625,.496,stone)
   for i in range(19):span(x,y,a,(i-9)*4.18,j*(d*.466+.681),7.079,.156,1.309,2.76,nickel)
 for k in range(12):
  v=d*(k/12-.5);u=v+d/12;mid=(v+u)/2
  for i in range(14):
   xx=w*(i/14-.5);yy=xx+w/14
   z=h+3.4*cos(xx/w*pi);q=h+3.4*cos(yy/w*pi)
   mesh([P(xx,v,h),P(yy,v,h),P(yy,mid,q),P(xx,mid,z),P(xx,u,h),P(yy,u,h)],[(0,1,2,3),(3,2,5,4)],rim if i%4 else zinc)
   pipe(P(xx,mid,z),P(yy,mid,q),.15,rim,8)
 if big:
  # The stair is on the east end of the front terrace. Preserve the open
  # shaded area underneath the long gallery, rather than burying it in steps.
  deck(-397,375.68,3.477,80.67,9.61,.384,stone)
  for i in range(11):
   u=-435.2+7.64*i
   deck(u,373.16,.137,.68,.76,3.361,stone)
   deck(u,373.16,3.169,1.21,1.36,.308,con)
  flight(-371.33,358.52,0,25.74,24,.537)
  for side in (-1,1):
   # Vertical circulation faces to the west, clear of the east name wall.
   for j in range(24):
    span(x,y,a,-(w*.43+j*.52),side*21,.02,.54,11.84,5.8-j*.228,con)
arena(-397,436,96,124.7,0,29,True)
arena(-491.5,469.4,42,69.8,.352,21,False)
finish('体育馆 · 折板、斜幕墙、疏散楼梯')
group('32 · 室外球场')
def play(x,y,w,d,tennis):
 deck(x,y,.12,w,d,.17,court if tennis else red)
 deck(x,y,.29,w-3,d-4,.012,green if tennis else court)
 for i in [-1,1]:
  deck(x+i*(w*.5-1.45),y,.31,.092,d-4,.024,stripe)
  deck(x,y+i*(d*.5-2),.31,w-2.91,.093,.024,stripe)
  if not tennis:
   pipe((x,y+i*(d*.5-1.3),.3),(x,y+i*(d*.5-1.3),3.8),.068,net)
   deck(x,y+i*(d*.5-1.45),3,1.75,.135,1.12,rim)
   deck(x,y+i*(d*.5-5),.31,4.86,5.95,.017,red)
 deck(x,y,.31,w-2.91,.11,.014,stripe)
 if tennis:deck(x,y,.32,w-1,.048,.93,net)
for i in range(8):play(-781+16.93*i,605,16.42,33,True)
for row in range(3):
 for i in range(8):play(-763+18.56*i+row*4,561-32*row,17.5,31.3,False)
for y in (441,578,625):
 for i in range(9):lamp(-779+i*18.5,y,0,12.8)
finish('篮球、排球与网球区')
