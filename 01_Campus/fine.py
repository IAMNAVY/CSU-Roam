group('28 · 细部 / 看台、入口广场、步道')
# Aisles cut between banks of the main stand. Each row follows the changing radius.
for row in range(1,25):
 for j in range(9):
  for k in range(28):
   t=(j+(k+1.5)/30)/9*2.028-1.014
   sc=1-.36*(t/1.014)**2
   x,y=bowl(pi+t,1+(row+.25)*.89*sc)
   a=atan2((y-306)*.68,x+623)
   z=3.46+(row+.79)*.444*sc
   colour=scarlet if j==4 and 8<=row<=13 else (stone if (row+j)%4 else sand)
   span(x,y,a,0,0,z,.43,.47,.139,colour)
   span(x,y,a,.195,0,z+.105,.089,.478,.272,colour)
for j in range(19):
 t=2.028*j/18-1.014;sf=1-.36*(t/1.014)**2
 xy=bowl(pi+t,1+26*.89*sf)
 pipe((*xy,3.2),(*xy,14.5*sf+7.4),.34,deepred)
 if j<18:
  other=bowl(pi+t+2.028/18,1+26*.89*(1-.36*((t+2.028/18)/1.014)**2))
  for k in range(9):wall(xy,other,4.8+11.54*sf+.28*k,.136,.14,deepred)
  if j%3==1:
   an=atan2(other[1]-xy[1],other[0]-xy[0])
   xx,yy=bowl(pi+t,1+11*.89*sf)
   deck(xx,yy,3+5*sf,5,2.49,1.96,con,an)
   deck(xx+1.16,yy,3+5*sf,3.66,.35,1.69,rubber,an)
finish('主场 · 分区坐席、百叶及通道')
for j in range(3):
 for i in range(10):
  x=-62+j*4+i*.24
  pipe((x,-144.33,.21),(x,-144.33,1.31),.058,rubber)
  deck(x,-144.33,1.26,.284,.076,.14,nickel)
# Inlaid entrance strip and paver joints outside the lake-facing storefronts.
for j in range(48):deck(375.8+j*1.08,-198.53,.214,.013,6.49,.007,con)
for j in range(6):deck(401,-196-j*1.1,.214,52.3,.011,.007,con)
for j in range(20):
 x=380.4+j*2.17
 deck(x,-195.32,1.6,1.14,.25,.085,stone)
 for u in (-.4,.4):deck(x+u,-195.4,.33,.043,.12,1.23,rubber)
for x in [382,420]:
 for j in range(4):deck(x+1.64*j,-201.12,.21,1.51,.84,.48,stone)
finish('室外配套与铺装')

