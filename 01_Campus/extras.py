group('27 · 核心区 / 滨水栏杆、路灯、停车与前坪')
for y in range(-175,-36,14):
 for x in [340,350]:
  pipe((x,y,.07),(x,y,4.21),.067,rubber)
  for j in [-1,1]:
   pipe((x,y,3.69),(x,y+.48*j,4.12),.042,rubber)
   drop(x,y+.48*j,4.21,.148,.147,.201,lampmat)
def car(x,y,a):
 body=pick([slate,stone,rim,rim,rim,dark,rubber,pewter,scarlet])
 span(x,y,a,0,0,.4,4.35,1.86,.72,body);span(x,y,a,0,0,1.09,2.81,1.75,.53,dark);span(x,y,a,0,0,1.58,2.28,1.72,.12,body)
 for f in (-1,1):
  for b in (-1,1):
   pipe((*coords2(x,y,a,f*1.41,b*.78),.42),(*coords2(x,y,a,f*1.41,b*1.),.42),.314,rubber,10)
   span(x,y,a,f*2.16,b*.57,.73,.081,.56,.165,letter if f>0 else scarlet)
for j in range(21):
 x=358.8+3.38*j
 if j%5!=2:car(x,-21,pi/2)
 deck(x+1.61,-21,.14,.08,5.7,.023,stripe)
for j in range(17):
 if j%4!=2:car(43+3.11*j,-3.1+14,pi/2)
for y in [-274,-252,-230,-206]:
 for x in (336,341):
  if y==-206 and x==341:lamp(x,y,0)
for y in [230,286,342,394]:
 for x in [-525,-717]:lamp(x,y,0,8.4)
finish('场地配套、铺装及细部')

