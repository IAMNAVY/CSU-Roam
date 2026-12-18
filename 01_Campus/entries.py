# A and D indoor landings are estimates within the traced building envelopes.
# References establish the exterior entrances and bridge lines, not a floor plan.
def teaching_entries(trace,landing,slab,steps,clean,sign,warm,trim):
 def portal(y,z,width,sg):
  for k in (-1,1):
   left=111+k*1.91
   deck(left,y,z,.22,.39,3.4,pewter)
   L=width/2-2.02
   for j in range(3):
    x=111+k*(2.02+L*(j+.5)/3)
    deck(x,y,z+.07,L/3-.07,.035,3.18,clean)
    deck(x+k*(L/6-.023),y,z,.061,.155,3.29,frameBlack9)
    for ht in (.04,1.16,3.22):deck(x,y,z+ht,L/3,.12,.067,frameBlack9)
   # Hinged entrance leaves with through-glass pulls.
   x=111+k*1.724
   deck(x,y-sg*.764,z+.047,.039,1.51,2.778,clean)
   for h in (.06,2.71):deck(x,y-sg*.764,z+h,.107,1.526,.104,nickel)
   tube(x-k*.109,y-sg*1.318,z+.78,z+1.72,.022,nickel)
   for h in (.86,1.629):pipe((x,y-sg*1.318,z+h),(x-k*.11,y-sg*1.318,z+h),.016,nickel)
  deck(111,y,z+2.84,3.74,.158,.099,frameBlack9)
  deck(111,y,z+2.94,3.69,.047,.354,clean)
  deck(111,y,z+3.294,width,.25,.192,stone)
  for j in range(21):deck(111-1.42+j*.142,y+.21*sg,z+.004,.089,.482,.009,under)
 def outside(start,end,depth,width,rise,count):
  for i in range(count):
   y=start+(end-start)*(i+.5)/count
   h=.156+(rise-.156)*(i+1)/count
   deck(111,y,.061,width,depth+.002,h-.061,stone)
   for off in (.043,.062):deck(111,y+(depth/2-off)*(1 if start>end else -1),h,width-.107,.012,.004,trim)
   for k in range(-4,5):deck(111+.1*width*k,y,h,.009,depth,.003,pewter)
   trace(111-width/2+.12,111+width/2-.12,y-.505*depth,y+.505*depth,h)
 def lamps(y,z):
  for x in (107.14,111,114.86):
   deck(x,y,z-.083,1.17,.426,.076,pewter)
   deck(x,y,z-.09,1.114,.375,.014,warm)
  bounceB('门厅散射',111,y,z-.16,526,6.71,2.43,'fff4df')
 group('77A · A座北入口和梯厅')
 outside(6.82,4.82,.4,11.64,.83,5)
 landing(105.21,116.79,-4.46,4.82,.83)
 trace(105.65,116.35,2.05,4.84,.83)
 trace(109.55,112.45,-2.13,2.28,.83)
 landing(108.23,113.77,-11.88,-4.46,.83)
 deck(112.37,-8.42,.83,2.64,.196,2.51,chalk)
 deck(112.37,-8.31,.83,2.64,.035,.138,trim)
 for x in (109.74,112.26):
  deck(x,-8.3,1.63,.38,.04,.59,pewter)
 portal(1.73,.83,10.19,1)
 for side in (-1,1):
  # The strip behind the hedges slopes up to the landing.
  x0=111+side*5.78
  for n in range(22):
   x=x0+side*(n+.5)*.586
   h=.83-.662*(n+.5)/22
   deck(x,3.218,.063,.59,1.89,h-.063,granite)
   trace(x-.299,x+.299,2.65,3.78,h)
   if n%2==0:tube(x,3.907,h,h+.938,.024,nickel)
  for h in (.46,.932):pipe((x0,3.907,.83+h),(x0+side*12.892,3.907,.168+h),.037,nickel)
 for j,z in enumerate([.83,5.27,9.71,14.15]):
  if j:landing(105.24,116.76,-4.46,1.78,z)
  trace(105.61,116.39,-4.471,-1.995 if not j else 1.26,z)
  for sg in (-1,1):
   x=111+sg*2.865
   deck(x,-8.17,z,.236,7.42,4.44,chalk)
   deck(x-sg*.129,-8.17,z,.037,7.42,.144,trim)
   slab(111+sg*4.32-1.39,111+sg*4.32+1.39,-14.9,-4.46,z)
   trace(111+sg*4.32-1.075,111+sg*4.32+1.075,-14.68,-4.44,z)
   guard((111+sg*3.05,-14.84),(111+sg*5.69,-14.84),z)
   deck(x,-4.352,z+1.45,.467,.038,.336,sign)
   text3(str(j+1)+'F',x,-4.306,z+1.627,.197,rim,pi)
  lamps(-2.21,z+4.06)
  if j==3:
   guard((108.25,-4.46),(111,-4.46),z)
   break
  mid=z+2.22
  landing(108.27,113.73,-11.91,-8.62,mid)
  trace(108.47,113.53,-11.68,-8.613,mid)
  guard((108.32,-11.77),(113.68,-11.77),mid)
  path([(110.88,-8.62,mid+1.002),(110.89,-8.716,mid+1.002),
        (111,-8.766,mid+1.002),(111.11,-8.716,mid+1.002),
        (111.12,-8.62,mid+1.002)],.035,nickel)
  for side in (-1,1):
   deck(111+side*2.704,-10.265,mid,.045,3.29,.144,trim)
   deck(111+side*2.692,-10.265,mid+.14,.052,3.29,.011,nickel)
  steps(109.633,-4.46,-8.62,z,mid,13,2.639,1)
  steps(112.367,-8.62,-4.46,mid,z+4.44,13,2.639,-1)
  lamps(-10.21,mid+3.97)
 for col in range(5):
  x=108.29+col*1.085
  deck(x,-11.98,1.11,.077,.19,17.57,zinc)
  for i in range(8):
   deck(x+.539,-11.98,1.13+i*2.18,1.019,.043,2.11,clean)
   deck(x+.539,-11.98,1.11+i*2.18,1.084,.142,.072,zinc)
 finish('A座 · 北门石阶、侧坡与采光梯厅')

 group('79C · C座南向转接')
 for j in range(5):
  z=1.97+4.04*j
  # From the circular stair landing to the south-facing bay.
  slab(104.12,117.88,-167.49,-156.59,z)
  trace(104.47,117.53,-167.21,-156.24,z)
  for side in (-1,1):
   x=111+side*16.71
   if j==1:
    trace(min(x,111)-.98,max(x,111)+.98,-164.43,-161.17,z)
    trace(x-1.161,x+1.161,-168.1,-162.37,z)
    for sg in (-1,1):
     deck(x+sg*1.467,-166.63,z,.163,2.72,3.59,pewter)
     deck(x+sg*1.468,-166.65,z+.162,.047,2.46,3.26,clean)
    deck(x,-165.38,z+3.494,3.08,.25,.19,pewter)
    deck(x,-165.25,z+3.136,1.33,.084,.297,sign)
    text3('D  →' if side>0 else '←  D',x,-165.17,z+3.277,.187,rim,pi)
   else:
    deck(x,-166.65,z,3.14,2.54,3.96,cream)
    deck(x,-168.02,z+.413,2.712,.075,3.26,teal)
    for k in (-1,0,1):deck(x+k*.911,-168.081,z+.37,.069,.095,3.33,pewter)
  lamps(-162.34,z+3.42)
  for side in (-1,1):
   # Glazed returns at the stair mouth leave the middle of the landing clear.
   guard((111+side*2.51,-154.09),(111+side*4.98,-154.09),z)
 for x in (94.32,127.82):
  trace(x-1.28,x+1.28,-254.86,-166.99,6.023)
  for n in range(15):
   y=-169.7-n*5.87
   deck(x,y,9.63,.986,.156,.046,warm)
   deck(x,y,6.025,3.09,.025,.004,trim)
 trace(94.23,128.05,-251.18,-248.41,6.015)
 finish('C座 · 圆厅后廊及通往D座的二层通道')

 group('79D · D座南门与两翼')
 outside(-283.29,-276.89,.64,16.77,1.74,10)
 landing(102.36,119.64,-276.89,-266.11,1.74)
 trace(102.98,119.02,-276.91,-274.64,1.74)
 trace(109.54,112.46,-272.26,-274.71,1.74)
 trace(102.95,119.05,-272.51,-266.09,1.74)
 landing(102.36,119.64,-266.11,-258.73,1.74)
 for side in (-1,1):
  deck(111+side*5.35,-261.87,1.74,6.54,.139,1.21,chalk)
  deck(111+side*5.35,-261.95,1.74,6.54,.064,.139,trim)
  for y in (-264,-259.7,-255.24,-252.72):
   x=111+side*7.39
   deck(x,y,8.529,.894,.254,.071,warm)
   bounceB('侧廊顶灯',x,y,8.42,151,1.97,1.53,'f3f8ff')
 portal(-274.23,1.74,17.64,-1)
 deck(111,-274.23,5.19,17.65,.151,3.78,clean)
 for i in range(11):deck(102.24+i*1.752,-274.31,5.19,.106,.171,3.78,zinc)
 for side in (-1,1):
  x=111+side*8.78
  for y in (-272.2,-268.15,-264.1,-260.05,-256,-251.95):
   deck(x,y,.17,.27,.433,8.62,cream)
   if y> -253:continue
   deck(x,y+1.96,.28,.046,3.91,8.41,clean)
   for h in (1,4.86,7.89):deck(x,y+1.96,h,.166,3.91,.094,zinc)
  # The central straight flight splits into two outward returns.
  lo=111+side*3.05
  landing(lo-3.05,lo+3.05,-261.95,-258.77,3.88)
  trace(lo-3.05,lo+3.05,-261.96,-259.02,3.88)
  guard((lo-2.88,-258.91),(lo+2.88,-258.91),3.88)
  guard((111+side*5.957,-258.91),(111+side*5.957,-261.95),3.88)
  path([(111+side*1.914,-261.95,4.882),(111+side*1.926,-261.833,4.882),
        (111+side*2.041,-261.774,4.882),(111+side*2.154,-261.834,4.882),
        (111+side*2.18,-261.95,4.882)],.034,nickel)
  steps(111+side*4.047,-261.95,-266.11,3.88,6.02,13,3.881,-side)
  deck(111+side*6.028,-264.03,1.71,.164,4.26,5.69,chalk)
  x=111+side*7.383
  landing(x-1.207,x+1.207,-266.12,-251.31,6.02)
  trace(x-.94,x+.94,-266.16,-251.06,6.02)
  guard((111+side*6.2,-262.01),(111+side*6.2,-251.48),6.02)
 steps(111,-266.11,-261.95,1.74,3.88,13,3.972,1)
 # Mirror the guard on the exposed side of the central run.
 for i in range(5):
  y=-266.11+1.04*i;z=1.74+i*.535
  tube(109.079,y,z,z+1.003,.029,nickel)
  if i<4:
   mesh([(109.079,y,z+.18),(109.079,y+1.04,z+.715),(109.079,y+1.04,z+1.453),(109.079,y,z+.918)],[(0,1,2,3)],clean)
 landing(102.41,119.59,-270.46,-266.11,6.02)
 trace(102.9,119.1,-270.26,-266.09,6.02)
 guard((102.46,-270.36),(119.54,-270.36),6.02)
 guard((108.99,-266.12),(113.01,-266.12),6.02)
 for y,z in [(-273.01,8.12),(-268.28,5.65),(-268.28,8.55),(-261.03,8.46),(-253.63,8.17)]:lamps(y,z)
 finish('D座 · 南入口三跑分流梯及双侧回廊')
