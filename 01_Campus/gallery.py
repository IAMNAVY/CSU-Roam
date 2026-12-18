group('67 · 建筑与艺术学院 / 一层展廊习作')
# The middle wing opens on both courts. Panel graphics are new scale studies.
oak9=grain(mat('展台木方','ab8055',.56),4.4,.001,.52,(1,17,23))
paper9=mat('冷白绘图纸','f0ece2',.66)
ink9=mat('油墨','263037',.54)
persimmon9=mat('展陈色','c95132',.52)
deck(575,-241.53,.038,47.13,17.833,.097,terra9)
deck(575,-241.533,3.991,48.09,17.688,.151,frame9)
for xx in [552.599,598.348]:deck(xx,-241.498,.13,.241,17.71,3.946,acoustic9)
for j in range(2):
 for k in range(19):
  x=547.85+2.93*k if j==0 else 556.472+2.827*k
  y=-250.52-.011*(x-546.62) if j==0 else -232.546-.0116*(x-555)
  w=2.923 if j==0 else 2.829
  if j and k==3:
   access9(x,y,.137,1,True)
   for sg in (-1,1):deck(x+sg*1.089,y,.139,.675,.102,3.28,window9)
  else:deck(x,y,.133,w,.042,3.922,window9)
  deck(x-w/2,y,.137,.083,.182,3.946,frame9)
  deck(x,y,3.291,w,.174,.088,zinc)
  deck(x,y,3.924,w,.44,.17,stone)
for i in range(163):
 x=552.73+.279*i
 deck(x,-241.459,3.766,.081,17.739,.24,zinc if i%4 else pewter)
 if i%7==0:
  for j in range(4):
   y=-235.145-j*4.371
   deck(x,y,3.71,.138,2.61,.108,rubber)
   deck(x,y,3.698,.094,2.525,.022,led9)
for j in range(6):
 x=559.4+6.77*j
 for sg in (-1,1):
  y=-241.579+sg*2.58
  deck(x,y,.137,.62,.66,3.869,fascia9)
  deck(x,y,.147,.69,.713,.124,granite)
  deck(x,y+.433*sg,.148,5.279,.16,2.837,paper9)
  deck(x,y+.539*sg,.242,5.322,.092,.143,ink9)
  c=[persimmon9,teal,frameBlack9,ochre,navy,oak9][j]
  aa=pi if sg>0 else 0
  text3(f'0{j+1}',x+2.057*sg,y+.533*sg,2.436,.628,c,aa)
  text3(['场地与尺度','构造研究','城市肌理','空间与光','院落序列','形体研究'][j],x+.259*sg,y+.547*sg,2.601,.269,ink9,aa,1)
  for k in range(3):
   xx=x+(k-1)*1.391
   deck(xx,y+sg*.539,1.169,1.312,.041,1.004,plaza)
   for t in range(16):
    xx0=xx+R(-.522,.522);h=R(.071,.224)
    deck(xx0,y+sg*.566,R(1.218,1.927),R(.048,.219),.021,h,pick([stone,paper9,c,ink9]))
   for l in range(7):deck(xx,y+.537*sg,.529+.062*l,R(.831,1.251),.03,.014,ink9)
  box(x,y+sg*1.546,.138,3.071,1.336,.73,acoustic9,.018)
  box(x,y+sg*1.546,.854,3.229,1.443,.056,oak9,.009)
  deck(x,y+sg*1.546,.911,3.021,1.231,.052,paper9)
  for k in range(14):
   xx=x+(k%7-3)*.396;yy=y+sg*(1.551+(k//7-.5)*.57)
   n=pick([2,3,4,7,8,9])
   deck(xx,yy,.963,.234,.356,.042*n,oak9 if k%5==2 else chalk)
   for z in range(n):deck(xx,yy,.977+z*.042,.271,.391,.014,paper9)
  for dx in [-1.509,1.509]:
   deck(x+dx,y+sg*1.546,.961,.012,1.232,.574,window9)
  deck(x,y+sg*1.546,1.537,3.026,1.232,.012,window9)
  data=B.data.lights.new('展板灯','AREA');data.energy=114;data.shape='RECTANGLE';data.size=3.12;data.size_y=1.98
  ob=obj('展板灯',data);ob.location=x,y+sg*2.141,3.606;ob.visible_glossy=False
finish('展览空间 · 展墙、微缩建筑、双侧窗及格栅顶')

