# Lake side elevation, based on CSU-8 and alumna shots. North is +Y.
group('64 · 计算机与自动化 / 临湖立面')
fascia9=tex(mat('米白墙面花岗岩','d6d4ce'),'concrete_wall_004',3.67,.354,.003)
frameBlack9=mat('藏青铝材','2a3946',.32,.38)
def tilefront9(x,y,a,w,z,h,m,dx=1.43,dz=.86):
 span(x,y,a,0,0,z,w,.327,h,m)
 for j in range(1,ceil(h/dz)):
  span(x,y,a,0,-.162,z+j*dz,w,.013,.022,pewter)
 for j in range(1,ceil(w/dx)):
  span(x,y,a,-w/2+j*dx,-.163,z,.021,.014,h,pewter)
def tower9():
 # Two colleges, common portal and high-level link.
 x=314.21
 deck(x,-416.42,.13,8.43,7.93,27.14,fascia9)
 tilefront9(x,-412.356,pi,8.44,.18,27.04,fascia9,1.414,.834)
 deck(x,-416.32,27.262,8.703,8.494,.265,zinc)
 for dx,name in [(1.63,'计算机学院'),(-1.63,'自动化学院')]:
  for i,ch in enumerate(name):text3(ch,x+dx,-412.113,24.73-1.992*i,1.616,frameBlack9,pi,1)
 for i in range(2):
  xx=308.193+i*.894
  deck(xx,-417.28,.198,.846,4.563,24.86,dark)
  for z in (4,8,12,16,20):deck(xx,-414.954,z,.837,.107,.124,pewter)
 deck(325.324,-420.99,15.368,14.152,9.989,9.445,stone)
 tilefront9(325.364,-415.87,pi,14.21,15.368,9.451,fascia9)
 for j in range(38):deck(318.499+j*.364,-420.88,15.242,.152,9.814,.181,zinc)
 curtain(325.3,-428.694,.24,14.611,15.11,pi,dark,1.216)
 deck(325.324,-426.39,4.47,13.991,6.244,.427,zinc)
 for j in range(4):
  xx=320.411+j*3.231
  deck(xx,-428.32,.847,3.22,.212,3.627,blue)
  for u in (-1.53,0,1.53):deck(xx+u,-428.124,.85,.083,.156,3.627,zinc)
  for u in (-.133,.133):deck(xx+u,-428.009,1.53,.048,.11,1.077,nickel)
 flight(325.4,-413.146,pi,13.84,6)
 deck(325.4,-421.67,.146,13.934,12.76,.823,granite)
 deck(325.4,-404.39,.022,13.964,18.529,.176,pathstone)
 for i in range(2):
  xx=318.19+14.38*i
  deck(xx,-416.33,.191,.649,4.998,15.49,fascia9)
  deck(xx,-410.43,.142,1.75,12.636,.378,granite)
  for j in range(9):
   ob=obj('入口矮植',variants[2+(j+i)%6]);ob.location=xx,-416+j*1.347,.41;ob.scale=(.19,.18,.129)
tower9()
# West wing, paired slit windows below a continuous dark storey.
for k in range(5):
 z=.22+k*4.098
 for i in range(11):
  x=262.989+i*4.245;y=-413.395-.0252*(x-261.021)
  deck(x,y,z,4.268,.974,4.107,fascia9)
  for sg in (-1,1):
   xx=x+sg*.817
   deck(xx,y+.497,z+.654,1.195,.163,2.994,pick([blue,dark,slate]))
   deck(xx,y+.612,z+2.971,1.242,.08,.084,pewter)
   deck(xx,y+.576,z+.548,1.37,.311,.123,zinc)
  for j in range(4):deck(x,y+.492,z+.997*j,4.236,.017,.021,pewter)
  for u in (-2.102,0,2.102):deck(x+u,y+.484,z,.022,.033,4.097,pewter)
a=pi-.0254
curtain(284.382,-413.71,20.71,47.121,4.436,a,frameBlack9,1.014)
for z in [20.67,25.037,25.549]:span(284.382,-413.713,a,0,-.21,z,47.51,.847,.29,zinc)
for j in range(14):
 x=333.007+j*1.641
 y=-415.96-(x-332)*.035
 deck(x,y,.169,1.648,1.294,25.07,fascia9)
 if j in [1,3,5,9,10,11]:
  for k in range(6):
   z=.623+k*4.048
   deck(x,y+.718,z,1.273,.18,3.846,dark if k%3 else blue)
   deck(x,y+.868,z+2.96,1.263,.147,.11,pewter)
 else:
  for k in range(24):deck(x,y+.648,k*1.027+.63,1.641,.021,.019,pewter)
span(344,-416.348,pi-.035,0,0,25.157,24.11,2.28,.41,zinc)
finish('湖岸 · 双楼牌、临湖深门廊与竖窗')
# Willow habit along the lake. Hanging shoots are separate from woody scaffolding.
willowTip9=grain(mat('柳梢','778c3c'),39,.001,.27)
for i,(x,y,h) in enumerate([(273,-372,6.6),(294,-365,6.94),(338,-354,7.791),(356,-348,6.66)]):
 pipe((x,y,.012),(x+.15,y,h*.41),.25,wood,10,.142)
 for j in range(13):
  a=j*2.397;r=R(1.694,3.56)
  top=V((x+r*cos(a),y+r*sin(a),h+R(-1.44,1.07)))
  base=V((x+.15,y,h*.363));mid=base.lerp(top,.622)+V((0,0,1.03))
  path([base,mid,top],[.11,.069,.02],wood,7)
  for k in range(14):
   p=top+V((R(-1.291,1.191),R(-1.097,1.238),R(-.721,.811)))
   pipe(mid,p,.024,wood,5,.008)
   ln=R(1.994,4.196)
   pts=[p+V((.26*i/5+.137*sin(i*pi/5),.14*sin(i*pi/5),-ln*i/5)) for i in range(6)]
   path(pts,.007,willowTip9,4)
   for m in range(18):
    t=m*5/18;t0=int(t);p0=pts[t0].lerp(pts[t0+1],t-t0)
    ang=R(0,tau);u=V((cos(ang),sin(ang),0));v=V((-sin(ang),cos(ang),0))
    mesh([p0,p0+.105*u+.041*v-V((0,0,.088)),p0+.18*u-V((0,0,.275)),p0+.105*u-.041*v-V((0,0,.094))],[(0,1,2,3)],pick([willowTip9,leaves[6],leaves[4]]))
finish('湖畔垂柳 · 下垂枝梢与叶片')

group('65 · 商学院 / 内庭、种植屋面与主楼')
frontAngle=atan2(12.24,61.27)
for x,y,l in [(796.86,-34.92,59.32),(857.955,-28.07,62.48)]:
 a=pi+frontAngle
 tilefront9(*coords2(x,y,a,0,-.77),a,l,10.67,2.527,fascia9)
 for i in range(14):
  xx,yy=coords2(x,y,a,(i-6.5)*l/14,-.79)
  span(xx,yy,a,0,0,.14,1.397,1.343,10.74,stone)
  for k in (4.205,8.388):span(xx,yy,a,0,0,k,l/14,1.44,.65,fascia9)
  for k in range(10):span(xx,yy,a,0,-.69,.807+k*1.021,1.383,.044,.019,pewter)
text3('中南大学商学院',*coords2(857.95,-28.07,frontAngle,13.3,1.117),11.918,1.797,letter,pi+frontAngle,2)
text3('BUSINESS SCHOOL',*coords2(857.95,-28.07,frontAngle,13.3,1.124),11.007,.393,letter,pi+frontAngle)
for x,y,w,d in [(834.9,-47.84,16.94,25.1),(877.02,-44.22,15.54,31.54),(855.84,-58.227,26.33,5.03),(856.6,-34.7,26.3,3.8)]:
 deck(x,y,13.178,w,d,.267,greenroof)
 for j in range(int(w*.41)):
  ob=obj('商院 · 屋顶灌丛',variants[3+j%7]);ob.location=x+(j+.56)*2.38-w*.5,y+d*.5-.95,13.41;ob.scale=(.301,.237,R(.096,.186))
deck(856.5,-46,.086,24.8,17.74,.184,granite)
for x in [850,862]:
 deck(x,-45.82,.25,5.44,10.98,.33,grass)
 planting(x,-45,9.5,8)
deck(795,-50.84,13.257,38.41,14.51,.246,blue)
for k in range(26):deck(776.01+k*1.518,-50.84,13.487,.119,14.67,.184,zinc)
for k in range(9):deck(795,-58.036+k*1.789,13.464,38.71,.155,.184,zinc)
for y in (-60.023,-80.345):
 for i in range(32):
  x=769.31+i*3.858
  deck(x-1.831,y,.17,.481,1.047,25.932,fascia9)
  for k in range(6):
   z=.436+4.256*k
   deck(x,y,z,3.961,1.11,.658,fascia9)
   deck(x,y,z+3.728,3.91,1.102,.52,fascia9)
   for sg in (-1,1):deck(x+.614*sg,y,z+.58,.118,.895,3.279,pewter)
 for x in [769.25,799.86,858.838,889.46]:
  deck(x,y,.169,3.977,1.171,26.057,fascia9)
  for k in range(24):deck(x,y,k*1.052+.555,4.001,1.189,.03,stone)
 deck(829,y,25.893,124.416,1.25,.591,fascia9)
deck(828.4,-59.64,13.278,7.36,2.864,12.978,dark)
for j in range(9):deck(825+j*.86,-58.109,13.278,.095,.367,13.24,zinc)
finish('商学院 · 绿化天井、格栅顶、窗台与石质主楼')
group('66 · 医学生命科学大楼 / 柱廊与广场')
a=math.radians(21.5)
def med9(u,v,z,w,d,h,m):span(505,-310,a,u,v,z,w,d,h,m)
for sg in (-1,1):
 for i in range(4):
  x=(18.44+4.752*i)*sg
  med9(x,32.72,.17,1.079,1.229,22.13,fascia9)
  for j in range(4):
   med9(x+sg*1.76,32.562,4.967+4.419*j,2.471,.386,3.16,pick([slate,dark,blue]))
   med9(x+sg*1.76,32.85,7.391+4.419*j,2.591,.319,.142,nickel)
   med9(x+sg*1.76,32.622,4.006+4.419*j,4.764,.834,1.02,fascia9)
 for j in range(14):med9((10.216+j*1.567)*sg,34.4,.191,.238,2.674,.165,granite)
 med9(33.884*sg,32.71,.153,4.39,1.359,22.51,fascia9)
 for j in range(20):med9(33.89*sg,33.402,.97+1.031*j,4.363,.044,.03,pewter)
for i in range(6):
 x=-15.2+6*i
 for j in range(20):med9(x,33.541,1.078*j+.921,.936,.041,.033,pewter)
for z in [4.261,8.721,13.194,17.681]:med9(0,32.5,z,30.22,.746,.664,stone)
med9(0,32.6,21.612,72.12,1.663,1.726,fascia9)
med9(0,32.61,23.318,72.356,1.791,.112,zinc)
for x in [-7.5,-4.5,-1.5,1.5,4.5,7.5]:
 med9(x,33.08,1.135,2.88,.357,3.189,dark)
 for u in [-1.411,0,1.411]:med9(x+u,33.295,1.135,.084,.119,3.19,zinc)
 for u in [-.164,.164]:med9(x+u,33.414,2.11,.064,.13,1.24,nickel)
med9(0,34.434,.271,20,3.756,.963,granite)
finish('生命科学 · 门廊、柱身分缝与前坪')

