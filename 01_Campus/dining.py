# The refectory. Camera references food19-0, food19-8 and route at 03:52.
# North arcade and east return are modelled from the photograph. Rear bays inferred.
def refectory17():
 group('B287 · 潇湘一食堂')
 joint=mat('石板阴缝','736e64',.74)
 basalt=tex(mat('食堂 · 火烧面深灰石','45484b'), 'concrete_wall_004',3,.23,.003)
 limestone=tex(mat('食堂 · 浅米色分格石板','d2c8b6'), 'concrete_wall_004',4,.13,.0015)
 anod=mat('香槟氧化铝','696359',.31,.64)
 tint=pane('食堂 · 净白橱窗','edf6f8',.135,.081)
 clear=pane('扶梯夹胶','d0e7e4',.18,.092)
 vision=pane('食堂 · 隔热幕墙','92b2ba',.254,.092)
 oak=grain(mat('餐厅 · 白橡木','bea07c'),6,.001,.41,(6,6,.16))
 porcelain=mat('米白人造石台面','eae1cf',.26)
 claret=mat('餐椅 · 棕红','923e2c',.38)
 light17=mat('餐厅灯带','fffadf',.29,0,'fff0d0',6.8)
 def panel(x,y,w,z,h,ang=0,m=limestone,mod=1.38,row=.79):
  nx,ny=round(w/mod),round(h/row)
  span(x,y,ang,0,-.18,z,w,.27,h,joint)
  for j in range(ny):
   for k in range(nx):
    span(x,y,ang,w*((k+.5)/nx-.5),-.029,z+j*h/ny,w/nx-.014,.064,h/ny-.013,m)
 def pier(x,y,h,b=1.08):
  box(x,y,.28,b-.04,b-.04,h-.28,joint,.015)
  for j in range(round(h/.82)):
   dh=(h-.28)/round(h/.82)
   box(x,y,.28+dh*j,b,b,dh-.014,limestone,.015)
  box(x,y,.27,b+.05,b+.05,.22,basalt,.017)
 # Stepped rear envelope
 for x,y,w,d in [(-49,-207.25,54,25.5),(-45,-191.25,62,6.5)]:
  deck(x,y,.1,w,d,23.12,under)
 for l in [(-76,-220,-22,-220),(-22,-220,-22,-194.5),(-22,-194.5,-14,-194.5),(-76,-185,-76,-220)]:
  front(*l,23.9,5,6,limestone)
 for x,y,w,d in [(-49,-207.25,54,25.5),(-45,-175.1,62,38.8)]:
  roofline(x,y,w,d,23.19,limestone)
 for x in (-64,-47,-29):
  deck(x,-202,23.17,7.3,4.3,2.2,limestone)
  deck(x,-202,25.37,7.66,4.68,.17,zinc)
  for j in range(9):deck(x,-199.8,23.6+j*.151,4,.19,.081,rubber)
  for j in range(4):
   y=-169-j*4.6
   deck(x,y,23.19,4.11,2.42,1.08,pewter)
   for u in (-1,1):
    tube(x+u,y,24.24,24.39,.8,under)
    for k in range(9):deck(x+u,y+(k-4)*.16,24.4,1.49,.051,.032,nickel)
 # Behind the curtain wall leave a shallow reveal for shadow and operable lights.
 deck(-37.5,-172.85,9.18,36,30.2,13.78,under)
 deck(-16.63,-175.31,9.18,5.74,25.79,13.78,under)
 # Return dining galleries. Furniture and lighting behind the visible bays are illustrative.
 for k,z in enumerate((9.86,14.09,18.24)):
  deck(-34.26,-154.32,z-.23,40.95,6.92,.232,porcelain)
  deck(-16.65,-160.07,z-.23,5.71,4.6,.232,porcelain)
  deck(-34.26,-154.32,z+3.819,40.95,6.92,.082,rim)
  for j in range(10):
   x=-52.61+j*4.039
   deck(x,-155.74,z,.548,.585,3.825,oak)
   deck(x,-155.74,z,.59,.625,.155,basalt)
   deck(x,-154.81,z+3.72,2.651,.085,.104,light17)
   deck(x,-151.72,z+.942,3.971,.594,.081,oak)
   for dx in (-1.56,1.56):deck(x+dx,-151.71,z,.107,.411,.942,anod)
   for i in range(3):
    u=x+(i-1)*1.184
    y=-152.4-.08*((i+j*7+k)%3)
    if (i+4*j+3*k)%7:
     tube(u,y,z,z+.064,.223,anod)
     tube(u,y,z,z+.626,.046,anod)
     tube(u,y,z+.625,z+.696,.232,claret if (j+k)%3 else oak)
     deck(u,y-.21,z+.673,.394,.054,.293,oak)
    if i!=1:
     tube(u,-151.76,z+2.48,z+3.823,.012,anod)
     tube(u,-151.76,z+2.33,z+2.49,.136,anod)
     tube(u,-151.76,z+2.289,z+2.333,.122,light17)
   if j%2==1:bounceB('食堂 · 窗边灯带',x,-153.27,z+3.55,219,4.51,2.139,'ffe3bf')
 deck(-65.5,-172,4.36,20.8,32,18.72,under)
 deck(-65.55,-171.5,.18,20.86,33,4.24,basalt)
 def curtainwall(x,y,w,n,a):
  def part(u,d,z,b,t,h,m):span(x,y,a,u,d,z,b,t,h,m)
  pw=w/n;ph=1.283
  for j in range(10):
   z=9.86+j*ph
   part(w/2,.067,z,w,.096,.042,frameBlack9)
   for i in range(n):
    u=(i+.5)*pw
    m=vision if j not in (3,6) else dark
    part(u,.016,z+.017,pw-.013,.054,ph-.029,m)
    if j in (1,5) and i%3!=1:
     tip=.313 if (i*3+7*j+n)%11<2 else .066
     pt=lambda d,k,Z:(*coords2(x,y,a,u+d,k),Z)
     half=pw*.463
     p=[pt(v*half,t,z+dz) for v,t,dz in [(-1,tip,.06),(-1,.075,ph-.031),(1,.075,ph-.031),(1,tip,.06)]]
     mesh(p,[(0,1,2,3)],blue if tip>.1 else m)
     path(p+[p[0]],.026,frameBlack9,5)
  for k in range(n+1):part(k*pw,.079,9.84,.047,.127,12.88,frameBlack9)
  for z in (9.82,22.66):part(w*.5,.048,z,w,.18,.114,anod)
 curtainwall(-54.6,-150.83,40.8,29,0)
 curtainwall(-13.8,-150.83,11.6,8,-pi/2)
 for z,h in [(8.95,.91),(22.68,1.06)]:
  for x,y,w,d in [(-34.5,-153.46,43,6.5),(-14.19,-172.55,2.38,43.6)]:
   deck(x,y,z,w,d,h,limestone)
  panel(-34.5,-150.15,43,z,h,0,limestone,1.34,.53)
  panel(-12.95,-172.24,44.2,z,h,-pi/2,limestone,1.34,.53)
 deck(-34.7,-155.25,8.77,42.11,9.54,.184,con)
 deck(-34.7,-155.22,8.714,41.91,9.32,.058,rim)
 for j in range(29):deck(-54.62+j*1.43,-155.21,8.689,.017,9.265,.026,pewter)
 # Slot windows with deep stone reveals wrapping the northwest corner and the east wall.
 def slots(x,y,a,count,step,glass,z,h):
  for j in range(count):
   def part(dx,dy,Z,w,d,H,m):span(x,y,a,dx+(j+.5)*step,dy,Z,w,d,H,m)
   part(0,-.352,z,step,.34,h,basalt)
   part(0,-.147,z,glass,.119,h,dark)
   for side in [-1,1]:part(side*(step+glass)/4,.041,z,(step-glass)/2-.009,.52,h,limestone)
   for k in range(round(h/4)):
    Z=z+h*k/round(h/4)
    part(0,.03,Z,glass,.37,.57,limestone)
    part(0,-.03,Z+1.4,glass,.112,.074,pewter)
    if glass>1.14:part(0,-.022,Z+.54,.073,.12,h/round(h/4)-.54,anod)
   for k in range(1,round(h/.88)):
    for side in [-1,1]:part(side*(step+glass)/4,.304,z+h*k/round(h/.88),(step-glass)/2,.018,.013,joint)
 slots(-75.93,-155,0,7,2.951,1.05,4.36,18.52)
 slots(-76.09,-185,pi/2,10,3,1.29,4.36,18.52)
 slots(-13.66,-162.44,-pi/2,7,3.24,1.37,9.65,13.09)
 slots(-13.66,-185.12,-pi/2,3,3.08,1.3,4.38,18.4)
 panel(-65.7,-155.02,20.79,22.89,.96)
 panel(-76.15,-170,30,22.89,.96,pi/2)
 panel(-55.3,-153.01,5.87,8.93,14.81,-pi/2)
 deck(-55.17,-152.55,8.97,1.12,4.77,14.78,limestone)
 deck(-15.26,-176.8,.11,3.2,34.55,8.89,basalt)
 panel(-13.54,-172.58,25.98,.19,8.81,-pi/2,basalt)
 panel(-15.29,-159.57,3.38,.19,8.65,0,basalt)
 for j in range(5):
  y=-166-j*3.69
  deck(-13.45,y,.29,.31,1.69,6.48,dark)
  deck(-13.23,y,.29,.27,.075,6.48,pewter)
  for z in [2.9,4.4]:deck(-13.22,y,z,.19,1.7,.118,zinc)
 for j in range(8):
  y=-157.5-j*3.43
  deck(-76.13,y,.31,.21,2.37,3.45,blue)
  deck(-76.27,y,.31,.087,.11,3.45,nickel)
 deck(-78,-163,3.83,4.43,8.45,.28,limestone)
 for y in (-159.16,-166.84):pier(-79.8,y,3.84,.41)
 finish('一食堂 · 开扇、转角玻璃肋与石材分缝')
 # Continuous paving and split mezzanine
 deck(-44.21,-148.04,.132,64.2,12.92,.156,granite)
 for j in range(15):deck(-74+4.26*j,-148,.288,.157,12.8,.014,basalt)
 for j in range(4):deck(-44.21,-142.4-j*2.67,.289,64.1,.114,.015,basalt)
 for j in range(3):
  deck(-40.88,-147.53-j*.413,.28,26.86,.425,.146*(j+1),granite)
  deck(-40.88,-147.72-j*.413,.404+j*.146,26.86,.044,.029,limestone)
 deck(-41,-153.79,.246,27.2,10.55,.472,plaza)
 deck(-21.96,-155,.156,13.5,9.5,.156,granite)
 deck(-36,-174,.064,39.15,29,.654,granite)
 deck(-36,-173.9,4.53,39.24,29,.421,limestone)
 deck(-36,-174,8.755,39.27,29,.39,stone)
 deck(-40.61,-154.66,4.51,26.32,9.41,.437,limestone)
 deck(-40.59,-150.34,4.33,26.42,1.16,.26,limestone)
 deck(-40.5,-149.36,4.28,24.4,2.04,.463,limestone)
 for x in (-15.01,-22.88,-30.76,-38.63,-46.51,-54.37):pier(x,-151.83,8.78,1.21)
 for x in [-51.9,-44.25,-36.58,-28.91]:pier(x,-148.94,4.35,.827)
 rail((-52.6,-148.5),(-28.44,-148.5),4.75,1.06,1.31)
 rail((-27.54,-150.21),(-27.54,-153.37),4.96)
 rail((-27.54,-157.46),(-27.54,-159.14),4.96)
 for z in [.718,4.95]:
  for j in range(26):
   x=-55.48+(j+.5)*1.5
   deck(x,-159.49,z,.072,.14,3.78,anod)
   deck(x+.75,-159.49,z+2.89,1.49,.15,.084,anod)
   if j not in (6,7,12,13,16,17):
    deck(x+.75,-159.49,z,1.46,.037,3.77,tint)
    deck(x+.75,-159.49,z,1.49,.163,.179,anod)
    deck(x+.75,-159.459,z+1.086,1.49,.035,.101,rim)
   else:
    deck(x+.75,-159.49,z+2.941,1.45,.049,.85,tint)
    a=pi*.42 if j%2==0 else -pi*.42
    xx=x if j%2==0 else x+1.5
    for d,h in [(.037,.097),(2.76,.124)]:span(xx,-159.49,a,.728 if j%2==0 else -.728,0,z+d,1.46,.113,h,anod)
    span(xx,-159.49,a,.728 if j%2==0 else -.728,0,z+.13,1.43,.026,2.63,tint)
    tube(*coords2(xx,-159.49,a,1.28 if j%2==0 else -1.28,.053),z+.82,z+1.85,.028,nickel)
 for j in range(9):
  for y in (-153.18,-158.33):
   x=-52.3+j*4.49
   for z in ([4.5,8.69] if x<-28 else [8.69]):
    tube(x,y,z-.061,z,.136,anod)
    tube(x,y,z-.072,z-.061,.104,light17)
 for x in (-45,-31,-21):bounceB('食堂 · 门廊洗墙',x,-156,8.55,280,6,4,'fff1d4')
 # Inclined escalator pair with stepped tread nosings and tangent return bends
 for y in [-154.54,-156.34]:
  x=-18.77
  for j in range(26):
   z=.312+4.639*(j+1)/26
   deck(x-j*.34,y,max(.245,z-.86),.349,1.32,min(.86,z-.245),pewter)
   deck(x-j*.34,y,z-.06,.344,1.31,.061,rubber)
   deck(x-j*.34+.142,y,z-.019,.052,1.32,.023,amber)
  deck(-17.66,y,.276,1.98,1.52,.052,nickel)
  deck(-28.29,y,4.941,1.65,1.52,.043,nickel)
  for sg in [-1,1]:
   v=y+sg*.725
   pts=[(-17.93,v,.322),(-18.55,v,.322),(-27.49,v,4.961),(-28.36,v,4.961)]
   for d0,d1,m in [(-.76,.26,anod),(.26,1.041,clear)]:
    for p,q in zip(pts,pts[1:]):
     mesh([(X,Y,max(.24,Z+dz)) for (X,Y,Z),dz in [(p,d0),(q,d0),(q,d1),(p,d1)]],[(0,1,2,3),(3,2,1,0)],m)
   belt=[(-17.93+.428*sin(t),v,.94-.428*cos(t)) for t in np.linspace(0,pi,11)]
   belt.extend([(u,v,w+1.045) for u,v,w in pts[1:3]])
   belt.extend([(-28.36-.428*sin(t),v,5.578+.428*cos(t)) for t in np.linspace(0,pi,11)])
   path(belt,.053,under,9)
   for dz in [.231,.315]:path([(u,v,w+dz) for u,v,w in pts],.049,nickel,7)
 finish('一食堂 · 柱廊、门扇、双扶梯和平台')
 # Dining room at the entrance. Preserve clear circulation along the outer doors.
 for level in [0,1]:
  z=(.718,4.951)[level];h=(4.53,8.755)[level]
  for i in range(5):
   x=-51+i*7.55
   for j in range(3):
    y=-164.86-j*8.12
    box(x,y,z,.96,1.14,h-z,oak,.027)
    deck(x,y,z,.99,1.16,.146,anod)
    for sg in (-1,1):
     for k in range(6):deck(x+sg*.487,y-.425+k*.17,z+.164,.017,.014,h-z-.181,joint)
    deck(x,y+2.91,h-.125,7.21,.136,.08,light17)
    deck(x,y+.99,h-.191,1.01,1.08,.192,rim)
    for k in range(7):deck(x,y+.68+k*.099,h-.197,.82,.051,.025,rubber)
    if j<2:bounceB('食堂 · 嵌灯',x,y,h-.27,487,5.6,5.3,'fff2dc')
   for j in range(10):
    y=-162-j*2.76
    for dx in (-2.16,2.16):tube(x+dx,y,h-.054,h,.112,light17)
  deck(-35.94,-187.93,z,39.04,.52,h-z,oak)
  for j in range(24):deck(-35.86,-160.44-1.13*j,h-.068,38.88,.042,.068,anod)
  for i in range(4):
   for col in (1,2):
    x=-51+7.55*i+col*2.54
    for j in range(7):
     y=-165.29-j*2.86
     box(x,y,z+.724,1.57,.811,.079,porcelain,.029)
     for u in (-.47,.47):
      tube(x+u,y,z,z+.724,.046,nickel)
      deck(x+u,y,z,.134,.642,.047,anod)
      for sg in (-1,1):
       X=x+u*.87;Y=y+sg*(.54+.048*sin(i*7+j))
       box(X,Y,z+.425,.414,.403,.065,claret,.028)
       box(X,Y+.184*sg,z+.473,.419,.059,.373,porcelain,.028)
       for a in (-1,1):
        pipe((X+a*.188,Y-sg*.179,z),(X+a*.153,Y-sg*.146,z+.44),.016,nickel,5)
        pipe((X+a*.188,Y+sg*.19,z),(X+a*.153,Y+sg*.179,z+.723),.016,nickel,5)
  for x in (-50,-42,-34,-26):
   y=-162.15
   box(x,y,z,2.62,.581,.892,porcelain,.024)
   deck(x,y,z+.878,2.5,.51,.037,soil)
   for i in range(38):
    t=i*2.41;xx=x+1.08*sin(i*4.18);yy=y+.15*sin(t)
    end=(xx+.22*cos(t),yy+.16*sin(t),z+1.127+.14*cos(i*7))
    pipe((xx,yy,z+.89),end,.011,leaves[i%6],4)
    drop(*end,.119,.083,.088,leaves[2+i%7],6,4)
  for x in [-48,-40,-32,-24]:
   deck(x,-185.1,z,6.52,1.24,1.01,oak)
   deck(x,-185.1,z+.978,6.76,1.38,.093,porcelain)
   for u in (-3,0,3):tube(x+u,-184.57,z+1.05,z+1.692,.032,nickel)
   deck(x,-184.63,z+1.687,6.14,.66,.034,tint)
   for k in range(8):
    deck(x-2.71+k*.78,-185,z+1.066,.69,.581,.072,nickel)
    deck(x-2.71+k*.78,-185,z+1.126,.61,.497,.026,under)
 finish('一食堂 · 两层餐区、木饰面、取餐台与桌椅')
refectory17()
