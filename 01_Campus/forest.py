swOutline=[[-616,-193],[-578,-193],[-542,-236],[-500,-271],[-450,-302],[-466,-336],[-573,-332],[-616,-193]]
def southwest9(x,y):
 return sum(1 for (u,v),(a,b) in zip(swOutline,swOutline[1:]) if (v>y)!=(b>y) and x<(a-u)*(y-v)/(b-v)+u)%2
group('40 · 植被 / 行道树与滨水林')
wood=grain(mat('树皮','564337'),14,.003,.64,(1,1,.2))
leafcols=['35492b','3d582c','52662e','647e39','798a40','41582a','748235','859443','8a8536','8e652c','a37e32','6a552a']
leafcols[-2:]=['643b33','512528']
leaves=[mat('叶片 · '+str(i),c,.57) for i,c in enumerate(leafcols)]
def fluff(x,y,z,r,d,h,materials):
 n=8;steps=4;v=[]
 for j in range(steps+1):
  a=(j/steps-.5)*pi*.97
  for k in range(n):
   t=tau*(k+.42*(j%2))/n
   q=cos(a)*R(.67,1.29)
   v.append((x+r*q*.52*cos(t),y+d*q*.71*sin(t),z+h*sin(a)*R(.38,.61)))
 loft(v,n,pick(materials))
 for k in range(353):
  a=R(-1.29,1.51);t=R(0,tau);q=cos(a)*R(.56,1.21)
  pt=V((x+r*q*cos(t),y+d*q*sin(t),z+h*sin(a)))
  u=V((R(.049,.142),R(-.115,.115),R(-.11,.11)));w=V((R(-.066,.074),R(.041,.105),R(-.076,.073)))
  mesh([pt-u,pt+w,pt+u,pt-w,pt+V((.014,-.012,.047))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pick(materials),0,True)
variants=[]
for i in range(22):
 decid=i>=20;column=i%5==0
 ht=8;rad=1.78 if column else R(2.55,3.7)
 mats=leaves[1+i%4:5+i%4] if not decid else leaves[7:12]
 path([(0,0,-.13),(.035,.03,1.32),(-.1,0,2.66),(.22,.09,4.2),(.41,.15,6.42)],[.215,.156,.155,.103,.025],wood,7)
 for j in range(16):
  a=2.4*j+R(-.41,.41);r=rad*R(.67,1)*(1-.59*(j/16)**3)
  start=V((0,0,1.57+j*.213));top=V((r*cos(a),r*sin(a),3.68+j*.237+R(-.38,.38)))
  mid=start.lerp(top,.53)+V((R(-.42,.42),R(-.4,.4),.33))
  path([start,mid,top],[.094,.066,.017],wood,5)
  for k in (-1,1):
   c=top+V((R(-.6,.6),R(-.4,.4),R(-.25,.56)))+V((-.39*k*sin(a),.39*k*cos(a),.28))
   pipe(mid,c,.044,wood,5,.014)
   r0=R(.74,1.13) if not column else R(.56,.87)
   fluff(*c,r0,r0*R(.76,1.08),R(.84,1.3),mats)
 fluff(0,0,7.23,1.48,1.37,1.18,mats)
 prototype=B.data.collections.new('母树 '+str(i));variants.append(finish('树种 '+str(i),prototype)[0].data)
for i,(x,y,h) in enumerate(plan['trees']):
 if -571<x<9 and -146<y<-112:continue
 if -572<x<-537 and 69<y<126:continue
 if (-86<x<-5 and -156<y<-94) or (85<x<135 and -2<y<85) or (953<x<1089 and -67<y<110) or (5<x<250 and -290<y<5) or (300<x<440 and -202<y<-33):continue
 # Open the driveway to the southwest site and retain the lower row of lake willows.
 if southwest9(x,y) or (abs(.76822*(x+523.563)-.64018*(y+251.364))<6.6 and -3<.64018*(x+523.563)+.76822*(y+251.364)<26.1):continue
 if 258<x<361 and -410<y<-339:
  if i%2==0 or 305<x<333:continue
  h=min(5.21,h*.61)
 ob=obj('乔木 '+str(i),pick(variants))
 ob.location=(x,y,.02);ob.scale=(h*R(.102,.149),h*R(.105,.151),h/7.78);ob.rotation_euler.z=R(0,tau)
for x in [45,53,59,73,82,140,151,163,172,191,199]:
 for y in (-53.29,):
  if x in (53,172):continue
  h=R(11.63,16.29)
  ob=obj('内庭香樟',pick(variants[1:14]));ob.location=x,y,.03;ob.scale=(1.7,1.75,h/8)

for x in range(25,216,8):
 if x in range(80,141):continue
 for y in [-114.96,-145.37]:
  ob=obj('林荫道',pick(variants[1:15]));ob.location=(x,y,.16);ob.scale=(1.47,1.4,R(1.52,1.99))
for x,y in [(-229,-192),(-149,-181),(-421,258),(-470,200),(-425,185),(-402,267),(-824,899),(-789,923)]:
 for i in range(11):
  ob=obj('小树林',pick(variants));ob.location=(x+R(-20,20),y+R(-25,25),.08);ob.scale=(1.01,1.07,R(.89,1.4))


