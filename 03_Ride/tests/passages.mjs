import fs from 'node:fs'
import {gunzipSync} from 'node:zlib'
import {Rider,Surface} from '../../docs/ride.mjs'
const m=JSON.parse(fs.readFileSync(new URL('../../docs/scene/map.json',import.meta.url)))
const buf=gunzipSync(fs.readFileSync(new URL('../../docs/scene/ground.bin',import.meta.url)))
const g=new Surface(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.byteLength),JSON.parse(fs.readFileSync(new URL('../../docs/scene/steps.json',import.meta.url))))
const r=new Rider(m,g)

import assert from 'node:assert/strict'
function start(x,y,h,foot=true){
 Object.assign(r,{x,y,h,walking:foot,a:0,blocked:false,parked:null,history:[],impact:null,speed:0})
 if(!r.fits(x,y,0))throw Error('bad start '+[x,y,h])
}
function walk(x,y){
 r.a=Math.atan2(x-r.x,y-r.y);r.speed=0
 for(let j=0;j<6000;j++){
  if(Math.hypot(x-r.x,y-r.y)<(r.walking?.019:.08)){r.speed=0;return}
  r.tick(.008,{up:true})
  if(r.blocked||r.impact)break
 }
 throw Error('stop toward '+[x,y]+' at '+[r.x,r.y,r.h,r.at(r.x,r.y)])
}
let err=0
function check(label,cb){try{cb();console.log('PASS',label)}catch(e){console.log(label,e.message);err++}}
for(const c of [210.1,34.8,96.3,125.7]){
 check('tower '+c,()=>{
 const mid=c>200||c<50?-103.14:-106.06
 const route=[[c,-93.66],[c,-97.15]]
 for(let i=0;i<5;i++)route.push([c+1.334,-97.15],[c+1.334,mid],[c-1.334,mid],[c-1.334,-97.15])
 route.push([c,-97.15],[c,-93.66],[c<50?44:c>200?202:c>110?140:84,-93.66])
 start(c,-93.66,.215)
 for(const p of route)walk(...p)
 assert(r.h>18.49,'high landing '+r.h)
 for(const p of route.reverse())walk(...p)
 assert(r.h<.4,'street '+r.h)
 })
}
for(const [x,c,u] of [[93.36,96.3,92.33],[128.64,125.7,129.67]]){
 for(const y of [-121.39,-137.06])for(const foot of [true,false])check('under '+[x,y,foot],()=>{
  start(x-8,y,.27,foot);walk(x+8,y)
 })
 for(const foot of [true,false])check('along '+[x,foot],()=>{start(x,-146,.2,foot);walk(x,-111)})
 check('over '+x,()=>{
  start(c,-93.71,6.456)
  for(const p of [[u,-93.71],[u,-111],[x,-125],[x,-152.56],[x<111?93.78:128.22,-152.56],[x<111?93.78:128.22,-155.42],[111,-155.42]])walk(...p)
  assert(r.h>5.8)
 })
}
check('C tower',()=>{
 const route=[[109.795,-147.45],[109.795,-155.44]]
 for(let j=0;j<4;j++)route.push([112.205,-155.44],[112.205,-150.19],[109.795,-150.19],[109.795,-155.44])
 start(...route[0],.19)
 for(const p of route)walk(...p)
 assert(r.h>18)
 for(const p of route.reverse())walk(...p)
 assert(r.h<.42)
})
check('library',()=>{start(350,-98.66,.2);walk(381,-98.66);walk(350,-98.66)})
check('rescue above',()=>{
 start(210.1,-93.66,18.576);walk(196,-93.66)
 assert.equal(r.unstuck(),'trail');assert(r.walking&&r.x>197&&r.h>18)
})
check('rescue road',()=>{
 start(121,-121.39,.27,false);walk(137,-121.39)
 assert.equal(r.unstuck(),'trail');assert(!r.walking&&r.x<136&&r.h<.4)
})
for(const [x,c] of [[214.94,210.1],[28.49,34.8]]){
 check('street entrance '+c,()=>{
 const route=[[x,-110.62],[x,-93.66],[c,-93.66],[c,-97.15],[c+1.334,-97.15],[c+1.334,-103.14],[c-1.334,-103.14],[c-1.334,-97.15]]
 start(x,-110.62,.18)
 for(const p of route)walk(...p)
 assert(r.h>2.33)
 for(const p of route.reverse())walk(...p)
 assert(r.h<.38)
 })
}
for(const side of [-1,1]){
 check('A north entrance to top and back '+side,()=>{
  start(111,8,.15)
  const c=111+side*3.984,path=[[111,-3.21],[c,-3.21]]
  for(let i=0;i<3;i++)path.push([c+.902,-6.02],[c+.902,-12.15],[c-.902,-12.15],[c-.902,-6.02])
  path.push([c,-3.21],[111,-3.21],[111,-13.41])
  for(const p of path)walk(...p)
  assert(r.h>14)
  for(const p of path.reverse())walk(...p)
  walk(111,8)
  assert(r.h<.38)
 })
 check('B north stair '+side,()=>{
  const c=side>0?129.37:93.54
  start(c,-93.7,2.416)
  const path=[[c,-93.7]]
  for(let i=0;i<4;i++)path.push([c+1.057,-90.68],[c+1.057,-84.71],[c-1.057,-84.71],[c-1.057,-90.68])
  for(const p of path)walk(...p)
  assert(r.h>18.5)
  for(const p of path.reverse())walk(...p)
  assert(Math.abs(r.h-2.416)<.04)
 })
 const x=side===1?127.82:94.32,c=x+side*4.36
 for(const y of [-199.8,-237.61])check('D four flights to C '+[side,y],()=>{
  const a=111+side*7.383
  start(111,-285,.15)
  const path=[[111,-269.42],[a,-269.42],[a,-249.73],[x,-249.73],[x,y],[c,y]]
  for(let i=0;i<2;i++)path.push([c+1.082,y],[c+1.082,y+5.11],[c-1.082,y+5.11],[c-1.082,y])
  path.push([x,y],[x,-163.01],[111,-163.01],[111,-155.42])
  for(const p of path)walk(...p)
  assert(Math.abs(r.h-6.01)<.07)
  for(const p of path.reverse())walk(...p)
  walk(111,-285)
  assert(r.h<.38)
 })
 check('D upper return '+side,()=>{
  const y=-199.8
  start(x,y,6.023)
  const path=[[x,y],[c,y]]
  for(let i=0;i<2;i++)path.push([c+1.082,y],[c+1.082,y+5.11],[c-1.082,y+5.11],[c-1.082,y])
  path.push([x,y])
  for(const p of path)walk(...p)
  assert(Math.abs(r.h-11.786)<.05)
  for(const p of path.reverse())walk(...p)
  assert(Math.abs(r.h-6.023)<.05)
 })
 check('Through C between bridges '+side,()=>{
  const u=side===1?128.64:93.36
  start(u,-133,6.043)
  const path=[[u,-133],[u,-155.38],[x,-155.38],[x,-199.8]]
  for(const p of path)walk(...p)
  for(const p of path.reverse())walk(...p)
  assert(Math.abs(r.h-6.043)<.05)
 })
}
check('A central passage',()=>{start(111,8,.15);walk(111,-17.3);walk(111,8)})
for(const y of [-199.8,-237.61])for(const h of y===-199.8?[.26,6.023,11.786]:[.26,6.023])check('D cross hall '+[y,h],()=>{
 start(94.32,y,h);walk(127.82,y);walk(94.32,y);assert(Math.abs(r.h-h)<.04)
})
for(const [sg,cx,cy,rad,n] of [[1,150.96,-194.42,77.66,5],[-1,65.18,-225.96,56.73,4]]){
 const a=Math.PI*.5/n,point=(s,v)=>[cx+sg*(Math.cos(a)*rad*s+Math.sin(a)*v),cy-Math.sin(a)*rad*s+Math.cos(a)*v]
 for(const v of [-2,2])check('D fan '+sg+' side '+v,()=>{
  start(...point(1.14,v),.15)
  walk(...point(.931,v));assert(r.h>3.66)
  walk(...point(1.14,v));assert(r.h<.51)
 })
}
check('a parked bike below the bridge only blocks street level',()=>{
 start(93.36,-121.39,6.043);r.parked={x:r.x,y:r.y,h:.24,a:0}
 assert(r.fits(r.x,r.y,0))
 r.h=.24;assert(!r.fits(r.x,r.y,0))
})
for(let i=1;i<5;i++)check('B through gallery level '+(i+1),()=>{
 const z=2.416+4.04*i
 start(206,-93.69,z)
 for(const x of [169,123.4,98.5,61,34.8])walk(x,-93.69)
 assert(Math.abs(r.h-z)<.05)
 if(i===4){
  walk(34.8,-97.15)
  for(let j=0;j<5;j++){
   for(const p of [[33.466,-97.15],[33.466,-103.14],[36.134,-103.14],[36.134,-97.15]])walk(...p)
  }
  for(const p of [[34.8,-97.15],[34.8,-93.69],[28.49,-93.69],[28.49,-110.62]])walk(...p)
  assert(r.h<.4)
 }
})
check('B west door leaves',()=>{
 start(34.8,-95.46,18.576)
 assert(!r.fits(34.36,-95.46,0))
 assert(r.fits(33.9,-95.46,0))
})
check('life sciences forecourt, lobby and courtyard',()=>{
 const a=21.5*Math.PI/180
 const at=v=>[505-Math.sin(a)*v,-310+Math.cos(a)*v]
 start(...at(41),.15)
 for(const v of [25,4,-33.7,0,25,41]){
  walk(...at(v))
  assert(Math.abs(r.h-(v===25?1.23:.21))<.31)
 }
})
check('arena south flight and terrace',()=>{
 start(-371.33,356,.15)
 walk(-371.33,375)
 assert(Math.abs(r.h-3.86)<.08)
 walk(-397,375)
 walk(-371.33,375)
 walk(-371.33,356)
 assert(r.h<.34)
})
check('lecture hall rear lane',()=>{
 start(430.29,-189,.21)
 walk(430.29,-157)
 walk(430.29,-189)
})
check('model room aisle',()=>{
 start(-497.0935,30.49,4.063)
 walk(-497.0935,25.91)
 assert(!r.fits(-496.27,26.3,0))
 assert(!r.fits(-497.0935,25.36,0))
})
check('refectory window gallery',()=>{
 start(-15.37,-154.317,14.09)
 walk(-53.9,-154.317)
 assert(!r.fits(-52.61,-155.74,0))
 assert(!r.fits(-53.9,-152.35,0))
 walk(-15.37,-154.317)
})
if(err)process.exitCode=1
