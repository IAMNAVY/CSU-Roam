group('41 · 道路 / 路缘、雨水篦、标线和井圈')
def manhole(x,y,z,r=.388):
 for dz,d,m in [(0,r+.055,grate),(.011,r,con),(.017,r-.024,grate),(.023,r-.061,rubber)]:
  pipe((x,y,z+dz),(x,y,z+dz+.012),d,m,24)
 for i in range(-4,5):
  t=i*r*.174;L=2*sqrt(max(0,(r*.806)**2-t*t))
  deck(x,y+t,z+.035,L,.016,.007,pewter)
 for sg in (-1,1):deck(x+sg*.59*r,y,z+.036,.066,.036,.009,under)
def inlet(x,y,a,z):
 deck(x,y,z,.82,.398,.016,grate,a)
 for i in range(12):
  xx,yy=coords2(x,y,a,(i-5.5)*.062,0)
  deck(xx,yy,z+.015,.023,.34,.009,pewter,a)
 for k in (-1,1):span(x,y,a,0,k*.183,z+.015,.821,.034,.012,pewter)
def nearCore(x,y):return (10<x<233 and -183<y<-110) or (974<x<1067 and -12<y<54)
for jj,(l,w) in enumerate(plan['lanes']):
 for p,q in zip(l,l[1:]):
  x,y=p;u,v=q;L=hypot(u-x,v-y);a=atan2(v-y,u-x)
  if L<15 or nearCore(.5*(x+u),.5*(y+v)):continue
  for sg in (-1,1):
   for k in range(0,int((L-8)/1.27)):
    U=4.1+(k+.5)*1.27;Xr,Yr=coords2(x,y,a,U,sg*(w/2+.113))
    if nearCore(Xr,Yr):continue
    deck(Xr,Yr,.048,1.253,.214,.159,walkedge,a)
    if k%21==3:inlet(*coords2(x,y,a,U,sg*(w*.5-.316)),a,.143)
   for i in range(round((L-5)/8.0)):
    span(x,y,a,3.72+8*i,sg*(w*.5-.56),.126,7.2,.37,.001,worn)
  for k in range(int((L-4)/52)):manhole(*coords2(x,y,a,25+52*k,w*.24),.129)
  if w>=6.65 and L>55:
   for sg in (-1,1):
    uu=(L*.72 if sg>0 else L*.28)
    xx,yy=coords2(x,y,a,uu,-sg*w*.237)
    deck(xx,yy,.147,3.2,.146,.008,stripe,a)
    for d in [-1,1]:deck(*coords2(xx,yy,a,sg*1.061,d*.237),.147,1.22,.13,.009,stripe,a-sg*d*.413)
finish('市政构件 · 道路边线与排水')
group('42 · 架空步道、树下座椅和种植带')
benchWood=grain(mat('木坐凳 · 油饰','956649'),3.1,.002,.54,(1,21,17))
def seat9(x,y,a,z):
 def sl(u,v,h,w,d,t,m):span(x,y,a,u,v,z+h,w,d,t,m)
 for u in (-.76,.76):
  sl(u,0,0,.11,.54,.074,grate);sl(u,0,.045,.08,.075,.364,grate);sl(u,0,.37,.12,.54,.071,grate)
  pipe((*coords2(x,y,a,u,.2),z+.36),(*coords2(x,y,a,u,.31),z+.932),.036,grate,8)
 for k in range(5):sl(0,-.203+k*.101,.438,2.01,.089,.041,benchWood)
 for k in range(3):sl(0,.215+.022*k,.576+.122*k,2.01,.038,.105,benchWood)
 for u in [-.75,.75]:sl(u,.024,.48,.039,.38,.19,grate)
def litterBin(x,y,a,z):
 for u,m in [(-.246,navy),(.246,leaves[2])]:
  span(x,y,a,u,0,z,.458,.473,.738,pewter)
  span(x,y,a,u,-.245,z+.28,.292,.026,.266,m)
  span(x,y,a,u,0,z+.726,.379,.367,.041,under)
 for u in (-.518,.518):span(x,y,a,u,0,z,.071,.48,1.04,rubber)
 span(x,y,a,0,0,z+1.014,1.184,.62,.094,rubber)
for x in (32,56,78,144,168,192):
 for y,sg in ((-117.43,-1),(-142.79,1)):
  seat9(x,y,pi if sg==1 else 0,.186)
  if x in [56,168]:litterBin(x+1.85,y,0,.186)
for i in range(8):
 x=245.65+i*10.13
 for sg in (-1,1):
  y=-128+sg*10.13
  deck(x,y,.06,8.43,3.18,.261,granite);deck(x,y,.32,8.08,2.91,.063,grass)
  if i%2:seat9(x,y-sg*2.16,pi if sg<0 else 0,.16)
  for j in range(9):
   ob=obj('沿阶密植',variants[(i+j)%9+2]);ob.location=(x-3.22+j*.838,y,.322);ob.scale=(.16,.22,.093);ob.rotation_euler.z=j*1.83
for x in [46,74,149,181,197]:
 for y in (-123,-135.5):
  for j in range(48):
   xx=x+R(-4,4);yy=y+R(-2.02,2.02);a=R(0,tau)
   v=[(*coords2(xx,yy,a,u*.077,h*.041),.2+z) for u,h,z in [(-1,0,.013),(0,-1,.001),(1,0,0),(0,1,.005),(0,0,.019)]]
   mesh(v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pick(leaves[6:10]))
for x,y in [(346,-96),(346,-110),(341,-133),(261,-127),(303,-128),(111,-121.5),(111,-134.7)]:
 manhole(x,y,.184,.322)
finish('街具、树池和铺装细部')

