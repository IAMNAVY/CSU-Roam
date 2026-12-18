# Local +Y to tail. All details share the prototype mesh for each finish.
def basket17(y,z,paint):
 deck(0,y,z,.337,.274,.024,paint)
 for k in range(3):
  a=.162+k*.014;b=.129+k*.012
  path([(i*a,y+j*b,z+.103*k) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]],.009 if k<2 else .014,paint,5)
 for sg in (-1,1):
  for k in range(-2,3):
   pipe((sg*.161,y+k*.064,z),(sg*.19,y+k*.076,z+.21),.006,paint,4)
   pipe((k*.081,y+sg*.129,z),(k*.094,y+sg*.153,z+.21),.006,paint,4)
def scooter17(paint):
 def shell(layers,m,n=12):
  loft([(w*cos(tau*j/n),y+d*sin(tau*j/n),z) for z,y,w,d in layers for j in range(n)],n,m)
 for y in (-.55,.55):
  for r,b,m in [(.186,.046,under),(.139,.019,pewter)]:
   path([(0,y+r*cos(t),.232+r*sin(t)) for t in np.linspace(0,tau,17)],b,m,7)
  pipe((-.066,y,.232),(.066,y,.232),.061 if y<0 else .128,rubber,10)
  for j in range(5):
   t=j*tau/5
   pipe((0,y,.232),(0,y+.143*cos(t),.232+.143*sin(t)),.017,zinc,4)
  for sg in (-1,1):
   pipe((sg*.072,y,.232),(sg*.082,y*.76,.571),.024,nickel,6)
   pipe((sg*.079,y,.232),(sg*.079,y*.84,.414),.031,rubber,6)
  path([(0,y+.263*cos(t),.232+.263*sin(t)) for t in np.linspace(.37,pi-.28,10)],.051,paint,6)
 shell([(.172,0,.159,.44),(.219,0,.211,.484),(.276,0,.187,.462)],paint)
 deck(0,-.079,.264,.329,.508,.024,under)
 shell([(.264,.223,.167,.217),(.474,.336,.204,.392),(.592,.355,.211,.424),(.631,.378,.188,.396)],paint)
 shell([(.61,.347,.179,.373),(.673,.347,.204,.381),(.749,.357,.182,.341),(.761,.382,.157,.287)],under)
 shell([(.232,-.344,.112,.101),(.584,-.435,.194,.128),(.821,-.444,.137,.086)],paint)
 shell([(.844,-.46,.11,.067),(.924,-.46,.181,.13),(1.017,-.442,.129,.083)],paint)
 pipe((0,-.44,.722),(0,-.446,.949),.048,pewter,8)
 pipe((0,-.525,.93),(0,-.603,.931),.082,nickel,12)
 pipe((0,-.603,.931),(0,-.614,.931),.069,rim,12)
 for sg in (-1,1):
  path([(0,-.465,.949),(sg*.192,-.426,.965),(sg*.32,-.367,.956)],.021,rubber,6)
  pipe((sg*.197,-.424,.961),(sg*.329,-.367,.956),.029,under,6)
  path([(sg*.143,-.414,.97),(sg*.18,-.438,1.088),(sg*.288,-.46,1.167)],.012,nickel,5)
  drop(sg*.29,-.463,1.171,.078,.032,.051,under,8,4)
  drop(sg*.29,-.439,1.171,.069,.013,.044,pewter,8,4)
  drop(sg*.109,.724,.568,.047,.031,.033,scarlet,6,4)
  pipe((sg*.123,.065,.221),(sg*.163,.166,.012),.014,under,5)
 deck(0,.776,.366,.19,.024,.104,greenroof)
 if paint in [ochre,pewter,slate]:basket17(-.636,.586,rubber)
 if paint in [rim,dark]:
  shell([(.722,.69,.133,.112),(.835,.693,.142,.113),(.869,.693,.115,.086)],under)
