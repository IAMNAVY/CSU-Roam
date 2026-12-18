import {floorAt} from './levels.mjs'
// Grid coordinates are metres east / north. Heights use 3 cm steps.
// Empty pages are a single value. A mixed page is a 64x64 array of contacts.
export class Surface {
 constructor(buf,routes=[]){
  this.layers=new Map()
  for(const rect of routes){
   const [left,right,bottom,top]=rect
   for(let i=Math.floor(left/4);i<=Math.floor(right/4);i++)
    for(let j=Math.floor(bottom/4);j<=Math.floor(top/4);j++){
     const key=i*2048+j
     if(!this.layers.has(key))this.layers.set(key,[])
     this.layers.get(key).push(rect)
    }
  }
  const [w,h,s]=new Int32Array(buf,0,3),[x0,top,dx]=new Float32Array(buf,12,3)
  Object.assign(this,{w,h,s,x0,top,dx,map:new Uint32Array(buf,24,w*h),data:new Uint8Array(buf,24+w*h*4)})
 }
 layer(x,y,z){
  const candidates=this.layers.get(Math.floor(x/4)*2048+Math.floor(y/4))
  if(!candidates)return Infinity
  let best=Infinity,d=.465
  for(const [l,r,b,t,h] of candidates)if(x>=l&&x<=r&&y>=b&&y<=t&&Math.abs(z-h)<d){d=Math.abs(z-h);best=h}
  return best
 }
 at(x,y){
  const col=Math.floor((x-this.x0)/this.dx),row=Math.floor((this.top-y)/this.dx)
  if(col<0||row<0||col>=this.w*64||row>=this.h*64)return Infinity
  const b=this.map[(row>>6)*this.w+(col>>6)]
  const k=b<256?b:this.data[((b-256)<<12)+(row&63)*64+(col&63)]
  return k===255?Infinity:k*.03
 }
}
// Project a blocked step onto a clear tangent. Exact cardinal directions matter
// because the street raster and the edges of the stair strips are axis-aligned.
const tangents=Array.from({length:16},(_,i)=>{
 const a=i*Math.PI/16
 return [i===8?0:Math.cos(a),Math.sin(a)]
})
export class Rider{
 constructor(map,ground){
  this.map=map;this.ground=ground;this.odometer=0;this.walked=0
  this.place(17)
 }
 place(id){
  const [,,,x,y,a]=this.map.locations[id]
  Object.assign(this,{x,y,a,id,speed:0,turn:0,tilt:0,travel:0,blocked:false,walking:false,parked:null,pitch:0,bounce:0,safeDistance:0,fallen:false,strafe:0})
  this.history=[];this.impact=null;this.h=this.ground.at(x,y);this.lastSafe=[x,y,a]
  if(!this.fits(x,y,a))throw Error('起点被占用 '+id)
 }
 at(x,y,foot=this.walking,z=this.h){
  return foot?floorAt(this.ground,x,y,z):this.ground.at(x,y)
 }
 fits(x,y,a,foot=this.walking){
  const center=this.at(x,y,foot)
  if(!Number.isFinite(center))return false
  const sn=Math.sin(a),cs=Math.cos(a)
  for(let k=foot?0:-2;k<=(foot?0:2);k++){
   const m=x+k*.305*sn,n=y+k*.305*cs
   for(let j=-1;j<2;j++){
    const v=this.at(m+j*(foot?.15:.218)*cs,n-j*(foot?.15:.218)*sn,foot,center)
    if(!Number.isFinite(v)||Math.abs(v-center)>(foot?.58:.89))return false
   }
  }
  if(foot&&this.parked){
   const p=this.parked,u=x-p.x,v=y-p.y
   if(Math.abs(center-p.h)<1.31&&Math.abs(u*Math.sin(p.a)+v*Math.cos(p.a))<.93&&Math.abs(u*Math.cos(p.a)-v*Math.sin(p.a))<.45)return false
  }
  return true
 }
 get distance(){return this.parked?Math.hypot(this.x-this.parked.x,this.y-this.parked.y,this.h-this.parked.h):0}
 dismount(){
  if(this.walking){
   this.impact=null
   if(this.distance>2.6||Math.abs(this.h-this.parked.h)>.72)return false
   for(let j=1;j<9;j++)if(!Number.isFinite(this.at(this.x+(this.parked.x-this.x)*j/9,this.y+(this.parked.y-this.y)*j/9)))return false
   const p=this.parked
   Object.assign(this,{...p,history:[],fallen:false,walking:false,parked:null,blocked:false,speed:0})
   return true
  }
  this.parked={x:this.x,y:this.y,a:this.a,turn:0,tilt:0,travel:this.travel,h:this.h,pitch:this.pitch,bounce:0}
  for(const d of [.84,1.06,1.44])for(const k of [1,-1,.5,-.5,1.5,-1.5,0,2]){
   const dir=this.a+k*Math.PI/2
   let ok=true,x,y
   for(let j=1;j<=6;j++){
    x=this.x+Math.sin(dir)*d*j/6;y=this.y+Math.cos(dir)*d*j/6
    if(Math.abs(this.ground.at(x,y)-this.h)>.48)ok=false
   }
   if(ok&&this.fits(x,y,this.a,true)){
    this.history=[];this.walking=true;this.x=x;this.y=y;this.speed=this.turn=this.tilt=this.pitch=this.bounce=0
    this.h=this.at(x,y,true);this.blocked=false;return true
   }
  }
  this.parked=null;return false
 }
 crash(){
  const speed=this.speed
  if(!this.dismount())return false
  this.parked.fallen=true
  this.impact={speed}
  return true
 }
 reset(){
  this.history=[]
  this.impact=null
  if(this.walking){const p=this.parked;Object.assign(this,p,{fallen:false});this.walking=false;this.parked=null}
  else [this.x,this.y,this.a]=this.lastSafe
  this.h=this.ground.at(this.x,this.y);this.turn=this.tilt=this.speed=this.pitch=this.bounce=0;this.blocked=false
 }
 turnAround(){this.a+=Math.PI;this.speed=this.tilt=this.turn=0;this.blocked=false}
 remember(){
  const {x,y,a,h,walking}=this
  const last=this.history.at(-1)
  if(last&&Math.hypot(last.x-x,last.y-y)<.72)return
  const z=this.at(x,y,walking,h)
  if(!Number.isFinite(z)||!this.fits(x,y,a))return
  this.history.push({x,y,a,h:z})
  if(this.history.length>54)this.history.shift()
 }
 unstuck(){
  const old=this.h
  const attempt=(p)=>{
   this.h=p.h
   const ok=this.fits(p.x,p.y,p.a)&&[0,Math.PI/2,Math.PI,1.5*Math.PI].every(d=>{
    const x=p.x+.135*Math.sin(d),y=p.y+.135*Math.cos(d)
    return this.fits(x,y,p.a)
   })
   this.h=old
   if(!ok)return false
   Object.assign(this,p,{speed:0,turn:0,tilt:0,bounce:0,pitch:0,strafe:0,impact:null,blocked:false})
   return true
  }
  for(let i=this.history.length-1;i>=0;i--){
   const p=this.history[i]
   if(Math.hypot(p.x-this.x,p.y-this.y)<1.6)continue
   if(attempt(p)){this.history.length=i;return 'trail'}
  }
  // Never look for a lower level through the floor, or through a nearby wall.
  for(let d=.74;d<=3.33;d+=.36)for(let j=0;j<16;j++){
   const a=this.a+Math.PI+j*Math.PI/8,dx=Math.sin(a),dy=Math.cos(a)
   let ok=true
   for(let u=.18;u<=d;u+=.095){
    const h=this.at(this.x+u*dx,this.y+u*dy)
    if(!Number.isFinite(h)||Math.abs(h-old)>.42){ok=false;break}
   }
   if(!ok)continue
   const x=this.x+dx*d,y=this.y+dy*d,h=this.at(x,y)
   if(Number.isFinite(h)&&attempt({x,y,h,a:this.a})){this.history=[];return 'near'}
  }
  if(this.parked){this.reset();return 'bike'}
  this.place(this.id);return 'start'
 }
 tick(dt,key){
  if(!this.blocked)this.remember()
  const steps=Math.max(1,Math.ceil(dt/.0055))
  for(let step=0;step<steps;step++){this.move(dt/steps,key);if(this.impact){this.speed=0;break}}
 }
 slide(dx,dy,a,apply){
  const len=Math.hypot(dx,dy)
  if(len<1e-7)return false
  const fast=!this.walking&&Math.abs(this.speed)>3.6
  const look=this.walking?.115:.245
  let best=len*(fast?.54:.14),sx=0,sy=0
  for(const [tx,ty] of tangents){
   const along=tx*dx+ty*dy,d=Math.abs(along)
   if(d<=best)continue
   // Probe beyond this substep so a tiny gap in front never masquerades as
   // a route along the wall. Only the projected, validated substep is applied.
   const probe=Math.sign(along)*look
   if(!this.fits(this.x+tx*probe,this.y+ty*probe,a))continue
   if(!this.fits(this.x+tx*along,this.y+ty*along,a))continue
   best=d;sx=tx*along;sy=ty*along
  }
  return (sx!==0||sy!==0)&&apply(this.x+sx,this.y+sy,a)
 }
 move(dt,k){
  const approach=(u,v,d)=>u+Math.max(-d,Math.min(d,v-u)),foot=this.walking
  const ax=Number(k.analogX)||0,ay=Number(k.analogY)||0
  const free=foot&&(ax!==0||ay!==0)
  const throttle=k.up?1:k.down?-1:ay
  const target=k.brake?0:free?Math.min(1,Math.hypot(ax,ay))*2.36:throttle*(throttle>0?(foot?2.36:50/3.6):(foot?1.7:2.6))
  const accel=foot?10:k.brake?11.4:target*this.speed<0?7.2:target?4.41:3.68
  this.speed=approach(this.speed,target,accel*dt)
  this.turn=approach(this.turn,k.right?1:k.left?-1:foot?0:ax,dt*(foot?11:6.5))
  this.tilt=approach(this.tilt,foot?0:this.turn*Math.min(.185,Math.abs(this.speed)*.031),dt*1.2)
  const rot=foot?2.065:(1.42-.43*Math.min(1,Math.abs(this.speed)*.08))
  const da=this.turn*rot*(this.speed<-.15&&!foot?-1:1)*dt
  const dir=this.a+da,dist=this.speed*dt
  if(free)this.strafe=Math.atan2(ax,ay)
  else if(!foot||Math.abs(this.speed)<.01||throttle)this.strafe=0
  const heading=dir+(foot?this.strafe||0:0)
  const test=(x,y,a)=>{
   const old=this.at(this.x,this.y),h=this.at(x,y)
   if(!Number.isFinite(h)||Math.abs(h-old)>(foot?.58:.84)||!this.fits(x,y,a))return false
   const delta=Math.hypot(x-this.x,y-this.y)
   if(foot)this.walked+=delta
   else{this.odometer+=delta;this.safeDistance+=delta;this.travel+=delta*Math.sign(this.speed)}
   if(!foot&&Math.abs(h-old)>.135&&Math.abs(this.speed)>3.35){
    this.speed*=.943;this.bounce=Math.min(.104,Math.abs(this.speed)*.0072)
   }
   this.x=x;this.y=y;this.a=a
   return true
  }
  const dx=Math.sin(heading)*dist,dy=Math.cos(heading)*dist
  if(test(this.x+dx,this.y+dy,dir)||this.slide(dx,dy,dir,test)||
     (da!==0&&this.slide(dx,dy,this.a,test))){
   if(Math.abs(dist)>.0006)this.blocked=false
   if(!foot){
    if(this.safeDistance>2.9&&this.fits(this.x,this.y,dir+Math.PI/2)){
     this.safeDistance=0;this.lastSafe=[this.x,this.y,dir]
    }
   }
  }else{
   if(da&&!test(this.x,this.y,dir)){
    for(const sign of [1,-1])if(test(this.x+Math.cos(dir)*sign*.008,this.y-Math.sin(dir)*sign*.008,dir))break
   }
   // A high step and a blocked cell are different contacts. Only impact with a solid can eject the rider.
   if(!foot&&Math.abs(this.speed)>3.6){
    const front=(this.speed>0?.61:-.61)+dist
    const solid=[-.218,0,.218].some(lat=>!Number.isFinite(this.ground.at(
     this.x+Math.sin(dir)*front+Math.cos(dir)*lat,this.y+Math.cos(dir)*front-Math.sin(dir)*lat)))
    if(solid&&this.crash())return
   }
   this.speed=0;this.blocked=true
  }
  const sx=Math.sin(this.a)*.576,sy=Math.cos(this.a)*.576
  const cur=this.at(this.x,this.y)
  let up=foot?cur:this.ground.at(this.x+sx,this.y+sy),rear=foot?cur:this.ground.at(this.x-sx,this.y-sy)
  if(!Number.isFinite(up))up=cur
  if(!Number.isFinite(rear))rear=cur
  this.bounce*=Math.exp(-dt*11)
  this.pitch+=(Math.atan2(up-rear,1.152)-this.pitch)*(1-Math.exp(-dt*17))
  this.h+=((foot?cur:Math.max(cur-.042,(up+rear)*.5))+this.bounce-this.h)*(1-Math.exp(-dt*(foot?20:33)))
 }
}
