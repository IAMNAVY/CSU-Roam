import * as T from './lib/three.module.min.js'
// Render the 2:1 Cycles panorama at a fixed centre. No fake translation or zoom parallax.
export function panoramas(dialog,reset){
 const cv=dialog.querySelector('canvas'),buttons=Array.from(dialog.querySelectorAll('[data-spot]'))
 const label=dialog.querySelector('output')
 let renderer,yaw=0,pitch=0,fov=72,token=0,touch=new Map(),pinch=0
 const scene=new T.Scene(),camera=new T.Camera()
 const u={view:{value:new T.Vector4()},photo:{value:null}}
 const m=new T.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,toneMapped:false,
  vertexShader:`varying vec2 v;void main(){v=position.xy;gl_Position=vec4(position.xy,0.,1.);}`,
  fragmentShader:`varying vec2 v;uniform vec4 view;uniform sampler2D photo;
  void main(){
   vec3 q=normalize(vec3(v*vec2(view.z,view.w),1.));
   vec2 r=mat2(cos(view.y),-sin(view.y),sin(view.y),cos(view.y))*q.yz;
   float az=atan(q.x,r.y)+view.x;
   vec2 coord=vec2(fract(.5+az*.159154943),.5+asin(clamp(r.x,-1.,1.))*.31830989);
   gl_FragColor=vec4(texture2D(photo,coord).rgb,1.);
  }`})
 const o=new T.Mesh(new T.PlaneGeometry(2,2),m);o.frustumCulled=false;scene.add(o)
 function draw(){
  if(!dialog.open||!u.photo.value)return
  pitch=Math.max(-1.54,Math.min(1.54,pitch));fov=Math.max(33,Math.min(103,fov))
  const tan=Math.tan(fov*Math.PI/360)
  u.view.value.set(yaw,pitch,tan*cv.clientWidth/cv.clientHeight,tan)
  renderer.render(scene,camera)
 }
 function size(){
  if(!dialog.open)return
  renderer.setPixelRatio(Math.min(devicePixelRatio,2))
  renderer.setSize(cv.clientWidth,cv.clientHeight,false);draw()
 }
 async function show(id){
  const t=++token;reset()
  if(!dialog.open)dialog.showModal()
  if(!renderer)renderer=new T.WebGLRenderer({canvas:cv,alpha:false,antialias:false})
  size()
  for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.spot===id))
  label.hidden=false;label.textContent='正在载入全景…'
  try{
   const photo=await new T.TextureLoader().loadAsync('./panorama/view'+id+'.jpg')
   if(t!==token||!dialog.open){photo.dispose();return}
   photo.wrapS=T.RepeatWrapping;photo.generateMipmaps=false;photo.minFilter=T.LinearFilter
   u.photo.value?.dispose();u.photo.value=photo
   yaw=0;pitch=0;fov=cv.clientWidth>cv.clientHeight?64:87
   label.hidden=true;draw()
  }catch(e){if(t===token)label.textContent='载入失败，点击地点重试'}
 }
 dialog.querySelector('.return').onclick=()=>dialog.close()
 for(const b of buttons)b.onclick=()=>show(b.dataset.spot)
 dialog.addEventListener('close',()=>{
  token++;touch.clear();u.photo.value?.dispose();u.photo.value=null
 })
 cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);touch.set(e.pointerId,[e.clientX,e.clientY]);pinch=0}
 cv.onpointermove=e=>{
  const p=touch.get(e.pointerId);if(!p)return
  touch.set(e.pointerId,[e.clientX,e.clientY])
  if(touch.size===2){
   const [a,b]=touch.values(),d=Math.hypot(a[0]-b[0],a[1]-b[1])
   if(pinch&&d>1)fov*=pinch/d
   pinch=d
  }else{
   const k=fov*.01745329/cv.clientHeight
   yaw-=(e.clientX-p[0])*k;pitch+=(e.clientY-p[1])*k
  }
  draw()
 }
 cv.onpointercancel=cv.onlostpointercapture=cv.onpointerup=e=>touch.delete(e.pointerId)
 cv.onwheel=e=>{e.preventDefault();fov+=e.deltaY*.041;draw()}
 dialog.onkeydown=e=>{
  if(!e.code.startsWith('Arrow'))return
  e.preventDefault()
  if(e.code==='ArrowRight')yaw+=.097
  if(e.code==='ArrowLeft')yaw-=.097
  if(e.code==='ArrowUp')pitch+=.085
  if(e.code==='ArrowDown')pitch-=.085
  draw()
 }
 addEventListener('resize',size)
 return show
}
