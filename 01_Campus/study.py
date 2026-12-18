# Plane origin near the centre of B-C. Manual trace in the 1320x743 rotated overhead reference.
# (u,v) maps to campus metres. No photo is mapped onto the geometry.
def plot(u,v):return (111+(406-v)*.316,-(u-221)*.317)
def slabUV(u,v,r,t,h,z,m):
 x,y=plot((u+r)/2,(v+t)/2);deck(x,y,z,abs(v-t)*.316,abs(u-r)*.317,h,m)
brass=mat('氧化铜绿 · 菱纹格栅','668689',.42,.35)
umber=mat('青灰陶板','918782',.67)
cream=tex(mat('外墙面砖 · 细灰','b7adab',.51),'concrete_wall_004',2.34,.39,.002)
teal=mat('楼梯间天光','23394b',.119,.38)
silver=mat('铝型材','b3ada4',.34,.48)
dglass=mat('蓝灰玻璃','284454',.24,.26)
sidewindow=[blue,blue,blue,teal,dark,milk]
def tube(x,y,z,t,r=.26,m=stone):pipe((x,y,z),(x,y,t),r,m,16)
def fillet(x,y,z,w,d,h,m,b=.028):box(x,y,z,w,d,h,m,b)
def grille(x,y,z,w,h):
 # horizontal slats and paired diagonal ornaments
 for j in range(11):deck(x,y,z+(j+.5)*h/11,w,.094,.063,brass)
 for j in [-1,0,1]:
  deck(x+w*.5*j,y,z,.093,.155,h,brass)
 for dx in [-.248,.248]:
  xx=x+w*dx
  deck(xx,y,z,.069,.109,h,brass)
  pts=[(xx,y-.07,z+h*.194),(xx+w*.207,y-.07,z+h*.5),(xx,y-.07,z+h*.806),(xx-w*.207,y-.07,z+h*.5),(xx,y-.07,z+h*.194)]
  path(pts,.082,brass,6)
def gridpanes(x,y,z,w,h,sg,wallmat=cream):
 deck(x,y,z,w,.086,h,pick(sidewindow))
 for k in (-.487,-.245,.245,.487):
  deck(x+k*w,y+sg*.135,z,.124,.278,h,wallmat)
 for hh in [0,.216*h,.79*h,h]:
  deck(x,y+sg*.113,z+hh,w,.268,.098,wallmat)
 deck(x,y+sg*.184,z-.099,w+.09,.452,.127,stone)
def roofline(x,y,w,d,h,mat):
 deck(x,y,h-.23,w,d,.23,cap)
 for sg in (-1,1):
  yy=y+sg*d*.5
  deck(x,yy,h,w,.24,.58,mat);deck(x,yy,h+.576,w+.21,.39,.091,pewter)
  deck(x+sg*w*.5,y,h,.24,d,.65,mat)
  rail((x-w*.5,yy),(x+w*.5,yy),h+.67,.38,4)
 for i in range(int(w/3.85)):deck(x-w*.5+i*3.85,y,h,.035,d,.022,con)
def classroom(x0,x1,y0,y1,n,h,style='solid'):
 # Long classroom faces use deep sill reveals. Front and back are separate from the colonnade.
 x=(x0+x1)*.5;y=.5*(y0+y1);w=x1-x0;d=y1-y0
 st=h/n;cnt=max(1,round((w-.49)/3.67));dx=(w-.49)/cnt
 deck(x,y,.11,w-.42,d-.74,h-.23,under)
 for sign in [-1,1]:
  yy=y+sign*(d/2-.29)
  for j in range(n):
   z=st*j
   deck(x,yy,z,w,.55,st*.23,cream)
   deck(x,yy,z+st*.816,w,.61,st*.184,cream)
   deck(x,yy+sign*.288,z+st*.86,w,.53,.141,stone)
   for col in range(cnt):
    xx=x0+.245+(col+.5)*dx
    gridpanes(xx,yy+sign*.1,z+st*.228,dx,st*.581,sign)
  for j in range(cnt+1):deck(x0+.245+dx*j,yy+sign*.248,0,.435,.538,h+.41,tile)
  deck(x+sign*(w*.5-.1),y,.03,.372,d,h,cream)
 roofline(x,y,w,d,h,cream)
 for j in range(math.floor(w/18)):
  xx=x0+7+17.94*j
  deck(xx,y,h,2.54,1.66,.74,pewter)
  for k in (-.51,.51):tube(xx+k,y,h+.71,h+.81,.43,rubber)
def screen(x0,x1,y,sg):
 # Open gallery below a continuous outward-raking clerestory, repeated relief grilles at third floor.
 w=x1-x0;c=(x0+x1)/2;pitch=w/max(1,round(w/7.12));count=round(w/pitch)
 for j in range(5):
  zz=j*4.04+(2.39 if sg<0 else 1.92)
  deck(c,y-sg*1.79,zz-.33,w,3.58,.346,stone)
  deck(c,y,zz-.41,w,.47,.493,cream)
  rail((x0,y),(x1,y),zz,.985,1.82)
  for l in range(count):
   xx=x0+(l+.5)*pitch
   if j==2:grille(xx,y+.14*sg,zz-.39,pitch-.58,3.45)
   if j==0 and l%2==0:deck(xx,y-2.85*sg,zz+.12,1.8,.32,2.52,blue)
 for i in range(count+1):
  xx=x0+pitch*i
  deck(xx,y,0,.65,.77,18.49,tile)
  deck(xx,y+.44*sg,10,.239,.19,8.7,stone)
 deck(c,y+sg*.33,17.53,w,1.13,.81,cream)
 for j in range(count*3):
  xx=x0+pitch*j/3;L=pitch/3
  p=V((xx,y+sg*.29,18.12));q=V((xx,y+sg*1.83,22.71));du=V((L,0,0))
  mesh([p,p+du,q+du,q],[(0,1,2,3)],blue)
  for dz in [.08,.14,.196,.77,.83]:pipe(p.lerp(q,dz),p.lerp(q,dz)+du,.053,brass,5)
  # slanted masonry jambs
  a=atan2(1.54,4.59)
  pts=[(xx+dx,y+sg*(.29+t*1.54)+k,18.12+t*4.59) for t in (0,1) for dx,k in [(-.26,-.26),(.26,-.26),(.26,.26),(-.26,.26)]]
  mesh(pts,faces6,cream)
 deck(c,y-sg*.74,22.6,w,5.66,.34,stone)
 deck(c,y+sg*1.81,22.65,w,.45,.67,tile)
 rail((x0,y+sg*1.81),(x1,y+sg*1.81),23.35,.48,3.47)
def shaft(x,y,w,d,h,side):
 deck(x,y,0,w,d,h,cream)
 curtain(x,y+side*(d/2+.033),.41,w-.95,h-.83,pi if side>0 else 0,teal,1.1)
 deck(x,y,h,w+.29,d+.32,.18,pewter)
 for j in range(4):
  deck(x,y+side*(d/2+.13),2.08+j*4.04,w-.73,.13,.14,rubber)
skyglass=pane('格架采光玻璃','c2d9df',.19,.26)
def longwalk(x,y0,y1,z,lev=1,w=3.86,cover=1):
 L=y1-y0;c=(y0+y1)*.5
 for i in range(lev):
  Z=z+4.04*i
  deck(x,c,Z-.34,w,L,.37,stone)
  for k in (-1,1):
   xx=x+k*(w/2-.126)
   # Align truss openings with each D side landing, on both faces.
   gaps=[(-251.65,-247.81),(-239.48,-235.74),(-201.67,-197.93)] if y0<-250 else []
   def inOpening(a,b):return any(a<hi and b>lo for lo,hi in gaps)
   for dh in (.12,.48,.81,1.14):
    if gaps:
     for start,end in [(y0,-251.6),(-247.86,-239.48),(-235.74,-201.67),(-197.93,y1)]:
      deck(xx,(start+end)*.5,Z+dh,.055,end-start,.064,rubber)
    else:deck(xx,c,Z+dh,.055,L,.064,rubber)
   for j in range(ceil(L/2.8)):
    yy=y0+L*j/ceil(L/2.8)
    if not inOpening(yy-.1,yy+.1):deck(xx,yy,Z,.13,.15,3.98 if cover or i!=lev-1 else 1.24,rubber)
   n0=max(2,round(L/2.98))
   if z>5 and lev==1:
    for j in range(n0):
     p=V((xx,y0+L*j/n0,Z+.07 if j%2==0 else Z+3.91))
     q=V((xx,y0+L*(j+1)/n0,Z+3.91 if j%2==0 else Z+.07))
     # Keep the door bay of the D cross-bridge clear of diagonal braces.
     if not inOpening(p.y,q.y):
      pipe(p,q,.114,rubber,8)
    deck(xx,c,Z+3.67,.15,L,.31,rubber)
    deck(xx,c,Z-.22,.24,L,.23,rubber)
    deck(x,c,Z+.031,w-.29,L,.012,stone)
    for j in range(ceil(L/2.8)):deck(x,y0+L*j/ceil(L/2.8),Z+3.59,w,.099,.239,rubber)
   for j in range(int(L/12)+1):
    yy=y0+L*j/max(1,int(L/12))
    if -184<yy<-173:yy=-184.52
    if -142<yy<-116:yy=-142.8 if yy<-133 else -116 if yy>-123 else -129.2
    if lev==1:
     if inOpening(yy-.3,yy+.3):continue
     pipe((xx,yy,.04),(xx,yy,Z-.18),.157,rubber,10)
     pipe((xx,yy,.02),(xx,yy,.46),.23,stone,10)
     for side in [-1,1]:
      if y0<yy+3.5*side<y1 and not inOpening(yy-3.5,yy+3.5):pipe((xx,yy,.36),(xx,yy+3.5*side,Z-.34),.107,rubber,8)
    else:deck(xx,yy,.02,.39,.53,Z,stone)
 if cover:
  Z=z+4.04*lev
  deck(x,c,Z-.25,w+.22,L,.15,skyglass if lev==1 else pewter)
  for j in range(ceil(L/1.85)):deck(x,y0+j*1.85+.84,Z-.021,w+.21,.097 if lev==1 else 1.67,.066,rubber if lev==1 else zinc)
finish('场地收口')
run('teaching')
group('A · 北门与两侧阶梯状教学翼')
# North elevation traced from the front-on A entrance photo and overhead.
classroom(47,92,-21,-2,4,18.45)
wing9(135,173,-16,-3,4,18.45,'A')
for j in range(4):
 z=.23+j*4.555
 deck(154,-1.63,z-.25,38.05,2.92,.27,terra9)
 rail((135,-.23),(173,-.23),z)
for j in range(9):deck(135.14+j*4.71,-.264,.073,.429,.563,18.43,tile)
deck(154,-1.68,18.397,38.05,2.88,.328,stone)
# Leave a real lobby and a daylight slot between the classroom wings.
classroom(88,105,-15,-.5,4,18.88)
classroom(117,134,-15,-.5,4,18.88)
deck(111,-7.72,18.67,12.18,14.96,.31,stone)
classroom(117,131,-30.5,-12,4,19.19)
classroom(88,105,-29.8,-12,4,19.19)
classroom(34,49,-45,-13,4,18.5)
shaft(39,-45.51,8.48,6.86,19.55,-1)
classroom(49,56,-48,-35,4,18.48)
classroom(173,192,-40,-12,4,18.53)
classroom(64,87,-28,-22,4,18.46)
classroom(135,151,-43,-22,4,18.34)
classroom(151,181,-42,-28,4,18.34)
classroom(191,207,-41,-19,4,18.51)
for x in (54,182,103,118):longwalk(x,-65,-41 if x in (54,182) else -19,5.98,3,3.6)
for i in range(13):
 x=79.8+5.2*i
 fillet(x,1.3,4.46 if i==6 else .1,.68,3.8,15.05 if i==6 else 19.41,cream)
 deck(x,3.19,9.46,.31,.22,9.17,rim)
 if i<12:
  for z in [4.88,9.27,14.42,18.34]:deck(x+2.6,2.6,z,5.21,1.36,.41,stone)
  if i not in [5,6]:grille(x+2.6,3.19,6,4.82,5.02)
  gridpanes(x+2.6,2.36,15.03,5.1,2.96,1)
  if i in [5,6]:
   for z in (5.06,9.84):gridpanes(x+2.6,1.88,z,5.09,3.32,1)
   deck(x+2.6,2.22,8.36,5.21,1.21,1.13,stone)
  for k in range(4):deck(x+.57+1.28*k,1.22,13.81,.117,3.96,.42,cream)
deck(111,1.25,19.41,63.5,4.84,.61,cream)
deck(111,3.76,4.49,10.74,6.32,.26,milk)
for i in range(9):deck(105.8+i*1.3,3.76,4.37,.103,6.44,.16,silver)

deck(111,2.74,3.56,1.28,.16,.75,teal)
text3('A座',111,2.912,3.96,.46,letter,pi,1)
for i in (-1,1):
 deck(111+i*15.6,4.16,.14,17.91,1.47,.42,stone);deck(111+i*15.6,4.16,.52,17.75,1.32,.62,leaves[4])
finish('A座 · 入口雨棚、框架、花格与连廊')

group('B · 东西两翼、楼梯塔与三开间主入口')
# The recessed ground passage under the 3-bay entrance remains open.
classroom(97,125,-91.52,-72.3,5,20.32)
classroom(97,125,-72.3,-60.41,4,16.21)
shaft(111,-66.93,15.04,12.05,17.5,1)
classroom(25,38,-92,-71,5,22.21)
classroom(207,217,-92,-68,5,22.21)
# Two north returns flank the B lift hall. Keep the facade behind the stair window.
classroom(90,97,-81.97,-67,5,22.18)
classroom(125,133,-81.97,-67,5,22.18)
for x in (93.5,129):deck(x,-87.14,22.13,7.06,10.35,.22,stone)
run('courts')
group('B3 · 门厅与采光层')

for x0,x1 in [(34,91.36),(130.64,207)]:screen(x0,x1,-107.83,-1)
for x in [26.6,214.42]:shaft(x,-82.34,4,10.97,22.78,-1)
for z in [5.93,10.09,14.13,18.17]:
 deck(111,-93,z-.48,24.1,13.21,.55,cream)
 deck(111,-78.22,z-.49,25.31,5.52,.5,cream)
 for side in (-1,1):
  xx=111+side*11
  rail((xx,-100),(xx,-95.48),z)
  rail((xx,-92.03),(xx,-77),z)
 for i in range(3):
  xx=106.62+i*4.38
  if z<7:grille(xx,-99.79,z+.04,4.13,3.45)
  elif z<16:gridpanes(xx,-99.63,z+.216,4.4,3.11,-1,chalk)
  if 7<z<16:
   for v in (-1.64,-.83,0,.83,1.64):
    for h in (.3,2.62):deck(xx+v,-99.813,z+h,.064,.105,.57,chalk)
   for v in [-1,1]:
    deck(xx+1.77*v,-99.976,z+1.28,.81,.085,1.05,milk,v*.69)
    for h in (1.26,2.31):deck(xx+1.77*v,-99.976,z+h,.87,.119,.064,rim,v*.69)
  if z<16:deck(xx,-99.52,z+3.39,4.41,.42,.638,stone)
for x in (104.4,108.8,113.2,117.6):
 tube(x,-104.2,.33,21.32,.318,rim)
 tube(x,-99.92,5.57,19.56,.18,chalk)
 for j in range(8):tube(x,-104.2,2.66*j+1,2.66*j+1.07,.326,pewter)
deck(111,-101.88,21.94,23.51,12.73,.078,skyglass)
for y in (-107.96,-96.19):deck(111,y,21.29,23.51,.54,.79,zinc)
for i in range(14):deck(100.21+1.68*i,-101.88,21.32,.174,12.6,.71,pewter)
for j in range(6):deck(111,-107.64+2.34*j,21.78,23.4,.16,.18,pewter)
deck(111,-99.41,17.77,13.44,.82,1.89,cream)
for j in (105.4,109.7,114.4):deck(j,-98.1,18.19,1.44,.84,.92,pewter)
for k in (-1,1):deck(111+k*9.49,-99.41,1.16,5.29,.53,4.79,under)
for xx in (101.56,120.48):
 for k in range(10):
  deck(xx,-105-k*.53,.13,3.44,.541,1.21-.111*k,stone)
for x in (103.69,118.31):rail((x,-107.91),(x,-103.27),1.19)
for k in range(10):deck(111,-90.87,18.21+k*.21,15.8,.09,.057,zinc)
flight(111,-111.94,0,14.44,7,.53)
deck(111,-98,.16,14.51,21,1.04,plaza)
for xx in [93.36,128.64]:longwalk(xx,-152.6,-107.8,6,1,4.23)
finish('B座 · 错进立面、下穿门厅与两侧玻璃塔')
group('C · 狭长翼楼与圆筒中厅')
wing9(19,93,-167.8,-154.18,5,22.06,'C')
wing9(129,212,-167.8,-154.18,5,22.06,'C')
for xx in (16.9,214.46):shaft(xx,-159.42,4.54,10.81,22.92,-1)
for xx in (68.3,152.87):shaft(xx,-167.8,4.27,5.31,23.42,-1)
for x0,x1 in [(19,93),(129,212)]:screen(x0,x1,-150.86,1)
for z in [1.92,5.96,10,14.04,18.08]:
 deck(111,-161.12,z-.34,37.32,13.88,.36,stone)
 for x in [-1,1]:
  # Open transfer from the north gallery into the stair lobby.
  rail((111+6*x,-167.88),(111+(14.92 if z==5.96 else 17.89)*x,-167.88),z)
 # Southern stair landings have a shallow convex front, visible from D.
 for j in range(16):
  def curved(i):return (111+10.71*cos(pi*i/16),-166.48-4.56*sin(pi*i/16))
  p,q=curved(j),curved(j+1)
  mesh([(*p,z),(*q,z),(111,-164,z)],[(0,1,2)],stone)
  wall(p,q,z-.36,.29,.51,stone);rail(p,q,z)
for k in (-1,1):
 for xx in [8.34,12.33,16.06]:
  deck(111+k*(17.37 if xx==16.06 else xx),-157.84,.14,.71,.71,22,cream)
  deck(111+k*xx,-152.87,.14,.71,.71,22,cream)
 for j in range(5):
  z=1.92+j*4.04
  if j==1:
   # The bridge sightline across the C lobby remains open on both sides.
   deck(111+k*10.46,-160.23,z,6.93,.22,3.96,chalk)
   deck(111+k*15.47,-160.23,z+3.14,3.12,.22,.82,chalk)
  else:deck(111+k*12,-160.23,z,10,.22,3.96,chalk)
  for dx in (-2,2):
   if j==1 and k*dx>0:continue
   deck(111+k*12+dx,-160.01,z+.02,1.43,.15,2.87,pewter)
   deck(111+k*12+dx,-159.926,z+2.21,1.18,.069,.49,blue)
  deck(111+k*11.97,-153.2,z-.29,11.16,2.77,.34,cream)
  rail((111+k*6.55,-151.92),(111+k*(15.54 if abs(z-5.96)<.1 else 17.39),-151.92),z)
for i in range(28):
 a=pi*i/28;b=pi*(i+1)/28
 p=(111+7.34*cos(a),-156.14+7.34*sin(a));q=(111+7.34*cos(b),-156.14+7.34*sin(b))
 if i in (0,1,26,27):
  # The two side doors into the drum align with the landing at every storey.
  for floor in range(5):
   z=1.97+floor*4.04
   wall(p,q,z+2.92,.27,.76 if floor==4 else 1.12,pewter)
   wall(p,q,z+.005,.29,.014,stone)
  continue
 cut=11<=i<=16
 wall(p,q,3.318 if cut else .29,.27,18.502 if cut else 21.53,pewter if i<10 or i>=18 else skyglass)
 for z in range(4 if cut else 2,22,2):wall(p,q,z,.289,.036,rubber)
 if 10<=i<=18:tube(*p,3.26 if cut else .18,21.67,.043,rubber)
for x in [97.1,102.63,108.04,113.96,119.37,124.9]:tube(x,-148.14,.13,22.05,.294,silver)
deck(111,-158.32,21.92,37.65,21.49,.91,cream)
tube(111,-156.61,22.8,23.23,8.01,pewter)
drop(111,-156.61,23.16,7.88,7.88,.36,zinc,48,8)
for xx in range(-3,4):
 for yy in range(-3,4):
  if xx*xx+yy*yy<=11:tube(111+xx*2.18,-156.61+yy*2.18,23.43,23.56,.82,cap)
for xx in (99,123):
 deck(xx,-165.81,22.56,4.8,4.4,3.78,cream)
 for dx in [-1.5,0,1.5]:
  tube(xx+dx,-165.74,26,29.88,.087,pewter);tube(xx+dx,-165.74,28.04,30.16,.211,silver)
finish('C座 · 曲面竖井与南侧弧形回廊')
group('CD · 跨路双连廊与中部架空')
for xx in (94.32,127.82):
 longwalk(xx,-256.4,-167,5.98,1,3.46)
 shift=1 if xx>110 else -1
 for y in [-249.73]:
  a,b=sorted((xx-shift*1.69,111))
  wall((a,y),(b,y),5.44,3.9,.55,tile)
  rail((a+3.5 if shift<0 else a,y+1.87),(b-3.5 if shift>0 else b,y+1.87),5.98)
  for l,r in ((a+3.5,102.24),(104.89,b)) if shift<0 else ((a,117.11),(119.76,b-3.5)):
   rail((l,y-1.87),(r,y-1.87),5.98)
for k in (-1,1):
 for j in range(6):
  x=111+k*(21.6+j*8.53)
  for u in [-1,1]:deck(x,-177.62+4.46*u,.07,6.92,1.85,.16,grass)
deck(111,-178.94,.138,195,5.51,.076,pathstone)
for k in range(9):deck(111,-178.94+(k-4)*.58,.214,188,.018,.012,con)
finish('C-D · 双廊、过街开口、独立楼梯及横向步道')

sandstoneD=stone
group('D · 双扇阶梯教室及中央天光')
# Digitised roof radii in metres, separate from C. Radial voids between the two banks stay open.
for sg,cx,cy,r,k in [(1,150.96,-194.42,77.66,5),(-1,65.18,-225.96,56.73,4)]:
 def xy(t,R):return (cx+sg*R*cos(t),cy-R*sin(t))
 def roof(start,end,ri,ro,zi,zo,m,num):
  for j in range(num):
   a=start+(end-start)*j/num;b=a+(end-start)/num
   p=(*xy(a,ri),zi);q=(*xy(b,ri),zi);r1=(*xy(b,ro),zo);r2=(*xy(a,ro),zo)
   mesh([p,q,r1,r2],[(0,1,2,3)],m)
   pipe(p,r2,.062,zinc,5)
   wall(p[:2],q[:2],zi-.43,.16,.49,pewter);wall(r1[:2],r2[:2],zo-.43,.14,.52,pewter)
 off=1 if sg==1 else 0
 endx=136.81 if sg==1 else 87.4
 # Larger inner fan wraps a true planted quarter-court, distinct from the glazed circulation spine.
 aperture=.272*r if sg==1 else .082*r
 sweep(cx,cy,sg,aperture,r*.503,.11,9.11,stone)
 roof(0,pi/2,aperture,.511*r,9.38,10.65,rim,130)
 sweep(cx,cy,sg,.663*r,.865*r,.12,8.11,umber)
 for j in range(k):
  unit=pi*.5/k;a=j*unit;b=a+unit
  margin=.043
  if j in [0,1]:margin=.075
  roof(a,b,r*.64,r*.818,9.04,8.42,rim,29)
  roof(a+margin,b-margin,r*.816,r*.955,8.42,7.91,rim,24)
  sweep(cx,cy,sg,.843*r,.925*r,.24,7.39,dark,a+margin,b-margin,12)
  for t in (a+margin,b-margin):
   wall(xy(t,r*.797),xy(t,r*.925),.14,.37,7.65,stone)
  t=(a+b)/2
  for step in range(3):
   aa=t+(step-1)*.024
   wall(xy(aa,r*.875),xy(aa,r*.954),5.2,.18,2.57,cream)
  for h in [r*.962,r*.986]:
   pts=[xy(t,h) for t in np.linspace(a,b,17)]
   if j!=1:along(pts[:-5] if j==0 else pts,4,.29,1.48,stone)
   else:along(pts[5:],4,.29,1.48,stone)
  if j!=1:
   for l in range(4 if j==0 else 5):
    tt=a+(l+.46)*unit/5
    wall(xy(tt,r*.88),xy(tt,r*.983),4.09,.21,1.66,stone)
   for l in range(12):
    tt=a+(l+.46)*unit/12
    if l in (0,11):continue
    tube(*xy(tt,r*.923),.14,7.89,.091,zinc)
  if j==1:
   for t1 in (a-.084,a+.084):
    wall(xy(t1,r*.891),xy(t1,r*1.135),.14,.39,2.19,sandstoneD)
    wall(xy(t1,r*.891),xy(t1,r*1.135),2.31,.49,.16,zinc)
   # Radial stairs with a resting platform and recessed nosing.
   step=r*.16/23.5
   az=-a if sg>0 else a
   def radial(u,v,h):return (*coords2(*xy(a,r*.968),az,sg*u,v),h)
   half=r*.079
   for idx in range(22):
    d=step*(idx+(1.5 if idx>=11 else 0))
    h=.08+.167*(22-idx)
    loc=radial(d,0,.08)
    deck(*loc,step+.003,half*2,h-.08,stone,az)
    deck(*radial(d+.5*step-.042,0,h),.046,half*2-.21,.006,under,az)
   deck(*radial(11.25*step,0,.08),step*1.502,half*2,.167*11,stone,az)
   for v in (-half+.17,0,half-.17):
    for i0,i1,h0,h1 in [(-.5,10.5,3.754,1.917),(10.5,12,1.917,1.917),(12,23,.0+1.917,.08)]:
     for dz in (.54,1.02):
      pipe(radial(i0*step,v,h0+dz),radial(i1*step,v,h1+dz),.034,nickel,10)
     for j in range(4):
      t=j/4;xx=(i0+(i1-i0)*t)*step;h=h0+(h1-h0)*t
      pipe(radial(xx,v,h-.06),radial(xx,v,h+1.02),.028,nickel,8)
   for u in (-1,1):
    xx,yy=xy(a+u*.136,r*.996)
    ob=obj('扇形入口树',variants[6]);ob.location=xx,yy,3.97;ob.scale=1.07,1.09,1
   for l in range(6):
    lo=a-.085+l*.17/6;hi=lo+.17/6
    wall(xy(lo,r*.893),xy(hi,r*.893),3.742,.16,3.78,teal if l in (2,3) else blue)
    wall(xy(lo,r*.893),xy(hi,r*.893),7.17,.41,.69,stone)
   sweep(cx,cy,sg,r*.842,r*.968-.5*step,.116,3.638,stone,a-.083,a+.083,14)
   roof(a-.092,a+.092,r*.818,r*.962,8.32,7.87,zinc,20)
   for jj in range(9):
    vv=a+(jj-4)*.018
    pipe((*xy(vv,r*.898),3.5),(*xy(vv,r*.871),8.12),.096,pewter,7)
 # Open rafters with occasional glass crossings, recessed planting & earth berm.
 for j in range(49):
  t=pi*j/96
  if j%2==0:
   p,q=xy(t,r*.494),xy(t,r*.671)
   pipe((*p,9.96),(*q,8.81),.221,stone,6)
   pipe((*q,8.89),(*q,.18),.197,stone,7)
  if j in (6,29):roof(t,t+.071,.448*r,.712*r,10.74,9.1,blue,5)
  if j<48:
   b=t+pi/96;radius=1.14 if sg<0 else 1.131
   if abs(t+pi/192-pi*.5/k)>.088:
    v=[(*xy(a,h*r),z) for h,z in [(.984,4.36),(radius,.17)] for a in (t,b)]
    mesh(v,[(0,1,3,2)],grass)
    wall(xy(t,r*.984),xy(b,r*.984),.03,.47,4.83,stone)
   pipe((*xy(t,r*.972),5.11),(*xy(t,r*.927),7.68),.161,con,6)
   if j%5==0 and abs(t-pi*.5/k)>.119:
    ob=obj('坡面灌木',variants[1+j%9]);ob.location=*xy(t,r*.956),3.81;ob.scale=.42,.42,.36
 for t0,t1,z,ma in [(0,.25,8.87,cap),(.25,.51,10.31,rim),(.51,.64,8.37,blue),(.64,.95,8.4,rim)]:
  xx=(cx+endx)/2;L=abs(endx-cx)
  deck(xx,cy-r*(t0+t1)/2,.1,L,r*(t1-t0),z-.1,tile if ma!=blue else dark)
  deck(xx,cy-r*(t0+t1)/2,z,L,r*(t1-t0),.29,ma)
  for j in range(int(L)):deck(min(endx,cx)+j,cy-r*(t0+t1)/2,z+.3,.046,r*(t1-t0),.066,pewter)
 finish('东扇 · 环带采光井与边坡' if sg>0 else '西扇 · 环带采光井与边坡')
for j in range(3):
 y=-208.2-j*26.31
 if j!=2:
  # Separate teaching rooms either side of the east-west galleries.
  for lo,hi in ([(-221.38,-201.74)] if j==0 else [(-235.62,-221.38),(-247.62,-239.6)]):
   deck(111,(lo+hi)/2,.05,17.7,hi-lo,8.71,dark)
 deck(111,y+4.44,8.99,18.07,17.61,.32,rim)
 deck(111,y-8.78,8.91,17.97,8.82,.245,blue)
 for k in range(17):deck(102.21+1.071*k,y,9.28,.056,26.38,.087,zinc)
 for k in range(6):deck(111,y-13+k*1.52,9.21,17.92,.072,.08,pewter)
 for sg in (-1,1):
  for k in range(6):
   yy=y-12.8+k*4.36
   if min(abs(yy-t) for t in [-237.61,-199.8,-249.73])>1.9:deck(111+sg*8.98,yy,.12,.51,.4,8.88,stone)
for x0,x1,y0,y1 in [(65.23,87.41,-279.7,-226.12),(136.78,150.97,-268.22,-194.51),(2,-.99,-223.74,-217.12)]:
 for sg in (0,1):
  x=[x0,x1][sg]
  curtain(x+(-.13 if not sg else .13),(y0+y1)/2,.53,y1-y0,6.89,-pi/2 if not sg else pi/2,blue,1.64)
  for i in range(int((y1-y0)/3.72)):deck(x,y0+i*3.72,.17,.51,.56,7.81,stone)
 if x1>x0:
  curtain((x0+x1)/2,y0-.12,.6,x1-x0,6.9,0,blue)
  for j in range(6):deck(x0+j*(x1-x0)/5,y0,.03,.76,1.35,8.35,cream)
for xx in [94.36,127.86]:
 curtain(xx,-256.41,3.12,3.9,6.75,0,blue)
deck(111,-191,.14,28.78,7.39,4.79,blue)
deck(111,-191,4.92,28.94,7.55,.37,stone)

for q in [-1,1]:deck(111+9.35*q,-263,0,.61,24.3,4.6,stone)
deck(111,-279.7,.08,18.08,11.27,.1,plaza)
deck(111,-274.55,5.67,17.93,.42,.69,pewter)
text3('D座',111,-274.97,6.03,.59,letter,0,1)
# West wing transom and covered gallery caps. No continuous block from the corner of C.
deck(43,-220.38,.05,85,7.18,7.84,blue);deck(43,-220.36,7.91,85.22,7.26,.41,stone)
for k in range(18):deck(2.3+k*4.77,-217,.12,.58,.42,8.11,stone)
finish('D轴线 · 交替采光顶与南入口')

group('BC · 中庭铺地及林荫带')
deck(126.1,-129.31,.107,229.766,37.11,.069,plaza)
rows(126,-129.19,229,37.11,3.16,.177)
for x in range(25,216,8):
 if x in range(80,141):continue
 for y in (-114.96,-145.37):
  deck(x,y,.176,6.72,5.08,.21,stone)
  deck(x,y,.38,6.42,4.84,.054,grass)
  for j in [-1,1]:deck(x+j*3.01,y,.42,.31,4.71,.41,leaves[1])
finish('BC · 方形花池与石材铺地')

group('BD · 车棚、停车列、林下花境')
# Tree lanes alongside the central paved walk, as seen from the east footbridge.
def planting(x,y,h,idx,fw=1):
 o=obj('道路乔木',variants[idx%len(variants)])
 o.location=x,y,.15;o.rotation_euler.z=R(0,tau);o.scale=h*.125*fw,h*.126*fw,h*.127
for x in [100.47,121.71]:
 for y in (-111.31,-146.56):
  planting(x,y,R(7.28,9.06),3 if y<-120 else 8,.86)
# Grey pedestrian paving with transverse planted beds and bays for bike parking.
for side in (-1,1):
 y=-129.19+side*3.745
 for x in range(20,242,7):
  if 82<x<141:continue
  deck(x,y,.183,2.085,1.425,.091,con);deck(x,y,.273,1.925,1.31,.031,soil)
  planting(x,y,R(5.77,7.92),[2,7,4,6][(x//7)%4],.79)
  pipe((x,y,.307),(x,y,1.52),.194,rim,8,.139)
 for v in [6.3,9.93]:
  deck(111,-129.19+side*v,.184,189,.094,.017,granite)
for x in [21,37,53,69,83,142,158,174,190,206,222,237]:
 deck(x,-129.19,.163,3.552,7.424,.239,granite)
 deck(x,-129.19,.402,3.279,7.197,.064,soil)
 for j in range(18):
  ob=obj('横向花带',variants[20+j%2]);ob.location=x+(j%3-1)*1.109,-132.312+j//3*1.253,.427;ob.scale=(.198,.185,R(.092,.132));ob.rotation_euler.z=j*2.37
 for sx in [-1,1]:
  for j in range(6):deck(x+sx*2.876,-131.84+j*1.052,.19,2.16,.05,.008,stripe)
for x in range(24,226,8):
 if 87<x<135:continue
 for y in (-172.45,-185.13):
  if y<-182 and x<80:continue
  deck(x,y,.142,5.25,2.71,.22,stone)
  deck(x,y,.36,5.12,2.53,.09,grass)
  planting(x,y,R(6.44,10.67),int(R(1,13)))
for x in range(6,88,12):
 for y in (-191.8,-202.7,-211):
  if y==-211 and x<40:continue
  planting(x,y,R(6.3,12.7),int(R(2,14)))
  deck(x,y,.138,9.71,6.7,.02,grass)
for y in (-197.22,-207.24):deck(46,y,.171,86,1.56,.03,pathstone)
for x in range(8,91,12):deck(x,-198.7,.176,1.67,35.89,.023,pathstone)
for x in (33,51,65,78,147,163,175,181,193,207):planting(x,6.59,R(8.6,13.8),int(R(1,12)))
finish('密植树列、横穿园路及隔离带')
for x,y in [(337,-99),(345,-74),(407,-27),(441,-53),(440,-71),(440,-78),(351,-45),(449,-141),(452,-109),(381,-26)]:
 if x==337:continue
 planting(x,y,R(7.12,11.65),int(R(0,12)))
for x in (346,349):
 for y in (-53,-61,-67,-74,-146,-155,-163,-174):planting(x,y,R(4.85,7.7),int(R(0,13)),.86)
# Shared mesh instances keep all cycle rows editable. Only on the public avenue / library forecourt.
scoot=[]
run('cycles_detail')
for paint in [ochre,rim,pewter,rubber,dark,slate]:
 scooter17(paint)
 cc=B.data.collections.new('二轮车原型')
 scoot.append(finish('停车 · '+paint.name,cc)[0].data)
for x0,x1,y in [(24,79,-117.36),(23,87,-141.27),(139,219,-117.36),(136,211,-141.27),(336,361,-83.1),(331,362,-128.8),(349,375,-28.9),(16,86,-175.17),(136,218,-175.52)]:
 for i in range(int((x1-x0)/.83)):
  if R(0,1)<.29:continue
  ob=obj('停放车辆',pick(scoot));ob.location=x0+.83*i,y+R(-.11,.17),.222;ob.rotation_euler.z=pick([pi,0])+R(-.3,.28)


for x in [21,37,53,69,83,142,158,174,190,206,222,237]:
 for sx in [-1,1]:
  for j in range(6):
   if R(0,1)<.21:continue
   ob=obj('停放车辆 · 中央带',pick(scoot));ob.location=x+sx*2.861,-131.37+j*1.036+R(-.076,.076),.19
   ob.rotation_euler.z=pi/2*sx+R(-.13,.13)
