# Four connected courts across both B wings. Different circulation levels are open underneath.
group('B1 · 内院 / 架空层与地面')
floorB=2.39
stepB=4.04
terra=tex(mat('水磨石楼面','cec1ac',.28,.08),'terrazzo_tiles',2.04,.45,.004)
smoke=pane('夹胶玻璃栏板','b2c6c2',.125,.1)
veneer=grain(mat('面砖 · 银灰','b7b3aa',.43),4.1,.005,.31,(1,1,9))
cold=mat('廊道照明','f7f2dc',.31,0,'fff4dc',1.9)
expansion=mat('地坪嵌条','807872')
way=mat('疏散指示','428468',.35,.05,'21da81',.54)
def guard(p,q,z):
 x,y=p;xx,yy=q
 L=hypot(xx-x,yy-y)
 if L<.52:return
 a=atan2(yy-y,xx-x);n=ceil(L/1.36)
 wall(p,q,z,.16,.119,under)
 pipe((*p,z+1.164),(*q,z+1.164),.039,nickel,10)
 for k in range(n+1):
  pos=coords2(x,y,a,k*L/n,0)
  tube(*pos,z+.09,z+1.172,.031,nickel)
  deck(*pos,z+.097,.114,.14,.076,nickel,a)
  if k<n:
   pos=coords2(x,y,a,(k+.5)*L/n,0)
   deck(*pos,z+.241,L/n-.115,.024,.731,smoke,a)
   for h in (.209,.961):deck(*pos,z+h,L/n-.041,.044,.049,nickel,a)
def bBay(x0,x1,y0,y1):
 w=x1-x0;d=y1-y0;x=(x0+x1)/2;y=(y0+y1)/2
 nc=round(w/3.66);dx=w/nc
 deck(x,y,floorB-.29,w,d,.286,stone)
 for j in range(0,nc+1,2):
  for yy in (y0+.46,y,y1-.46):
   deck(x0+.26+(w-.52)*j/nc,yy,.08,.6,.6,2.09,veneer)
 for j in range(5):
  z=floorB+j*stepB
  deck(x,y,z-.23,w,d,.21,stone)
  deck(x,y,z-.014,w,d,.04,terra)
  for sg in [-1,1]:
   yy=y+sg*(d/2-.21)
   for i in range(nc):
    xx=x0+(i+.5)*dx
    deck(xx-dx/2+.12,yy,z,.43,.66,stepB,veneer)
    deck(xx,yy,z+3.19,dx,.39,.84,chalk)
    if y0<-90 and sg>0 and i%4==1:
     for side in [-1,1]:deck(xx+side*(dx*.25+.378),yy,z,dx*.5-.755,.411,3.21,chalk)
     access9(xx,yy,z,1,j in (0,2,4) and i%8==1)
    else:
     deck(xx,yy,z,dx,.37,.82,chalk)
     if i%4==2:
      for pos in (-.349,.349):deck(xx+pos*dx,yy,z+.817,dx*.17,.041,2.39,window9)
      deck(xx,yy,z+2.68,dx*.536,.039,.52,window9)
      deck(xx-.13*dx,yy-.036,z+.82,.258*dx,.031,1.89,window9)
      deck(xx,yy-.057,z+.828,.062,.093,1.878,pewter)
     else:deck(xx,yy,z+.816,dx-.37,.047,2.39,window9)
     for qx in (-.431,-.264,.264,.431):deck(xx+qx*dx,yy+sg*.087,z+.79,.086,.181,2.48,pewter)
     for zz in [.8,2.68,3.22]:deck(xx,yy+sg*.109,z+zz,dx-.35,.192,.084,zinc)
     deck(xx,yy+sg*.179,z+.71,dx-.34,.35,.11,cream)
     if i%6==0:deck(xx,yy+.24*sg,z+3.28,1.13,.16,.231,stone)
  for xx in (x0+.09,x1-.09):deck(xx,y,z,.203,d,stepB,chalk)
  for ix in range(0,nc,4):
   xx=x0+ix*dx
   if ix:deck(xx,y,z,.126,d,stepB,chalk)
   end=min(x1,xx+4*dx)
   if end-xx<8:
    deck(xx+.22,y,z+.08,.27,d-.7,2.24,zinc)
    continue
   room9(xx,end,y0,y1,z,stepB,'B',ix==8 and j in (0,2,4))
 h=floorB+5*stepB
 deck(x,y,h-.21,w,d,.21,stone);roofline(x,y,w,d,h,veneer)
 for i in range(int(w/14)):
  xx=x0+6.33+i*14
  deck(xx,y,h,2.07,1.91,.95,zinc)
  for dx in [-.5,.5]:tube(xx+dx,y,h+.93,h+1.04,.4,pewter)
for left,right,brx in [(37.86,90,65.2),(133,207,180.7)]:
 width=right-left;cx=(left+right)/2
 deck(cx,-84.9,.022,width,47.8,.061,pathstone)
 # Continuous open half-story under north & south wings. Fixed planters are set back from walkways.
 y=-84.87
 for j in range(round(width/1.22)):
  xx=left+1.22*j
  deck(xx,y,.084,.018,17.81,.009,con)
 for j in range(16):deck(cx,-94.24+1.08*j,.084,width,.018,.01,con)
 for yy in (-91.01,-81.03):
  deck(cx,yy,.087,width,.286,.017,under)
  for k in range(int(width/.265)):deck(left+.13+.265*k,yy,.102,.136,.279,.021,pewter)
 for a0,a1 in [(left+5.76,brx-2.31),(brx+2.31,right-5.76)]:
  w=a1-a0;n=max(1,round(w/9.64));pitch=w/n
  for i in range(n):
   xx=a0+(i+.5)*pitch;bw=pitch*.46;bd=3.65 if i%2 else 4.17
   deck(xx,y,.099,bw,bd,.127,soil)
   for sg in [-1,1]:
    deck(xx+sg*bw*.5,y,.118,.39,bd+.31,.28,stone)
    deck(xx,y+sg*bd*.5,.118,bw,.39,.28,stone)
    deck(xx+sg*bw*.5,y,.397,.41,bd+.38,.071,pathstone)
    deck(xx,y+sg*bd*.5,.397,bw,.41,.071,pathstone)
   ob=obj('内庭香樟 · '+str(round(xx)),variants[[2,7,9,13,4,12][int(xx)%6]])
   ob.location=xx,y,.164;ob.scale=.966,.902,R(.644,1.082);ob.rotation_euler.z=R(0,tau)
   tube(xx,y,.2,1.16,.204,chalk)
   for k in range(28):
    ex=R(-.39,.39)*bw;ey=R(-.42,.42)*bd
    if abs(ex)<.83 and abs(ey)<.83:continue
    drop(xx+ex,y+ey,.31,R(.17,.39),.26,.247,pick(leaves[2:8]),7,4)
   for k in range(52):deck(xx+R(-.45,.45)*bw,y+R(-.45,.45)*bd,.237,.079,.036,.013,pick(leaves[7:]),R(0,pi))
 finish('东侧树庭' if brx>100 else '西侧树庭')
 bBay(left,right,-104.38,-95.32)
 bBay(left,right,-76.92,-62.08)
 finish('B 组团 · 真实挑空、两列教学空间、分层窗廊与设备')
group('B2 · 横廊与顺长边下行的敞开梯')
def sideStairs(xx,sg):
 # Longitudinal run, continuous landing and a second flight, independent of the transverse walk.
 y=-90.88;w=2.35
 for j in range(4):
  z=floorB+j*stepB
  for idx in range(24):
   h=z+(idx+1)*stepB/24
   u=2.06+.311*idx+(1.22 if idx>=12 else 0)
   dx=xx+sg*u
   deck(dx,y,h-.292,.313,w,.285,terra)
   deck(dx,y,h-.023,.315,w,.026,pathstone)
   deck(dx-sg*.126,y,h+.003,.038,w,.007,rubber)
   if idx%3==0 or idx in (11,23):tube(dx,y+1.142,h-.02,h+1.064,.03,nickel)
  for f in (0,1):
   u=2.06+f*4.952
   bot=z+.1683+2.02*f
   for off in (1.077,.931,.21):
    pipe((xx+sg*u,y+1.142,bot+off),(xx+sg*(u+3.421),y+1.142,bot+1.8517+off),.034 if off>1 else .024,nickel)
   # Laminated infill follows both flights. Do not close off the intermediate landing.
   for bay in range(4):
    def inset(t,h):return (xx+sg*(u+t*3.421),y+1.142,bot+1.8517*t+h)
    a=bay*.25+.014;b=a+.222
    mesh([inset(a,.247),inset(b,.247),inset(b,.896),inset(a,.896)],[(0,1,2,3)],smoke)
    for t in (a+.015,b-.015):
     for h in (.311,.831):
      xg,yg,zg=inset(t,h)
      pipe((xg,yg-.022,zg),(xg,yg+.022,zg),.027,nickel,8)
   pipe((xx+sg*u,y-1.079,bot+.98),(xx+sg*(u+3.421),y-1.079,bot+2.8317),.035,nickel)
   v=[(xx+sg*(u+k),y+i,bot+t+dz) for k,t in [(0,0),(3.42,1.85)] for i,dz in [(-1.23,-.47),(1.23,-.47),(1.23,-.16),(-1.23,-.16)]]
   mesh(v,faces6,veneer)
  for yb,h in [(y+1.142,1.077),(y-1.079,.98)]:
   path([(xx+sg*5.481,yb,z+2.02+h),(xx+sg*5.708,yb,z+2.02+h),(xx+sg*6.719,yb,z+2.02+h),(xx+sg*7.012,yb,z+2.1883+h)],.034,nickel)
  deck(xx+sg*6.246,y,z+1.794,1.234,w,.23,terra)
  guard((xx+sg*5.64,y+1.142),(xx+sg*6.88,y+1.142),z+2.02)
  deck(xx+sg*11.58,y,z+3.792,2.04,w+.16,.264,terra)
  guard((xx+sg*10.57,y+1.142),(xx+sg*12.56,y+1.142),z+4.04)
  guard((xx+sg*12.57,y+1.142),(xx+sg*12.57,y-1.142),z+4.04)
 for j in range(5):
  z=floorB+j*stepB
  deck(xx+sg*6.3,y-1.22,z,8.65,.17,3.812,chalk)
  deck(xx+sg*6.3,y-1.113,z+.04,8.59,.071,.19,under)
  deck(xx+sg*10.77,-92.04,z,.56,.43,3.86,veneer)
  deck(xx+sg*10.77,-91.811,z+2,.36,.041,.42,blue)
 if sg>0:
  for i in range(14):
   h=.108+(floorB-.108)*(i+1)/14
   deck(xx+sg*(6.56+.295*i),y,.085,.298,w,h-.083,terra)
   if i%3==0:tube(xx+sg*(6.56+.295*i),y+1.142,h,h+1.07,.032,nickel)
  pipe((xx+sg*6.56,y+1.142,1.344),(xx+sg*10.51,y+1.142,3.482),.032,nickel)
  deck(xx+sg*11.58,y,2.1,2.09,w+.13,.296,terra)
def crosswalk(x,z,centre=False):
 deck(x,-84.56,z-.311,3.81,15.26,.342,terra)
 for side in (-1,1):
  xx=x+side*1.807
  guard((xx,-89.67 if centre else -92.16),(xx,-77.07),z+.04)
  for y in (-92.1,-89.63,-85.41,-81.19,-77.06):
   deck(xx,y,z-.35,.51,.53,4.09,veneer)
   deck(x,y,z+3.32,3.86,.28,.39,cream)
 for y in (-90.89,-87.5,-83.2,-79.19):deck(x,y,z+3.574,1.12,.49,.104,cold)
def bounceB(name,x,y,z,power,w,d,col):
 data=B.data.lights.new(name,'AREA');data.energy=power;data.color=rgb(col)[:3]
 data.shape='RECTANGLE';data.size=w;data.size_y=d
 ob=obj(name,data);ob.location=(x,y,z);ob.visible_glossy=False
for left,right,brx in [(37.86,90,65.2),(133,207,180.7)]:
 width=right-left;cx=(left+right)/2
 sideStairs(brx,1)
 if left>100:sideStairs(left+2,1)
 else:sideStairs(brx,-1)
 for k in range(round(width/11)):
  xx=left+(k+.5)*width/round(width/11)
  bounceB('天井散射',xx,-84.42,21.92,2530,10.2,12.1,'edf5ff')
  bounceB('中庭下层漫射',xx,-84.26,10.8,719,9.6,9.12,'eff6ff')
  for yy in [-70,-100,-93.7]:
   bounceB('架空层灯',xx,yy,2.032,145,3.11,.67,'fff2da')
   deck(xx,yy,2.041,1.52,.231,.091,cold)
 for x in [left+2,right-2,brx]:
  deck(x,-84.55,22.3,4.12,15.48,.372,cream)
 for x in [left+2.31,right-2.31]:
  deck(x,-84.57,22.63,3.91,15.56,.47,stone)
 for u in [left+4.45,right-4.45]:
  deck(u,-80.65,.12,.46,.41,22.74,veneer)
 for i in range(4):
  z=floorB+stepB*i
  for u in [1.03,3.41]:
   deck(cx,-77.23,z+u,width,.55,.148,veneer)
  deck(cx,-77.07,z+3.9,width,.39,.62,veneer)
  for k in range(round(width/3.66)+1):
   xx=left+k*width/round(width/3.66)
   deck(xx,-77.26,z,.513,.623,stepB,veneer)
 for j in range(6):
  u=brx-1.32+j*.54
  tube(u,-81.07,22.53,23.21,.032,pewter)
 for x in (brx-6.88 if left<100 else left+8.88,brx+6.88):
  deck(x,-90.91,22.32,10.59,2.56,.49,stone)
  deck(x,-89.61,22.7,10.59,.21,.382,cream)
 for j in range(5):
  z=floorB+j*stepB
  # The two open galleries, crosswalks and landings share a level.
  for yy in (-93.71,):
   deck(cx,yy,z-.27,width,3.45,.245,veneer)
   deck(cx,yy,z-.025,width,3.43,.046,terra)
   for u in (-1.47,1.47):deck(cx,yy+u,z+.021,width,.153,.007,expansion)
   segments=[(left+3.86,brx-12.62),(brx+12.62,right-3.86)]
   if left>100:segments=[(left+14.62,brx-1.94),(brx+12.62,right-3.86)]
   if yy>-80:segments=[(left,brx-1.95),(brx+1.95,right)]
   edgeY=yy+1.59 if yy<-80 else yy-1.59
   deck(cx,edgeY,z-.376,width,.32,.401,cream)
   for a1,a2 in segments:guard((a1,edgeY),(a2,edgeY),z+.026)
   for k in range(1,round(width/2.15)):
    xx=left+k*width/round(width/2.15)
    deck(xx,yy,z+.021,.012,3.33,.007,con)
    if k%2==1:
     deck(xx,yy+.16,z+.024,.147,1.39,.007,expansion)
     if abs(xx-brx)>12.83 and left+(14.85 if left>100 else 4.98)<xx<right-4.98:
      deck(xx,edgeY,.11,.531,.64,22.53,veneer) if j==0 else None
      deck(xx,edgeY,z,.56,.71,.181,under)
      deck(xx,yy,z+3.35,.39,3.43,.412,chalk)
      if k%8==1:tube(xx+.184,edgeY+(.419 if yy<-80 else -.419),z,z+4.05,.073,zinc)
    else:
     tube(xx,yy,z+3.617,z+3.753,.175,pewter)
     tube(xx,yy,z+3.596,z+3.625,.152,cold)
  for x in (left+2,brx,right-2):crosswalk(x,z,x==brx or (left>100 and x==left+2))
  if j==4:
   deck(cx,-77.64,z-.237,width,1.406,.293,cream)
   for q1,q2 in ((left+4,brx-1.9),(brx+1.9,right-4)):
    guard((q1,-78.24),(q2,-78.24),z+.056)
  for k in range(1,int(width/8.2)):
   bounceB('廊灯',left+7.97*k,-93.57,z+3.495,62,1.41,.49,'ffeacb')
  for sg in (-1,1):
   xx=left+.42 if sg==-1 else right-.42
   for m in range(3):
    y=-87.35+3.86*m
    deck(xx,y,z,.33,3.48,3.8,chalk)
    deck(xx-sg*.23,y,z+.79,.188,2.88,2.27,dglass)
    for k in (-1,0,1):deck(xx-sg*.35,y+1.33*k,z+.8,.14,.08,2.26,silver)
    for h0 in (1.36,2.76):deck(xx-sg*.37,y,z+h0,.19,2.88,.09,silver)
  for xx in ():
   deck(xx,-93.34,z,.41,3.16,3.86,chalk)
   deck(xx,-93.42,z,1.03,1.68,2.91,teal)
   deck(xx,-93.42,z+1.36,1.06,.68,1.37,slate)
   deck(xx,-92.58,z+.416,1.067,.381,.15,way)
 for yy in (-93.71,):
  deck(cx,yy,22.29,width,3.75,.31,cream)
  deck(cx,yy+(1.64 if yy<-84 else -1.64),22.57,width,.36,.47,stone)
 for i in range(13):
  xx=left+(i+.5)*width/13
  deck(xx,-77.45,18.62,1.07,.42,.79,zinc)
  pipe((xx,-77.67,19.02),(xx,-77.72,19.02),.303,rubber,20)
  for k in range(1,7):ring(xx,-77.733,19.02,.046*k,.0067,nickel,17)
  for k in range(11):deck(xx+.377,-77.603,18.83+.032*k,.143,.032,.018,rubber)
 for i in range(0,12,3):
  xx=left+3.08+i*width/12
  tube(xx,-77.64,.15,22.37,.076,zinc)
  for k in range(10):tube(xx,-77.64,.51+2.11*k,.59+2.11*k,.11,rubber)
 finish('B座 · 走廊、不锈钢夹胶护栏、排水管、室外机和四组双跑楼梯')
