# Context has its own toggle. Outside geometry is included for perspective shots only.
group('80 · 校外背景 / 简化参照')
context=C
outer=json.loads((home/'context.json').read_text())
suburb=grain(mat('远景草坡','748459'),.044,.063,.68)
far=[stone,con,chalk,tile,pewter]
# Ground outside the campus must not cap the water under the arches.
outer10=[(-6500,-6500),(6500,-6500),(6500,6500),(-6500,6500),(-6500,-6500)]
inner10=list(plan['edges']['campus'][0])
if inner10[-1]!=inner10[0]:inner10.append(inner10[0])
chunk([outer10,inner10],-4.3,-1.09,suburb)
for pts,h in outer['buildings']:
 chunk([pts],-1.32,h,pick(far),cap)
 for j in range(1,int(h/3.7)):
  if j%2!=0:along(pts,j*3.61,.19,1.19,pewter)
for pts,w in outer['paths']:along(pts,-1.25,w,.41,asphalt)
for pts in outer['lakes']:chunk([pts],-1.23,-.92,lake)
finish('外部道路与相邻街块 / 非测绘')
for x,y,h in outer['trees']:
 ob=obj('边界树',pick(variants));ob.location=(x,y,-1.24);ob.scale=(.145*h,.146*h,h/8);ob.rotation_euler.z=R(0,pi)
# Broad skyline, no attempt at hill-by-hill surveying.
for k in range(2):
 N=160;v=[]
 for r in (1560+k*650,2150+k*715,3200+k*1050):
  for j in range(N):
   t=tau*j/N
   top= (190+60*sin(t*4+1)+28*sin(t*12)+R(-19,19))*max(0,-.85*cos(t)+.75*sin(t))
   v.append((r*cos(t),r*sin(t)+150,top if r==2150+k*715 else -2))
 mesh(v,[(j,j+N,j+N+1 if (j+1)%N else j+1,j+1 if (j+1)%N else j+1-N) for j in range(N*2)],mat('远山'+str(k),'596c61' if not k else '819192'),0,True)
finish('远景 · 山线')

