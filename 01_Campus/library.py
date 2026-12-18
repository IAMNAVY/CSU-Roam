group('20a · 图书馆 / 挑空主馆与非对称屏风')
sandstone=tex(mat('米色石材干挂','c8bbae'),'concrete_wall_004',4.29,.18,.002)
enamel=mat('干挂缝','897d73',.67)
azure=mat('天光 · 幕墙','24516a',.097,.53)
def cladding(x,y,z,w,d,h):
 deck(x,y,z,w,d,h,sandstone)
 for j in range(1,round(h/.77)):
  deck(x,y,z+j*h/round(h/.77),w+.02,d+.02,.031,enamel)
 for j in [-1,1]:
  for k in range(1,round(d/1.34)):deck(x+j*w*.5,y+d*(k/round(d/1.34)-.5),z,.02,.029,h,enamel)
  for k in range(1,round(w/1.34)):deck(x+w*(k/round(w/1.34)-.5),y+j*d*.5,z,.026,.02,h,enamel)
def lf(x,y,z,w,h,sg=-1,step=1.41):
 # Glazing behind bronze frames. Each bay has individual shadow boxes.
 n=max(1,round(w/step));d=w/n
 for i in range(n):
  yy=y-w*.5+(i+.5)*d
  color=pick([blue,azure,teal,dark,azure,azure])
  if (x==364.88 or x==367.1) and -107.88<yy<-89.34:
   if x==367.1:
    deck(x,yy,4.747,.132,d,z+h-4.747,color)
    deck(x+.134*sg,yy-d*.5,4.747,.136,.068,z+h-4.747,silver)
   continue
  deck(x,yy,z,.132,d,h,color)
  deck(x+.134*sg,yy-d*.5,z,.136,.068,h,silver)
 for i in range(1,round(h/2)+1):
  if x in (364.88,367.1) and z+i*h/round(h/2)<4.7:continue
  deck(x+.116*sg,y,z+i*h/round(h/2)-.08,.193,w,.066,pewter)
def fins(x,y,z,n,pitch,h,sg,levels):
 # Vertical sandstone blades, spandrels, inner aluminum lattices and narrow transoms.
 w=n*pitch
 deck(x-.97*sg,y,z+.8,1.26,w+.29,h-.8,sandstone)
 deck(x-.45*sg,y,z+.48,1.01,w+.46,.61,stone)
 for i in range(n+1):
  yy=y+(i-n/2)*pitch
  depth=.85 if i in [0,n] else .55
  deck(x+sg*.41,yy,z,1.21,depth,h+.07,sandstone)
  for k in range(1,round(h/.82)):deck(x+sg*1.02,yy,z+k*.82,.026,depth,.032,enamel)
  if i==n:break
  yy+=pitch*.5
  for k in range(levels):
   dz=(h-.91)/levels;zz=z+.71+k*dz
   deck(x+.1*sg,yy,zz,.2,pitch-.36,dz*.74,pick([dglass,azure,teal,teal]))
   deck(x+.253*sg,yy,zz+dz*.742,.58,pitch-.39,dz*.266,sandstone)
   deck(x+sg*.36,yy,zz+dz*.53,.18,pitch-.29,.094,rubber)
   deck(x+sg*.32,yy,zz,.22,.086,dz*.74,pewter)
   if k<levels-1:
    for l in range(7):
     yi=yy+(l-3)*(pitch-.71)/6
     deck(x+.66*sg,yi,zz-.24,.182,.076,dz-.14,zinc)
     if l%2:deck(x+.78*sg,yi,zz+dz*.26,.094,.11,dz*.49,pewter)
    for f in (.145,.585,.797):deck(x+.66*sg,yy,zz+dz*f,.153,pitch-.21,.077,zinc)
 for j in range(n//3+1):deck(x-.7*sg,y+(j*3-n/2)*pitch,.14,.79,.75,z+.45,stone)
# Main reading rooms. The through lane towards the lake is left entirely free below the atrium.
deck(399,-95,7.36,55.5,43,26.2,stone)
deck(404.625,-95,.11,44.25,43,7.25,stone)
for a18,b18 in [(-116.5,-107.7),(-89.49,-73.5)]:deck(376.875,(a18+b18)*.5,.11,11.25,b18-a18,7.25,stone)
deck(399,-128,7.87,55.5,24,25.71,under)
deck(399,-143.68,.11,55.5,7.68,33.6,stone)
for side,x in [(-1,370.8),(1,427.19)]:
 lf(x,-109.62,30.8,71,3.72,side,1.53)
 for j in range(17):
  yy=-143.5+4.29*j
  for dd in (-.44,.44):deck(x+side*.43,yy+dd,30.71,.47,.185,3.92,rim)
 deck(x+side*.4,-109.62,30,3.06,73.02,.98,sandstone)
 deck(x+side*.62,-109.62,34.5,4.28,74.2,2.46,sandstone)
 for h in [34.71,35.24,35.79,36.43,36.92]:
  deck(x+side*2.77,-109.62,h,.05,74.21,.052,enamel)
 for j in range(55):deck(x+side*2.77,-146+j*1.345,34.45,.035,.027,2.51,enamel)
 for y in [-144.91,-74.98]:cladding(x+side*.6,y,.12,6.15,5.54,36.9)
 yy=-128.43 if side<0 else -131.44
 lf(x,yy,7.71,22.26,22.32,side)
 for j in range(6):deck(x+side*.44,-139.34+j*4.41,7.69,.63,.27,22.34,pewter)
 for j in range(6):deck(x+.32*side,yy,7.68+j*4.43,.54,22.12,.246,pewter)
 for y in [-116.52,-139.7]:
  deck(x,y,.09,3.55,.79,29.95,sandstone)
# Raised upper block on the two narrower faces and the exposed northern loggia
for yy,signY in [(-147.56,-1),(-73.35,1)]:
 curtain(399,yy,30.65,56.7,4.17,0 if signY<0 else pi,azure)
 deck(399,yy,34.53,57.18,1.58,2.46,sandstone)
 deck(399,yy,29.58,56.96,1.77,1.08,sandstone)
 for i in range(13):deck(372.22+i*4.44,yy+.38*signY,30.47,.27,.51,4.19,rim)
 for i in range(15):
  xx=372.84+3.73*i
  deck(xx,yy,.32,.51,1.64,29.33,sandstone)
  if i==14:break
  for j in range(7):
   z=.31+j*4.19
   gridpanes(xx+1.86,yy+.25*signY,z+.73,3.44,2.46,signY)
   deck(xx+1.86,yy+.46*signY,z+3.18,3.72,1.04,1.69,sandstone)
   if j<6:
    for k in range(6):deck(xx+.46+k*.54,yy+1.071*signY,z+.52,.075,.275,3.72,zinc)
deck(399,-110,33.1,58.59,74.8,1.99,cap)
for i in range(19):
 x=372+i*2.94
 deck(x,-110,35.09,.079,71,.034,con)
for x in (379,415):
 for j in range(8):
  y=-82.37-6.63*j
  if abs(y+111)<10:continue
  deck(x,y,35.11,3.37,2.57,1.12,zinc)
  for rj in [-.84,.84]:tube(x+rj,y,36.2,36.34,.73,rubber)
# Shallow skylight over the central stack, running east-west
for i in range(30):
 def archpt(i,x):
  u=i/15-1
  return (x,-111+u*6.46,36.45+1.86*(1-u*u))
 p,q,r1,r2=archpt(i,376),archpt(i+1,376),archpt(i+1,423),archpt(i,423)
 mesh([p,q,r1,r2],[(0,3,2,1)],rim)
 for x in (376,423):
  A,archB=archpt(i,x),archpt(i+1,x)
  mesh([A,archB,(x,archB[1],35.08),(x,A[1],35.08)],[(0,1,2,3)],slate)
  pipe(A,(x,A[1],35.05),.057,pewter,5)
 for j in range(17):pipe(archpt(i,376+j*2.93),archpt(i+1,376+j*2.93),.041,pewter,6)
for y in (-117.46,-104.54):deck(399.5,y,35.06,47.2,.28,1.51,azure)
# West face
lf(367.1,-96.11,1.28,37.83,28.82,-1)
fins(363.92,-97.89,8.72,9,3.14,21.43,-1,4)
fins(365.34,-80.03,8.72,2,3.34,21.43,-1,4)
cladding(366.42,-117.93,.09,7.56,7.44,41.55)
lf(362.49,-115.92,1.47,2.63,39.93)
lf(362.43,-119.47,1.47,4.31,31.83)
for y in [-114.45,-117.28,-121.7]:deck(362.24,y,1.53,.39,.18,31.51 if y<-117 else 40.16,stone)
flight(351.73,-101.66,-pi/2,37.96,10,.548)
deck(361.48,-101.6,.08,9.13,38.16,1.53,pathstone)
lf(364.88,-98.71,1.63,29.41,3.1,-1,1.04)
for j in range(4):
 y=-85.07-9.09*j
 deck(364.29,y,1.58,.86,.82,3.54,sandstone)
deck(364.11,-98.55,4.94,4.16,30.22,.61,stone)
for j in range(22):
 y=-84.93-1.3*j
 if not 7<=j<=13:pipe((363.89,y,4.01),(363.68,y,4.01),.606,zinc,24)
deck(363.55,-98.65,4.59,.41,8.22,.57,under)
text3('中 南 大 学 图 书 馆',363.26,-98.65,4.901,.415,gold,-pi/2,2)
# East back
fins(431.15,-105.11,2.03,9,3.17,28,1,5)
fins(428.12,-83.7,8.18,4,3.09,21.84,1,4)
deck(430,-105.12,.14,3.48,28.7,2.14,sandstone)
lf(427.71,-83.09,.31,12,7.87,1)
for y in [-90.23,-77.54]:deck(429.1,y,.12,5.54,.78,8.33,stone)
deck(429,-83.72,5.63,4.77,13.58,.42,rim)
for j in range(9):
 x=372.4+j*6.58
 for y in [-138.49,-117.95]:deck(x,y,.14,.78,.76,8.1,sandstone)
deck(400,-128.17,.1,73,22,.11,con)
finish('图书馆 · 竖向玻璃、格栅、采光带与架空层')
group('20b · 图书馆 / 北附楼与中南讲堂')
deck(386.34,-49.23,.04,54.54,27.33,20.63,stone)
deck(391,-68.97,.07,29.12,12.65,18.3,stone)
cladding(357.3,-36.28,.06,6.21,4.46,21.29)
lf(358.76,-49.27,.07,24,20.84)
fins(354.12,-51.06,.26,6,3.15,21.12,-1,5)
fins(414,-49.3,.46,7,3.2,19.81,1,5)
cladding(415.5,-35.93,.1,7.43,5.48,21.64)
for i in range(13):
 x=362.7+i*3.75
 deck(x,-35.19,.05,.53,1.91,20.79,sandstone)
 if i==12:break
 for j in range(5):
  z=.11+j*4.09
  gridpanes(x+1.87,-35.36,z+1,3.69,2.51,1)
  for l in range(5):deck(x+.73+.57*l,-34.29,z+.64,.066,.139,3.52,rim)
deck(385.6,-48.6,20.66,61.8,29.22,.43,cap)
roofline(385.6,-48.6,61.8,29.22,21.09,sandstone)
for i in range(10):
 x=362+5.03*i
 deck(x,-41,21.09,1.97,1.5,1.25,zinc)
 for k in range(8):deck(x,-40.22,21.21+.13*k,1.69,.1,.068,pewter)
# Full height loggia with open lower storey
for j in range(6):
 y=-61.5-j*3.23
 cladding(356.48,y,.05,3.61,.84 if j<5 else 2.35,21.34)
 if j<5:
  for k in range(5):deck(355.71,y-.85-k*.37,8.34,.18,.09,10.97,zinc)
  for k in range(9):deck(355.62,y-1.6,8.49+k*1.34,.135,2.61,.057,zinc)
for z in [3.13,19.14]:deck(359.97,-69.31,z,10.77,17.84,1.12 if z<10 else 2.33,stone)
for k in range(7):deck(362.96,-69.65,3.18,1.06,17,.13,pewter)
# Lecture hall mass. South & east door trim is built separately in landmarks.py
# Cut real recesses behind the street glazing and the east door.
deck(400.65,-174.18,3.984,51.69,40.96,10.116,stone)
deck(398.63,-172.26,.11,47.65,37.12,3.875,stone)
deck(400.65,-174.18,.09,51.69,40.96,.213,granite)
deck(402.6,-151.59,.07,32.79,7.61,11.39,stone)
lf(385.97,-151.61,.63,7.6,10.92)
lf(419.14,-151.61,.63,7.6,10.92,1)
for y in [-152.84,-149.61]:
 for j in (385.55,419.6):deck(j,y,.13,.58,.44,11.34,sandstone)
cladding(375.31,-173.21,.12,1.58,39.84,13.82)
for i in range(9):
 y=-154.76-i*4.46
 cladding(373.94,y,.09,2.22,.91,13.44)
 if i<8:
  lf(374.4,y-2.24,8.69,3.63,2.11,-1,1.78)
  if i not in (1,7):lf(374.4,y-2.24,.24,2.68,4.37,-1,1.32)
deck(373.44,-172.59,13.41,2.4,37.77,.38,zinc)
for i,ch in enumerate('中南讲堂'):text3(ch,372.65,-165.88-4.46*i,12.11,1.96,gold,-pi/2,2)
curtain(426.65,-174.03,5.35,36.15,7.48,pi/2,azure,2.26)
for j in range(10):
 y=-156.51-j*3.88
 deck(426.92,y,4.95,1.13,.49,8.42,sandstone)
 for q in [-.67,.67]:deck(427.12,y+q,5.23,.57,.191,7.64,rim)
deck(426.21,-174.07,12.71,3.21,37.42,1.47,stone)
deck(426.25,-174.07,4.84,3.2,37.41,.58,stone)
roofline(400.56,-174.19,51.93,41.05,14.2,sandstone)
for j in range(86):
 x=376.29+.565*j
 deck(x,-174.67,14.25,.558,36.18,.05,zinc if j<38 or j>60 else umber)
 deck(x,-174.67,14.298,.03,36.18,.046,pewter)
deck(343.08,-107,.07,22.63,87.94,.058,plaza)
rows(342,-107,20.1,86.03,3.66,.13)
# Mature tree on a circular raised island to the right of the steps
for i in range(64):
 def tp(j,r):return (339.08+r*cos(tau*j/64),-120.95+r*sin(tau*j/64))
 for rr,zz,m in [(4.71,.13,stone),(4.79,.69,con)]:wall(tp(i,rr),tp(i+1,rr),zz,.31,.56 if zz<.5 else .15,m)
tube(339.08,-120.95,.16,.58,4.56,grass)
for i in range(2):
 ob=obj('图书馆前坪香樟',variants[[3,11,7][i]]);ob.location=339.08+i*.79,-120.95+i*.63,.31;ob.scale=2.13,2.53,1.69+i*.21;ob.rotation_euler.z=i*1.91
for j in range(23):
 for i in (-1,1):
  if i==-1 and j>16:continue
  x=331.7+1.34*j;y=-126.8+i*.76
  if x>352:continue
  deck(x,y,.12,.062,.064,.87,rubber)
  for k in (-1,1):tube(x,y+k*.26,.2,1.09,.044,pewter)
finish('北门廊 / 中南讲堂 / 前坪')
