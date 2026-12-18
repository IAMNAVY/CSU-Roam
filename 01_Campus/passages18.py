# Continuous public walk surfaces are recorded while building the same geometry.
# They use east, north, height in metres and do not replace street contacts.
def access18():
 import os
 nonlocal_routes=[]
 sign=mat('门牌 · 靛蓝搪瓷','254661',.36,.22)
 steel=mat('防火门 · 蓝灰喷涂','556775',.36,.26)
 nosing=grain(mat('梯级防滑嵌条','453a34'),8,.001,.24)
 clean=pane('楼梯 · 净白夹胶','e4f3f9',.129,.092)
 stair=tex(mat('米色细骨料水磨石','cfc1a7',.32),'terrazzo_tiles',1.78,.49,.003)
 darkstone=tex(mat('梯侧磨面花岗石','777574'),'granite_tile_03',2.09,.41,.003)
 warm=mat('门厅灯带','fff1cf',.34,0,'fff4e4',3.43)
 trim=mat('深灰磨光踢脚','393a3a',.31)
 brassStrip=mat('防滑槽 · 黄铜','b59766',.29,.66)
 def trace(x0,x1,y0,y1,z):
  nonlocal_routes.append([round(t,4) for t in (min(x0,x1),max(x0,x1),min(y0,y1),max(y0,y1),z)])
 def slab(x0,x1,y0,y1,z,m=stair,th=.23):
  deck((x0+x1)/2,(y0+y1)/2,z-th,x1-x0,y1-y0,th,m)
 def landing(x0,x1,y0,y1,z):
  slab(x0,x1,y0,y1,z)
  for j in range(1,round(x1-x0)):deck(x0+j,(y0+y1)/2,z,.008,y1-y0,.002,expansion)
  for j in range(1,round(y1-y0)):deck((x1+x0)/2,y0+j,z,x1-x0,.008,.002,expansion)
  for y in (y0+.089,y1-.089):deck((x0+x1)/2,y,z,x1-x0,.161,.007,darkstone)
 def steps(x,y0,y1,z0,z1,n,w,inner):
  d=(y1-y0)/n;h=(z1-z0)/n;sg=1 if d>0 else -1
  for j in range(n):
   y=y0+d*(j+.5);z=z0+(j+1)*h
   box(x,y,z-.262,w,abs(d)+.002,.255,stair,.006)
   deck(x,y,z-.022,w,abs(d),.022,stair)
   for side in [-1,1]:
    deck(x+side*(w/2-.091),y,z-.016,.181,abs(d),.019,darkstone)
   deck(x,y-d*.36,z,w-.366,.042,.004,nosing)
   for dv in (-.014,0,.014):deck(x,y-d*.36+dv,z+.004,w-.364,.004,.002,brassStrip)
   # Separate riser, shadow line and the dark stepped wall skirting.
   deck(x,y-d*.494,z-.034,w-.363,.007,.021,darkstone)
   deck(x-inner*(w/2-.011),y,z-.009,.023,abs(d)+.001,.126,trim)
   deck(x-inner*(w/2-.012),y+d*.471,z+.084,.025,.021,h+.035,trim)
   trace(x-w*.5+.13,x+w*.5-.13,y-d*.505,y+d*.505,z)
  a=x+inner*(w*.5-.073);b=x-inner*(w*.5-.073)
  for xx in [a,b]:
   pipe((xx,y0,z0+1.002),(xx,y1,z1+1.002),.035,nickel,10)
   for j in range(5):
    y=y0+j*d*n/4;z=z0+j*h*n/4
    if xx==a:
     tube(xx,y,z-.08,z+1.01,.027,nickel)
     tube(xx,y,z,z+.067,.063,pewter)
    else:
     pipe((xx,y,z+.948),(xx-inner*.143,y,z+.948),.016,nickel,6)
     pipe((xx-inner*.07,y,z+.948),(xx-inner*.086,y,z+.948),.057,nickel,12)
  for j in range(4):
   def pt(i,dz):return (a,y0+i*d*n/4,z0+i*h*n/4+dz)
   mesh([pt(j,.221),pt(j+1,.221),pt(j+1,.907),pt(j,.907)],[(0,1,2,3)],clean)
   pipe(pt(j,.209),pt(j+1,.209),.021,nickel,6)
   for frac in (.075,.925):
    for dz in (.29,.84):
     xx,yy,zz=pt(j+frac,dz)
     pipe((xx-.025,yy,zz),(xx+.025,yy,zz),.03,nickel,8)
  mesh([(x+i*w/2,y,z+k) for y,z in [(y0,z0),(y1,z1)] for i,k in [(-1,-.36),(1,-.36),(1,-.081),(-1,-.081)]],faces6,cream)
 def door(x,y,z,w,openAngle=1.493):
  for sg in (-1,1):
   deck(x+sg*(w/2+.057),y,z,.109,.287,2.748,steel)
   # Each open leaf rests against the jamb, clear of the walking axis.
   a=sg*openAngle
   px=x+sg*w/2;u=-sg*w*.25
   span(px,y,a,u,0,z+.025,w*.5,.071,2.619,steel)
   span(px,y,a,u,.041,z+.273,w*.5-.144,.018,2.186,rubber)
   span(px,y,a,u,.059,z+.296,w*.5-.196,.022,2.136,steel)
   span(px,y,a,1.6*u,.123,z+.977,.18,.064,.043,nickel)
   for ht in [.28,1.36,2.29]:tube(px,y-.057,z+ht,z+ht+.158,.026,nickel)
  deck(x,y,z+2.657,w,.32,.118,steel)
  deck(x,y,z+2.775,w+.226,.24,1.035,chalk)
  deck(x,y,z+.003,w,.286,.014,darkstone)
 def westPortal(c,n,z):
  # Four narrower leaves distinguish the west fire doors from the long glass wall.
  # Two leaves rest in the frame and the others swing into the stair enclosure.
  for sg in (-1,1):
   deck(c+sg*1.98,n,z,.117,.236,2.723,steel)
   deck(c+sg*1.631,n,z+.021,.592,.083,2.598,steel)
   deck(c+sg*1.63,n-.045,z+.134,.514,.024,.232,pewter)
  for pivot,width,angle in [(-.437,.876,-1.52),(1.311,1.231,-1.39)]:
   x=c+pivot
   for off in (-.046,.046):
    span(x,n,angle,width*.5,off,z+.047,width,.038,2.541,steel)
    span(x,n,angle,width*.5,off*1.59,z+.202,width-.087,.014,.186,pewter)
    span(x,n,angle,width*.83,off*2.15,z+.98,.168,.048,.032,nickel)
   for ht in (.24,1.32,2.35):tube(x,n,z+ht,z+ht+.166,.021,nickel)
   span(x,n,angle,.223,.084,z+2.439,.327,.088,.081,nickel)
   pipe((x,n,z+2.618),(*coords2(x,n,angle,.306,.084),z+2.524),.012,nickel,7)
  deck(c,n,z+2.615,4.04,.248,.119,steel)
  deck(c,n,z+2.734,4.13,.251,1.306,chalk)
  deck(c,n,z+.003,3.95,.361,.014,darkstone)
  for u in (-.18,.18):deck(c,n+u,z+.017,3.94,.013,.004,trim)
 def tower(c,front,label,link):
  group('78 · B座 / '+label)
  # Two full flights per storey with a shorter pair below floor 1.
  n=-95.42;start=-98.16;turn=front+2.182
  deck(c,(front+n)/2,22.583,5.96,n-front,3.265 if link else .54,cream)
  for sg in [-1,1]:
   x=c+sg*2.82
   deck(x,(front+n)/2,.06,.25,n-front,22.54,chalk)
   deck(x,front,.04,.37,.39,22.64,veneer)
   for j in range(6):
    z=.18 if not j else 2.416+(j-1)*4.04
    deck(x-sg*.14,(start+n)/2,z,.04,n-start,.132,under)
  # Window at the half landing with operable narrow side lights.
  for i,offset in enumerate([-2.663,-2.033,-.678,.678,2.033,2.663]):
   x=c+offset
   deck(x,front,.08,.073,.175,22.55,frameBlack9)
   for j in range(11):
    z=.21+2.02*j
    if i<5:
     pitch=.63 if i in (0,4) else 1.355
     deck(x+pitch/2,front,z,pitch-.043,.034,2.004,clean)
     deck(x+pitch/2,front,z,pitch,.16,.071,frameBlack9)
     if i in (0,4):
      deck(x+.315,front,z+1.112,.627,.16,.06,frameBlack9)
      deck(x+.315,front+.085,z+1.26,.201,.067,.033,nickel)
  for j in range(6):
   z=[.215,2.416,6.456,10.496,14.536,18.576][j]
   landing(c-2.69,c+2.69,start,n,z)
   if c<50 and j:
    trace(c-2.5,c+2.5,start-.006,n-1.32,z)
    trace(c-2.5,c-.608,n-1.33,n-.25,z)
    trace(c-.308,c+1.172,n-1.33,n-.25,z)
   else:trace(c-2.5,c+2.5,start-.006,n-.25,z)
   if j and c<50:westPortal(c,n,z)
   elif j:door(c,n,z,3.95,1.46 if j%2 else 1.42)
   else:
    for side in (-1,1):deck(c+1.98*side,n-.007,.171,.113,.31,2.039,steel)
   if c<50 and j:
    trace(c-1.235,c-.61,n-.4,n+.53,z)
    trace(c-.305,c+1.164,n-.4,n+.53,z)
   else:trace(c-1.49,c+1.49,n-.32,n+.53,z)
   for sg in [-1,1]:
    deck(c+sg*2.442,n,z,.802,.236,2.335 if not j else 4.034,chalk)
   tube(c+2.459,n-.412,z,z+(2.204 if not j else 4.04),.062,scarlet)
   for k in [.23,1.72]:tube(c+2.46,n-.413,z+k,z+k+.062,.087,rubber)
   deck(c+2.31,n-.17,z+.39,.372,.099,.196,way)
   # Inside and outside floor plates face opposite ways.
   deck(c-2.394,n-.146,z+1.53,.446,.049,.42,sign)
   text3(str(j)+'F' if j else 'G',c-2.394,n-.185,z+1.74,.267,rim)
   deck(c+2.226,n-.149,z+.49,.37,.047,.147,way)
   for dx in (-.09,.09):deck(c+2.226+dx,n-.176,z+.541,.082,.007,.027,rim)
   deck(c+2.223,n-.173,z+.608,.019,.021,1.19,pewter)
   for side in (-1,1):
    deck(c+2.684*side,(start+n)/2,z,.031,n-start,.137,trim)
   deck(c-2.394,n+.143,z+1.69,.52,.05,.34,sign)
   text3(str(j)+'F' if j else 'G',c-2.388,n+.188,z+1.854,.223,rim,pi)
   if j==5:continue
   zn=2.416+4.04*j
   zm=(z+zn)*.5
   landing(c-2.69,c+2.69,front,turn,zm)
   trace(c-2.494,c+2.494,front+.291,turn+.006,zm)
   guard((c-2.56,front+.191),(c+2.56,front+.191),zm)
   # The street-to-first-floor pair has only about half the regular rise.
   # Its shorter run leaves space at the exit instead of stretching the treads.
   foot=start if j else turn+2.18
   if not j:
    landing(c-2.69,c+2.69,foot,start,z)
    trace(c-2.49,c+2.49,foot-.004,start+.008,z)
    # Upper landing extends only over the ascending half, keeping head clearance.
    slab(c-2.69,c-.052,foot,start,zn)
    trace(c-2.49,c-.18,foot-.004,start+.008,zn)
    guard((c-.067,foot),(c-.067,start),zn)
   steps(c+1.334,foot,turn,z,zm,12 if j else 7,2.565,-1)
   steps(c-1.334,turn,foot,zm,zn,12 if j else 7,2.565,1)
   for side in (-1,1):
    deck(c+side*2.68,(turn+front)/2,zm,.038,turn-front,.137,trim)
   # Returned handrail around the well, with radiused corners.
   path([(c+.125,turn+.069,zm+1.002),(c+.119,turn-.046,zm+1.002),
         (c+.075,turn-.112,zm+1.002),(c,turn-.132,zm+1.002),
         (c-.075,turn-.112,zm+1.002),(c-.119,turn-.046,zm+1.002),
         (c-.125,turn+.069,zm+1.002)],.035,nickel)
   deck(c,front+1.07,zm+3.72,1.453,.219,.071,cold)
   bounceB('楼梯间 · 窗口漫射',c,front+1.31,zm+3.48,485,3.55,1.89,'edf4ff')
   bounceB('楼梯间 · 梯段漫射',c,(turn+start)/2,zm+2.96,181,2.74,1.92,'fff6ec')
   if j>0:
    deck(c,n-1.29,z+3.68,1.508,.233,.079,warm)
    bounceB('平台漫射',c,n-1.29,z+3.44,342,2.73,1.82,'fff2d9')
  # Continuous north lobby at all five levels. Door sills sit clear of the returns.
  left,right=(25.13,37.94) if c<50 else (89.9,99.26) if c<110 else (122.74,133.1) if link else (206.9,216.87)
  for j in range(5):
   z=2.416+j*4.04
   landing(left,right,n,-92.06,z)
   trace(left-.68,right+.68,-95.21,-92.29,z)
   for x in [left+.59,right-.59]:
    deck(x,-92.22,z,.391,.335,4.04,veneer)
   deck((left+right)/2,-93.76,z+3.56,1.21,.26,.084,cold)
   deck(left+.031 if c<110 else right-.031,-93.72,z+.012,.112,3.17,.019,granite)
   if link:
    x=92.33 if c<110 else 129.67
    slab(x-.975,x+.975,-106.86 if j==1 else -107.82,n,z,terra)
    if j==1:
     # Three shallow steps down to the existing bridge.
     for k in range(3):
      zz=6.043+(k+1)*.413/3
      deck(x,-107.658+.32*k,zz-.294,1.94,.322,.296,granite)
      trace(x-.79,x+.79,-107.818+k*.32,-107.49+k*.32,zz)
     trace(x-.79,x+.79,-106.87,n+.572,z)
    else:guard((x-.96,-107.77),(x+.96,-107.77),z)
    if c<110:slab(90,91.36,-104.28,n,z)
    else:slab(130.64,133,-104.28,n,z)
    guard((x+(-.93 if c<110 else .93),-104.21),(x+(-.93 if c<110 else .93),n),z)
   elif c<50:
    guard((left,-95.3),(left,-92.34),z)
    guard((left,-95.35),(c-2.97,-95.35),z)
   else:
    guard((right,-95.3),(right,-92.34),z)
    guard((c+3.02,-95.35),(right,-95.35),z)
  slab(left,right,n,-92.06,22.64,stone)
  # Ground floor exit, aligned paving and drainage.
  slab(left,right,n,-92.06,.215,granite,.129)
  if c<50:
   slab(left,c-2.96,-108.06,n,.215,granite,.129)
   for k in range(18):deck(28.49,-107.98+k*.704,.215,6.61,.014,.006,expansion)
   for k in range(8):deck(25.46+k*.803,-101.72,.215,.014,12.53,.005,expansion)
   for y in (-105.34,-99.58):deck(left+.23,y,.176,.445,.46,3.646,veneer)
   deck(28.49,-101.95,3.733,6.71,13.37,.31,cream)
   for y in [-105,-102,-99]:deck(28.49,y,3.678,.238,.866,.06,cold)
   for sg in (-1,1):
    deck(28.49+sg*1.56,-107.26,.18,.137,.223,2.83,steel)
    deck(28.49+sg*1.44,-106.64,.225,.086,1.242,2.675,steel)
   deck(28.49,-107.26,2.971,3.24,.234,.718,chalk)
   text3('B',28.49,-107.39,3.317,.427,sign)
  elif not link:
   slab(c+2.967,right,-108.06,n,.215,granite,.129)
   for k in range(18):deck(c+4.707,-107.98+k*.704,.215,3.39,.015,.005,expansion)
   for k in range(5):deck(c+3.036+k*.72,-101.71,.215,.014,12.53,.005,expansion)
   for k in range(43):deck(c+3.061+.08*k,-107.14,.221,.044,.185,.014,grate)
   for y in (-105.34,-99.58):
    deck(right-.23,y,.176,.445,.461,3.646,veneer)
   deck(c+4.652,-101.95,3.733,3.461,13.37,.31,cream)
   for y in [-105,-102,-99]:deck(c+4.663,y,3.678,.238,.866,.06,cold)
   for sg in (-1,1):
    deck(c+4.63+sg*1.453,-107.26,.166,.137,.223,2.84,steel)
    deck(c+4.63+sg*1.317,-106.65,.237,.086,1.248,2.618,steel)
   deck(c+4.63,-107.26,2.971,3.1,.234,.718,chalk)
   text3('B',c+4.63,-107.39,3.317,.427,sign)
  finish('B座 · '+label+' · 双跑梯、金属扶手、门厅及通高窗')
 tower(34.8,-104.38,'西端楼梯',False)
 tower(210.1,-104.38,'图书馆侧东端楼梯',False)
 tower(125.7,-107.24,'东连廊楼梯',True)
 tower(96.3,-107.24,'西连廊楼梯',True)
 # The wings share a through route above the high ground entrance.
 # Keep the floor at the wing datum under the central roof, and leave the
 # open space below the first crossing free of a fictitious ground passage.
 group('78B · B座中部横廊')
 for j in range(1,5):
  z=2.416+4.04*j
  landing(99.26,122.74,-95.42,-92.06,z)
  trace(99.15,122.85,-95.17,-92.33,z)
  for side in (-1,1):
   y=-93.74+side*1.612
   deck(111,y,z,23.476,.092,.146,trim)
   for i in range(6):
    x=99.26+(i+.5)*23.48/6
    deck(x,y,z+.128,3.912,.182,.732,chalk)
    deck(x,y,z+.842,3.912,.251,.067,darkstone)
    deck(x,y,z+3.13,3.912,.191,.68,chalk)
    for k in range(3):
     xx=x+(k-1)*1.304
     deck(xx,y,z+.913,1.267,.027,2.214,clean)
     deck(xx-.652,y,z+.892,.066,.136,2.249,frameBlack9)
     deck(xx,y,z+2.549,1.307,.135,.051,frameBlack9)
    deck(x-1.93,y,z,.186,.279,3.798,veneer)
  deck(111,-93.74,z+3.518,23.49,3.33,.115,chalk)
  for i in range(6):
   x=100.98+i*3.998
   tube(x,-93.74,z+3.475,z+3.527,.138,pewter)
   tube(x,-93.74,z+3.468,z+3.478,.118,cold)
   if i%2: bounceB('B座 · 中部横廊',x,-93.74,z+3.343,213,3.94,1.87,'fff4e4')
   deck(x,-93.74,z+.005,.113,1.175,.008,darkstone)
  for x in (99.48,122.52):
   deck(x,-93.74,z+.006,.139,3.17,.005,darkstone)
   deck(x,-93.74,z+3.158,.096,.739,.259,way)
   deck(x,-93.74,z+3.412,.023,.023,.141,nickel)
 finish('B座 · 东西梯厅之间的高层走廊')
 group('79 · B–C / 桥面与圆厅')
 for x in [93.36,128.64]:
  trace(x-1.681,x+1.681,-152.79,-107.78,6.043)
  for sg in [-1,1]:
   for y in [-151.7,-108.05]:
    deck(x+sg*1.783,y,6.034,.067,.054,1.22,nickel)
  for i in range(37):
   deck(x,-151.56+i*1.181,6.044,3.65,.022,.005,expansion)
  for y in [-149.72,-112.33]:
   for k in range(5):deck(x,y+.082*k,6.046,3.65,.036,.007,darkstone)
  for i in range(8):
   y=-149.91+i*5.77
   deck(x,y,9.531,1.23,.166,.042,warm)
   bounceB("钢廊反射光",x,y,9.45,139,3.1,3.56,"f1f7ff")
 # C's curved outer wall wraps the two parallel runs. Landings face south.
 for j in range(5):
  z=1.97+4.04*j;zz=6.01+4.04*j
  landing(103.87,118.13,-156.63,-154.18,z)
  trace(93.04,128.96,-156.46,-154.164,z)
  trace(19.67,103.49,-153.74,-151.36,z)
  trace(118.51,211.37,-153.74,-151.36,z)
  for xx in [93.76,128.24,96.94,125.06,100.44,121.56]:
   trace(xx-.684,xx+.684,-154.76,-152.42,z)
  for x in (94.94,98.67,102.66,119.34,123.33,127.06):
   deck(x,-152.87,z,.79,.79,.104,darkstone)
  for x in (104,118):
   tube(x,-155.93,z,z+4.02,.12,nickel)
  # A guard replaces the missing ascending flight on the top storey.
  if j==4:guard((111.02,-154.17),(113.39,-154.17),z)
  if j<4:
   mid=z+2.02
   landing(108.59,113.41,-150.82,-149.49,mid)
   trace(108.77,113.23,-150.821,-149.67,mid)
   guard((108.77,-149.58),(113.23,-149.58),mid)
   for side in (-1,1):
    guard((111+side*2.32,-149.61),(111+side*2.32,-150.82),mid)
   path([(111.129,-150.84,mid+1.002),(111.121,-150.735,mid+1.002),
         (111,-150.67,mid+1.002),(110.879,-150.735,mid+1.002),
         (110.871,-150.84,mid+1.002)],.035,nickel)
   steps(112.205,-154.18,-150.82,z,mid,12,2.313,-1)
   steps(109.795,-150.82,-154.18,mid,zz,12,2.313,1)
  for xx in [108.49,113.51]:
   deck(xx,-152.43,z,.173,3.49,4.039,chalk)
  deck(111,-155.36,z+3.49,2.47,.261,.118,cold)
  for x in (-1,1):
   deck(111+x*3.39,-156.46,z+.07,.44,.134,2.9,cream)
   deck(111+x*3.39,-156.34,z+1.53,.385,.063,.28,sign)
   text3(str(j+1)+'F',111+x*3.39,-156.289,z+1.671,.174,rim,pi)
  bounceB('C座 · 转角漫射',111,-155.1,z+3.25,217,2,1.38,'fff0d6')
 # The short approach flight is recessed below the middle landing.
 slab(108.66,113.33,-151.065,-148.64,.21,granite,.117)
 trace(108.82,113.18,-151.065,-148.64,.21)
 steps(109.795,-150.82,-154.18,.21,1.97,11,2.313,1)
 for x in [108.54,113.46]:
  deck(x,-149.29,.16,.126,.127,3.11,rubber)
  deck(x,-149.79,.21,.078,1.01,2.76,steel)
  tube(x+(.154 if x<111 else -.154),-149.71,.89,1.86,.034,nickel)
 deck(111,-149.28,3.04,4.974,.193,.288,sign)
 text3('C',111,-149.159,3.171,.225,rim,pi)
 finish('C 座 · 折返楼梯、门扇、平台、玻璃护栏及两座桥落脚')
 group('79a · 图书馆 / 西侧门厅')
 # Recessed lobby. The depth behind the glazed doors is a visual approximation.
 landing(365.93,382.63,-107.71,-89.46,1.61)
 slab(365.93,382.63,-107.71,-89.46,7.43,chalk,.35)
 for y in [-107.66,-89.51]:
  deck(374.34,y,1.19,16.93,.212,6.07,sandstone)
 for x in (364.88,367.11):
  for j in range(-6,7):
   y=-98.65+j*1.436
   if abs(j)<=1:
    if j:deck(x,y+copysign(.705,j),1.62,.145,.116,3.136,anod17)
    deck(x,y,4.176,.059,1.438,.573,clean)
   else:
    deck(x,y,1.61,.057,1.429,3.15,clean)
    deck(x,y+copysign(.696,j),1.61,.155,.078,3.141,anod17)
    deck(x,y,2.73,.102,1.448,.063,pewter)
   deck(x,y,4.136,.164,1.437,.099,nickel)
  for v in [-1,1]:
   y=-98.65+v*2.231
   deck(x+.674,y,1.635,1.34,.065,2.55,clean)
   for z in (1.62,4.09):deck(x+.674,y,z,1.36,.127,.099,anod17)
   tube(x+1.29,y-v*.094,2.37,3.32,.029,nickel)
 for x in (370.65,378.63):
  for y in (-104.54,-92.63):
   box(x,y,1.61,.91,.931,5.56,sandstone,.029)
   deck(x,y,1.61,.987,.988,.201,basalt18)
 for i in range(15):
  x=367.61+i*.997
  deck(x,-98.59,6.976,.19,17.93,.111,anod17)
  if i%3==1:
   for y in [-104.77,-98.61,-92.44]:deck(x,y,6.961,.104,5.43,.031,warm)
 for y in [-103,-94]:
  bounceB('图书馆 · 门厅灯',374.76,y,6.81,1178,9.65,3.44,'ffead5')
 for y in [-102.1,-100.35,-96.95,-95.2]:
  box(373.71,y,1.612,1.72,.27,.956,nickel,.061)
  box(373.71,y,2.567,1.665,.234,.076,rubber,.025)
  deck(373.053,y,2.647,.219,.161,.015,way)
 for y in [-105.95,-91.2]:
  box(379.42,y,1.613,2.12,1.32,.975,anod17,.049)
  box(379.42,y,2.571,2.26,1.42,.097,rim,.032)
  deck(379.61,y,2.68,.106,.669,.472,under)
  deck(379.539,y,2.733,.045,.626,.393,blue)
 deck(382.55,-98.6,1.43,.272,18.02,5.828,sandstone)
 for k in range(52):deck(382.34,-107.23+k*.338,1.82,.143,.083,4.92,anod17)
 deck(382.19,-98.58,3.091,.17,7.82,1.06,basalt18)
 text3('中 南 大 学 图 书 馆',382.025,-98.58,3.626,.518,gold,-pi/2,1)
 trace(357.02,363.42,-110.78,-85.79,1.61)
 trace(363.22,369.14,-100.33,-96.97,1.61)
 trace(369.03,372.48,-103.61,-93.88,1.61)
 trace(372.31,374.97,-100.017,-97.29,1.61)
 trace(374.81,381.97,-103.63,-93.85,1.61)
 finish('图书馆 · 前厅、嵌槽吊顶、门把手与门禁翼机')
 run('entries')
 teaching_entries(trace,landing,slab,steps,clean,sign,warm,trim)
 target=Path(os.getenv('CSU_STAGE',str(home.parent/'docs/scene')))
 target.mkdir(exist_ok=True,parents=True)
 (target/'steps.json').write_text(json.dumps(nonlocal_routes,separators=(',',':')),encoding='utf8')
basalt18=mat('踢脚 · 炭灰花岗石','474646',.41)
access18()
