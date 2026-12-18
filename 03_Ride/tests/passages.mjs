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
if(err)process.exitCode=1
