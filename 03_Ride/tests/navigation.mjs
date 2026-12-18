import fs from 'node:fs'
import {gunzipSync} from 'node:zlib'
import {Rider,Surface} from '../../docs/ride.mjs'
import assert from 'node:assert/strict'
const map=JSON.parse(fs.readFileSync(new URL('../../docs/scene/map.json',import.meta.url)))
const bytes=gunzipSync(fs.readFileSync(new URL('../../docs/scene/ground.bin',import.meta.url)))
const ground=new Surface(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength))
const r=new Rider(map,ground)
for(const [i] of map.locations.entries())r.place(i)
function go(x,y){
 const dist=Math.hypot(r.x-x,r.y-y)
 r.a=Math.atan2(x-r.x,y-r.y);r.speed=0
 for(let j=0;j<900;j++){
  const d=Math.hypot(x-r.x,y-r.y)
  if(d<.022){r.speed=0;return}
  r.tick(.01,{up:true})
  if(r.blocked){throw Error('blocked toward '+[x,y]+' from '+[r.x,r.y,r.h,r.at(r.x,r.y)])}
 }
 throw Error('timeout')
}
const trip=[[71.23,-93.72],[71.23,-90.88],[76.99,-90.88],[76.99,-93.72]]
for(let j=0;j<4;j++)trip.push([65.2,-93.72],[65.2,-90.88],[76.99,-90.88],[76.99,-93.72])
const start=trip[0]
Object.assign(r,{walking:true,parked:null,x:start[0],y:start[1],h:ground.at(...start)})
for(const [x,y] of trip){go(x,y);console.log(x,y,r.h.toFixed(2))}
assert.ok(r.h>18.48)
for(const [x,y] of trip.reverse())go(x,y)
assert.ok(r.h<.5)
console.log('stairs PASS',r.h)
for(const shift of [135-65.2,180.7-65.2]){
 const path=trip.slice().reverse().map(([x,y])=>[x+shift,y])
 r.place(17)
 Object.assign(r,{walking:true,x:path[0][0],y:path[0][1],h:ground.at(...path[0])})
 for(const [x,y] of path)go(x,y)
 assert(r.h>18.48)
 for(const [x,y] of path.reverse())go(x,y)
 assert(r.h<.5)
 console.log('B east stairs PASS',shift)
}

for(const id of [17,18,21,22,23,24]){
 r.place(id);assert(r.dismount());assert(r.walking);assert(r.dismount());assert(!r.walking)
}
r.place(17)
let event
for(let k=0;k<3000&&!r.impact;k++)r.tick(.02,{up:true})
console.log('ride',r.x,r.y,r.odometer,r.impact,r.walking,r.parked?.fallen)
assert(r.odometer>69)
if(r.impact){assert(r.walking&&r.parked.fallen);assert(r.dismount());assert(!r.walking)}
for (const k of ['wall','tree','curb','slope']){
 const z=(x,y)=>k==='wall'? (y>11?Infinity:0):k==='tree'?(Math.hypot(x,y-11)<.23?Infinity:0):k==='curb'?(y>=11&&y<14?.4:0):Math.max(0,Math.min(3,.31*(y-11)))
 const r=new Rider({locations:Array(18).fill(['',0,0,0,0,0])},{at:z})
 let peak=0
 for(let j=0;j<230&&!r.impact;j++){r.tick(.02,{up:true});peak=Math.max(peak,r.h)}
 if(k==='tree'||k==='wall'){assert(r.walking&&r.parked.fallen&&r.impact);assert(r.dismount());assert(!r.walking)}
 else assert(!r.impact&&r.y>25&&peak>.32)
 console.log(k,'PASS',r.y,peak)
}
Object.assign(r,{walking:true,parked:null,x:-17.79,y:-154.54,h:.312,blocked:false,impact:null})
go(-30,-154.54);assert(r.h>4.8)
go(-17.79,-154.54);assert(r.h<.5)
console.log('food PASS')

{
 const rider=new Rider({locations:Array(18).fill(['',0,0,0,0,0])},{at:()=>0})
 const step=(n,k)=>{for(let i=0;i<n;i++)rider.tick(.02,k)}
 step(150,{analogY:.25})
 assert(Math.abs(rider.speed-50/3.6*.25)<.02)
 step(45,{analogY:.68,analogX:.48});assert(rider.a>.2)
 step(50,{brake:true});assert.equal(rider.speed,0)
 assert(rider.dismount())
 const start=[rider.x,rider.y,rider.a]
 step(55,{analogX:1})
 assert.equal(rider.a,start[2])
 assert(Math.hypot(rider.x-start[0],rider.y-start[1])>2)
 step(40,{});assert.equal(rider.speed,0)
 console.log('analog steering PASS')
}

// Oblique contact must preserve the clear component of motion without crossing a wall.
for(const foot of [false,true])for(const angle of [0,.47,Math.PI/2,-.66]){
 const nx=Math.sin(angle),ny=Math.cos(angle)
 const surface={at:(x,y)=>x*nx+y*ny>3?Infinity:0}
 const m=new Rider({locations:Array(18).fill(['',0,0,0,0,angle+.93])},surface)
 m.walking=foot
 for(let i=0;i<(foot?240:130);i++){
  m.tick(.02,{up:true})
  assert(!m.impact&&m.walking===foot)
  assert(m.fits(m.x,m.y,m.a))
 }
 assert(m.x*nx+m.y*ny<=3)
 assert(m.x*ny-m.y*nx>8,'lost forward motion on a glancing hit')
 assert(!m.blocked)
}
for(const walking of [false,true]){
 const m=new Rider({locations:Array(18).fill(['',0,0,0,0,0])},{at:(x,y)=>y>.99||x>1.8?Infinity:0})
 m.walking=walking
 for(let i=0;i<80;i++)m.tick(.02,{up:true})
 assert(m.y<=.99&&Math.abs(m.x)<1e-5&&!m.impact)
 if(walking){
  for(let i=0;i<140;i++)m.tick(.02,{analogX:1,analogY:.5})
  assert(m.x>1.5&&m.x<=1.8&&m.y<=.99)
 }
 for(let i=0;i<60;i++)m.tick(.02,{down:true})
 assert(!m.blocked&&m.y<0)
}
console.log('wall sliding and corner exits PASS')
