# A/B/D directories and interior walkthroughs establish the arrangement.
# Widths and offsets are fitted to the campus mesh, not surveyed dimensions.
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
 # Dimensions are fitted to the traced envelope. A/B have paired cores.
 # D has a window every other return and four short flights per storey.
 def core(x,y,d,w,zs,count,run,treads,side=0,tag=''):
  span=w*2+.104
  lead=1.39
  def pos(v):return y+d*v
  def floor(u,v,z):
   a,b=sorted((pos(u),pos(v)))
   landing(x-span/2,x+span/2,a,b,z)
   trace(x-span/2+.135,x+span/2-.135,a-.006,b+.006,z)
  far=lead+run
  last=far+1.87
  for k in (-1,1):
   sx=x+k*(span/2+.081)
   deck(sx,pos((lead+last)/2),zs[0]-.15,.162,last-lead,zs[-1]-zs[0]+3.76,chalk)
   if k!=side:deck(sx,y,zs[0]-.15,.162,lead*2,zs[-1]-zs[0]+3.76,chalk)
  for j,z in enumerate(zs):
   floor(-lead,lead,z)
   if side:
    deck(x,pos(-lead),z,span,.142,5.763 if j<len(zs)-1 else 3.59,chalk)
    deck(x,pos(-lead+.087),z,span,.045,.141,trim)
    sx=x+side*(span/2+.074)
    deck(sx,y,z+2.99,.19,lead*2,.56,chalk)
    for yy in [-1.294,1.294]:deck(sx,pos(yy),z,.19,.148,3.061,frameBlack9)
    # Landings open to the corridor through a transom with two steel jambs.
    deck(sx,y,z+2.91,.196,2.52,.098,frameBlack9)
    if tag=='D':
     deck(x,pos(-lead+.115),z+1.326,.65,.05,.443,sign)
     text3(str(j+1)+'F',x,pos(-lead+.146),z+1.54,.265,rim,pi)
   if j==len(zs)-1:
    guard((x+.05,pos(lead)),(x+span/2,pos(lead)),z)
    break
   rise=(zs[j+1]-z)/count
   for i in range(count):
    h=z+i*rise
    sg=1 if i%2==0 else -1
    a,b=(lead,far) if sg>0 else (far,lead)
    steps(x+sg*(w/2+.052),pos(a),pos(b),h,h+rise,treads,w,-sg)
    if i==count-1:continue
    if sg>0:floor(far,last,h+rise)
    else:
     floor(-lead,lead,h+rise)
     for k in (-1,1):deck(x+k*(span/2+.081),y,h+rise-.068,.162,lead*2,2.88,chalk)
    path([(x+sg*.125,pos(b),h+rise+1.002),(x+sg*.102,pos(b+sg*.094),h+rise+1.002),
          (x,pos(b+sg*.13),h+rise+1.002),(x-sg*.102,pos(b+sg*.094),h+rise+1.002),
          (x-sg*.125,pos(b),h+rise+1.002)],.035,nickel)
    deck(x,pos(b+sg*.86),h+rise-.29,1.15,.193,.046,warm)
    if sg>0:bounceB('楼梯间窗光',x,pos(b+.72),h+rise+2.29,96,2.31,1.08,'fff5e4')
  # Full-height panes with horizontal transoms and a low sill at each landing.
  z0=zs[0]; roof=zs[-1]+3.57
  for j in range(4):
   sx=x+(j-1.5)*span/4
   deck(sx,pos(last),z0,span/4-.041,.035,roof-z0,clean)
  for j in range(5):deck(x+(j-2)*span/4,pos(last),z0,.069,.177,roof-z0,frameBlack9)
  for j,z in enumerate(zs[:-1]):
   dh=(zs[j+1]-z)/count
   for n in range(1,count,2):
    for h in (z+n*dh+.091,z+n*dh+.876):
     deck(x,pos(last),h,span,.152,.071,frameBlack9)
    for h in (.22,.84):pipe((x-span/2,pos(last-.18),z+n*dh+h),(x+span/2,pos(last-.18),z+n*dh+h),.031,nickel)
  deck(x,pos((last-lead)/2),roof,span+.33,last+lead,.17,cream)
  deck(x,pos((last-lead)/2),roof-.084,1.02,.29,.076,warm)

 def kiosk(x,y,z):
  # Freestanding floor directory. Draw only the silhouette and floor bands.
  deck(x,y,z,1.54,.611,.083,trim)
  deck(x,y,z+.076,1.22,.372,.794,frameBlack9)
  deck(x,y,z+.838,1.763,.14,1.089,pewter)
  deck(x,y-.076,z+.859,1.693,.029,1.013,rim)
  deck(x,y-.095,z+1.761,1.693,.018,.117,trim)
  deck(x-.775,y-.095,z+.867,.127,.018,.889,pewter)
  for j in range(3):
   for i in range(8):
    deck(x-.577+i*.18,y-.096,z+.962+j*.283,.15,.015,.105,stone)
    deck(x-.577+i*.18,y-.11,z+.997+j*.283,.077,.009,.015,trim)
 group('77A · A座北入口和梯厅')
 outside(6.82,4.82,.4,11.64,.83,5)
 landing(105.21,116.79,-4.46,4.82,.83)
 trace(105.65,116.35,2.05,4.84,.83)
 trace(109.55,112.45,-2.13,2.28,.83)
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
 # Two separate returns either side of a central passage. The entrance
 # axis is open all the way through to the south courtyard.
 for side in (-1,1):
  core(111+side*3.984,-6.02,-1,1.699,[.83,5.27,9.71,14.15],2,3.91,13,0,'A')
  x=111+side*1.976
  # Enclose the unused head space under the descending run.
  sx=111+side*3.984-.902
  deck(sx,-9.11,.83,1.692,.172,2.59,chalk)
  deck(sx,-8.997,.835,1.694,.071,.155,trim)
  deck(sx,-9.025,2.27,.612,.073,.53,pewter)
  for j in range(4):
   z=.83+j*4.44
   deck(x,-4.55,z,.34,.38,4.41,chalk)
   deck(x,-4.344,z+1.51,.327,.041,.305,sign)
   text3(str(j+1)+'F',x,-4.317,z+1.662,.163,rim,pi)
 for j in range(4):
  z=.83+j*4.44
  if j:landing(105.24,116.76,-4.62,1.78,z)
  else:slab(105.24,116.76,-4.63,-4.46,z)
  trace(105.61,116.39,-4.655,-1.995 if not j else 1.26,z)
  slab(108.99,113.01,-15.36,-4.612,z)
  trace(109.19,112.81,-15.07,-4.51,z)
  if j:guard((109.01,-15.24),(112.99,-15.24),z)
  else:
   for k in range(4):
    h=.83-.164*(k+1)
    slab(108.98,113.02,-15.36-(k+1)*.409,-15.36-k*.409,h,granite,.157)
    trace(109.16,112.84,-15.36-(k+1)*.409,-15.35-k*.409,h)
   trace(109.19,112.81,-15.42,-15.06,z)
  lamps(-2.69,z+3.98)
  for y in (-6.79,-10.55,-14.24):
   deck(111,y,z+3.803,3.96,.36,.395,cream)
   deck(111,y,z+3.734,1.24,.223,.071,warm)
   deck(111,y,z+.002,.117,1.31,.009,trim)
   for sg in (-1,1):deck(111+sg*1.998,y,z,.181,.36,4.24,cream)
  bounceB('A座 · 侧光',111,-9.05,z+3.61,204,3.19,2.12,'fff3dc')
 kiosk(106.89,-.89,.83)
 # Vending machines beside the east stair, printers against the opposite wall.
 for k in range(2):
  x=114.09+1.14*k
  deck(x,-.677,.83,1.095,.82,1.943,trim)
  deck(x,-1.097,1.51,.947,.03,1.143,clean)
  for j in range(4):
   deck(x,-1.12,1.57+.236*j,.912,.055,.022,nickel)
   for m in range(5):tube(x-.351+.169*m,-1.129,1.59+.236*j,1.751+.236*j,.059,[cream,sign,pewter][(m+j)%3])
  deck(x,-1.1,1.106,.79,.033,.168,under)
  deck(x,-1.111,2.713,1.01,.041,.04,warm)
 finish('A座 · 双侧折返梯、穿堂及南侧院门')

 group('78C · B座北侧梯厅')
 for c,lo,hi in [(93.54,90,97),(129.37,125,133)]:
  core(c,-90.68,1,2.011,[2.416+j*4.04 for j in range(5)],2,3.74,12,0,'B')
  for j in range(5):
   z=2.416+j*4.04
   slab(lo,hi,-92.1,-92.057,z)
   trace(c-1.973,c+1.973,-92.48,-91.93,z)
   for sg in (-1,1):
    x=c+sg*2.51
    deck(x,-92,z,.741,.264,3.91,chalk)
    deck(x,-92.156,z+1.55,.465,.032,.314,sign)
    text3(str(j+1)+'F',x,-92.18,z+1.702,.186,rim)
   deck(c,-92.04,z+3.12,4.57,.285,.824,cream)
   deck(c,-92.222,z+3.223,1.36,.083,.288,way)
   deck(c,-93.47,z+.009,.13,.94,.008,trim)
   bounceB('B座北梯 · 入口',c,-90.25,z+3.45,155,3.25,1.78,'f7f4ff')
 finish('B座 · 电梯厅两侧北梯及楼层标牌')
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
    # The truss from B is visible from the matching truss to D.
    u=111+side*16.68
    trace(u-.906,u+.906,-162.68,-155.34,z)
    for k in (-1,1):
     deck(u+k*1.241,-160.216,z,.172,.341,3.496,veneer)
     deck(u+k*1.251,-160.216,z,.201,.376,.135,trim)
    deck(u,-160.218,z+3.23,2.823,.33,.273,cream)
    deck(u,-158.944,z+3.369,1.125,.211,.074,warm)
    for y in (-155.72,-161.87):bounceB('C座 · 换廊',u,y,z+3.27,428,3.26,2.31,'fff5e9')
    if side<0:
     deck(97.47,-159.407,z,1.298,.866,2.11,trim)
     for c in (-1,1):
      deck(97.47+c*.314,-158.963,z+.244,.577,.042,1.63,clean)
      for q in range(5):
       deck(97.47+c*.314,-158.922,z+.32+q*.288,.559,.033,.042,pewter)
     deck(97.47,-158.927,z+1.977,1.231,.034,.194,way)
    trace(x-1.161,x+1.161,-168.1,-162.37,z)
    for sg in (-1,1):
     deck(x+sg*1.467,-166.63,z,.163,2.72,3.59,pewter)
     deck(x+sg*1.468,-166.65,z+.162,.047,2.46,3.26,clean)
    deck(x,-165.38,z+3.494,3.08,.25,.19,pewter)
    deck(x,-165.25,z+3.136,1.33,.084,.297,sign)
    text3('D',x,-165.17,z+3.277,.187,rim,pi)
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
 red22=mat('消防管 · 朱红漆','a5221b',.326,.18)
 # The south entrance branches around the central auditorium, not up
 # a ceremonial stair. Short steps lead down to the lower galleries.
 portal(-274.23,1.74,17.64,-1)
 deck(111,-274.23,5.19,17.65,.151,3.78,clean)
 for i in range(11):deck(102.24+i*1.752,-274.31,5.19,.106,.171,3.78,zinc)
 deck(111,-260.47,.18,11.36,11.19,8.46,chalk)
 deck(111,-266.094,1.72,11.36,.072,.168,trim)
 for k in (-1,1):
  x=111+k*3.35
  deck(x,-266.162,1.74,2.357,.09,2.922,frameBlack9)
  for i in (-1,1):
   deck(x+i*.573,-266.231,1.78,1.119,.063,2.78,pewter)
   deck(x+i*.573,-266.284,3.28,.371,.047,.917,clean)
   tube(x+i*.119,-266.324,2.587,3.093,.026,nickel)
  deck(x,-266.137,4.773,.87,.065,.36,sign)
  text3('D107',x,-266.19,4.947,.209,rim)
 kiosk(111,-265.94-.78,1.74)
 for y,z in [(-273.01,8.12),(-268.28,5.69)]:lamps(y,z)
 finish('D座 · 南门与中轴教室')
 for s in (-1,1):
  label='西' if s<0 else '东'
  group('79D · D座'+label+'廊')
  x=94.32 if s<0 else 127.82
  a=111+s*7.383
  c=x+s*4.36
  for y in (-272.2,-268.15,-264.1,-260.05,-256,-251.95):
   deck(111+s*8.78,y,.17,.27,.433,8.62,cream)
   if y> -253:continue
   deck(111+s*8.78,y+1.96,.28,.046,3.91,8.41,clean)
   for h in (1,4.86,7.89):deck(111+s*8.78,y+1.96,h,.166,3.91,.094,zinc)
  steps(a,-262.96,-266.11,.26,1.74,9,2.46,-s)
  slab(a-1.294,a+1.294,-262.96,-248.01,.26)
  trace(a-1.06,a+1.06,-262.97,-249.27,.26)
  lo,hi=sorted((x,a))
  slab(lo-1.45,hi+1.45,-251.52,-247.94,.26)
  trace(lo-.99,hi+.99,-251.12,-248.35,.26)
  slab(x-1.61,x+1.61,-256.53,-197.87,.26)
  trace(x-1.09,x+1.09,-256.48,-198.65,.26)
  for y in (-199.8,-237.61):
   # Glazed outside return and internal intermediate landing on each side.
   north=y> -210
   levels=[.26,6.023,11.786] if north else [.26,6.023]
   core(c,y,1,2.06,levels,4,2.79,9,-s,'D')
   for j,z in enumerate(levels):
    inner=c-s*2.112
    end=111 if j<2 else x-s*1.87
    lo,hi=sorted((inner,end))
    slab(lo,hi,y-1.791,y+1.791,z)
    trace(lo-.26,hi+.26,y-1.101,y+1.101,z)
    if j==2:
     for k in (-1,1):
      deck(x,y+k*1.748,z,4.51,.073,3.48,clean)
      guard((lo,y+k*1.614),(hi,y+k*1.614),z)
      deck(x+s*1.96,y+k*1.728,z,.243,.213,3.44,veneer)
     deck(x,y,z+3.317,.199,1.252,.062,warm)
     continue
    for k in (-1,1):
     # Repeated deep beams, door reveals and exhibit boards beside the stairs.
     p=x-s*3.85
     deck(p,y+k*1.764,z,4.08,.132,3.45,chalk)
     deck(p,y+k*1.674,z,4.08,.067,.132,trim)
     deck(x-s*2.14,y+k*1.528,z,.226,.414,3.443,veneer)
     if k<0:
      tube(p,y-1.588,z,z+3.189,.052,red22)
      deck(p-s*.66,y-1.633,z+1.035,.548,.14,.839,red22)
      deck(p-s*.66,y-1.549,z+1.118,.439,.045,.677,clean)
     else:
      for k2 in range(3):
       q=p+1.261*(k2-1)
       deck(q,y+1.593,z+.06,1.19,.064,2.071,rim)
       deck(q,y+1.54,z+1.898,1.173,.022,.165,sign)
       for row in range(6):
        deck(q,y+1.546,z+1.684-.119*row,.913,.022,.018,stone)
       for dx in (-.48,.48):deck(q+dx,y+1.581,z,.065,.342,.066,pewter)
    for n in range(5):
     u=x-s*(n*3.16+.94)
     deck(u,y,z+3.464,.33,3.63,.285,cream)
     deck(u,y,z+3.392,.197,1.15,.07,warm)
     deck(u,y,z+.005,.974,.119,.009,trim)
    bounceB('D座 · 梯口',x-s*2.39,y,z+3.243,216,3.15,1.83,'fff5e8')
    deck(x+s*1.96,y,z+2.812,.111,1.318,.186,way)
    for k in [-.434,.434]:deck(x+s*1.96,y+k,z+2.998,.018,.018,.772,nickel)
    for k in (-1,1):deck(x+s*1.964,y+k*1.275,z,.52,.331,3.427,chalk)
    deck(x-s*5.61,y,z+3.741,13.52,3.602,.24,cream)
   if north:
    deck(x,y,15.21,4.56,3.84,.216,cream)
    # The top storey is limited to D's short northern arm.
    lo,hi=sorted((x-s*1.87,111))
    slab(lo,hi,y-1.784,y+1.784,11.786)
    trace(lo-.26,hi+.26,y-1.107,y+1.107,11.786)
    deck((lo+hi)/2,y,15.21,hi-lo,3.84,.216,cream)
    for k in (-1,1):
     deck((lo+hi)/2,y+1.77*k,11.786,hi-lo,.162,3.447,chalk)
     deck((lo+hi)/2,y+1.671*k,11.786,hi-lo,.044,.132,trim)
     for n in range(4):
      p=111+s*(n+.5)*3.686
      deck(p,y+1.75*k,9.377,.27,.36,5.97,veneer)
      deck(p,y,15.14,.174,1.083,.067,warm)
     deck(111+s*2.2,y+1.653*k,11.787,2.21,.115,2.77,pewter)
     deck(111+s*2.2,y+1.572*k,13.367,.739,.045,.727,clean)
     deck(111+s*2.2,y+1.553*k,14.62,.79,.052,.315,sign)
     text3('D301' if k>0 else 'D303',111+s*2.2,y+1.511*k,14.78,.18,rim,0 if k>0 else pi)
    bounceB('D座 · 三层短廊',111+s*6.6,y,14.989,283,6.17,2.31,'fff3dd')

  for y in (-269.9,-266.8,-261.7,-258.04,-254.27,-250.33):
   deck(a,y,5.781,.179,1.108,.071,warm)
   bounceB('D座 · 侧厅',a,y,5.71,141,2.07,2.12,'fff5e5')
  finish('D座 · '+label+'侧两处四跑楼梯及贯通走廊')
