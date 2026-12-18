import * as T from './lib/three.module.min.js'
const V=(...p)=>new T.Vector3(...p)
const mat=(hex,r=.53,m=.05)=>new T.MeshStandardMaterial({color:hex,roughness:r,metalness:m})
const gold=mat(0xffb32c,.27,.26),skin=mat(0xdea379),shell=mat(0xfff7de,.32),dark=mat(0x162331,.62),rubber=mat(0x171b22,.88)
const metal=mat(0xadb8c5,.25,.75),rim=mat(0x5d6773,.34,.51),denim=mat(0x253456,.78),coat=mat(0x255599,.69),stitch=mat(0x6083ae)
const lamp=new T.MeshStandardMaterial({color:0xfff6dc,emissive:0xffecce,emissiveIntensity:.7})
const tail=new T.MeshStandardMaterial({color:0xfa3b33,emissive:0xff1515,emissiveIntensity:1.35})
const mirror=mat(0x9dc6df,.19,.31)
const sphere=new T.SphereGeometry(1,24,16)
function group(parent,x=0,y=0,z=0){let o=new T.Group();o.position.set(x,y,z);parent.add(o);return o}
function make(parent,geo,m,x=0,y=0,z=0){const obj=new T.Mesh(geo,m);obj.position.set(x,y,z);parent.add(obj);obj.castShadow=true;obj.receiveShadow=true;return obj}
function orb(parent,m,x,y,z,w,h,d){const o=make(parent,sphere,m,x,y,z);o.scale.set(w,h,d);return o}
function cyl(parent,m,a,b,r,t=r,n=16){
 const from=V(...a),to=V(...b);const q=to.clone().sub(from)
 const o=make(parent,new T.CylinderGeometry(t,r,q.length(),n),m)
 o.position.copy(from.lerp(to,.5));o.quaternion.setFromUnitVectors(V(0,1,0),q.normalize());return o
}
function hose(parent,m,points,r){
 return make(parent,new T.TubeGeometry(new T.CatmullRomCurve3(points.map(p=>V(...p))),Math.max(points.length*4,12),r,8,false),m)
}
function profile(parent,m,rings){
 const points=[],ix=[];let k=0;const n=28
 for(const [y,z,w,d] of rings){
  for(let j=0;j<n;j++){
   const a=j*Math.PI*2/n;points.push(Math.sin(a)*w,y,z+Math.cos(a)*d)
   if(k){const a=(k-1)*n+j,b=(k-1)*n+(j+1)%n;ix.push(a,b,a+n,b,b+n,a+n)}
  }
  k++
 }
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(points,3));g.setIndex(ix);g.computeVertexNormals()
 return make(parent,g,m)
}
function ring(parent,m,p,r,tube,axis='x'){
 let q=make(parent,new T.TorusGeometry(r,tube,10,42),m,...p)
 if(axis==='x')q.rotation.y=Math.PI/2
 if(axis==='y')q.rotation.x=Math.PI/2
 return q
}
function screen(parent,txt,x,y,z,w,h,rot=0){
 const can=document.createElement('canvas');can.width=384;can.height=128
 const ctx=can.getContext('2d');ctx.fillStyle='#213647';ctx.fillRect(0,0,384,128)
 ctx.fillStyle='#e5f6fa';ctx.font='bold 69px Arial';ctx.textAlign='center';ctx.fillText(txt,192,85)
 const mp=new T.CanvasTexture(can);mp.colorSpace=T.SRGBColorSpace
 const o=make(parent,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:mp}),x,y,z);o.rotation.x=rot;return o
}
export function scooter(scene){
 const root=group(scene),frame=group(root),steer=group(frame,0,0,-.57),human=group(frame),gloves=group(steer)
 root.name='潇湘 · 电动车与骑手';frame.name='踏板电动车';steer.name='前叉和车把';human.name='骑手';gloves.name='骑手视角双手'
 function wheel(base,z){
  const hub=group(base,0,.233,z)
  ring(hub,rubber,[0,0,0],.185,.049)
  ring(hub,rim,[0,0,0],.142,.018)
  cyl(hub,metal,[-.055,0,0],[.055,0,0],.059)
  for(const s of [-1,1]){
   ring(hub,rim,[s*.04,0,0],.177,.005)
   ring(hub,metal,[s*.036,0,0],.127,.006)
  }
  for(let i=0;i<9;i++){
   let a=i*2*Math.PI/9
   cyl(hub,rim,[0,.041*Math.sin(a),.041*Math.cos(a)],[0,.147*Math.sin(a+.3),.147*Math.cos(a+.3)],.013,.009,7)
  }
  return hub
 }
 const front=wheel(steer,0),rear=wheel(frame,.577);front.name="前轮";rear.name="后轮"
 for(const s of [-1,1]){
  cyl(steer,metal,[s*.077,.224,0],[s*.077,.716,.102],.029,.023)
  cyl(steer,rim,[s*.077,.224,0],[s*.077,.396,.042],.036,.037)
  cyl(frame,rim,[s*.083,.226,.604],[s*.099,.3,-.047],.027)
  cyl(frame,metal,[s*.089,.243,.569],[s*.113,.586,.396],.024)
  hose(frame,rim,Array.from({length:64},(_,i)=>[s*.104+Math.cos(i*.91)*.034,.315+i*.00384,.545-i*.00194+Math.sin(i*.91)*.034]),.006)
 }
 profile(frame,gold,[[.175,.05,.085,.39],[.194,.05,.184,.501],[.262,.054,.195,.572],[.314,.061,.19,.523],[.326,.062,.143,.473]])
 orb(frame,rubber,0,.311,-.183,.182,.022,.337)
 for(let i=-3;i<=3;i++)cyl(frame,rim,[i*.038,.331,-.401],[i*.038,.331,.005],.003)
 profile(frame,gold,[[.268,.306,.114,.195],[.398,.343,.185,.318],[.532,.35,.217,.423],[.62,.352,.218,.436],[.713,.343,.168,.373],[.742,.296,.127,.336]])
 profile(frame,dark,[[.667,.328,.18,.365],[.708,.332,.213,.407],[.776,.339,.216,.396],[.801,.337,.185,.356],[.812,.34,.017,.036]])
 ring(frame,dark,[0,.762,.358],.188,.007,'y').scale.y=1.97
 hose(frame,metal,[[-.192,.656,.519],[-.218,.779,.693],[-.16,.794,.806],[0,.795,.829],[.16,.794,.806],[.218,.779,.693],[.192,.656,.519]],.017)
 orb(frame,rubber,0,.372,.769,.12,.19,.041)
 orb(frame,dark,0,.608,.759,.168,.075,.051)
 orb(frame,tail,0,.619,.781,.145,.053,.046)
 screen(frame,'CSU 026',0,.404,.818,.217,.082,-.1)
 for(const s of [-1,1])orb(frame,gold,s*.177,.566,.76,.035,.018,.031)
 profile(steer,gold,[[.293,.184,.145,.145],[.489,.115,.198,.142],[.779,.135,.205,.122],[.889,.16,.16,.102],[.941,.181,.098,.072]])
 orb(steer,dark,0,.904,.18,.097,.171,.059)
 orb(steer,gold,0,.423,0,.117,.059,.247)
 cyl(steer,rim,[0,.91,.18],[0,1.06,.205],.04)
 orb(steer,gold,0,1.066,.15,.196,.123,.149)
 cyl(steer,metal,[0,1.068,.046],[0,1.068,-.017],.095,.107,32)
 cyl(steer,lamp,[0,1.068,-.014],[0,1.068,-.027],.092,.087,32)
 orb(steer,dark,0,1.098,.257,.124,.083,.055)
 const dial=screen(steer,'00',0,1.145,.324,.162,.063,-.662)
 const pix=dial.material.map.image.getContext('2d');let previous=-1
 for(const s of [-1,1]){
  cyl(steer,metal,[0,1.04,.159],[s*.346,1.08,.286],.017)
  cyl(steer,dark,[s*.239,1.07,.249],[s*.383,1.081,.301],.029)
  hose(steer,metal,[[s*.201,1.09,.191],[s*.285,1.245,.176],[s*.364,1.289,.163]],.009)
  orb(steer,dark,s*.373,1.305,.164,.085,.061,.022)
  orb(steer,mirror,s*.373,1.305,.174,.075,.051,.019)
  cyl(steer,metal,[s*.215,1.046,.214],[s*.365,1.043,.207],.008)
  orb(steer,lamp,s*.128,.824,.062,.02,.061,.027)
  const gp=[s*.318,1.091,.277]
  orb(gloves,dark,...gp,.062,.048,.059)
  orb(gloves,rubber,s*.28,1.082,.303,.034,.027,.046)
  cyl(gloves,coat,[s*.262,.984,.652],[s*.317,1.066,.335],.089,.051)
  cyl(gloves,dark,[s*.317,1.062,.36],[s*.317,1.071,.321],.055,.051)
 }
 orb(human,denim,0,.869,.21,.193,.107,.141)
 profile(human,coat,[[.87,.189,.168,.106],[.923,.191,.222,.158],[1.098,.146,.194,.134],[1.302,.086,.232,.151],[1.376,.076,.194,.123],[1.401,.077,.086,.065]])
 orb(human,stitch,0,1.336,.184,.185,.074,.102)
 cyl(human,skin,[0,1.361,.079],[0,1.504,.036],.07)
 orb(human,skin,0,1.55,.024,.115,.143,.122)
 orb(human,dark,0,1.588,.022,.15,.147,.163)
 orb(human,shell,0,1.631,.022,.158,.153,.168)
 orb(human,dark,0,1.59,-.097,.137,.081,.085)
 orb(human,gold,0,1.592,.182,.078,.015,.007)
 for(const s of [-1,1])cyl(human,metal,[s*.143,1.59,.015],[s*.166,1.59,.015],.026)
 // Canvas day pack, its shoulder webbing and a reflective insert.
 const canvas=mat(0x15304a,.89),trim=mat(0x486079,.68)
 for(const s of [-1,1]){
  hose(human,canvas,[[s*.157,1.067,.272],[s*.131,1.291,.279],[s*.128,1.386,.099],[s*.168,1.324,-.048],[s*.201,1.024,.034]],.023)
  cyl(human,gold,[s*.164,1.187,.302],[s*.16,1.228,.292],.012)
 }
 profile(human,canvas,[[.981,.311,.119,.054],[1.022,.333,.162,.1],[1.206,.301,.155,.119],[1.303,.237,.146,.131],[1.347,.229,.124,.094],[1.36,.22,.026,.027]])
 orb(human,trim,0,1.107,.404,.143,.084,.043)
 hose(human,dark,[[-.126,1.13,.408],[-.086,1.153,.431],[0,1.159,.44],[.1,1.149,.424],[.126,1.13,.408]],.007)
 cyl(human,metal,[-.078,1.217,.42],[.078,1.217,.42],.007)
 orb(human,gold,0,1.269,.39,.031,.016,.011)
 hose(human,gold,[[-.152,1.624,.055],[-.111,1.617,.142],[0,1.609,.19],[.111,1.617,.142],[.152,1.624,.055]],.007)
 // Contact shadows remain attached even between updates of the street shadow map.
 const ca=document.createElement('canvas');ca.width=ca.height=128
 const cx=ca.getContext('2d'),grad=cx.createRadialGradient(64,64,3,64,64,64)
 grad.addColorStop(0,'rgba(0,0,0,.61)');grad.addColorStop(.62,'rgba(0,0,0,.22)');grad.addColorStop(1,'rgba(0,0,0,0)')
 cx.fillStyle=grad;cx.fillRect(0,0,128,128)
 const shadow=make(root,new T.PlaneGeometry(1.13,2.37),new T.MeshBasicMaterial({map:new T.CanvasTexture(ca),transparent:true,depthWrite:false}),0,.015,0)
 shadow.rotation.x=-Math.PI/2;shadow.castShadow=false;shadow.name='接触阴影'
 function graySole(){return rim}
 // Pelvis follows the seat, one supporting foot, or the walking stride.
 const body=group(scene),pivot=group(body),limbs=[]
 pivot.add(human);human.position.set(0,-.888,-.202)
 const up=V(0,1,0)
 const link=(o,a,b)=>{
  o.position.copy(a).lerp(b,.5)
  const d=b.clone().sub(a);o.scale.y=d.length()
  o.quaternion.setFromUnitVectors(up,d.normalize())
 }
 for(const side of [-1,1]){
  const bone=(m,r,t)=>cyl(pivot,m,[0,0,0],[0,1,0],r,t)
  limbs.push({side,thigh:bone(denim,.105,.083),shin:bone(denim,.084,.054),knee:orb(pivot,denim,0,0,0,.087,.086,.085),
   boot:orb(pivot,shell,0,0,0,.076,.061,.137),sole:orb(pivot,rim,0,0,0,.078,.02,.142),
   upper:bone(coat,.09,.071),lower:bone(coat,.071,.048),elbow:orb(pivot,coat,0,0,0,.071,.073,.075),
   glove:orb(pivot,rubber,0,0,0,.061,.065,.066),shoulder:orb(pivot,coat,0,0,0,.094,.092,.093)})
 }
 function pose(r,veh,action,first){
  const p=action?.t??1,fall=action?.type==='fall'
  let t=action?(action.type==='mount'?1-p:p):r.walking?1:0
  const smooth=u=>{u=Math.min(1,Math.max(0,u));return u*u*(3-2*u)}
  const lift=fall?smooth(t*3):smooth(t)
  const walk=action?0:Math.min(1,Math.abs(r.speed)*.78)
  const wave=Math.sin(r.walked*4.24)*walk
  const lean=fall?smooth((p-.06)*2.48)*(1-smooth((p-.61)/.39)):0
  const foot=action?.foot||r
  const side=action?.side||veh.side||1
  const swing=fall?smooth(p*2.42):smooth((t-.14)/.86)
  const mix=(a,b)=>a+(b-a)*swing
  body.visible=!!action||!first
  body.position.set(mix(veh.x,foot.x),mix(veh.h,foot.h)+.012,-mix(veh.y,foot.y))
  const da=foot.a+(r.walking&&!action?r.strafe||0:0)-veh.a
  body.rotation.y=-veh.a-Math.atan2(Math.sin(da),Math.cos(da))*swing
  const drop=.708*lean
  pivot.position.set(0,.888+lift*.038+.033*wave*wave+.088*Math.sin(t*Math.PI)-drop,.202*(1-lift))
  pivot.rotation.set((1-lift)*veh.pitch+.15*wave*wave-.08*lift-.24*lean,0,-veh.tilt*(1-lift)-side*(lean*1.42+.105*Math.sin(t*Math.PI)))
  const down=fall?smooth(p*3.1):action?.fallen?smooth(t*2):veh.fallen?1:0
  frame.rotation.z=-veh.tilt+side*down*1.29
  frame.position.y=down*.14
  for(const o of limbs){
   const s=o.side,u=wave*s,step=lift*(1-lift)*4
   const hip=V(s*.099,0,0)
   const ankle=V(s*(.128+.149*step),-.481-.358*lift+.14*Math.max(0,Math.cos(r.walked*4.24)*s)*walk+(s===side?-.15:.12)*step,-.236*(1-lift)+.304*u-.198*step)
   const mid=hip.clone().lerp(ankle,.5),d=ankle.clone().sub(hip)
   const bend=Math.sqrt(Math.max(.001,.435**2-d.lengthSq()*.25))
   const knee=mid.addScaledVector(V(0,-d.z,d.y).normalize(),bend)
   link(o.thigh,hip,knee);link(o.shin,knee,ankle);o.knee.position.copy(knee)
   o.boot.position.copy(ankle);o.boot.position.z-=.057;o.boot.position.y-=.012
   o.sole.position.copy(o.boot.position);o.sole.position.y-=.05
   const shoulder=V(s*.183,.427,-.126),elbow=V(s*(.274+.195*lean),.165+.077*lean,-.18+.145*lift-.126*u)
   const palm=V(s*(.302+.28*lean),.192-.298*lift+.25*lean+.045*u*u,-.504+.4*lift-.289*u)
   link(o.upper,shoulder,elbow);link(o.lower,elbow,palm)
   o.elbow.position.copy(elbow);o.glove.position.copy(palm);o.shoulder.position.copy(shoulder)
  }
  return body.position
 }
 return {pose,body,root,frame,human,steer,front,rear,tail,update(r,h,first,braking){
  const value=Math.round(3.6*Math.abs(r.speed||0))
  if((first||previous===-1)&&value!==previous){
   previous=value;pix.fillStyle='#142735';pix.fillRect(0,0,384,128)
   pix.fillStyle='#ffffff';pix.font='bold 107px Arial';pix.textAlign='right';pix.fillText(String(value).padStart(2,'0'),213,105)
   pix.textAlign='left';pix.fillStyle='#bcfbde';pix.font='bold 28px Arial';pix.fillText('km/h',241,100)
   for(let j=0;j<4;j++)pix.fillRect(244+17*j,31,12,23)
   dial.material.map.needsUpdate=true
  }
  root.position.set(r.x,h,-r.y);root.rotation.y=-r.a
  frame.rotation.z=-r.tilt
  human.visible=true;gloves.visible=first;steer.rotation.y=-r.turn*.35
  rear.rotation.x=front.rotation.x=-r.travel/.23
  tail.emissiveIntensity=braking?4.3:.84
 }}
}
