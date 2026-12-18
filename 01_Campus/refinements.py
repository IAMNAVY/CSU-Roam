trim23=mat('踢脚 · 深灰石材','343532',.38)
grout23=mat('细石板缝','888682',.67)
oak23=grain(mat('柜台 · 橡木','b68656'),6,.001,.39,(6,6,.14))

# Medical building. The north entrance faces the library. Keep the entrance
# square clear and locate the planted beds inside the four wings only.
def medicine23():
 group('66 · 医学生命科学大楼 / 前厅、院廊及内庭')
 angle=math.radians(21.5)
 def P(u,v):return coords2(505,-310,angle,u,v)
 def D(u,v,z,w,d,h,m,a=0):deck(*P(u,v),z,w,d,h,m,angle+a)
 def line(p,q,r=.031,m=nickel):pipe((*P(*p[:2]),p[2]),(*P(*q[:2]),q[2]),r,m,8)
 def poollight(u,v,z,w,d,power):
  bounceB('医学楼 · 反射光',*P(u,v),z,power,w,d,'f6f7fa')
 finishStone=tex(mat('医学楼 · 灰白通长石材','d9d8cf'),'concrete_wall_004',3.76,.27,.0022)
 grout=mat('医学楼 · 刻缝','868782',.72)
 lintel=mat('低光铝型材','26343b',.37,.57)
 glazing=pane('医学楼 · 入口玻璃','e0f3f3',.164,.087)
 window=mat('医学楼 · 深蓝灰窗','29444e',.146,.51)
 soffit=mat('铝板吊顶','e4e4db',.36,.18)
 floor=tex(mat('医学楼 · 灰色水磨石','bdbeb7',.21),'terrazzo_tiles',2.24,.38,.004)
 wood=grain(mat('白蜡木扶手','ae7c4e'),5,.001,.35,(1,1,8))
 led=mat('门厅 · 线灯','fffdfa',.3,0,'fffaf0',4)
 # The south passage remains open beneath a high glazed connecting room.
 for s in [-1,1]:
  D(s*25.83,0,.098,19.98,63.98,22.61,under)
  D(s*25.86,0,22.68,20.27,64.27,.47,stone)
  for k in (-1,1):
   d=s*29.1
   D(d,15.9*k,23.15,8.52,7.89,1.74,finishStone)
   D(d,15.9*k,24.89,8.88,8.16,.131,zinc)
   for j in range(8):D(d,15.9*k+3.97,23.47+j*.155,5.7,.084,.07,lintel)
 for signY in (-1,1):
  v=21.505 if signY>0 else -22.73
  depth=20.88 if signY>0 else 18.61
  D(0,v,22.68,32.21,depth,.476,stone)
  for s in (-1,1):
   D(10.46*s,v,.1,11.08,depth-.5,22.61,under)
  D(0,v,9.19,10.11,depth-.51,13.51,under)
  D(0,v,8.92,10.21,depth-.41,.316,finishStone)
  if signY>0:
   D(0,v,5.52,9.81,depth-.45,.114,floor)
   for j in range(5):
    D(0,12.3+j*4.21,8.812,4.23,.127,.123,led)
    for k in (-1,1):D(k*4.78,12.3+j*4.21,5.54,.312,.49,3.522,soffit)
   D(0,31.87,5.58,9.78,.107,3.34,glazing)
   for j in range(9):D((j-4)*1.204,31.98,5.54,.106,.21,3.412,lintel)
 # Staggered deep stone fins and horizontal recessed shadow slots on the returns.
 for ax in range(4):
  a=ax*pi/2
  spanLength,off=(72,32) if ax%2==0 else (64,36)
  def F(u,v,z,w,d,h,m):
   q,r=coords2(0,0,a,u,v+off)
   D(q,r,z,w,d,h,m,a)
  # Solid corner panels with horizontally aligned joints.
  for s in (-1,1):
   xx=(spanLength/2-2.56)*s
   F(xx,0,.11,5.16,.63,22.93,finishStone)
   for k in range(1,33):
    F(xx,.325,k*.694,5.164,.018,.049 if k%6==0 else .016,lintel if k%6==0 else grout)
  pitch=(spanLength-10.24)/16
  for j in range(16):
   u=(j-7.5)*pitch
   for k in range(5):
    z=.19+4.526*k
    if k==0 and ax in (0,2) and abs(u)<5.66:continue
    if k==1 and ax in (0,2) and abs(u)<5.66:continue
    F(u,.066,z,pitch,.45,.732,finishStone)
    F(u,.153,z+.73,pitch,.182,3.533,window if (j+2*k)%7 else teal)
    F(u,.224,z+4.264,pitch,.341,.264,finishStone)
    F(u,.31,z+3.334,pitch,.135,.095,lintel)
    F(u-pitch*.49,.282,z+.712,.123,.171,3.586,lintel)
    F(u,.287,z+.712,.067,.159,3.549,lintel)
    if k>=2:
     w=pitch*(.57 if ax%2 else .448)
     F(u-pitch*.285,.59,z,w,1.041,4.502,finishStone)
     F(u-pitch*.285,1.116,z+2.26,w,.027,.028,grout)
    elif not j%2:F(u-pitch/2,.42,z,.68,.859,4.505,finishStone)
   F(u,.721,22.63,pitch,1.053,.632,finishStone)
   F(u,.76,23.25,pitch,1.152,.094,zinc)
   F(u,.64,9.123,pitch,1.164,.203,finishStone)
 # Vestibule and full-width high clerestory under the glazed canopy.
 D(0,34.61,4.229,23.65,5.22,.09,soffit)
 for j in range(16):
  D((j-7.5)*1.421,34.61,4.164,.08,5.11,.079,soffit)
  if j%3==1:D((j-7.5)*1.421,34.61,4.146,.047,4.68,.028,led)
 D(0,33.54,.14,20,2.7,1.097,granite)
 for s in (-1,1):
  D(s*6.488,32.973,1.23,4.406,.096,2.971,window)
  for j in range(4):D(s*(4.34+1.444*j),33.04,1.23,.093,.165,3.022,lintel)
  for k in (0,1,2):
   D(s*(1.861+k*1.19),32.1,1.23,.096,.154,3.994,lintel)
   if k<2:D(s*(2.446+1.19*k),32.1,1.23,1.18,.042,2.894,glazing)
  for h in (1.253,2.41,4.04):
   D(s*3.127,32.07,h,2.486,.192,.09,lintel)
  # Clear swing leaves with twin pulls and threshold plates.
  D(s*1.735,31.33,1.25,.045,1.511,2.714,glazing)
  for h in (1.246,3.9):D(s*1.73,31.33,h,.096,1.55,.087,lintel)
  for yy in (30.57,32.06):D(s*1.73,yy,1.234,.096,.076,2.738,lintel)
  line((s*1.602,30.785,2.03),(s*1.602,30.785,3.11))
  for h in (2.09,3.05):line((s*1.602,30.785,h),(s*1.73,30.785,h),.017)
 D(0,32.1,4.01,9.76,.26,.258,lintel)
 D(0,32.1,4.268,9.76,.08,1.257,glazing)
 for j in range(7):D((j-3)*1.61,32.1,4.21,.076,.16,1.333,lintel)
 D(0,21.84,1.028,9.99,20.947,.21,floor)
 D(0,21.84,5.273,9.994,21.19,.297,soffit)
 for s in (-1,1):
  D(s*4.818,21.82,1.21,.186,21.28,4.09,chalk)
  D(s*4.708,21.82,1.233,.04,21.28,.155,trim23)
  D(s*3.491,21.84,1.24,.087,20.9,.006,granite)
  for j in range(4):
   v=13.64+5.131*j
   D(s*3.821,v,1.223,.826,.86,4.106,finishStone)
   D(s*3.821,v,1.237,.856,.89,.209,trim23)
   D(s*4.671,v+2.38,1.24,.061,2.617,3.067,window)
   D(s*4.622,v+2.38,1.24,.075,.086,3.067,nickel)
   D(s*4.617,v+2.38,3.697,.076,2.621,.069,nickel)
 for j in range(17):
  v=11.66+1.24*j
  D(0,v,1.239,9.498,.008,.004,grout)
  for s in (-1,1):
   D(s*2.42,v,5.209,.118,1.21,.072,lintel)
   if j%2==0:D(s*2.42,v,5.194,.047,.903,.021,led)
  if j%4==1:poollight(0,v,5.131,4.3,3.9,407)
 for j in range(7):
  z=1.238-.148*(j+1)
  D(0,11.37-(j+.5)*.412,z-.169,9.679,.416,.169,granite)
  D(0,11.37-(j+.909)*.412,z,9.632,.031,.004,trim23)
 for s in (-1,1):
  line((s*4.17,11.36,2.28),(s*4.17,8.45,1.22),.046)
  for j in range(4):line((s*4.17,11.36-j*.962,1.186-j*.339),(s*4.17,11.36-j*.962,2.28-j*.35),.026)
 # Inner court. Daylight recesses, upper operable bays and an exposed return passage.
 D(0,-1.83,.066,31.91,23.11,.141,pathstone)
 D(0,-22.331,.057,10.29,20.78,.151,granite)
 D(0,-22.43,9.247,10.18,20.64,.282,finishStone)
 for s in (-1,1):
  D(s*4.701,-22.38,.117,.565,20.78,9.14,finishStone)
  for v in (-14,-22,-30):
   D(s*4.387,v,.203,.114,.836,9.193,grout)
   D(s*2.381,v,9.17,.157,3.61,.104,led)
  # Glazed bridge head, flanked by stone jambs.
  for k in (-1,1):
   D(5.601*k,s*10.817-1.17,.209,1.731,.539,8.923,finishStone)
   for j in range(13):
    D(5.601*k,s*10.534-1.17,.25+j*.689,1.736,.022,.014,grout)
  for z in (5.1,8.62):D(0,s*10.78-1.17,z,9.744,1.22,.455,finishStone)
  for z in (6.412,8.03):D(0,s*10.685-1.17,z,9.79,.178,.066,lintel)
  D(0,s*10.77-1.17,5.53,9.62,.12,.151,lintel)
  D(0,s*10.78-1.17,5.456,9.657,.046,3.14,glazing)
  for j in range(9):D((j-4)*1.184,s*10.78-1.17,5.43,.073,.131,3.178,lintel)
  for j in range(4):
   v=-9.61+j*4.84
   D(s*12.31,v,.207,4.21,4.576,.147,soil)
   D(s*10.148,v,.208,.174,4.817,.389,stone)
   D(s*11.86,v+2.329,.21,3.49,.101,.187,con)
   q=obj('院内小乔木',variants[3+(j+(s>0)*2)%6]);q.location=(*P(s*12.57,v),.311);q.scale=(.439,.462,.62);q.rotation_euler.z=j*.73
   for dx,dy in ((-.833,-.722),(.833,-.722),(0,.867)):
    line((s*12.57+dx,v+dy,.334),(s*12.57,v,1.981),.039,wood)
  for k in range(4):
   D(9.024*s,-9.104+k*4.33,.226,1.314,2.64,.203,stone)
   D(9.024*s,-9.104+k*4.33,.426,1.362,2.718,.059,rim)
  for k in range(20):D(7.981*s,-11.485+1.076*k,.205,.207,1.062,.011,lintel)
 for ax in range(4):
  a=ax*pi/2
  width,dist=(31.87,10.78) if ax%2==0 else (21.54,15.792)
  def Q(u,v,z,w,d,h,m):
   xx,yy=coords2(0,-1.167,a,u,dist+v)
   D(xx,yy,z,w,d,h,m,a)
  n=10 if not ax%2 else 7
  pitch=width/n
  for j in range(n):
   u=(j+.5)*pitch-width/2
   for k in range(5):
    if ax%2==0 and k<2 and abs(u)<5.14:continue
    z=.201+k*4.492
    Q(u,0,z,pitch,.339,.858,finishStone)
    Q(u,-.082,z+.855,pitch,.13,3.12,window if (k+j)%4 else teal)
    Q(u,-.181,z+3.218,pitch,.118,.073,lintel)
    Q(u,-.217,z+3.984,pitch,.274,.508,finishStone)
    for f in [-.5,0]:Q(u+pitch*f,-.189,z+.839,.074,.121,3.166,lintel)
    if not k or j%4==1:Q(u-pitch/2,-.173,z,.484,.536,4.492,finishStone)
    Q(u+pitch/4,-.25,z+2.246,pitch/2,.061,.078,pewter)
    Q(u,-.23,z+.851,pitch,.239,.076,zinc)
    for h in (.266,.531):Q(u,-.178,z+h,pitch,.021,.011,grout)
    if k and (j+2*k)%3==0:
     Q(u+pitch*.25,-.317,z+2.232,pitch*.483,.173,.059,zinc)
     for side in (.023,.473):Q(u+pitch*side,-.303,z+.867,.044,.086,1.38,zinc)
 # Exterior paving joints, charcoal coping and the inner channel drain.
 for i in range(25):
  D(0,-11.62+i*.94,.207,17.83,.009,.003,grout)
 for i in range(17):
  D((i-8)*1.071,-1.444,.207,.009,21.119,.003,grout)
 for s in (-1,1):
  D(4.804*s,10.179,.217,.421,2.466,5.074,finishStone)
  D(4.804*s,10.179,.215,.445,2.51,.294,trim23)
  D(7.289*s,-1.06,.209,.151,21.03,.006,lintel)
  for j in range(121):D(7.289*s,-11.46+.173*j,.215,.157,.031,.012,nickel)
  Q(0,0,22.654,width,.464,.598,finishStone)
 finish('医学生命科学大楼 · 可穿行门厅、采光天井和条形窗')


def athletics23():
 group('81 · 体育馆 / 斜挂墙、透光板与东端大阶梯')
 frosted=mat('漫反射白铝板','d7d4c9',.42,.27)
 blueblack=mat('檐下深灰铝型材','323d41',.29,.49)
 strip=mat('乳白灯片','f5f6eb',.31,0,'fff9e5',1.87)
 tinted=pane('体育馆 · 深青窗玻璃','77a4ad',.274,.073)
 # Raking sign wall. Two horizontal joints follow the wrapped returns.
 def face(v,z):return (-347.39-.194*z,443+v+.097*z,z)
 def shell(z0,z1,y0,y1,thick,m):
  p=[(x-(.09 if thick>1 else 0),y,t) for z in [z0,z1] for v in (y0,y1) for x,y,t in [face(v,z)]]
  mesh([*p,*[(x-thick,y,z) for x,y,z in p]],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
 shell(.09,20.15,-9.9,34.8,5.91,blueblack)
 for r in range(20):
  for j in range(24):
   y=-9.9+j*1.8625
   z=.142+r*.998
   shell(z,z+(.921 if r in (6,13) else .977),y+.011,y+1.854,.078,frosted)
 for z in (6.99,13.97,20.08):
  a,b=face(-9.9,z),face(34.8,z)
  pipe(a,b,.066,zinc,6)
 for z,txt,size in [(16.67,'中南大学体育馆',2.71),(14.86,'CENTRAL SOUTH UNIVERSITY GYMNASIUM',.707)]:
  x,y,_=face(14.98,z)
  text3(txt,x+.45,y,z,size,tealpanel,pi/2,2 if size>1 else 0)
 for i in range(10):
  y=435.47+i*4.52
  deck(-346.93,y,.131,.306,.46,.23,blueblack)
  deck(-346.98,y,.353,.209,.317,.024,strip)
 # White-tiled pool wall on the smaller angled hall.
 def W(u,v,z,w,d,h,m):span(-491.5,469.4,.352,u,v,z,w,d,h,m)
 W(-20.211,-5.55,.134,5.31,38.21,15.612,fascia9)
 for j in range(20):W(-22.884,-5.55,.23+j*.772,.043,38.23,.023 if j%6 else .094,grout23)
 for j in range(24):W(-22.884,-23.92+1.59*j,.123,.04,.02,15.52,grout23)
 W(-20.25,-5.55,15.738,5.448,38.57,.171,zinc)
 text3('游泳馆 · 羽毛球馆',*coords2(-491.5,469.4,.352,-22.955,-2.71),12.48,1.782,gold,.352-pi/2,2)
 # Swept covered terrace with a concave inner edge between the two halls.
 def arc(t,k):
  a=t*pi/2
  return (-462.2+(22.7+k)*cos(a),413.12+(26.06+k)*sin(a))
 for n in range(32):
  a,b=n/32,(n+1)/32
  pts=[arc(a,-3.36),arc(b,-3.36),arc(b,3.36),arc(a,3.36)]
  mesh([(*p,z) for z in (5.661,6.36) for p in pts],faces6,stone)
  for k in (-3.277,3.277):
   p,q=arc(a,k),arc(b,k)
   for z in (6.52,6.968,7.44):pipe((*p,z),(*q,z),.037,nickel,7)
   tube(*p,6.36,7.47,.043,pewter)
   wall(p,q,5.51,.17,.322,fascia9)
  if n%6==2:tube(*arc(a,0),.167,5.678,.387,stone)
 for j in range(11):W(-17.2+j*3.44,-34.77,6.91,.54,.727,9.64,fascia9)
 W(0,-34.89,16.317,38.86,.984,.95,fascia9)
 W(0,-34.66,6.337,38.57,5.043,.573,fascia9)
 # Each LED is a flush diamond in the recessed screen. Keep the unlit panels
 # visible in daytime instead of making the entire facade luminous.
 glyphs=[['1111','1000','1000','1000','1000','1000','1111'],['1111','1000','1000','1111','0001','0001','1111'],['1001','1001','1001','1001','1001','1001','1111']]
 for side in (-1,1):
  def pp(t,y):
   return (-397+side*(40.96+7.21*t),436+y*(.95+.05*t),6.55+22.45*t)
  for j in range(12):
   if side>0 and 6<=j<=9:continue
   y=124.7*((j+.5)/12-.5)
   pipe(pp(.52,y-4.87),pp(.984,y-4.87),.089,strip,6)
   for r in range(14):
    start=(r+.5)/15
    for k in range(8):
     a,b,c=pp(start,y+(k-3.5)*1.242)
     col=j*8+k-(9 if side>0 else 49)
     if side<0:col=27-col
     lit=0<=col<28 and col//2%5<4 and 0<=12-r<7 and glyphs[col//10][12-r][col//2%5]=='1'
     rad=.274 if lit else .111 if r<4 else .066
     if not lit and r>7 and k%2:continue
     pts=[(a+side*(.054+.321*rad*sin(t)),b+rad*cos(t),c+rad*sin(t)) for t in [n*pi/4 for n in range(8)]]
     mesh(pts,[list(range(8))],strip if lit else blueblack)
  for i in range(28):
   y=383.3+3.79*i
   if side>0 and 432<y<479:continue
   x=-397+side*41.084
   deck(x,y,.28,.085,3.72,5.945,tinted)
   for h in (.28,2.5,5.02,6.23):deck(x+side*.07,y,h,.171,3.75,.073,blueblack)
   for k in (-1,0,1):deck(x+side*.063,y+k*1.877,.27,.128,.082,6.07,blueblack)
 # Front terrace is separate from the east side wall and the curtain behind it.
 for y in (371.12,380.16):
  deck(-397,y,3.375,80.81,.26,.462,fascia9)
 rail((-437.24,371.19),(-384.86,371.19),3.862,1.155,1.4)
 rail((-437.24,371.19),(-437.24,380.28),3.862)
 rail((-356.78,371.19),(-356.78,380.28),3.862)
 for x in (-383.82,-375.52,-367.14,-358.86):
  for h in (.69,1.042):
   pipe((x,358.51,.16+h),(x,370.889,3.839+h),.042,nickel,10)
  for j in range(9):
   y=358.51+1.545*j;z=.121+.46*j
   tube(x,y,z,z+1.091,.036,nickel)
   tube(x,y,z,z+.115,.093,pewter)
 for i in range(24):
  y=358.52+i*.537
  for k in (-1,1):deck(-371.33,y-.211+k*.013,.16*(i+1)+.019,24.204,.016,.006,trim23)
 for j in range(16):
  x=-435.15+j*4.812
  deck(x,375.587,3.851,.019,9.184,.014,trim23)
  deck(x,375.746,3.278,.283,8.92,.203,trim23)
  deck(x+.62,375.77,3.437,.162,1.278,.04,strip)
 for j in range(18):
  x=-435.17+2.88*j
  deck(x,367.096,.159,.074,6.39,.008,stripe)
  for d in (-.79,.79):deck(x+1.439+d,369.88,.162,.487,.171,.138,under)
 # Raked glazed screen, dark fins and a shadow box over the entrance.
 for s in (-1,1):
  def win(u,z):return (-397+u,436+s*(58.91+(z-10.35)*.16),z)
  for j in range(36):
   x=-36.72+2.04*j
   for k in range(4):
    z=10.4+k*3.661
    pts=[win(u,h) for u,h in [(x,z),(x+2.04,z),(x+2.04,z+3.66),(x,z+3.66)]]
    mesh(pts,[(0,1,2,3)],tinted)
    pipe(pts[0],pts[1],.049,blueblack,6)
   for u in (x,x+.68,x+1.36):pipe(win(u,10.37),win(u,25.15),.058,blueblack,6)
  for h in [10.31,25.19]:
   pipe(win(-36.83,h),win(36.83,h),.166,zinc,8)
  for u in (-36.76,36.76):pipe(win(u,10.24),win(u,25.12),.194,blueblack)
 finish('体育馆 · 斜挂墙与退台入口')
 group('82 · 田径场 / 曲面挑棚和环廊下部')
 # Thin radial purlins over the walkway. The eight passage openings remain clear.
 for j in range(72):
  t=tau*j/72;u=t+tau/72
  for d,z in ((6.73,3.107),(3.53,2.907)):
   pipe((*bowl(t,d),z),(*bowl(u,d),z),.071,pewter,7)
  for k in [0,.5]:
   r=t+(u-t)*k
   wall(bowl(r,1.59),bowl(r,6.57),2.966,.134,.229,stone)
   if k==0:
    wall(bowl(r,2.74),bowl(r,4.262),2.883,.151,.082,strip)
  if j%9 in (0,8):continue
  if j%3==1:
   x,y=bowl(t,6.54)
   tube(x,y,.131,3.196,.083,pewter)
   for z in (.327,1.44,2.87):tube(x,y,z,z+.067,.113,blueblack)
  for i in range(4):
   a=t+(u-t)*i/4;b=t+(u-t)*(i+1)/4
   bowlwall(a,b,6.84,3.321,.11,.624,frosted if i%3 else stone)
   bowlwall(a,b,6.88,3.962,.139,.085,zinc)
 for end in (-1,1):
  for sg in (-1,1):
   x,y=-623+sg*2.86,306+end*102.07
   for k in (-1,1):
    deck(x+k*.576,y,.151,.187,1.34,.944,blueblack)
    deck(x+k*.576,y,1.097,.195,1.331,.058,nickel)
    deck(x+k*.576,y+end*.425,1.157,.147,.269,.038,tealpanel)
    deck(x+k*.467,y,.298,.038,.738,.751,tinted)
   for z in (2.884,):deck(x,y-end*.39,z,2.672,.153,.082,pewter)
  for n in range(-3,4):
   deck(-623+1.17*n,306+end*104.491,3.292,.211,.517,.18,blueblack)
   deck(-623+1.17*n,306+end*104.491,3.273,.147,.44,.022,strip)
 finish('鸟巢 · 入口闸机、雨水管和看台下翼缘')


def civic23():
 group('83 · 图书馆 / 前坪、门廊与入馆设备')
 led=mat('嵌入灯槽','ffedcc',.27,0,'fff3df',4.3)
 grille=mat('排水沟盖板','45443f',.38,.57)
 # Slab joints, two side handrails and drain slots along the actual landing.
 for n in range(10):
  x=351.73+n*.548
  for k in range(31):
   y=-101.66+(k-15)*1.21
   deck(x,y,.16*(n+1)+.003,.535,.012,.008,grout23)
  deck(x-.179,-101.66,.16*(n+1)+.005,.027,37.16,.009,trim23)
 for side in (-1,1):
  y=-101.66+side*18.596
  for h in (.658,1.058):
   path([(351.17,y,.197+h),(351.72,y,.197+h),(356.84,y,1.619+h),(357.33,y,1.619+h)],.039,nickel)
  for i in [0,2,4,6,8,9]:
   x=351.81+i*.548;z=.16*(i+1)
   tube(x,y,z,z+1.089,.031,nickel)
   tube(x,y,z,z+.067,.083,pewter)
 for j in range(48):
  y=-121.44+.83*j
  deck(351.11,y,.143,.268,.816,.018,grille)
  for k in range(7):deck(351.11,y+(k-3)*.114,.162,.263,.037,.012,zinc)
 for k in range(4):
  y=-85.07-9.09*k
  for z in (1.661,1.886,4.655):deck(364.29,y,z,.89,.866,.086,stone)
  for j in range(1,5):deck(364.29,y,1.646+j*.656,.876,.84,.021,enamel)
 for j in range(22):
  y=-84.93-1.30*j
  if j%2==0:
   tube(363.097,y,4.854,4.912,.109,led)
  if 7<=j<=13:continue
  for k in range(7):
   half=sqrt(.55**2-((k-3)*.154)**2)
   deck(363.645,y,4.012+(k-3)*.154,.083,2*half,.039,pewter)
 # Entry mat, return slots, stanchions and two light banks above the gates.
 deck(367.92,-98.64,1.618,1.48,3.66,.017,trim23)
 for j in range(18):deck(367.25+j*.079,-98.64,1.636,.011,3.65,.006,grille)
 for j in (-1,1):
  y=-98.64+j*5.89
  box(369.33,y,1.61,1.18,2.51,1.303,pewter,.036)
  deck(368.729,y,2.416,.055,1.594,.205,grille)
  deck(368.69,y,2.412,.151,1.619,.045,nickel)
  deck(369.33,y,2.902,1.217,2.537,.076,rim)
  for k in range(3):
   x=371.36+k*1.59
   tube(x,-98.64+j*3.072,1.61,2.523,.032,nickel)
   tube(x,-98.64+j*3.072,1.61,1.675,.186,pewter)
   if k<2:deck(x+.795,-98.64+j*3.072,2.373,1.59,.03,.081,trim23)
  for i in range(8):
   yy=-98.64+j*(3.39+i*.67)
   deck(377.66,yy,6.849,6.561,.066,.06,led if i%3==1 else pewter)
 for y in (-101.62,-99.34,-97.97,-95.67):
  box(372.939,y,2.578,.339,.206,.117,trim23,.021)
  deck(372.94,y,2.699,.209,.135,.014,tealpanel)
  deck(372.795,y,2.661,.034,.107,.041,way)
 # Eight boxed lights, drainage and soffit beams over the through lane.
 for j in range(9):
  x=372.4+j*6.58
  deck(x,-128.12,7.239,.354,22.1,.658,stone)
  for y in (-133.5,-122.94):
   deck(x+.641,y,7.713,1.47,.281,.162,nickel)
   deck(x+.641,y,7.69,1.35,.211,.031,led)
   if j%2:bounceB('馆下 · 筒灯',x,y,7.38,437,5.98,4.453,'f5f8fe')
 finish('图书馆 · 门前排水、入馆等候与架空层')
 group('84 · 讲堂 / 后门外摆、湖边铺面与雨棚')
 # Rear lane and terrace in the supplied rainy walk. The space between the
 # table row and storefronts is clear, all the way to the drive under the library.
 deck(430.29,-174.83,.21,3.779,39.72,.021,asphalt)
 deck(428.61,-174.83,.233,.106,39.71,.009,stripe)
 deck(428.311,-174.83,.218,.267,39.71,.021,grille)
 for j in range(192):deck(428.314,-194.609+j*.207,.242,.257,.051,.007,pewter)
 rail((436.45,-194.84),(436.45,-156.92),.21,1.114,1.45)
 for j in range(145):deck(436.46,-194.82+j*.262,.27,.054,.041,.97,rim)
 for y in (-187.03,-159.68):
  deck(427.26,y,.25,1.582,8.63,1.935,trim23)
  for j in range(14):
   deck(428.13,y,.29+.134*j,.179,8.664,.065,rim)
   for side in (-1,1):deck(427.234,y+side*4.362,.29+.134*j,1.839,.076,.065,rim)
  for j in range(5):deck(428.17,y+(j-2)*2.147,.244,.137,.083,1.97,rim)
 for y in (-179.7,-166.11):
  deck(427.29,y,.247,1.282,.644,3.829,sandstone)
  for j in range(5):deck(427.29,y,.58+j*.677,1.296,.655,.024,enamel)
 for j in range(14):
  y=-180.61+j*1.151
  deck(427.65,y,3.562,2.623,.067,.052,nickel)
  if j%2:tube(427.97,y,3.502,3.571,.119,led)
 # The counter and lit shelves are recessed behind transparent storefronts.
 for row in range(2):
  for i in range(7):
   y=-178.63+1.821*i
   deck(423.21+1.674*row,y,.319,.632,1.757,.93,oak23)
   deck(423.21+1.674*row,y,1.235,.716,1.791,.071,rim)
   deck(424.77,y,3.84,2.936,.12,.142,led if row else stone)
  x=425.19
  for i in range(4):deck(x,-173.11,1.58+i*.42,.69,6.098,.046,rim)
 deck(426.969,-177.92,.331,.115,3.412,2.872,ochre)
 deck(427.159,-169.46,3.992,.17,6.58,.868,trim23)
 text3('SUBWAY',427.28,-169.46,4.426,.68,way,pi/2)
 deck(427.54,-173.44,.242,1.288,2.589,.021,trim23)
 for k in range(5):
  x=401+(k-2)*8.75
  for j in range(2):
   xx=x+(j-.5)*3.356
   deck(xx,-192.89,.31,2.76,.68,1.032,oak23)
   deck(xx,-192.89,1.317,2.849,.783,.071,rim)
   deck(xx,-192.89,3.798,2.83,.141,.187,led)
   for h in (1.77,2.19,2.61):deck(xx,-191.747,h,2.744,.6,.082,stone)
   for i in range(8):
    u=xx+(i-3.5)*.283
    deck(u,-191.84,1.856,.192,.24,.273,(ochre,cream,tealpanel)[(i+k)%3])
  for sg in (-1,1):
   deck(x+sg*1.445,-195.284,.33,.087,.124,3.253,nickel)
   tube(x+sg*.153,-195.509,1.134,2.269,.033,nickel)
   for z in (1.23,2.158):pipe((x+sg*.153,-195.509,z),(x+sg*.153,-195.181,z),.021,nickel,8)
  bounceB('湖畔橱窗',x,-193.517,3.517,266,4.193,2.144,'ffdfb5')
 finish('中南讲堂 · 湖侧店窗、东侧后门与非机动车通道')


def housing23():
 group('84 · 西区宿舍 / 原型间及入口')
 pine=grain(mat('宿舍 · 白橡木','d2b48a'),5,.001,.43,(6,1,.18))
 fabric=grain(mat('床品 · 雾蓝','718c9c'),7,.001,.81)
 warm=mat('台灯 · 扩散板','fff8dc',.35,0,'ffefd7',3.2)
 linen=mat('灰白床品','dedaca',.84)
 for n,x,y,w,h in dorm9:
  if n in (7,9,12):continue
  for k in range(3):
   deck(x,y-9.548-k*.451,.461-.093*k,10.329,.039,.008,trim23)
  for j in range(12):
   deck(x+(j-5.5)*.802,y-8.94,3.516,.739,3.796,.054,pine if j%3 else con)
  for s in (-1,1):
   deck(x+s*4.36,y-10.37,.192,.439,.47,.48,trim23)
   deck(x+s*4.36,y-10.61,2.312,.171,.069,.706,warm)
   deck(x+s*1.897,y-9.07,3.489,2.86,.131,.045,warm)
   for u in (-1,1):
    xx=x+s*1.897+u*.138
    tube(xx,y-7.21,1.187,2.21,.026,nickel)
    for z in (1.231,2.161):pipe((xx,y-7.21,z),(xx,y-7.049,z),.023,nickel,6)
   deck(x+s*1.897,y-7.081,2.876,3.535,.074,.095,nickel)
   deck(x+s*1.897,y-7.083,.448,3.535,.086,.178,zinc)
  finish('西区 · 宿舍入口 '+str(n))
 # Four berths in an illustrative room. This bay is for viewing only.
 x=sample23
 def D(dx,y,z,w,d,h,m):deck(x+dx,y,4.063+z,w,d,h,m)
 def R(u,y,z,w,d,h,m):box(x+u,y,4.063+z,w,d,h,m,.027)
 D(0,28.73,.002,3.739,5.861,.023,plaza)
 D(0,30.991,.023,3.79,.126,3.42,chalk)
 D(0,30.899,.026,.989,.073,2.27,pine)
 D(.37,30.841,.981,.168,.081,.04,nickel)
 D(0,25.41,.02,3.763,.123,3.33,pane('宿舍 · 阳台门','e4f3ff',.139,.088))
 for u in (-1.79,-.703,.364,1.79):D(u,25.39,0,.084,.188,3.43,rubber)
 for z in (.035,2.447,3.25):D(0,25.37,z,3.729,.168,.093,rubber)
 for s in (-1,1):
  D(s*1.875,28.189,.02,.1,5.731,3.391,chalk)
  D(s*1.811,28.189,.022,.047,5.711,.144,trim23)
  for j in range(2):
   v=26.669+2.204*j
   u=1.312*s
   D(u,v,1.769,1.013,2.136,.113,rim)
   R(u,v,1.883,.961,2.069,.103,linen)
   R(u,v+.381,1.985,.934,1.231,.084,fabric if s<0 else cream)
   R(u,v-.737,1.988,.551,.331,.102,linen)
   for sign in (-1,1):
    D(.854*s,v+sign*1.044,.026,.067,.063,2.28,rim)
    D(.854*s,v+.461+sign*.495,1.878,.048,.042,.373,rim)
   for z in (2.076,2.244):D(.854*s,v+.461,z,.046,1.03,.046,rim)
   for k in range(5):D(.854*s,v-.352,.294+k*.312,.099,.493,.062,pine)
   for y in (-.118,-.588):D(.854*s,v+y,.026,.047,.042,1.788,rim)
   D(s*1.459,v-.709,.09,.671,.602,1.677,pine)
   for off in (-.152,.152):
    D(s*1.104,v-.709+off,.115,.05,.293,1.636,rim)
    D(s*1.06,v-.709+off*.29,.812,.046,.032,.173,nickel)
   D(s*1.454,v+.333,.799,.709,1.384,.068,pine)
   D(s*1.476,v+.857,.027,.622,.337,.772,pine)
   for z in (.069,.31,.551):D(s*1.147,v+.857,z,.046,.327,.221,rim)
   for z in (1.339,1.72):D(s*1.663,v+.331,z,.319,1.381,.043,pine)
   for k in range(7):
    D(s*1.646,v+.51+.063*k,1.383,.18,.056,.223+.027*(k%3),(fabric,linen,ochre,stone)[(j+k)%4])
   D(s*1.501,v+.31,1.308,.063,.783,.031,warm)
   R(.846*s,v+.347,.452,.411,.423,.065,pine)
   R(.656*s,v+.347,.551,.063,.411,.344,tealpanel)
   for du in (-.168,.168):
    for dv in (-.174,.174):D(.846*s+du,v+.347+dv,.027,.034,.034,.438,nickel)
 for y in (26.638,29.148):
  D(0,y,3.214,.391,1.189,.113,zinc)
  D(0,y,3.192,.354,1.165,.028,warm)
  bounceB('宿舍 · 顶灯',x,y,3.16,256,1.23,1.24,'fff5df')
 finish('宿舍 · 四人样板间示意')


medicine23()
athletics23()
civic23()
housing23()
