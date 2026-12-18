def span(x,y,a,u,v,z,w,d,h,m):
 deck(*coords2(x,y,a,u,v),z,w,d,h,m,a)
def front(x,y,u,v,height,floors,style,finish_mat):
 L=hypot(u-x,v-y);a=atan2(v-y,u-x)
 if L<.82:return
 st=(height-.78)/floors
 def band(c,d,z,w,t,h,m):span(x,y,a,c,-d,z,w,t,h,m)
 if L<2.8:
  band(L*.5,.16,.12,L,.36,height-.1,finish_mat)
  return
 pitch=[3.83,3.55,3,5.6,2.4,3.38,3.95,3.47][style]
 n=max(1,round((L-.5)/pitch));p=(L-.44)/n
 slab=[.5,.38,.48,.6,.15,.66,.38,.62][style]
 wcol=[.47,.48,.54,.33,.115,.63,.29,.44][style]
 for k in range(floors):
  if i==44 and k==0 and L>45 and abs(y-v)<1.41 and -251.2<y<-231:continue
  z=k*st+.09
  band(L/2,.104,z,L,.29,slab+.32,finish_mat)
  band(L/2,.14,z+st-.49,L,.32,.47,finish_mat)
  band(L/2,.254,z+slab+.28,L,.54,.095,rim if style in [1,5,7] else con)
  band(L/2,.29,z+st-.63,L,.62,.092,finish_mat)
  if style==1 or style==7:
   band(L/2,.205,z+st-.79,L,.48,.105,stone)
  if style==3:
   band(L/2,.16,z+1,L,.27,st*.385,finish_mat)
  for j in range(n):
   c=.22+p*(j+.5)
   band(c,.044,z+.46,p-.15,.1,st-1,pick(window if style!=3 else [slate,blue]))
   if style!=3:
    band(c,.134,z+st-1.25,p-.075,.15,.087,rubber if style in [4,6] else chalk)
    for pos in ([-.25,.25] if style in [0,1,5,7] else [0]):
     band(c+p*pos,.122,z+.7,.07,.15,st-1.27,pewter if style in [2,4,6] else zinc)
   if style==2:
    band(c,.58,z+.16,p,.98,.18,con);band(c,1,z+.32,p,.098,.64,stone)
    band(c,1,z+1.09,p,.095,.092,nickel)
   if style in (1,0) and rng.random()<.145:
    band(c+.62,.5,z+.58,.87,.54,.63,pewter)
    band(c+.62,.78,z+.66,.76,.024,.45,rubber)
   if style==6:
    band(c,.61,z+st-.68,p,.47,.101,zinc)
 for j in range(n+1):
  c=.22+p*j
  band(c,.244,.094,wcol,.51,height-.11,finish_mat)
  if style in (4,7,6):
   band(c,.527,.13,.093,.39,height-.2,gold if style==7 else rim)
 band(L*.5,.145,height-.88,L,.338,.89,finish_mat)
 band(L*.5,.22,height-.05,L+.1,.55,.12,zinc)
def roofStuff(poly,h,style):
 xy=[V((x,y)) for x,y in poly[0][:-1]]
 lo=[min(x[k] for x in xy) for k in (0,1)];hi=[max(x[k] for x in xy) for k in (0,1)]
 def inside(x,y,r):
  for loop in poly:
   if len(loop)<4:continue
   parity=False
   for (xx,yy),(ux,uy) in zip(loop,loop[1:]):
    if (yy>y)!=(uy>y) and x<(ux-xx)*(y-yy)/(uy-yy)+xx:parity=not parity
   if parity!=(loop is poly[0]):return False
  return True
 for k in range(int((hi[0]-lo[0])*(hi[1]-lo[1])/690)):
  x=R(lo[0]+3,hi[0]-3);y=R(lo[1]+3,hi[1]-3)
  if not all(inside(x+i,y+j,2) for i in (-2.4,2.4) for j in (-1.6,1.6)):continue
  if k%5==1 and style not in (3,7):
   deck(x,y,h-.42,5,3.45,2.6,stone);deck(x,y,h+2.18,5.38,3.72,.19,zinc)
   deck(x,y-1.77,h+.17,3,.13,1.38,rubber)
  else:
   deck(x,y,h-.48,3.68,2.34,1.14,pewter)
   for i in (-1,0,1):pipe((x+1.1*i,y,h+.62),(x+1.1*i,y,h+.79),.47,rubber,10)
def core_build(poly,h,n,style,m):
 chunk(poly,4.138 if i==44 else -.25,h-.44,under,greenroof if style==7 else cap)
 for k,loop in enumerate(poly):
  cw=sum(u*y-v*x for (x,y),(u,v) in zip(loop,loop[1:]))>0
  l=loop[::-1] if cw==(k==0) else loop
  for (x,y),(u,v) in zip(l,l[1:]):
   L=hypot(u-x,v-y)
   if L<.83:wall((x,y),(u,v),.01,.25,h,m)
   else:front(x,y,u,v,h,n,style,m)
   wall((x,y),(u,v),h-.46,.28,.52,m)
   wall((x,y),(u,v),h+.06,.36,.092,zinc)
 if h>13:roofStuff(poly,h,style)
for i,label,polys,levels,style,height in plan['buildings']:
 if i in (500,7,9,12,1001,1002,1003,1004,1005):continue
 if i==281:levels=6;style=5;height=26.4
 if i==280:
  style=5
  if len(polys[0])==1:polys[0].append([(844,-55),(844,-37),(869,-37),(869,-55),(844,-55)])
 if i in [261,262]:style=5
 if i in (4,5,6,43,44,55,153,259,260,501):style={4:1,5:5,6:0,43:1,44:6,55:5,153:0,259:3,260:0,501:4}[i]
 group(f'B{i:03} · {label}')
 m=[stone,tile,ochre,con,stone,chalk,stone,stone][style]
 for poly in polys:core_build(poly,height,levels,style,m)
 if i==287:
  buf.clear();continue
 batch=finish(label+' · 结构、窗间墙及设备')
 for ob in batch:
  ob['层数参考']=levels;ob['模型高度 m']=height
  ob['资料']='OSM + 航拍' if i<400 else '影像与规划参照'
 if i in (12,9,7,287,500) or i>=1000:stamp(label)
group('60 · 新建工程 / 示意施工阶段')
for l in plan['edges']['cuts']:
 along(l,.138,.075,2.22,fence);along(l,2.36,.1,.12,zinc)
for i,loop,n in plan['blocks']:
 if i<10:continue
 name='学生宿舍' if i<10 else '智能科学与信息技术' if i<14 else '文科综合楼'
 x,y=[sum(a[:-1])/(len(a)-1) for a in zip(*loop)]
 h=3.62 if i<10 else 4.05
 for j in range(n+1):chunk([loop],j*h+.17,j*h+.39,con)
 for p,q in zip(loop,loop[1:]):
  a,b=p;c,d=q;count=ceil(hypot(c-a,d-b)/5.2)
  for j in range(count):deck(a+(c-a)*j/count,b+(d-b)*j/count,.15,.55,.55,h*n+1,con)
  if n>3:
   wall(p,q,.4,.19,h*(n-2),fence)
   for j in range(1,n-1):wall(p,q,j*h,.3,.13,safety if j%3==2 else pewter)
  for j in range(n-2,n+1):wall(p,q,h*j+.45,.065,.81,safety if j==n else zinc)
 finish(name+' · '+str(i))
def crane(x,y,h,a):
 for i in (-1,1):
  for j in (-1,1):deck(x+i*.84,y+j*.84,.15,.13,.13,h+3,safety)
 for k in range(int(h/2)):
  for d in [-1,1]:
   pipe((x-.84,y+.84*d,k*2),(x+.84,y+.84*d,k*2+2),.057,safety,5)
   pipe((x-.84*d,y-.84,k*2),(x-.84*d,y+.84,k*2+2),.057,safety,5)
 for j in (-1,1):
  span(x,y,a,12,j*.64,h,49,.134,.18,safety)
  for k in range(-12,36,2):
   for t in (k,k+2):pipe((*coords2(x,y,a,t,.64*j),h),(*coords2(x,y,a,k+1,0),h+1.3),.061,safety,5)
 span(x,y,a,12,0,h+1.3,49,.134,.18,safety)
 span(x,y,a,-10,0,h-1.7,4,2,1.7,con);span(x,y,a,1.7,0,h-1.55,2,2.3,1.6,blue)
 for u in (-11,18,34):pipe((x,y,h+4.2),(*coords2(x,y,a,u,0),h+1.3),.052,rubber,5)
 deck(x,y,h,1,1,4.21,safety)
for item in [(-490,-47,37,.76),(-463,-199,33,-.58),(144,-445,31,1.6),(837,32,28,-.94)]:crane(*item)
finish('施工 · 塔式起重机与围挡')
