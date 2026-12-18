fonts={}
def text3(n,x,y,z,h,m,az=0,ch=False,w=0):
 curve=B.data.curves.new(n,'FONT');curve.body=n;curve.size=h;curve.align_x='CENTER';curve.align_y='CENTER';curve.extrude=.037;curve.bevel_depth=.007;curve.bevel_resolution=2
 if ch:
  if ch not in fonts:
   fontfile=Path(os.getenv('CSU_FONT','C:/Windows/Fonts/'+('simkai.ttf' if ch==2 else 'simhei.ttf')))
   fonts[ch]=B.data.fonts.load(str(fontfile)) if fontfile.exists() else curve.font
  curve.font=fonts[ch]
 o=obj('铭牌 · '+n,curve);o.location=x,y,z;o.rotation_euler=(pi/2,0,az);curve.materials.append(m)
 if w:
  B.context.view_layer.update();o.scale.x=min(1,w/max(o.dimensions.x,o.dimensions.y,.01))
 return o
def curtain(x,y,z,w,h,a,m,spacing=1.6):
 span(x,y,a,0,0,z,w,.19,h,m)
 n=round(w/spacing)
 for j in range(n+1):span(x,y,a,w*(j/max(1,n)-.5),-.171,z,.086,.19,h,pewter)
 for j in range(1,round(h/2.1)):span(x,y,a,0,-.17,z+h*j/round(h/2.1),w,.125,.074,pewter)
def flight(x,y,a,w,n,depth=.42):
 for j in range(n):
  span(x,y,a,0,j*depth,0,w-j*.043,depth+.01,.16*(j+1),stone)
  span(x,y,a,0,j*depth-.21,.145+.16*j,w-j*.043,.05,.04,rim)
 for side in [-1,1]:
  for j in range(n):
   span(x,y,a,side*(w/2+.23),j*depth,0,.53,depth+.03,.16*(j+1)+.25,con)
group('21 · 中南讲堂 / 湖侧橱窗与后门')
navy=mat('罗森蓝','124887',.33,0,'144e9c',.38)
sign=mat('冷白灯箱','dfdeda',.34,0,'effaff',.38)
letter=mat('暖白发光字','ffefc9',.37,.1,'fff0bc',1.62)
coffee=mat('咖啡字','a27d46')
shopPane23=pane('店面 · 透明玻璃','e4f3f6',.18,.082)
# Five large bays. Sign order is taken from the supplied secondary reference.
for k,name in enumerate(['',"McDonald’s",'McCafé','CHAGEE','LAWSON 罗森']):
 x=401+(k-2)*8.75
 curtain(x,-195.11,.35,8.55,3.43,0,shopPane23,1.44)
 curtain(x,-195.28,5.15,8.4,7.87,0,blue,2.1)
 for i in (-2.37,0,2.37):deck(x+i,-195.64,5.31,.23,.55,7.91,rim)
 deck(x,-195.66,3.64,8.6,.43,1.67,navy if k==4 else (under if k in (1,3) else sign))
 if name:
  text3(name,x+(.86 if k in (2,3) else 0),-195.92,4.43,1.11 if k!=4 else 1.3,coffee if k==2 else letter,0,k==4,7)
  if k==2:text3('M',x-2.56,-195.93,4.47,1.54,safety)
  if k==3:pipe((x-2.56,-195.89,4.46),(x-2.56,-195.98,4.46),.47,scarlet,26)
 for j in (-1,1):
  deck(x+3.32*j,-195.55,1.47,1.12,.09,.62,pick([safety,ochre,letter]))
for i in range(6):deck(379.125+8.75*i,-195.48,0,.43,1.57,14.25,chalk)
for i in [-1,1]:deck(401+23.69*i,-194.52,0,3.06,5.21,14.39,stone)
deck(401,-195.12,13.06,44.7,2.57,1.31,chalk)
deck(401,-196.38,14.33,45,.28,.18,rim)
deck(400.9,-198.71,-1.26,53,7,1.47,plaza)
rail((376,-202.08),(427,-202.08),.23,1.18,1.7)
for j in range(188):deck(376.3+j*.268,-202.06,.25,.033,.037,1.01,rim)
# Rear doors and a shaded terrace from the walkaround, including folded edge and tube frames.
curtain(426.68,-173,.24,15.6,3.7,pi/2,shopPane23)
deck(427.87,-173,3.61,3.35,16.2,.46,rim)
for k in (-1,1):
 deck(426.92,-173+k*.79,.28,.12,1.49,2.94,blue)
 pipe((427.09,-173+k*.17,1.14),(427.09,-173+k*.17,2.06),.033,nickel)
for j in range(12):deck(426.85,-186.77,.53+j*.146,.25,5.2,.07,rim)
deck(431.12,-176,-.45,10.92,38.58,.66,con)
for j in range(4):
 x,y=433.7,-186.7+6.25*j
 pipe((x,y,.19),(x,y,3.65),.062,rubber)
 for i in range(8):
  a=i*pi/4;u=a+pi/4
  p=(x+2.28*cos(a),y+2.28*sin(a),2.95);q=(x+2.28*cos(u),y+2.28*sin(u),2.95)
  mesh([(x,y,3.62),p,q],[(0,1,2)],safety)
  pipe((x,y,3.59),p,.024,rubber,6)
 pipe((x,y,.94),(x,y,1.03),.81,safety,32)
 for an in [0,pi/2,pi,pi*1.5]:
  xx=x+1.13*cos(an);yy=y+1.13*sin(an)
  pipe((xx,yy,.62),(xx,yy,.7),.265,safety)
  path([(xx+.237*cos(an)-.207*sin(an),yy+.237*sin(an)+.207*cos(an),.64),
        (xx+.281*cos(an)-.205*sin(an),yy+.281*sin(an)+.205*cos(an),1.026),
        (xx+.293*cos(an),yy+.293*sin(an),1.081),
        (xx+.281*cos(an)+.205*sin(an),yy+.281*sin(an)-.205*cos(an),1.026),
        (xx+.237*cos(an)+.207*sin(an),yy+.237*sin(an)-.207*cos(an),.64)],.024,safety,7)
  for dy in [-.16,.16]:
   for dx in [-.16,.16]:pipe((xx+dx,yy+dy,.21),(xx+dx,yy+dy,.61),.026,safety,6)
finish('中南讲堂 · 南立面、店铺、后门及外摆')
def gallery(p,q,k,width):
 z=1.9+k*4.08
 a=atan2(q[1]-p[1],q[0]-p[0])
 wall(p,q,z-.54,width,.55,tile)
 for j in [-1,1]:
  s1=coords2(*p,a,0,j*width*.48);s2=coords2(*q,a,0,j*width*.48)
  rail(s1,s2,z)
  wall(s1,s2,z,.084,.83,milk)
def sweep(x,y,s,r1,r2,z,h,mat,t0=0,t1=pi/2,steps=42):
 def arc(r,t):return (x+s*r*cos(t),y-r*sin(t))
 poly=[arc(r1,t) for t in np.linspace(t0,t1,steps+1)]+[arc(r2,t) for t in np.linspace(t1,t0,steps+1)]
 chunk([poly+[poly[0]]],z,z+h,mat)
group('24 · 门区与新楼细部')
# Second, smaller northern sports access along the campus road.
for x,y,a in [(-605,753,-.79),(-519,603,-.8)]:
 for side in [-1,1]:
  span(x,y,a,side*6.7,0,.05,1.85,2.45,3.74,stone)
  span(x,y,a,side*6.7,0,3.75,2.06,2.65,.16,zinc)
 span(x,y,a,-9,1,.05,3.85,3.74,2.97,blue);span(x,y,a,-9,1,3.03,4.19,4.2,.28,chalk)
# Upper glazing and structural bays are built by dining.py.
deck(-45.5,-187.83,23.5,27,22,.44,milk)
for j in range(11):deck(-58+2.53*j,-187.83,23.93,.13,22,.17,zinc)


for j in range(6):span(505,-310,math.radians(21.5),-15.2+6*j,32.73,.11,.91,1.61,22.04,chalk)
for j in range(7):span(505,-310,math.radians(21.5),0,38.9-j*.62,.12,20,.63,.16*(j+1),stone)
span(505,-310,math.radians(21.5),0,34.82,4.28,24,5.4,.49,rim)
finish('门柱、校园门房、餐饮入口与医学楼台阶')
