# Classroom fit-out. Furniture defined at full size and instanced as fixed rows.
desk9=grain(mat('榉木桌面','cc9d61',.42),6,.0015,.42,(11,1,6))
deskSide9=mat('曲木靠背','9e7447',.41)
frame9=mat('课桌灰色钢架','505860',.36,.53)
felt9=mat('黑板磨砂','242e2c',.74)
monitor9=mat('显示器面板','19242d',.115,.38)
acoustic9=grain(mat('吸声板','dad9d2'),49,.001,.33)
led9=mat('嵌入式灯盘','fff9ed',.33,0,'fff4dc',3.14)
clock9=mat('计时屏','c95044',.25,.1,'ff3b20',2)
window9=pane('教室窗玻璃','f8fcfe',.027,.042)
for glassnode in window9.node_tree.nodes:
 if glassnode.bl_idname=='ShaderNodeMapRange':glassnode.inputs[4].default_value=.36
def protoBench(n):
 c=B.data.collections.new('联排课桌原型 '+str(n))
 w=n*.565
 box(0,0,.754,.432,w,.045,desk9,.011)
 box(.11,0,.464,.04,w-.02,.29,frame9,.007)
 deck(.05,0,.628,.32,w-.063,.024,frame9)
 for j in range(n):
  y=.566*(j-.5*(n-1))
  box(-.431,y,.431,.39,.485,.041,desk9,.008)
  # Bent wood seat back. Visible bow in plan and a slight recline.
  pts=[]
  for k in range(8):
   dy=(k-3.5)*.069
   for dz in [0,1]:pts.append((-.607-.062*dz+dy*dy*.82,y+dy,.536+.287*dz-.35*dy*dy*dz))
  mesh(pts,[(k,k+2,k+3,k+1) for k in range(0,14,2)],deskSide9,0,True)
  for d in [-.16,.16]:
   pipe((-.32,y+d,.406),(-.62,y+d,.692),.017,frame9,6)
   deck(-.36,y+d,.371,.44,.04,.056,frame9)
 for k in range(n+1):
  y=(k-n*.5)*.556
  deck(-.203,y,.037,.768,.066,.04,frame9)
  deck(.036,y,.077,.069,.058,.682,frame9)
  deck(-.397,y,.075,.068,.048,.322,frame9)
  for dx in [-.545,.118]:deck(dx,y,.003,.088,.102,.04,rubber)
 return [ob.data for ob in finish('连排座椅 '+str(n),c)]
deskMeshes={i:protoBench(i) for i in [3,4,5]}
def row9(x,y,z,n):
 for me in deskMeshes[n]:
  o=obj('课桌 · 联排',me);o.location=x,y,z

def panel9(x,y,z,w,h):
 deck(x,y,z,.119,w,h,under)
 deck(x-.066,y,z+.033,.022,w-.074,h-.066,monitor9)
 deck(x-.08,y,z+.021,.018,.088,.013,zinc)
def room9(left,right,y0,y1,z,st,mode='B',full=False):
 L=right-left;D=y1-y0;cx=(right+left)/2;cy=(y1+y0)/2
 # Two longitudinal aisles. Rows stop before the teaching platform.
 if D<10.3:bands=[(cy-2.558,3),(cy,4),(cy+2.558,3)]
 else:bands=[(cy-3.68,5),(cy,5),(cy+3.68,5)]
 for j in range(max(2,int((L-4.4)/1.085))):
  xx=left+1.83+j*1.085
  for yy,n in bands:row9(xx,yy,z+.033,n)
 deck(right-.107,cy,z+.017,.148,D-.71,st-.22,chalk)
 deck(right-1.26,cy,z+.039,2.23,min(7.81,D-.87),.161,granite)
 deck(right-2.363,cy,z+.198,.044,min(7.82,D-.87),.012,walkedge)
 deck(right-.23,cy,z+1.049,.141,6.04,1.638,frame9)
 for j in (-1,0,1):deck(right-.309,cy+j*1.985,z+1.096,.043,1.956,1.529,felt9)
 for sg in [-1,1]:deck(right-.396,cy+sg*2.71,z+1.09,.09,1.29,1.554,felt9)
 deck(right-.364,cy,z+1.029,.219,6.11,.047,pewter)
 x=right-1.461;y=cy+1.962
 deck(x,y,z+.205,.666,1.42,1.044,zinc)
 deck(x-.335,y,z+.489,.034,1.36,.531,pewter)
 box(x,y,z+1.232,.846,1.588,.069,desk9,.018)
 deck(x,y,z+1.31,.095,.181,.172,rubber)
 deck(x-.024,y,z+1.408,.084,.569,.321,rubber)
 deck(x-.089,y-.429,z+1.299,.08,.233,.056,under)
 pipe((x,y+.538,z+1.306),(x+.032,y+.537,z+1.662),.014,under,7)
 if mode in ('A','C'):
  deck(right-.584,cy-.544,z+2.892,.214,4.42,.181,rim)
  for q in [-2.13,2.13]:
   pipe((right-.56,cy-.544+q,z+2.91),(right-.56,cy-.544+q,z+st-.343),.023,rubber,7)
  if mode=='A':
   deck(right-.584,cy-.544,z+.852,.021,4.311,2.062,under)
   deck(right-.599,cy-.544,z+.915,.012,4.189,1.925,acoustic9)
   deck(right-.585,cy-.544,z+.832,.056,4.356,.046,frame9)
  pipe((right-4.7,cy-.544,z+st-.904),(right-4.7,cy-.544,z+st-.338),.03,nickel,9)
  box(right-4.7,cy-.544,z+st-1.06,.387,.504,.166,rim,.019)
  pipe((right-4.51,cy-.662,z+st-.988),(right-4.462,cy-.662,z+st-.988),.065,monitor9,12)
 if full:
  for j in range(5):
   yy=cy+(j-2)*.873
   deck(left+.133,yy,z+1.07,.105,.763,1.11,frame9)
   deck(left+.196,yy,z+1.09,.031,.703,1.068,acoustic9)
   deck(left+.221,yy,z+1.948,.021,.705,.139,teal)
   for k in range(9):deck(left+.222,yy,z+1.781-.064*k,.021,.599 if k%3 else .421,.018,pewter)
  for sg in (-1,1):
   for u in range(1,round(L/2)):
    deck(left+2*u,cy+sg*(D/2-.56),z+.993,.034,.048,.33,pewter)
   pipe((left+.091,cy+sg*(D/2-.56),z+1.301),(right-.093,cy+sg*(D/2-.56),z+1.301),.024,nickel,9)
 deck(cx,cy,z+st-.383,L-.12,D-.53,.136,acoustic9)
 for k in range(4):
  for l in range(3):
   xx=left+L*(k+.56)/4;yy=cy+(l-1)*D*.285
   deck(xx,yy,z+st-.414,1.211,.61,.034,zinc)
   deck(xx,yy,z+st-.419,1.134,.546,.018,led9)
 if not full:return
 for k in range(1,round(L/.609)):
  deck(left+.609*k,cy,z+st-.389,.013,D-.49,.016,pewter)
 for k in range(1,round((D-.46)/.609)):deck(cx,y0+.249+k*.609,z+st-.391,L-.16,.015,.017,pewter)
 for a0 in (-1,1):
  xx=left+L*.551;yy=cy+a0*D*.31
  panel9(xx,yy,z+2.456,1.553,.929)
  for dd in [-.285,.285]:pipe((xx+.081,yy+dd,z+3.02),(xx+.081,yy+dd,z+st-.36),.019,frame9,8)
  deck(xx+.078,yy,z+2.936,.139,.687,.12,frame9)
  for xf in (.26,.73):
   xx=left+xf*L;yy=cy+a0*D*.174
   pipe((xx,yy,z+st-.4),(xx,yy,z+st-.849),.025,pewter,8)
   pipe((xx,yy,z+st-.92),(xx,yy,z+st-.794),.143,zinc,16)
   for ang in [0,2*pi/3,4*pi/3]:
    deck(xx+.417*cos(ang),yy+.417*sin(ang),z+st-.888,.69,.116,.019,zinc,ang)
  deck(right-.27,cy+a0*3.416,z+2.243,.26,.36,.539,under)
  for h1 in [.13,.367]:pipe((right-.413,cy+a0*3.416,z+2.243+h1),(right-.438,cy+a0*3.416,z+2.243+h1),.098,rubber,15)
 deck(right-.25,cy+1.875,z+2.927,.167,.931,.264,under)
 text3('10:28',right-.35,cy+1.875,z+3.059,.219,clock9,-pi/2)
 text3('中 南 大 学',x-.363,y,z+.78,.139,teal,-pi/2,2)
 # Corner trim and chalk tray
 for sg in [-1,1]:
  deck(cx,cy+sg*(D*.5-.449),z+.042,L,.067,.114,frame9)
  for h in (.779,3.23):deck(cx,cy+sg*(D*.5-.42),z+h,L,.11,.06,zinc)
 for j in range(4):deck(right-.419,cy-.84+j*.195,z+1.082,.016,.102,.018,chalk)
 for f in (.25,.76):
  for g in (-1,1):
   data=B.data.lights.new('教室面光','AREA');data.shape='RECTANGLE';data.energy=175;data.size=3.25;data.size_y=1.92
   data.color=rgb('fff6ea')[:3]
   o=obj('教室灯盘',data);o.location=left+L*f,cy+g*D*.24,z+st-.483;o.visible_glossy=False
def access9(xx,yy,z,side=1,opened=True):
 for sg in [-1,1]:
  deck(xx+sg*.711,yy,z,.089,.55,2.83,frame9)
  deck(xx+sg*.778,yy+side*.278,z,.041,.065,2.909,pewter)
 deck(xx,yy,z+2.762,1.536,.51,.114,frame9)
 deck(xx,yy,z+2.88,1.55,.321,.42,chalk)
 deck(xx,yy+.224*side,z+3.011,.72,.092,.211,teal)
 deck(xx,yy,z+.019,1.443,.799,.014,granite)
 angle=side*1.31 if opened else 0
 x=xx-.666+.654*cos(angle);y=yy+.654*sin(angle)
 for u,v,h,w,d,h2,m in [(0,0,.048,1.323,.071,.915,pewter),(0,0,2.373,1.328,.071,.357,pewter),(-.47,0,.96,.381,.071,1.42,pewter),(.47,0,.96,.381,.071,1.42,pewter),(0,0,.96,.56,.032,1.42,window9),(.487,-.093,1.11,.237,.078,.021,nickel)]:
  span(x,y,angle,u,v,z+h,w,d,h2,m)
def wing9(left,right,y0,y1,n,h,tag):
 width=right-left;D=y1-y0;midX=.5*(right+left);midY=.5*(y0+y1)
 base=2.03 if tag=='C' else .23;step=(h-base)/n
 rooms=round(width/14.93);w=width/rooms
 deck(midX,midY,base-.26,width,D,.269,stone)
 if tag=='C':
  for j in range(rooms*2+1):
   for yy in [y0+.43,midY,y1-.43]:deck(left+j*w*.5,yy,.02,.53,.57,2,cream)
 for j in range(n):
  z=base+j*step
  deck(midX,midY,z-.207,width,D,.229,terra9)
  for i in range(rooms):
   x=left+i*w
   deck(x+.041,midY,z,.142,D,step,chalk)
   for sg in [-1,1]:
    yy=midY+sg*(D/2-.21)
    for k in range(4):
     xx=x+(k+.5)*w/4
     deck(xx-w/8,yy,z,.48,.59,step,cream)
     if sg==1 and k==0:
      for side in [-1,1]:deck(xx+side*(w/16+.385),yy,z,w/8-.76,.419,3.22,chalk)
      access9(xx,yy,z,sg,i%3==1)
     else:
      deck(xx,yy,z,w/4,.447,.858,cream)
      if k!=2:deck(xx,yy,z+.827,w/4,.062,2.427,window9)
      else:
       for q in [-.297,.116,.391]:deck(xx+q*w/4,yy,z+.827,w/4*(.408 if q<0 else .226),.039,2.427,window9)
      for q in [-.276,0,.276]:deck(xx+w/4*q,yy,z+.81,.083,.171,2.46,zinc)
      for hh in [.82,2.631,3.21]:deck(xx,yy,z+hh,w/4,.162,.088,pewter)
      deck(xx,yy+sg*.226,z+.757,w/4,.261,.079,stone)
     deck(xx,yy,z+3.19,w/4,.44,step-3.19,cream)
   room9(x,x+w,y0,y1,z,step,tag,i==1 and j in (1,n-1))
  deck(right-.092,midY,z,.17,D,step,cream)
 roofline(midX,midY,width,D,h,cream)
 finish(tag+' 座 · 教室、独立课桌、门洞与走道')
terra9=tex(mat('教学用地砖','d5cabb',.43),'terrazzo_tiles',2.01,.37,.003)

