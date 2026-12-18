# Street-level details and material differentiation.
group('68 · 体育馆 / 金属遮阳、临街侧墙与架空平台')
for k in [-1,1]:
 for i in range(57):
  x=-397+40.9*k;y=382.66+1.906*i
  deck(x,y,.085,.59,.123,6.427,rim)
  deck(x,y,1.988,.41,1.91,.104,zinc)
  deck(x,y,4.162,.41,1.91,.104,zinc)
 for j in range(12):
  y=436+(j-5.5)*9.91
  for u in [-2.38,2.38]:
   x=-397+k*41.212
   deck(x,y+u,.21,.794,.501,6.416,stone)
   for n in range(6):deck(x,y+u,.46+n,.812,.512,.023,con)
  for t in range(9):
   v=t/9
   v1=(t+1)/9
   def rline(f,u):return (-397+k*(40.81+7.2*f),436+(j-5.5+u)*124.7*(.95+f*.05)/12,6.55+22.45*f)
   for u in (-.46,.46):pipe(rline(v,u),rline(v1,u),.069,zinc,6)
# Secondary hall · arcade columns and glazed clerestory shadow lines.
for i in range(7):
 x,y=coords2(-491.5,469.4,.352,-16.9+5.63*i,-33.702)
 deck(x,y,.041,.697,.971,6.689,stone,.352)
 for j in range(6):deck(x,y,.392+j,.724,1.012,.025,con,.352)
span(-491.5,469.4,.352,0,-33.611,6.074,37.956,2.592,.711,slab10)
for j in range(19):
 span(-491.5,469.4,.352,0,-36.555-j*.366,.072,34.294,.375,.162*(19-j),stone)
for x in [-14.18,0,14.18]:
 pipe((*coords2(-491.5,469.4,.352,x,-36.38),4.224),(*coords2(-491.5,469.4,.352,x,-43.181),1.273),.056,nickel)
finish('体育馆 · 下部横窗、板缝、外梯与副馆柱廊')
group('69 · 各学院 / 雨棚、竖向交通、门厅和石材细部')
# Axis from the clockwise outline; choose the longest unobstructed edge on the target side.
def academic10(key,name,loop,h,levels,heading,kind):
 area=sum(x*v-u*y for (x,y),(u,v) in zip(loop,loop[1:]))
 if area<0:loop=loop[::-1]
 options=[]
 for (x,y),(u,v) in zip(loop,loop[1:]):
  L=hypot(x-u,y-v);a=atan2(v-y,u-x)
  if L>14.4:options.append((L*(1.02+cos(a-heading)),(x+u)/2,(y+v)/2,L,a))
 if not options:return
 _,x,y,L,a=max(options)
 w=min(15.43,L*.411,8.54+kind*2.27)
 def draw(dx,v,z,w,d,h,m):span(x,y,a,dx,-v,z,w,d,h,m)
 def pt(dx,v,z):return (*coords2(x,y,a,dx,-v),z)
 # Entry and a sheltered recessed doorway. Depth kept within the apron.
 draw(0,1.17,.057,w+1.327,2.41,.254,granite)
 draw(0,1.18,.298,w+1.168,2.02,.138,slab10)
 draw(0,.75,.176,w,.48,4.58,under)
 for j in range(4):
  xx=(j-1.5)*(w-.78)/4
  draw(xx,1.019,.452,(w-.80)/4,.174,3.787,dark if j in [1,2] else blue)
  for dx in [-1,1]:
   draw(xx+dx*(w-.87)/8,1.143,.451,.088,.128,3.794,zinc)
   draw(xx+dx*.115,1.189,1.089,.039,.101,1.062,nickel)
  draw(xx,1.161,3.118,(w-.8)/4,.148,.114,pewter)
 draw(0,1.371,4.173,w+1.49,2.519,.242,skyglass if kind%2 else fascia9)
 draw(0,2.639,4.189,w+1.59,.17,.348,pewter)
 for j in range(ceil(w)+1):draw((j/ceil(w)-.5)*w,1.39,4.106,.066,2.456,.139,nickel)
 for sg in [-1,1]:
  if kind<3:pipe(pt(sg*w*.401,2.502,4.448),pt(sg*w*.401,.626,6.293),.035,nickel,7)
  else:draw(sg*w/2,1.878,.19,.539,.582,4.281,fascia9)
  draw(sg*(w+.61)/2,.941,.084,.564,1.07,4.55,fascia9)
  for j in range(6):draw(sg*(w+.61)/2,1.496,.531+j*.59,.589,.056,.019,pewter)
 if L>28:
  dx=(-1 if key%2 else 1)*L*.299
  draw(dx,.77,.17,4.25,.517,h-.243,frameBlack9)
  for j in range(4):
   draw(dx+(j-1.5)*1.217,1.16,.152,.144,.61,h-.253,zinc)
  for k in range(levels):
   z=.32+k*(h-.78)/levels
   draw(dx,1.106,z+1.781,4.213,.244,.119,pewter)
   draw(dx,1.109,z+.11,4.211,.243,.546,stone)
   if kind==3:
    for j in range(6):draw(dx,1.41,z+.675+j*.46,4.311,.443,.081,cream)
  for u in [-.418,.418]:pipe(pt(u*L,.761,.14),pt(u*L,.761,h-.137),.083,pewter,8)
 if key in (4,5,6,43,44,55,153,259,260,501):
  draw(0,.789,4.511,w+.411,.61,.969,fascia9)
  text3(name,*pt(0,1.147,5.01),min(.751,w/(len(name)+2)),frameBlack9,a,1)
 # Threshold, glazing beads, door closers and recessed lights.
 draw(0,1.649,.434,w*.467,.887,.016,frameBlack9)
 draw(0,2.133,.441,w+.37,.093,.009,rubber)
 for j in range(4):
  u=(j-1.5)*(w-.78)/4
  draw(u,1.176,.448,(w-.91)/4,.056,.169,pewter)
  draw(u,1.18,2.931,.296,.117,.083,nickel)
  draw(u,1.136,1.414,(w-.906)/4,.018,.061,cream)
  draw(u,1.819,4.071,.971,.089,.036,lampmat)
 for side in (-1,1):
  draw(side*(w+.61)/2,1.495,.191,.593,.088,.386,frameBlack9)
  draw(side*(w+.61)/2,1.546,2.91,.199,.118,.666,rubber)
  draw(side*(w+.61)/2,1.613,2.99,.148,.037,.509,lampmat)
  draw(side*w*.33,1.894,.432,.051,.693,.011,nickel)
 finish(name+' · 分格门厅、门把及外护构件')
directions={4:pi/2,5:pi,6:pi,43:pi+.38,44:pi+.38,55:pi+.38,153:pi+.38,259:pi,260:pi,501:pi+.38,52:pi,57:0,106:pi,110:0,111:pi/2,129:0,152:pi,154:0,155:pi,241:0,243:pi,244:0}
for key,name,poly,lv,style,ht in plan['buildings']:
 if key in directions:academic10(key,name,poly[0][0],ht,lv,directions[key],1+key%3)
