import {levelName} from './levels.mjs'
import {panoramas} from './panorama.mjs'
import * as T from './lib/three.module.min.js'
import {World,unzip} from './world.mjs'
import {Rider,Surface} from './ride.mjs'
import {scooter} from './scooter.mjs'
const $=s=>document.getElementById(s)
const game=$('game'),guide=$('guide'),planner=$('planner')
const settings=$('settings')
const keys={}, ptr=new Map(), down=new Set()
const params=new URLSearchParams(location.search)
const small=matchMedia('(pointer:coarse)').matches||innerWidth<800
let toastAt=0
const prefName='xiaoxiang.ride.v1'
let prefs={}
try{prefs=JSON.parse(localStorage.getItem(prefName))||{}}catch{}
const modes=['keyboard','screen','stick']
let mode=modes.includes(prefs.mode)?prefs.mode:small?'stick':'keyboard'
if(modes.includes(params.get('mode'))){
 mode=prefs.mode=params.get('mode');savePrefs();params.delete('mode')
 history.replaceState(null,'',location.pathname+(params.size?'?'+params:'')+location.hash)
}
let screenMode=mode!=='keyboard'
function savePrefs(){
 try{localStorage.setItem(prefName,JSON.stringify(prefs))}
 catch{$('stored').textContent='浏览器限制了保存，本次选择仍然有效'}
}
function notice(text,ms=1850){
 const hint=document.querySelector('.stairsGuide');if(hint)hint.hidden=true
 $('toast').textContent=text;$('toast').classList.add('on');toastAt=performance.now()+ms
}
function fail(err){console.error(err);$('phase').textContent='载入失败，请检查网络和浏览器的 WebGL 2 支持。';$('reload').hidden=false;$('reload').onclick=()=>location.reload()}
function path(shape){
 const p=new Path2D()
 for(const region of shape)for(const ring of region){p.moveTo(ring[0][0],-ring[0][1]);for(let i=1;i<ring.length;i++)p.lineTo(ring[i][0],-ring[i][1]);p.closePath()}
 return p
}
function maps(data,rider){
 const course=new Path2D()
 for(const [i,[x,y]] of (data.course||[]).entries()){
  if(!i)course.moveTo(x,-y)
  else course.lineTo(x,-y)
 }
 const world=Object.fromEntries(['outline','water','buildings','sites','asphalt'].map(k=>[k,path(data[k])]))
 const draw=(canvas,x,y,z,all)=>{
  const ctx=canvas.getContext('2d'),w=canvas.width,h=canvas.height
  ctx.setTransform(1,0,0,1,0,0);ctx.fillStyle='#d1dfdc';ctx.fillRect(0,0,w,h)
  ctx.translate(w/2,h/2);ctx.scale(z,z);ctx.translate(-x,y)
  for(let [k,color] of [['outline','#bdd9bd'],['water','#6eafd8'],['buildings','#f3f5ec'],['sites','#dfc5a5'],['asphalt','#398cc5']]){
   ctx.fillStyle=color;ctx.fill(world[k],'evenodd')
   if(k==='asphalt'){ctx.lineWidth=(all?3:2)/z;ctx.strokeStyle='#4a94c5';ctx.stroke(world[k])}
  }
  if($('course').checked){
   ctx.lineCap='round';ctx.lineJoin='round'
   ctx.strokeStyle='#fff';ctx.lineWidth=(all?9:12)/z;ctx.stroke(course)
   ctx.strokeStyle='#d86519';ctx.lineWidth=(all?5.6:8)/z;ctx.stroke(course)
  }
  if(rider.parked){
   const pt=rider.parked;ctx.fillStyle='#123954';ctx.beginPath();ctx.arc(pt.x,-pt.y,16/z,0,Math.PI*2);ctx.fill()
   ctx.fillStyle='#fff';ctx.font='bold '+(20/z)+'px sans-serif';ctx.textAlign='center';ctx.fillText('P',pt.x,-pt.y+7/z)
  }
  ctx.translate(rider.x,-rider.y);ctx.scale(1/z,1/z);ctx.rotate(rider.a)
  const r=all?14:22;ctx.beginPath();ctx.moveTo(0,-r*1.25);ctx.lineTo(r*.83,r);ctx.lineTo(0,r*.61);ctx.lineTo(-r*.83,r);ctx.closePath()
  ctx.lineJoin='round';ctx.strokeStyle='white';ctx.lineWidth=all?4:7;ctx.stroke();ctx.fillStyle='#ed5b22';ctx.fill()
 }
 return {radar(){draw($('radar'),rider.x,rider.y,2.15,false)},all(){draw($('sheet'),55,355,.562,true)}}
}
async function start(){
 const r=await fetch('./scene/map.json');if(!r.ok)throw new Error('map')
 const [data,buf,steps]=await Promise.all([r.json(),unzip('ground'),fetch('./scene/steps.json').then(res=>{if(!res.ok)throw Error('楼层数据');return res.json()})])
 const rider=new Rider(data,new Surface(buf,steps)),world=new World(game,small),bike=scooter(world.scene)
 let first=false,ready=false,dirty=true,drag=null,yaw=0,pitch=0,heldUntil=0,last=performance.now(),prevHud=-1000
 let action=null,zoom=T.MathUtils.clamp(+prefs.zoom||1,.55,2.75),pinch=0
 const fingers=new Map()
 const hall=data.locations.length
 data.locations.push(
  ['B 座西翼中庭梯',71,-91,70.39,-93.72,0],
  ['B 座东端 · 图书馆侧',210,-99,214.1,-110.62,0],
  ['B 座西端 · 折返梯',34,-99,27.65,-110.62,0],
  ['B–C 东天桥下',129,-130,128.64,-144.58,0],
  ['B–C 西天桥下',93,-130,93.36,-144.58,0],
  ['C 座圆厅',111,-153,110.63,-145.85,Math.PI],
  ['图书馆西门厅',373,-99,348.39,-97.82,Math.PI/2],
  ['B 座东端 · 五楼',210,-99,214.1,-110.62,0],
  ['B 座西端 · 五楼',34,-99,27.65,-110.62,0],
  ['B–C 东天桥上',129,-130,128.64,-144.58,Math.PI],
  ['B–C 西天桥上',93,-130,93.36,-144.58,Math.PI],
  ['A 座北门 · 梯厅',111,-4,111.84,9.17,Math.PI],
  ['D 座南门 · 两侧通道',111,-267,110.16,-285.41,0],
  ['C–D 西连廊',94,-189,91.2,-180.4,Math.PI],
  ['C–D 东连廊',128,-189,131.2,-180.4,Math.PI],
  ['B 座五楼 · 由东向西',180,-93,214.1,-110.62,0],
  ['D 座东侧 · 二楼下楼',132,-200,131.2,-180.4,0],
  ['D 座西侧 · 二楼下楼',90,-238,91.2,-180.4,0],
  ['B 座北梯 · 二楼',129,-90,214.1,-110.62,0],
  ['A 座穿堂 · 双侧楼梯',111,-5,111.84,9.17,Math.PI],
  ['生命科学大楼 · 入口门厅',496,-287,448.503,-290.369,.632],
  ['生命科学大楼 · 内庭',508,-317,448.503,-290.369,.632],
  ['体育馆 · 南阶梯',-371,364,-434.978,349.905,1.595],
  ['中南讲堂 · 后门小路',430,-177,343.076,-170.316,-.6],
  ['宿舍 · 样板间示意',-497,29,-402,-128.46,1.562],
  ['生命科学大楼 · 前坪',490,-272,448.503,-290.369,.632],
  ['一食堂 · 临窗餐区示意',-32,-154,-47,-121.31,1.57])
 const highStarts={32:[208.77,-97.65,18.576],33:[33.466,-97.65,18.576],34:[128.64,-117.3,6.043],35:[93.36,-117.3,6.043],38:[94.32,-171,6.023],39:[127.82,-171,6.023],40:[206,-93.69,18.576],41:[131.098,-200.15,6.023],42:[88.878,-237.96,6.023],43:[129.37,-93.77,6.456],44:[111,-1.41,.83],
  45:[495.8375,-286.7396,1.23],46:[507.932,-317.4433,.21],47:[-371.33,356,.15],48:[430.29,-189,.21],
  49:[-497.0935,30.49,4.063],50:[489.9734,-271.8529,.15],51:[-15.37,-154.317,14.09]}
 const stopHeading={51:-1.337,40:-Math.PI/2,41:0,42:0,43:0,45:Math.PI-0.3752457891787808,46:-0.3752457891787808,47:0,48:0,50:Math.PI-0.3752457891787808}
 for(let i=hall;i<data.locations.length;i++){
  const stop=data.locations[i],x=stop[3],y=stop[4],a=stop[5]
  let ok=false
  for(let n=0;n<=32&&!ok;n++)for(let j=0;j<12;j++){
   const u=x+.29*n*Math.sin(Math.PI*j/6),v=y+.29*n*Math.cos(Math.PI*j/6)
   if(rider.fits(u,v,a,false)){stop[3]=u;stop[4]=v;ok=true;break}
  }
 }
 const nav=maps(data,rider)
 const stepHint=document.createElement('div')
 stepHint.className='stairsGuide'
 stepHint.hidden=true
 $('hud').append(stepHint)
 function guideStairs(){
  const {x,y,h,walking}=rider
  // Follow the actual left-hand descent, including the intermediate return
  // beside the door where there is no exit until the fourth flight.
  if(walking&&performance.now()>=toastAt&&(rider.id===41||rider.id===42)){
   const c=rider.id===41?132.18:89.96,y0=rider.id===41?-199.8:-237.61
   if(Math.abs(x-c)<2.19&&y>=y0-1.39&&y<=y0+6.05&&h<=6.04){
    const north=y>y0+4.18,south=y<y0+1.4
    const exit=h<.3&&south
    let tx=c+(north?1:south?-1:Math.sign(x-c))*1.082
    let ty=north?y0+5.11:y0
    const turn=(north||south)&&Math.abs(tx-x)>.425
    if(exit){tx=c+(c>111?-4.36:4.36);ty=y0}
    else if(!turn)ty=tx<c?y0+5.11:y0
    const label=exit?'一楼出口':turn?'平台折返':'下楼 '+Math.min(4,Math.floor((6.023-h)*4/5.763+.001)+1)+'/4'
    stepHint.hidden=false
    stepHint.textContent=['↑','↗','→','↘','↓','↙','←','↖'][(Math.round((Math.atan2(tx-x,ty-y)-rider.a)*4/Math.PI)%8+8)%8]+'　'+label
    return
   }
  }
  if(walking&&performance.now()>=toastAt&&y> -108.15&&y< -92.1&&(x>206.8&&x<217.3||x>24.7&&x<38)){
   const east=x>110,c=east?210.1:34.8,exit=east?214.73:28.49,mid=-103.25
   const down=rider.id===32||rider.id===33||rider.id===40
   let tx=c,ty=-93.79,word='进入梯间'
   if(down&&h>18.42&&y> -95.39){
    word='进入楼梯间'
    if(Math.abs(x-c)<.4)ty=-97.18
   }else if(h<.54&&y> -95.39){
    if(down){tx=exit;word='前往出口';if(Math.abs(x-exit)<.54)ty=-109}
    else if(Math.abs(x-c)<.52)ty=-97.03
   }else if(h<.53&&Math.abs(x-c)>2.71){tx=exit;ty=-93.87;word='沿通道直行'}
   else if(y> -98.13){
    tx=c+(down?-1:1)*1.334;ty=-97.08;word=down?'向下走':'向上走'
    if(Math.abs(x-tx)<.48)ty=mid
    if(down&&h<.42||!down&&h>18.42){tx=c;ty=-97;word='出楼梯间';if(Math.abs(x-c)<.45)ty=-93.74}
   }else if(y< -102.18){
    tx=c+(down?1:-1)*1.334;ty=mid;word='平台折返'
    if(Math.abs(x-tx)<.42)ty=-97
   }else{tx=c+Math.sign(x-c)*1.334;ty=(x>c)!==down?mid:-97;word='沿梯段直行'}
   stepHint.hidden=false
   stepHint.textContent=['↑','↗','→','↘','↓','↙','←','↖'][(Math.round((Math.atan2(tx-x,ty-y)-rider.a)*4/Math.PI)%8+8)%8]+'　'+word
   return
  }
  stepHint.hidden=performance.now()<toastAt||!walking||x<63.27||x>78||y< -95.35||y> -89.69||h>18.45||!!action
  if(stepHint.hidden)return
  const [tx,ty,label]=y< -92.35?
    h<.55?[71.24,-90.88,'架空层 · 前往起步梯']:x>65.88?[65.2,-93.7,'沿走廊回到梯口']:[65.2,-90.88,'转入横廊']:
    x>=76.65?[76.98,-93.74,'从平台回到走廊']:[77,-90.88,'沿楼梯向上']
  const ang=Math.atan2(tx-x,ty-y)-rider.a
  stepHint.textContent=['↑','↗','→','↘','↓','↙','←','↖'][(Math.round(ang*4/Math.PI)%8+8)%8]+'　'+label
 }
 const actionFor=(type,foot,veh,fallen=false)=>{
  const side=Math.sign((foot.x-veh.x)*Math.cos(veh.a)-(foot.y-veh.y)*Math.sin(veh.a))||1
  action={type,foot:{x:foot.x,y:foot.y,h:foot.h,a:foot.a},side,fallen,t:0}
  if(type==='fall')veh.side=side
  dirty=true
 }
 const zoomBy=factor=>{
  zoom=T.MathUtils.clamp(zoom*factor,.55,2.75);prefs.zoom=zoom
  dirty=true;world.dirty=true
 }
 game.addEventListener('wheel',e=>{e.preventDefault();zoomBy(Math.exp(-T.MathUtils.clamp(e.deltaY,-220,220)*.00135));savePrefs()},{passive:false})
 const resize=()=>{world.resize(innerWidth,innerHeight);dirty=true;if(planner.open)arrangePins()}
 addEventListener('resize',resize);resize()
 const stick=$('stick'),cap=stick.querySelector('i')
 let stickId=null
 function centerStick(){
  stickId=null;keys.analogX=keys.analogY=0
  stick.classList.remove('active')
  cap.style.transform='translate(0,0)'
  dirty=true
 }
 const resetKeys=()=>{centerStick();fingers.clear();pinch=0;down.clear();ptr.clear();drag=null;document.querySelectorAll('.pressed').forEach(b=>b.classList.remove('pressed'));for(const k in keys)keys[k]=false;rider.speed=rider.turn=rider.tilt=0;dirty=true}
 const panorama=$('panorama')
 const openPanorama=panoramas(panorama,resetKeys)
 $('panoramaBtn').onclick=()=>openPanorama(rider.x< -510?'67':rider.x< -100?'68':'72')
 function showStop(i){
  resetKeys();action=null;rider.place(i);if(i<hall||i===28||i===29)first=false;if(i>=hall&&![28,29].includes(i)){if(rider.dismount()){first=true;if(highStarts[i]){[rider.x,rider.y,rider.h]=highStarts[i];rider.a=stopHeading[i]??Math.PI}}}syncMode();yaw=0;pitch=[32,33,41,42].includes(i)?.36:0;planner.close();dirty=true;world.dirty=true;prevHud=-1000
  if(i>=hall){$('toast').classList.remove('on');toastAt=0}else if(ready)notice(data.locations[i][0])
 }
 function setFirst(){first=!first;dirty=true;world.dirty=true;yaw=pitch=0;notice(first?'第一人称':'第三人称')}
 function turn(){if(action)return;rider.turnAround();yaw=0;dirty=true;notice('已掉头')}
 function syncMode(){
  const foot=rider.walking
  $('walk').textContent=foot?'上车':'下车';$('back').textContent=foot?'返回电动车':'返回安全位置'
  $('walk').ariaLabel=foot?'上车':'下车'
  $('walk').title=foot?'上车 E':'下车 E'
  $('recover').hidden=!foot||rider.distance<=2.6
  document.body.classList.toggle('onFoot',foot)
  document.querySelector('[data-control="down"] span').textContent=foot?'后退':'倒车'
  document.querySelector('[data-control="brake"]').textContent=foot?'站定':'刹车'
  $('speedUnit').textContent=foot?'m/s':'km/h'
 }
 function untangle(){
  action=null;resetKeys()
  const kind=rider.unstuck()
  yaw=pitch=0;first=rider.walking;syncMode();guide.close();settings.close()
  prevHud=-300;world.dirty=dirty=true
  notice(({trail:'已退回最近通过的位置',near:'已移至附近空位',bike:'已回到停车处',start:'已回到当前起点'})[kind])
 }
 $('unstuck').onclick=untangle
 function rescue(){action=null;const foot=rider.walking;resetKeys();rider.reset();syncMode();yaw=pitch=0;guide.close();settings.close();prevHud=-1000;dirty=true;world.dirty=true;notice(foot?'已返回电动车':'已回到安全位置')}
 function walk(){
  if(action)return
  const old=rider.parked,was={x:rider.x,y:rider.y,h:rider.h,a:rider.a}
  resetKeys()
  if(!rider.dismount()){notice(rider.walking?'靠近电动车再上车，或点“返回电动车”':'这里太挤了，请换个位置下车');return}
  actionFor(old?'mount':'exit',old?was:rider,old||rider.parked,!!old?.fallen)
  syncMode();yaw=pitch=0;world.dirty=true;dirty=true;prevHud=-300
  notice(rider.walking?'已下车 · 拖动环顾，靠近车辆可上车':'已上车')
 }
 $('walk').onclick=walk
 function pause(dialog){
  if(dialog.open){dialog.close();return}
  resetKeys();guide.close();planner.close();settings.close();if(dialog===planner)nav.all()
  dialog.showModal()
  if(dialog===planner)arrangePins()
 }
 const fs=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen?.().catch(()=>notice('当前浏览器不支持全屏'))
 function applyPrefs(){
  document.body.classList.toggle('screen',screenMode)
  document.body.classList.toggle('stickMode',mode==='stick')
  const detail=['fast','high','ultra'].includes(prefs.detail)?prefs.detail:small?'fast':'ultra'
  world.setDetail(detail)
  if(world.level===2)$('info').textContent=world.ultra?(world.loadedFull?'高细节模式已载入':'增强资源载入中…'):world.small?'流畅模式':'高清模式'
  $('detailTip').textContent=world.ultra?'近景使用独立树叶、环境反射和接触阴影，使用烘焙光影，建议独立显卡。':world.small?'降低渲染分辨率和远景距离，适合手机和低功耗设备。':'保留建筑与道路细节，适合大多数电脑。'
  for(const input of settings.querySelectorAll('input')){
   input.checked=input.name==='scheme'?input.value===mode:input.value===detail
  }
  $('modeTip').textContent=mode==='stick'?'左手推摇杆，轻推慢行，推到底加速。骑车时左右转向，步行时可横移。右手拖动画面看四周。':screenMode?'左手转向，右手按住前进或倒车。支持双指操作和鼠标按住，键盘也可用。':'用 W A S D 或方向键移动，空格刹车，E 上下车。也可以点右上方的上下车按钮。'
  resize();world.dirty=true
 }
 world.status=text=>{$('info').textContent=text;if(ready)notice(text,2350)}
 if(params.get('quality')==='ultra'){
  prefs.detail='ultra'
  params.delete('quality')
  history.replaceState(null,'',location.pathname+(params.size?'?'+params:'')+location.hash)
 }
 settings.onchange=e=>{
  resetKeys()
  if(e.target.name==='scheme'){mode=prefs.mode=e.target.value;screenMode=mode!=='keyboard'}
  if(e.target.name==='detail')prefs.detail=e.target.value
  savePrefs();applyPrefs()
 }
 applyPrefs()
 $('resume').onclick=()=>settings.close()
 $('settingsBtn').onclick=$('editSettings').onclick=()=>pause(settings)
 $('controlsHelp').onclick=()=>pause(guide)
 $('recover').onclick=rescue
 for(const b of document.querySelectorAll('.close'))b.onclick=()=>b.closest('dialog').close()
 $('map').onclick=$('mini').onclick=()=>pause(planner);$('help').onclick=()=>pause(guide)
 $('view').onclick=setFirst;$('turn').onclick=turn;$('full').onclick=fs;$('back').onclick=rescue
 const controls={KeyW:'up',ArrowUp:'up',KeyS:'down',ArrowDown:'down',KeyA:'left',ArrowLeft:'left',KeyD:'right',ArrowRight:'right',Space:'brake'}
 function tiltStick(e){
  if(e.pointerId!==stickId)return
  const b=stick.getBoundingClientRect(),lim=b.width*.345
  const x=e.clientX-b.left-b.width*.5,y=e.clientY-b.top-b.height*.5
  const r=Math.hypot(x,y),scale=Math.min(1,lim/Math.max(.01,r))
  cap.style.transform='translate('+x*scale+'px,'+y*scale+'px)'
  const strength=Math.pow(T.MathUtils.clamp((r/lim-.12)/.88,0,1),1.38)
  const dx=x/Math.max(.01,r),dy=-y/Math.max(.01,r)
  // A narrow axial dead zone keeps long straight runs stable.
  keys.analogX=Math.abs(dx)<.112?0:dx*strength
  keys.analogY=Math.abs(dy)<.11?0:dy*strength
  dirty=true
 }
 stick.onpointerdown=e=>{
  if(mode!=='stick'||!ready||e.button!==0||stickId!==null||action)return
  e.preventDefault();stickId=e.pointerId;stick.setPointerCapture(stickId)
  stick.classList.add('active');tiltStick(e)
 }
 stick.onpointermove=tiltStick
 stick.onpointerup=stick.onpointercancel=stick.onlostpointercapture=e=>{if(e.pointerId===stickId)centerStick()}
 stick.oncontextmenu=e=>e.preventDefault()
 function sync(){
  for(const k of Object.values(controls))keys[k]=false
  for(const code of down)keys[controls[code]]=true
  for(const b of ptr.values())keys[b.dataset.control]=true
  dirty=true
 }
 for(const b of document.querySelectorAll('[data-control]')){
  b.oncontextmenu=e=>e.preventDefault()
  b.onpointerdown=e=>{if(e.button!==0||!screenMode||!ready)return;e.preventDefault();b.setPointerCapture(e.pointerId);ptr.set(e.pointerId,b);b.classList.add('pressed');sync()}
  b.onlostpointercapture=b.onpointerup=b.onpointercancel=e=>{if(ptr.delete(e.pointerId)){if(![...ptr.values()].includes(b))b.classList.remove('pressed');sync()}}
 }
 addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey||!ready||panorama.open)return
  const c=e.code
  if(c==='KeyM'&&!e.repeat){pause(planner);return}
  if(c==='KeyH'&&!e.repeat){pause(guide);return}
  if(guide.open||planner.open||settings.open)return
  if(c in controls){e.preventDefault();down.add(c);sync();return}
  if(e.repeat)return
  if(c==='Tab'){e.preventDefault();$('hud').classList.toggle('hide')}
  if(c==='Equal'||c==='Minus'||c==='Digit0'){zoomBy(c==='Equal'?1.17:c==='Minus'?1/1.17:1/zoom);savePrefs()}
  if(c==='KeyE')walk()
  if(c==='KeyV')setFirst()
  if(c==='KeyT')turn()
  if(c==='KeyU')untangle()
  if(c==='KeyR')rescue()
  if(c==='KeyF')fs()
  if(c==='Escape'){$('hud').classList.remove('hide');yaw=pitch=0;dirty=true}
 })
 addEventListener('keyup',e=>{down.delete(e.code);sync()});addEventListener('blur',resetKeys)
 document.addEventListener('visibilitychange',resetKeys)
 const separation=()=>{const [p,q]=[...fingers.values()];return Math.max(1,Math.hypot(p[0]-q[0],p[1]-q[1]))}
 game.onpointerdown=e=>{game.setPointerCapture(e.pointerId);fingers.set(e.pointerId,[e.clientX,e.clientY])
  if(fingers.size>=2){pinch=separation();drag=null;return}
  drag=[e.clientX,e.clientY,yaw,pitch,e.pointerId]}
 game.onpointermove=e=>{
  if(fingers.has(e.pointerId))fingers.set(e.pointerId,[e.clientX,e.clientY])
  if(fingers.size>=2){const gap=separation();if(pinch>0)zoomBy(gap/pinch);pinch=gap;return}
  if(!drag||drag[4]!==e.pointerId||action)return
  yaw=drag[2]-(e.clientX-drag[0])*.008
  if(rider.walking){rider.a+=yaw;yaw=0;drag[0]=e.clientX;drag[2]=0}
  pitch=T.MathUtils.clamp(drag[3]+(e.clientY-drag[1])*.004,-.32,.88)
  dirty=true
 }
 game.onlostpointercapture=game.onpointercancel=game.onpointerup=e=>{fingers.delete(e.pointerId);if(pinch){pinch=0;savePrefs()}drag=null;heldUntil=performance.now()+800}
 let i=0
 $('course').checked=!!prefs.course
 $('course').onchange=()=>{prefs.course=$('course').checked;savePrefs();arrangePins();nav.radar()}
 // Keep every target clickable on narrow screens. Leader lines mark the actual position.
 function arrangePins(){
  nav.all()
  const sheet=$('sheet'),ctx=sheet.getContext('2d'),scale=sheet.width/sheet.clientWidth
  if(!Number.isFinite(scale))return
  const used=[]
  ctx.save();ctx.resetTransform();ctx.lineWidth=1.3*scale;ctx.strokeStyle='#193f5a9c'
  for(const [id,button] of [...$('pins').children].entries()){
   const [,x,y]=data.locations[id],ax=600+(x-55)*.562,ay=540-(y-355)*.562
   const gap=(button.offsetWidth+4)*scale
   let left=ax,top=ay
   outer:for(let r=0;r<=gap*6;r+=gap/5)for(let n=0;n<32;n++){
    const ang=n*Math.PI/16
    left=ax+r*Math.cos(ang);top=ay+r*Math.sin(ang)
    if(left<gap*.5||left>1200-gap*.5||top<gap*.5||top>1080-gap*.5)continue
    if(used.every(([u,v])=>Math.hypot(left-u,top-v)>=gap))break outer
   }
   used.push([left,top])
   button.style.left=(left/12)+'%';button.style.top=(top/10.8)+'%'
   if(Math.hypot(left-ax,top-ay)>gap*.5){
    ctx.beginPath();ctx.moveTo(ax,ay);ctx.lineTo(left,top);ctx.stroke()
   }
  }
  ctx.restore()
 }
 for(const [name,x,y] of data.locations){
  const n=i++,button=document.createElement('button'),p=document.createElement('button')
  button.innerHTML='<b>'+String(n+1).padStart(2,'0')+'</b>'+name;p.textContent=n+1;p.title=name;p.ariaLabel=name
  button.onclick=p.onclick=()=>showStop(n)
  $('stops').append(button);$('pins').append(p)
 }
 showStop(Math.max(0,Math.min(data.locations.length-1,params.has('start')?Number(params.get('start'))|0:17)))
 const cam=world.camera,eye=new T.Vector3(),target=new T.Vector3()
 function hud(now){
  $('speed').textContent=rider.walking?Math.abs(rider.speed).toFixed(1):Math.round(Math.abs(rider.speed)*3.6)
  $('gauge').setAttribute('stroke-dasharray',(Math.abs(rider.speed)*(rider.walking?32:5.46))+' 100')
  $('travel').textContent=rider.walking?'车 '+Math.round(rider.distance)+' m':rider.odometer<1000?Math.floor(rider.odometer)+' m':(rider.odometer*.001).toFixed(2)+' km'
  let j=0,best=Infinity
  for(const [k,v] of data.locations.entries()){
   const d=Math.hypot(v[3]-rider.x,v[4]-rider.y)
   if(d<best){best=d;j=k}
  }
  $('place').textContent=levelName(rider.x,rider.y,rider.h)|| (rider.walking?'步行 · '+(best<149?data.locations[j][0]:'潇湘校区'):best<149?data.locations[j][0]+'附近':'中南大学 · 潇湘校区')
  ;['pins','stops'].forEach(id=>Array.from($(id).children).forEach((b,i)=>b.classList.toggle('here',i===j)))
  nav.radar();guideStairs();prevHud=now
  document.querySelector('.hint').style.opacity=first||rider.odometer>8?'0':'1'
 }
 function frame(now){
  const elapsed=Math.max(0,(now-last)/1000),dt=Math.min(.08,elapsed);last=now
  if(now>toastAt&&$('toast').classList.contains('on')){$('toast').classList.remove('on');guideStairs()}
  if(ready&&!panorama.open&&!planner.open&&!guide.open&&!settings.open){
   if(rider.walking)$('recover').hidden=rider.distance<=2.6
   const moving=!!(action||Object.values(keys).some(Boolean)||rider.speed||rider.turn||rider.tilt||rider.bounce>.001||Math.abs(rider.h-rider.at(rider.x,rider.y))>.034&&rider.speed!==0)
   if(action){
    action.t+=Math.min(.45,elapsed)/(action.type==='fall'?1.65:.81)
    if(action.t>=1){action=null;world.renderer.shadowMap.needsUpdate=true;world.dirty=true}
    dirty=true;settle=now+260
   }else if(moving||now<settle){
    rider.tick(dt,keys);dirty=true
    if(moving)settle=now+260
    if(rider.impact){
     rider.impact=null;resetKeys();actionFor('fall',rider,rider.parked);syncMode()
    }
   }
   if(!rider.walking&&!drag&&moving&&now>heldUntil&&(Math.abs(yaw)+Math.abs(pitch))>.001){yaw*=Math.exp(-dt*4.2);pitch*=Math.exp(-dt*4.2)}
   if(dirty||world.dirty||now<settle){
    const {x,y,a,h}=rider
    const vehicle=rider.parked||rider
    world.extras.bikePose.value.set(vehicle.x,-vehicle.y,Math.sin(vehicle.a),-Math.cos(vehicle.a))
    bike.update(vehicle,vehicle.h+.013,first&&!action&&!rider.walking,keys.brake||keys.down)
    const body=bike.pose(rider,vehicle,action,first)
    const fov=T.MathUtils.clamp((cam.aspect<.88?72:59)/Math.pow(zoom,first&&!action?1:.46),26,93)
    if(cam.fov!==fov){cam.fov=fov;cam.updateProjectionMatrix()}
    bike.frame.rotation.x=vehicle.pitch
    const theta=a+yaw,dx=Math.sin(theta),dz=-Math.cos(theta)
    if(action||rider.walking&&!first){
     const d=(action?3.28:2.72)/Math.sqrt(zoom)
     let len=d
     for(let t=.29;t<d;t+=.1){
      const z=rider.at(body.x-dx*t,-body.z+dz*t)
      if(!action&&(!Number.isFinite(z)||z-body.y>1.43)){len=Math.max(.24,t-.16);break}
     }
     if(len<.72&&!action)bike.body.visible=false
     const cap=rider.walking&&h<1&&x>37&&x<207&&y> -105&&y< -61?1.87:3.35
     eye.set(body.x-dx*len,body.y+Math.min(cap,1.63+len*Math.sin(.17+pitch)),body.z-dz*len)
     target.set(body.x+dx*.87,body.y+(action?.type==='fall'?.74:1.27)-pitch,body.z+dz*.87)
    }else if(rider.walking){
     const sway=Math.sin(rider.walked*7.4)*.026*Math.min(1,Math.abs(rider.speed))
     eye.set(x,h+1.649+sway,-y);target.set(x+dx*5,eye.y-.28-pitch*4.71,-y+dz*5)
    }else if(first){
     eye.set(x-.176*Math.sin(a),h+1.487,-y+.176*Math.cos(a))
     target.set(eye.x+dx*4.1,eye.y-1.03-pitch*3,eye.z+dz*4.1)
    }else{
     const distance=(world.camera.aspect<1?4.48:3.65)/Math.sqrt(zoom)
     let range=distance*Math.cos(.26+pitch)
     // Shorten the camera arm at wall and tree contacts.
     const desired=range
     for(let r=.42;r<desired+.08;r+=.12){
      const back=rider.ground.at(x-dx*r,y+dz*r)
      if(!Number.isFinite(back)||back-h>1.36){range=Math.max(.36,r-.18);break}
     }
     eye.set(x-dx*range,h+1.31+distance*Math.sin(.26+pitch)+Math.max(0,desired-range)*.29,-y-dz*range)
     target.set(x+dx*2.26,h+1.12,-y+dz*2.26)
    }
    cam.position.copy(eye);cam.lookAt(target);cam.rotateZ(-rider.tilt*(first?.33:.085))
    if(moving&&!world.small&&rider.speed!==0&&world.renderer.info.render.frame%5===0)world.renderer.shadowMap.needsUpdate=true
    world.draw()
    if(now-prevHud>71||!moving)hud(now)
    dirty=false
   }
  }
  requestAnimationFrame(frame)
 }
 let settle=0
 if(location.hostname==='127.0.0.1'||location.hostname==='localhost')window.__ride={rider,world,data,showStop,setFirst,nav,bike,get action(){return action},get zoom(){return zoom},keys,paint:()=>{dirty=true}}
 $('phase').textContent='加载道路、建筑和树木…'
 requestAnimationFrame(frame)
 try{
  await world.load(tier=>{
   $('info').textContent=tier===2?'精细场景已载入':'正在载入更近处的建筑细节…'
   if(!ready){
    ready=true;$('splash').style.display='none';dirty=true
    if(['67','68','72'].includes(params.get('pano')))openPanorama(params.get('pano'))
   }
   settle=performance.now()+510
  })
 }catch(e){if(!ready)throw e;notice('细节暂时未载入，可继续骑行',4000);console.warn(e)}
}
start().catch(fail)
