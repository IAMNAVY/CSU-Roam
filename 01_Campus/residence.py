# West residential works. Block numbers are used for the scheme relationships only.
# Heights show different plausible assembly stages, not a survey of construction progress.
dorm9=[[1,-499,32,77,8],[2,-499,-19,76,8],[3,-499,-83,76,7],[4,-390,32,76,8],[5,-390,-19,76,7],[6,-390,-83,76,6],[7,-477,-175,70,4],[8,-389,-175,64,6],[9,-441,-219,63,3],[10,-373,-219,55,5],[11,-388,-258,67,4],[12,-442,-51,43,2]]
scrim9=mat('安全网 · 墨绿','426f61',.76)
plaster9=tex(mat('宿舍楼 · 砂岩浅灰','cdc8bc'),'white_plaster_02',2.7,.44,.003)
facade9=grain(mat('宿舍楼 · 深色面砖','726c63'),6,.003,.61,(1,1,7))
for number,x,y,w,levels in dorm9:
 if number==12:continue
 group(f'61 · 宿舍方案 {number:02} / 位置暂定')
 st=3.62;d=17.1
 bays=round(w/3.94);pitch=(w-.74)/bays
 clad={1:6,2:7,3:4,4:7,5:5,6:3,7:0,8:3,9:0,10:2,11:1}[number]
 H9=levels*st+.45
 deck(x,y,.158,w+2,d+2,.106,worn)
 for k in range(levels+1):
  deck(x,y,.239+k*st,w,17.11,.206,con if k else sandbed)
  for sg in [-1,1]:
   deck(x,y+sg*7.524,.061+k*st,w,.346,.255,con)
   deck(x,y+sg*1.57,.101+k*st,w,.241,.211,con)
 for sg in (-1,1):
  for i in range(bays+1):
   xx=x-w*.5+.37+i*pitch
   for v in ([7.54,1.52] if i%2==0 or i==bays else [7.54]):
    deck(xx,y+v*sg,.208,.43,.413,H9-.22,con)
   if i%2==0:
    for j in range(4):
     if levels<8:deck(xx+.21*(j//2)-.096,y+7.54*sg+.211*(j%2)-.105,H9,.022,.022,1.11,deepred)
  for k in range(levels):
   z=.443+k*st
   if k<clad:
    deck(x,y+sg*8.499,z-.207,w,.235,.417,plaster9)
    deck(x,y+sg*8.631,z+.18,w,.241,.103,zinc)
    for i in range(bays):
     xx=x-w*.5+.37+(i+.5)*pitch
     if k==0 and abs(xx-x)<4.41:
      deck(xx,y+sg*6.94,z,pitch,.154,3.4,dark)
      for u in (-.85,0,.85):deck(xx+u,y+sg*7.057,z,.071,.085,3.3,pewter)
      continue
     if number==1 and k==1 and sg==-1 and i==bays//2:
      sample23=xx
     else:
      deck(xx,y+sg*6.54,z,pitch,.24,3.54,facade9)
      deck(xx+.2,y+sg*6.719,z+.21,pitch*.718,.116,2.87,pick([blue,milk,dark,slate]))
      deck(xx+.2,y+sg*6.856,z+.19,.09,.102,2.93,zinc)
      deck(xx+.2,y+sg*6.833,z+2.38,pitch*.731,.12,.079,pewter)
     deck(xx-pitch*.5,y+sg*7.56,z,.23,2.04,3.5,plaster9 if i%3!=2 else facade9)
     deck(xx-pitch*.5+.48,y+sg*8.237,z,.741,.421,3.44,facade9)
     for v in range(10):deck(xx-pitch*.5+.48,y+sg*8.483,z+.36+v*.182,.708,.121,.074,pewter)
     deck(xx+.426,y+sg*8.307,z+.198,pitch-.8,.074,.159,zinc)
     deck(xx+.426,y+sg*8.307,z+1.123,pitch-.8,.077,.062,rubber)
     for kk in range(12):deck(xx+.426+(kk-5.5)*(pitch-.84)/12,y+sg*8.313,z+.255,.034,.041,.883,rubber)
     if i%4==0:pipe((xx-pitch*.5+.112,y+sg*8.62,z),(xx-pitch*.5+.112,y+sg*8.62,z+st),.062,zinc,7)
   else:
    for i in range(bays+1):
     xx=x-w*.5+.37+i*pitch
     deck(xx,y+sg*8.78,z-.28,.074,.071,st+.21,zinc)
     if i%2==0 and i+2<=bays:
      pipe((xx,y+sg*8.86,z),(xx+2*pitch,y+sg*8.86,z+3.42),.041,pewter,6)
      pipe((xx,y+sg*8.86,z+3.42),(xx+2*pitch,y+sg*8.86,z),.041,pewter,6)
    if k<levels-1 and (k+number)%3!=0:deck(x,y+sg*8.688,z+.19,w,.047,3.19,scrim9)
    for ht in [.17,1.21,2.11]:deck(x,y+sg*8.82,z+ht,w,.101,.118,safety if ht==.17 else zinc)
  rail((x-w*.5,y+sg*8.41),(x+w*.5,y+sg*8.41),H9,1.09)
  ex=x+w*.5*sg
  if clad:
   deck(ex,y,.38,.29,17.11,st*clad,plaster9)
   deck(ex+.252*sg,y,.384,.337,5.64,st*clad,facade9)
   for k in range(clad):
    deck(ex+.447*sg,y,.91+k*st,.125,3.48,2.64,blue)
    for j in (-1,0,1):deck(ex+.533*sg,y+1.02*j,.96+k*st,.104,.083,2.59,zinc)
    deck(ex+.199*sg,y,.68+k*st,.108,17.02,.06,con)
  if levels==8:
   deck(x+sg*(w*.5-4.7),y,H9,8.74,6.64,2.87,plaster9)
   deck(x+sg*(w*.5-4.7),y,H9+2.87,9.12,7.21,.24,walkedge)
   deck(x,y+sg*8.48,H9,w,.241,.842,plaster9)
 # Access and lift, kept inside the site fence.
 if clad:
  deck(x,y-8.77,3.562,10.14,4.37,.39,stone)
  for j in range(3):deck(x,y-9.41-j*.451,.15,10.4,.461,.31-.093*j,granite)
  for u in [-4.36,4.36]:deck(x+u,y-10.37,.177,.39,.42,3.398,plaster9)
 if levels<8:
  xx=x+.271*w
  for dx in [-.579,.579]:
   for dy in [-.46,.46]:deck(xx+dx,y-9.617+dy,.19,.085,.085,H9+1.62,safety)
  for i in range(int(H9)):
   deck(xx,y-10.064,.167+i,1.24,.065,.078,safety)
   pipe((xx-.56,y-10.084,.198+i),(xx+.56,y-10.084,1.18+i),.036,safety,5)
  deck(xx+1.61,y-9.59,H9*.59,2.12,1.78,2.15,deepred)
  deck(xx+1.61,y-10.49,H9*.59+.98,1.74,.055,.91,under)
 for ob in finish('宿舍楼 · 现浇楼板、阳台、竖井与临边防护'):
  ob['位置及进度']='按地块与规划效果推定，楼号用于表达连接关系'
  ob['设计地上层数']=8
group('62 · 宿舍区 / 学生服务、公共活动室与空中联系')
for x,y,a,w in [(-431.5,-175,0,21),(-405,-219,0,9),(-395,-197,pi/2,27)]:
 for j in (0,1):
  z=.415+j*3.62
  span(x,y,a,0,0,z-.22,w+.53,6.71,.281,stone)
  span(x,y,a,0,0,z+3.32,w+.53,6.71,.317,plaster9)
  for sg in [-1,1]:
   span(x,y,a,0,3.19*sg,z,w,.09,3.36,blue)
   span(x,y,a,0,3.28*sg,z+2.45,w,.13,.085,zinc)
   n=max(4,round(w/1.415))
   for i in range(n+1):span(x,y,a,w*(i/n-.5),3.22*sg,z,.144,.36,3.216,plaster9)
   for i in (-1,1):span(x,y,a,i*w*.32,3.19*sg,z,.453,.511,3.401,stone)
for k in range(2):
 z=.362+4.35*k;w=43-k*5.4
 deck(-442,-51,z-.21,w,18,.266,con)
 deck(-442,-51,z,w-.97,16.34,4.1,blue)
 for sg in [-1,1]:
  for j in range(24):
   deck(-442+(j-11.5)*(w-.77)/24,-51+sg*8.307,z,.132,.372,4.16,pewter)
  deck(-442,-51+sg*8.83,z+3.84,w+.43,.735,.51,plaster9)
 deck(-442,-51,z+4.137,w,18,.246,cap if k else pathstone)
for x in [-461,-451,-433,-423]:deck(x,-60.16,.18,.491,.466,4.373,plaster9)
deck(-442,-60.33,3.918,42.73,3.571,.38,rim)
deck(-442,-63.12,.15,49,5.433,.205,pathstone)
for x,y,w,h in [(-444,8,189,6.16),(-444,-36,187,5.67),(-443,-67,186,5.161),(-443,-103,179,6),(-437,-5,5,63),(-345,-28,5,149),(-541,-24,5,156),(-474,-197,41,6),(-424,-196,45,5),(-367,-196,38,6),(-383,-240,71,5),(-342,-220,4.91,102)]:
 deck(x,y,.151,w,h,.025,worn)
finish('服务中心 · 退台、雨棚及宿舍连廊示意')

group('63 · 校区西南角 / 弧形路外施工区')
# The southwest site is OUTSIDE the bend. Its outline is provisional.
yard9=[(-517,-184),(-502,-184),(-500,-189),(-483,-189),(-482,-219),(-496,-215),(-517,-184)]
chunk([yard9],.151,.185,sandbed)
for x,y,w in [(-502,-196,7.7),(-496,-202,8.2),(-490,-208,7.6)]:
 for j in range(6):
  for k in range(3):
   pipe((x-w*.5,y+.23*j,.29+.19*k),(x+w*.5,y+.23*j,.29+.19*k),.099,deepred,9)
 for dx in [-2.73,2.73]:deck(x+dx,y+.566,.195,.166,1.89,.127,ochre)
for x,y in [(-509,-190),(-500,-192),(-489,-193),(-485,-200),(-484,-211)]:
 for i in range(3):
  for j in range(7):deck(x+i*.931,y,.19+j*.13,.863,1.73,.124,stone if j!=1 else con)
for x,y in [(-505,-161),(-493,-161),(-481,-161)]:
 deck(x,y,.19,10.26,5.33,3.14,rim)
 deck(x,y,3.33,10.64,5.98,.184,navy)
 for u in (-4.9,-2,2,4.9):deck(x+u,y-2.71,.187,.13,.181,3.19,navy)
 for u in (-3.37,3.37):deck(x+u,y-2.732,1.22,1.81,.136,1.393,blue)
 deck(x,y-2.72,.196,1.202,.181,2.36,pewter)
for j in range(12):
 x=-483+j*2.27
 deck(x,-204.6,.183,2.041,.34,.68,con)
 for k in (-1,1):deck(x+.611*k,-204.793,.281,.216,.054,.491,safety)
for x,y in [(-463,-215),(-474,-190),(-501,-190),(-463,-203),(-425,-207)]:
 pipe((x,y,.153),(x,y,4.275),.063,pewter,8)
 deck(x,y,4.181,.67,.29,.414,grate)
 deck(x,y-.167,4.213,.572,.085,.351,lampmat)
for ob in finish('钢管堆场、材料托盘、移动板房、隔离墩与工灯'):ob.location=(-56,-106,0)
chunk([swOutline],.014,.151,soil)
for p,q in zip(swOutline,swOutline[1:]):
 L=hypot(q[0]-p[0],q[1]-p[1]);a=atan2(q[1]-p[1],q[0]-p[0])
 parts=[(0,L)] if p!=swOutline[2] else [(0,19),(29,L)]
 for lo,hi in parts:
  for z,d,h,m in [(.048,.254,.374,con),(.41,.11,1.82,fence),(2.26,.172,.111,zinc)]:
   span(*p,a,(lo+hi)/2,0,z,hi-lo,d,h,m)
  for j in range(ceil((hi-lo)/2.83)+1):
   span(*p,a,lo+(hi-lo)*j/ceil((hi-lo)/2.83),0,.11,.142,.168,2.31,pewter)
 if len(parts)==2:
  span(*p,a,24,0,5.36,11.007,.707,.88,navy)
  for xx in [19,29]:span(*p,a,xx,0,.162,.714,.704,5.472,navy)
  Xs,Ys=coords2(*p,a,24,0)
  span(Xs,Ys,a,0,-2.56,.121,9.744,14.49,.067,worn)
  span(Xs,Ys,a,0,13.062,.063,9.753,17.096,.122,worn)
  span(Xs,Ys,a,0,-20.33,.153,8.76,22.42,.041,worn)
  pts=[]
  for j in range(9):
   u=(j-4)*1.219;end=23.292-.118*u+.022*u*u
   for vv,zz in [(21.53,.185),(end-.22,.182),(end+.113,.127)]:pts.append((*coords2(Xs,Ys,a,u,vv),zz))
  mesh(pts,[(j,j+3,j+4,j+1) for j in range(24) if j%3!=2],worn)
  for sg in [-1,1]:
   for i in range(14):span(Xs,Ys,a,sg*4.984,.72+1.5*i,.061,.197,1.481,.176,walkedge)
   for k in range(7):
    span(Xs,Ys,a,sg*5.009,0,.442+k*.63,.751,.752,.196,safety)
   for v in (6.11,13.31,20.23):
    px,py=coords2(Xs,Ys,a,sg*4.511,v)
    pipe((px,py,.185),(px,py,.844),.222,scarlet,10,.048)
    pipe((px,py,.53),(px,py,.642),.144,rim,10,.112)
  for i in range(48):span(Xs,Ys,a,(i-23.5)*.192,-7.72,.277,.052,.468,.028,pewter)
  for j in range(3):
   span(Xs,Ys,a,0,18.27+.323*j,.186,8.972,.106,.012,safety)
  span(Xs,Ys,a,0,15.58,.186,8.94,.331,.012,grate)
  for j in range(63):span(Xs,Ys,a,(j-31)*.141,15.58,.196,.024,.323,.012,pewter)
  for j in [-1,1]:
   span(Xs,Ys,a,j*6.594,-1.77,.161,2.13,3.628,2.941,rim)
   span(Xs,Ys,a,j*6.594,.091,1.328,1.827,.087,1.3,blue)
   span(Xs,Ys,a,j*6.594,.171,1.278,1.923,.234,.084,pewter)
   span(Xs,Ys,a,j*6.594,-1.718,3.089,2.397,4.388,.221,navy)
  # Hardstanding and a parked site tipper.
  span(Xs,Ys,a,0,-32.41,.151,17.482,10.436,.062,sandbed)
  span(Xs,Ys,a,-2.169,-26,.799,2.243,7.629,.431,grate)
  span(Xs,Ys,a,-2.169,-23.32,1.163,2.411,2.386,1.988,safety)
  span(Xs,Ys,a,-2.169,-22.091,2.024,2.144,.134,1.026,blue)
  span(Xs,Ys,a,-2.169,-22.026,1.239,1.383,.101,.448,rubber)
  span(Xs,Ys,a,-2.169,-27.216,1.213,2.501,5.351,.249,ochre)
  for sg in [-1,1]:
   span(Xs,Ys,a,-2.169+sg*1.181,-27.216,1.39,.138,5.352,1.361,ochre)
   span(Xs,Ys,a,-2.169+sg*.874,-22.051,1.277,.382,.134,.211,letter)
   for j in range(6):span(Xs,Ys,a,-2.169+sg*1.282,-29.611+j*.959,1.33,.123,.119,1.477,deepred)
   for v in [-23.14,-27.311,-28.635]:
    pipe((*coords2(Xs,Ys,a,-2.169+sg*1.306,v),.766),(*coords2(Xs,Ys,a,-2.169+sg*.86,v),.766),.556,rubber,16)
    pipe((*coords2(Xs,Ys,a,-2.169+sg*1.322,v),.766),(*coords2(Xs,Ys,a,-2.169+sg*1.25,v),.766),.299,nickel,16)
  span(Xs,Ys,a,0,-7.72,.193,9.745,.492,.086,grate)
for x,y,w,d in [(-585,-214,32,17),(-571,-247,42,16),(-483,-312,24,18)]:
 deck(x,y,.154,w+1.27,d+.8,.132,con)
 for k in range(2):
  deck(x,y,.279+3.5*k,w,d,.187,con)
  n=round(w/4.09)
  for j in range(n+1):
   xx=x+(j/n-.5)*(w-.53)
   for v in [-d*.45,0,d*.45]:
    deck(xx,y+v,.465+3.5*k,.452,.459,3.338 if k==0 else 1.587,con)
    if k:
     for sg in [-1,1]:deck(xx+sg*.154,y+v,5.42,.031,.032,1.74,deepred)
  for sg in [-1,1]:
   deck(x,y+sg*d*.485,.407+k*3.5,w,.189,.147,safety)
   rail((x-w/2,y+sg*d*.48),(x+w/2,y+sg*d*.48),.489+k*3.5)
 for sg in [-1,1]:
  for j in range(1,5):deck(x,y+sg*d*.47,.526+.82*j,w,.09,.116,pewter)
  for j in range(0,int(w)-1,3):
   xx=x-w/2+j
   pipe((xx,y+sg*d*.47,.38),(xx+3,y+sg*d*.47,3.9),.048,zinc,5)
crane(-576,-231,23.6,-.37)
for x,y in [(-560,-271),(-547,-275),(-533,-278),(-499,-295)]:
 for i in range(9):
  drop(x+R(-5,5),y+R(-3,3),.161,R(2.48,3.992),R(1.71,3.337),R(.57,1.61),soil,12,6)
for ob in finish('西南角 · 弧形路外侧的独立工地、进场口与结构施工'):
 ob['定位']='用户确认在弧形路外侧。边界和施工内容为示意。'
