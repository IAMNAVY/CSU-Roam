import * as T from './lib/three.module.min.js'
const RAD=Math.PI/180
const get=async path=>{const r=await fetch('./scene/'+path);if(!r.ok)throw Error(path+' '+r.status);return r}
export const unzip=async name=>{
 const r=await get(name+'.bin')
 const buf=await r.arrayBuffer(),b=new Uint8Array(buf)
 if(b[0]===31&&b[1]===139){
  const stream=new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))
  return new Response(stream).arrayBuffer()
 }
 return buf
}
const lerp=T.MathUtils.lerp
function sky(scene,sun,extras){
 const geo=new T.SphereGeometry(650,36,19)
 const m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{S:{value:sun},clouds:extras.clouds,enabled:extras.enabled},vertexShader:`
 varying vec3 ray;
 void main(){ray=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}
 `,fragmentShader:`
 varying vec3 ray;uniform vec3 S;
 uniform sampler2D clouds; uniform float enabled;
vec3 outdoors(vec3 d){
 vec2 uv=vec2(.5+atan(d.z,d.x)*.15915494+.276,.5+asin(clamp(d.y,-1.,1.))*.31830989);
 return texture2D(clouds,uv).rgb;
}
 float hash(vec2 q){vec3 p=fract(vec3(q.xyx)*vec3(.1031,.103,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
 float noise(vec2 p){vec2 i=floor(p);vec2 u=fract(p);u=u*u*(3.-2.*u);return mix(mix(hash(i),hash(i+vec2(1,0)),u.x),mix(hash(i+vec2(0,1)),hash(i+1.),u.x),u.y);}
 void main(){
 vec3 d=normalize(ray);float y=max(0.,d.y);
 vec3 col=mix(vec3(.77,.876,.957),vec3(.13,.403,.833),pow(smoothstep(.0,.78,y),.45));
 float facing=max(0.,dot(S,d));col+=vec3(1.,.85,.55)*(.23*pow(facing,8.)+.78*pow(facing,120.)+2.*pow(facing,2200.));
 vec2 uv=3.42*d.xz/(y+.068);float f=0.,r=.58;
 for(int i=0;i<5;i++){f+=r*noise(uv);uv=mat2(1.54,1.33,-1.33,1.54)*uv+9.62;r*=.51;}
 col=mix(col,vec3(1.1,1.09,1.045),smoothstep(.56,.83,f)*.92*smoothstep(.02,.165,y));
 if(enabled>.5){
   vec3 realSky=outdoors(d)*1.32;
   col=mix(col,realSky,.9*smoothstep(-.018,.12,y));
  }
 gl_FragColor=vec4(col,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`})
 const dome=new T.Mesh(geo,m);dome.renderOrder=-99;dome.frustumCulled=false;scene.add(dome);return dome
}
function campusMaterial(renderer,extras){
 const m=new T.MeshStandardMaterial({vertexColors:true,roughness:.81,metalness:0,side:T.DoubleSide,flatShading:true})
 const names=['clean_asphalt','concrete_pavement_02','grass_ground','brick_pavement_04','concrete_wall_004','terrazzo_tiles_Diffuse']
 const loader=new T.TextureLoader()
 const maps=names.map(name=>{
  const t=loader.load('./scene/'+name+'.jpg',()=>{ window.dispatchEvent(new Event('resize')) });t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=Math.min(12,renderer.capabilities.getMaxAnisotropy());return t
 })
 m.shadowSide=T.DoubleSide
 m.onBeforeCompile=s=>{
  s.vertexShader='attribute float kind; varying float vKind; varying vec3 worldP;\n'+s.vertexShader.replace('#include <project_vertex>',`
   vKind=kind;vec4 wp=vec4(transformed,1.);
   #ifdef USE_INSTANCING
    wp=instanceMatrix*wp;
   #endif
   worldP=(modelMatrix*wp).xyz;
   #include <project_vertex>
  `)
  Object.assign(s.uniforms,extras)
  s.fragmentShader='varying vec3 worldP; varying float vKind; uniform sampler2D asphaltMap,pavementMap,turfMap,brickMap,rockMap,terrazzoMap;\n'+s.fragmentShader
  s.fragmentShader=`uniform sampler2D groundAO,barkMap,bcLight,bridgeLight; uniform vec4 bikePose; uniform vec4 gridBox;
uniform sampler2D clouds; uniform float enabled;
vec3 outdoors(vec3 d){
 vec2 uv=vec2(.5+atan(d.z,d.x)*.15915494+.276,.5+asin(clamp(d.y,-1.,1.))*.31830989);
 return texture2D(clouds,uv).rgb;
}\n`+s.fragmentShader
  ;['asphaltMap','pavementMap','turfMap','brickMap','rockMap','terrazzoMap'].forEach((k,i)=>s.uniforms[k]={value:maps[i]})
  s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>',`
  #include <color_fragment>
  float ki=floor(vKind+.5);
  vec3 wp=worldP;
  vec3 face=normalize(cross(dFdx(wp),dFdy(wp)));
  vec3 viewD=normalize(wp-cameraPosition);
  vec3 refl=reflect(viewD,face);
  vec3 an=abs(face);vec2 tile=an.y>.62?wp.xz:an.x>an.z?wp.zy:wp.xy;
  if(ki==1.){vec3 rock=texture2D(asphaltMap,tile/4.35).rgb;diffuseColor.rgb=mix(vec3(.049,.058,.069),rock*rock*.51,.61);}
  if(ki==2.){diffuseColor.rgb*=.46+texture2D(pavementMap,tile/3.9).rgb*.83;}
  if(ki==3.){diffuseColor.rgb*=.4+texture2D(turfMap,tile/7.04).rgb*1.21;}
  if(ki==4.){diffuseColor.rgb*=.53+texture2D(brickMap,tile/3.67).rgb;}
  if(ki==5.){
   float grazing=pow(1.-clamp(abs(dot(viewD,face)),0.,1.),2.);
   float r=clamp(refl.y*2.4+.44,.0,1.);
   float sky=texture2D(rockMap,refl.xz*vec2(.38,.26)+wp.xy*.003).r;
   vec3 tint=mix(vec3(.031,.062,.048),vec3(.31,.506,.71)*(.62+sky*.763),r);
   diffuseColor.rgb=mix(diffuseColor.rgb,tint,.274+.551*grazing);
  }
  if(ki==6.){
   vec2 pos=tile/vec2(1.26,.64);
   vec2 border=min(fract(pos),1.-fract(pos));
   vec2 fw=max(vec2(.0005),fwidth(pos));
   vec2 cuts=(1.-smoothstep(vec2(0.),vec2(.005,.011)+fw,border))*min(vec2(1.),vec2(.027)/fw);
   float seams=max(cuts.x,cuts.y);
   float plate=fract(sin(dot(floor(pos),vec2(119.2,32.03)))*1679.639);
   vec3 mineral=texture2D(rockMap,tile/3.84).rgb;
   float dust=texture2D(rockMap,tile*vec2(.118,.037)).r;
   float stains=pow(1.-smoothstep(.0,1.34,wp.y),2.)*(.35+.32*dust);
   diffuseColor.rgb*=(.615+mineral*.692)*(.954+.091*plate)*(1.-.31*seams)*(1.-stains);
  }
  if(ki==13.){
   vec3 chip=texture2D(terrazzoMap,tile/1.78).rgb;
   diffuseColor.rgb*=mix(vec3(1.),clamp(chip*chip*2.36,vec3(.34),vec3(1.41)),.64);
   float graze=pow(1.-abs(dot(viewD,face)),3.);
   diffuseColor.rgb+=vec3(.032,.038,.047)*graze;
  }
  if(ki==14.){
   vec3 band=mix(vec3(.28,.265,.241),vec3(.87,.921,.99),smoothstep(-.14,.31,refl.y));
   diffuseColor.rgb*=band;
   if(enabled>.5)diffuseColor.rgb+=.15*outdoors(vec3(refl.x,abs(refl.y),refl.z));
  }
  if(ki==15.){
   vec2 uv=tile/vec2(.213,.069);
   uv.x+=.5*mod(floor(uv.y),2.);
   vec2 edge=min(fract(uv),1.-fract(uv));
   vec2 footprint=max(vec2(.001),fwidth(tile/vec2(.213,.069)));
   vec2 seam=(1.-smoothstep(vec2(0.),vec2(.011,.036)+footprint,edge))*min(vec2(1.),.13/footprint);
   float batch=fract(sin(dot(floor(uv),vec2(17.71,9.812)))*4716.13);
   diffuseColor.rgb*=(.94+.12*batch)*(1.-.31*max(seam.x,seam.y))*(.78+.36*texture2D(rockMap,tile*.69).r);
  }
  if(ki==7.){
  float surf=texture2D(rockMap,wp.xz*vec2(.03,.239)).r;
  diffuseColor.rgb=mix(vec3(.035,.133,.122),vec3(.39,.64,.73),clamp(.97-abs(viewD.y)*1.66+(surf-.62)*.275,0.,1.));}
  if(ki==8.){diffuseColor.rgb*=vec3(.99,1.14,.87)*(.82+.24*smoothstep(.9,10.,wp.y));}
  if(ki==9.){diffuseColor.rgb*=1.6;}
  if(ki==10.){diffuseColor.rgb*=.77;}
  if(enabled>.5){
   vec2 cf=(wp.xz-vec2(gridBox.x,-gridBox.y))/gridBox.zw;
   float ao=texture2D(groundAO,cf).r;
   float contact=1.-smoothstep(.26,2.14,wp.y);
   if(wp.y>-.1&&ki!=7.)diffuseColor.rgb*=1.-clamp(ao*1.12,0.,.72)*contact;
   if(ki==1.){
    vec3 grit=texture2D(asphaltMap,tile*.047).rgb;
    vec3 road=texture2D(asphaltMap,tile*.67).rgb;
    diffuseColor.rgb*=vec3(1.23,1.201,1.164)*(.64+grit.r*.84)*(.51+road.r*1.32);
   }
   if(ki==3.){
    float lawn=texture2D(turfMap,tile*.104).r;
    diffuseColor.rgb*=mix(vec3(.59,.715,.51),vec3(1.08,1.16,.9),lawn);
   }
   if(ki==5.){
    vec3 skyReflection=outdoors(vec3(refl.x,max(refl.y,-.04),refl.z));
    float horizon=smoothstep(-.08,.075,refl.y);
    float fresnel=pow(1.-abs(dot(face,viewD)),2.);
    diffuseColor.rgb=mix(diffuseColor.rgb,skyReflection*vec3(.58,.73,.88),horizon*(.32+.35*fresnel));
   }
   if(ki==7.){
    float rip=texture2D(rockMap,wp.xz*vec2(.051,.72)).r-.59;
    vec3 mirror=outdoors(normalize(refl+vec3(rip*.06,rip*.12,0.)));
    diffuseColor.rgb=mix(diffuseColor.rgb*.62,mirror*vec3(.77,.98,1.),clamp(1.-abs(viewD.y),0.,1.)*.57);
   }
   if(ki==11.){
    vec2 barkUV=vec2((wp.x+wp.z)*.64,wp.y*.471);
    vec3 bark=texture2D(barkMap,barkUV).rgb;
    float chalk=1.-smoothstep(1.514,1.57,wp.y+.056*(bark.g-.42));
    vec3 rawWood=vec3(.12,.072,.045)*(.3+bark*2.02);
    diffuseColor.rgb=mix(rawWood,vec3(.68,.657,.602)*(.47+1.152*bark.g),chalk);
   }
   if(ki==8.){
    float sunlit=texture2D(turfMap,wp.xz*.234+wp.y*.133).r;
    diffuseColor.rgb*=vec3(.897,.958,.883)*(.65+.685*sunlit);
   }
  }
  
  `).replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
   if(ki==5.||ki==7.)roughnessFactor=.27;
   if(ki==13.)roughnessFactor=.36+.17*texture2D(terrazzoMap,tile/1.78).g;
   if(ki==14.)roughnessFactor=.29;
   if(enabled>.5&&ki==1.)roughnessFactor=.735;
  `).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
   if(enabled>.5&&(ki==1.||ki==6.||ki==11.)){
    float heightValue=ki==1.?texture2D(asphaltMap,tile*.683).g*.004:
      ki==6.?texture2D(rockMap,tile*.274).g*.0028:texture2D(barkMap,vec2((wp.x+wp.z)*.64,wp.y*.471)).g*.008;
    vec3 pu=dFdx(-vViewPosition),pv=dFdy(-vViewPosition);
    vec3 q1=cross(pv,normal),q2=cross(normal,pu);
    float det=dot(pu,q1);
    vec3 grad=sign(det)*(dFdx(heightValue)*q1+dFdy(heightValue)*q2);
    normal=normalize(normal-grad/max(0.000001,abs(det)));
   } `).replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
   if(ki==9.)totalEmissiveRadiance+=diffuseColor.rgb*1.7;
   if(enabled>.5&&ki==8.)totalEmissiveRadiance+=diffuseColor.rgb*vec3(.133,.164,.067);
   if(enabled>.5&&ki==5.)totalEmissiveRadiance+=diffuseColor.rgb*.16;`).replace('#include <opaque_fragment>',`
   if(enabled>.5&&wp.y>-.04&&wp.y<.355&&face.y>.87&&ki!=8.&&ki!=11.){
    vec2 bc=vec2((wp.x+6.)/252.,(153.-wp.z)/48.);
    vec2 br=vec2((wp.x+414.)/324.,(150.-wp.z)/36.);
    vec2 uvB=wp.x>-38.?bc:br;
    vec2 edge=min(uvB,1.-uvB);
    float valid=smoothstep(.0,.029,edge.x)*smoothstep(.0,.067,edge.y);
    if(valid>0.){
     vec3 irr=wp.x>-38.?texture2D(bcLight,bc).rgb:texture2D(bridgeLight,br).rgb;
     vec3 approx=diffuseColor.rgb*(vec3(.065,.079,.093)+irr*1.93);
     vec2 p=wp.xz-bikePose.xy;
     vec2 dv=bikePose.zw;
     vec2 vBike=vec2(dot(p,dv),dot(p,vec2(-dv.y,dv.x)));
     float under=exp(-vBike.x*vBike.x*1.68-vBike.y*vBike.y*10.);
     outgoingLight=mix(outgoingLight,approx,valid*.824)*(1.-under*.51*valid);
    }
   }
   #include <opaque_fragment>`)
 }
 return m
}
function decode(block,b){
 const [level,off,n,m,x,y,z,sx,sy,sz]=block
 const a=new Int16Array(b,off,n*3),p=new Float32Array(n*3)
 const col=new Uint8Array(b,off+n*6,n*4),rgb=new Uint8Array(n*3),kind=new Uint8Array(n)
 const lut=new Uint8Array(256)
 for(let i=0;i<256;i++)lut[i]=Math.round((i/255)**2.2*255)
 for(let i=0,j=0;i<n;i++,j+=3){
  p[j]=x+a[j]*sx;p[j+1]=y+a[j+1]*sy;p[j+2]=z+a[j+2]*sz
  rgb[j]=lut[col[4*i]];rgb[j+1]=lut[col[4*i+1]];rgb[j+2]=lut[col[4*i+2]];kind[i]=col[4*i+3]
 }
 const off2=(off+10*n+3)&~3,ind=n>65535?new Uint32Array(b,off2,m):new Uint16Array(b,off2,m)
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.BufferAttribute(p,3))
 geo.setAttribute('color',new T.BufferAttribute(rgb,3,true))
 geo.setAttribute('kind',new T.BufferAttribute(kind,1))
 geo.setIndex(new T.BufferAttribute(ind,1))
 geo.computeVertexNormals();geo.computeBoundingSphere()
 return geo
}
const temp=new T.Matrix4(),scale=new T.Vector3()
// A very small hedge does not need the full canopy mesh. Five irregular leaf masses
// keep its planted silhouette, while retaining original trees next to the rider.
function smallBush(){
 const pos=[],rgb=[],kind=[]
 const source=new T.IcosahedronGeometry(1,0).attributes.position
 for(let j=0;j<7;j++){
  const a=j*Math.PI/3,r=j===6?0:1.93
  for(let k=0;k<source.count;k++){
   let x=source.getX(k),y=source.getY(k),z=source.getZ(k)
   const f=1+Math.sin(x*7.13+y*4.48+z*19.12+j)*.155
   pos.push(Math.cos(a)*r+x*1.93*f,(j===6?6:4.21)+y*2.673*f,Math.sin(a)*r+z*1.93*f)
   const light=1+.116*y+.14*Math.sin(j*32.78)
   rgb.push(17*light,31*light,6*light);kind.push(8)
  }
 }
 source.array=null
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
 geo.setAttribute('color',new T.Uint8BufferAttribute(rgb,3,true))
 geo.setAttribute('kind',new T.Uint8BufferAttribute(kind,1))
 geo.computeVertexNormals()
 return geo
}

// Restore the individual folded leaves of the Blender tree. Keep the original
// trunks and branches, replacing only the coarse proxy canopy within riding range.
function foliage(group,buffer,count,offset){
 const base=group.mesh.geometry,src=base.attributes,n0=src.position.count
 const n=n0+count*5,pos=new Float32Array(3*n),rgb=new Uint8Array(n*3),kind=new Uint8Array(n)
 pos.set(src.position.array);rgb.set(src.color.array);kind.set(src.kind.array)
 const stem=base.index.array.filter(i=>src.kind.array[i]!==8)
 const ind=new Uint32Array(stem.length+count*12);ind.set(stem)
 const view=new DataView(buffer)
 for(let j=0;j<count;j++){
  const q=offset+15*j,i=n0+j*5
  for(let k=0;k<3;k++){
   const centre=view.getInt16(q+2*k,true)*.001
   const u=view.getInt8(q+6+k)/850,w=view.getInt8(q+9+k)/850
   pos[3*i+k]=centre-u;pos[3*i+3+k]=centre+w
   pos[3*i+6+k]=centre+u;pos[3*i+9+k]=centre-w
   pos[3*i+12+k]=centre+(k===0?.014:k===1?.047:.012)
   const color=view.getUint8(q+12+k)
   for(let v=0;v<5;v++)rgb[(i+v)*3+k]=color
  }
  kind.fill(8,i,i+5)
  for(let t=0;t<4;t++){
   const p=stem.length+j*12+t*3
   ind[p]=i+t;ind[p+1]=i+(t+1)%4;ind[p+2]=i+4
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.BufferAttribute(pos,3))
 geo.setAttribute('color',new T.BufferAttribute(rgb,3,true))
 geo.setAttribute('kind',new T.BufferAttribute(kind,1))
 geo.setIndex(new T.BufferAttribute(ind,1))
 geo.computeVertexNormals();geo.computeBoundingSphere()
 return geo
}

class Copies{
 constructor(part,entries,forest,band,geometry,mat,scene){
  if(forest===1){
   const kinds=geometry.attributes.kind.array
   for(let j=0;j<kinds.length;j++)if(kinds[j]===0)kinds[j]=11
  }
  this.part=part;this.entries=entries;this.band=band;this.forest=forest;this.size=entries.length
  this.data=new Float32Array(this.size*16)
  this.mesh=new T.InstancedMesh(geometry,mat,this.size)
  this.mesh.frustumCulled=false;this.mesh.count=0;this.mesh.receiveShadow=true
  this.mesh.instanceMatrix.setUsage(T.DynamicDrawUsage)
  for(let i=0;i<entries.length;i++){
   const [x,y,z,r,w,h,d]=entries[i]
   temp.makeRotationY(r);temp.scale(scale.set(w,h,d));temp.setPosition(x,y,z)
   temp.toArray(this.data,16*i)
  }
  this.mesh.castShadow=!!forest||this.size<300
  scene.add(this.mesh)
 }
 refresh(cam,fx,fz,range,near,dense=0){
  const out=this.mesh.instanceMatrix.array,a=this.data
  let n=0
  for(let i=0;i<this.size*16;i+=16){
   const x=a[i+12]-cam.x,z=a[i+14]-cam.z,d=x*x+z*z
   if(d>range*range||d<near*near)continue
   if(d>500&&fx*x+fz*z<Math.sqrt(d)*.32-7)continue
   if(this.forest===1&&a[i+5]<.42&&(!this.band||d>(dense?272.25:52)))continue
   if(this.forest===1&&this.band&&dense&&d<(a[i+5]<.42?52:dense*dense))continue
   if(this.forest===3&&a[i+5]<.42&&d>52)continue
   out.set(a.subarray(i,i+16),n*16);n++
  }
  this.mesh.visible=n>0;this.mesh.count=n
  if(n){this.mesh.instanceMatrix.clearUpdateRanges();this.mesh.instanceMatrix.addUpdateRange(0,n*16);this.mesh.instanceMatrix.needsUpdate=true}
 }
}
// Transparent solids are split by material before drawing opaque tile geometry.
// Screen-facing surfaces only where the glass is a closed box.
function splitGlass(geo){
 const kind=geo.attributes.kind.array
 if(!kind.includes(12))return
 const src=geo.index.array,solid=[],pane=[]
 for(let i=0;i<src.length;i+=3){
  const a=src[i],b=src[i+1],c=src[i+2]
  ;(kind[a]===12?pane:solid).push(a,b,c)
 }
 if(!pane.length)return
 const g=new T.BufferGeometry()
 g.setAttribute('position',geo.attributes.position)
 g.setAttribute('color',geo.attributes.color)
 g.setIndex(pane);g.boundingSphere=geo.boundingSphere.clone()
 geo.setIndex(solid)
 return g
}
function laminated(extras){
 return new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,forceSinglePass:true,vertexColors:true,
 uniforms:{clouds:extras.clouds,enhanced:extras.enabled},
 vertexShader:`varying vec3 wp,vTint;
 void main(){wp=(modelMatrix*vec4(position,1.)).xyz;vTint=color;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`,
 fragmentShader:`uniform sampler2D clouds;uniform float enhanced;varying vec3 wp,vTint;
 void main(){
 vec3 n=normalize(cross(dFdx(wp),dFdy(wp)));
 vec3 ray=normalize(wp-cameraPosition);vec3 r=reflect(ray,n);
 float f=pow(1.-abs(dot(ray,n)),4.);
 vec3 env=mix(vec3(.055,.098,.085),vec3(.58,.77,.93),smoothstep(-.1,.5,r.y));
 if(enhanced>.5){
 vec2 uv=vec2(.5+atan(r.z,r.x)*.15915494+.276,.5+asin(clamp(r.y,-1.,1.))*.31830989);
 env=mix(env,texture2D(clouds,uv).rgb,.82*smoothstep(-.06,.11,r.y));
 }
 float tint=clamp(1.-vTint.r,0.,1.);
 vec3 glint=env*(.66+.62*f)+vec3(.018,.049,.053);
 glint+=vec3(2.3,2.05,1.7)*pow(max(0.,dot(r,normalize(vec3(-53.,76.,42.)))),240.);
 gl_FragColor=vec4(glint,.066+.118*tint+.48*f);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`})
}
export class World {
 constructor(el,small){
  const r=this.renderer=new T.WebGLRenderer({canvas:el,antialias:!small,alpha:false,powerPreference:'high-performance'})
  this.small=small;this.limit=small?1.03:1.28
  r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.shadowMap.autoUpdate=false
  r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.013
  const scene=this.scene=new T.Scene()
  this.camera=new T.PerspectiveCamera(62,1,.065,750)
  this.extras={clouds:{value:null},groundAO:{value:null},barkMap:{value:null},bcLight:{value:null},bridgeLight:{value:null},bikePose:{value:new T.Vector4()},gridBox:{value:new T.Vector4(0,0,1,1)},enabled:{value:0}}
  this.ground=campusMaterial(r,this.extras)
  this.glass=laminated(this.extras);this.fixed=[];this.copies=[]
  this.dome=sky(scene,new T.Vector3(-.53,.76,.42).normalize(),this.extras)
  this.light=new T.DirectionalLight(0xffefcf,2.82)
  this.light.castShadow=true
  this.light.shadow.mapSize.setScalar(small?1024:2048)
  this.light.shadow.normalBias=.024;this.light.shadow.bias=-.00029
  Object.assign(this.light.shadow.camera,{near:1,far:196,left:-45,right:45,top:45,bottom:-45})
  this.light.shadow.camera.updateProjectionMatrix()
  scene.add(this.light,this.light.target,new T.HemisphereLight(0xe0effe,0xc2b9a8,1.59))
  scene.fog=new T.FogExp2(0xb4d0e5,small?.0067:.0051)
  this.level=-1;this.dirty=true;this.heading=0
 }
 setDetail(detail){
  this.detail=detail
  this.small=detail==='fast'
  this.ultra=detail==='ultra'
  this.limit=this.ultra?2:this.small?.94:1.45
  this.scene.fog.density=this.ultra?.00278:this.small?.0067:.0047
  const shadow=this.light.shadow
  const resolution=Math.min(this.renderer.capabilities.maxTextureSize,this.ultra?4096:this.small?1024:2048)
  if(resolution!==shadow.mapSize.x){
   shadow.map?.dispose();shadow.map=null
   shadow.mapSize.setScalar(resolution)
  }
  shadow.radius=this.ultra?2.4:1.3
  shadow.normalBias=this.ultra?.014:.024
  this.renderer.shadowMap.needsUpdate=true
  this.dirty=true
  this.extras.enabled.value=this.ultra&&this.loadedFull?1:0
  this.dense=!!this.extras.enabled.value
  if(this.ultra&&this.level===2&&!this.loadedFull&&!this.enhancing)this.loadDetail()
 }
 async loadDetail(){
  this.enhancing=true
  this.status?.('正在载入精细树叶和环境光…')
  try{
   const [grove,raw,skyMap,bark,bcLight,bridgeLight]=await Promise.all([unzip('grove'),unzip('contact'),new T.TextureLoader().loadAsync('./scene/sky.jpg'),new T.TextureLoader().loadAsync('./scene/bark.jpg'),new T.TextureLoader().loadAsync('./scene/bc-light.jpg'),new T.TextureLoader().loadAsync('./scene/bridge-light.jpg')])
   const [width,height]=new Uint32Array(raw,0,2)
   const tex=new T.DataTexture(new Uint8Array(raw,24),width,height,T.RedFormat)
   tex.minFilter=tex.magFilter=T.LinearFilter;tex.needsUpdate=true
   skyMap.wrapS=T.RepeatWrapping;skyMap.colorSpace=T.SRGBColorSpace
   bark.wrapS=bark.wrapT=T.RepeatWrapping
   bark.anisotropy=Math.min(8,this.renderer.capabilities.getMaxAnisotropy())
   this.extras.barkMap.value=bark
   for(const t of [bcLight,bridgeLight]){t.colorSpace=T.SRGBColorSpace;t.anisotropy=Math.min(8,this.renderer.capabilities.getMaxAnisotropy())}
   this.extras.bcLight.value=bcLight;this.extras.bridgeLight.value=bridgeLight
   this.extras.clouds.value=skyMap;this.extras.groundAO.value=tex
   this.extras.gridBox.value.fromArray(new Float32Array(raw,8,4))
   const near=this.copies.filter(o=>o.forest===1&&o.band===1)
   const count=new Uint32Array(grove,0,near.length)
   let offset=count.length*4
   const dense=[]
   for(let j=0;j<near.length;j++){
    const o=near[j]
    const geo=foliage(o,grove,count[j],offset)
    offset+=count[j]*15
    const ob=new Copies(o.part,o.entries,3,1,geo,this.ground,this.scene)
    ob.mesh.visible=false;dense.push(ob)
    if(j%3===2)await new Promise(r=>setTimeout(r,0))
   }
   this.copies.push(...dense)
   this.loadedFull=true;this.setDetail(this.detail)
   this.status?.(this.ultra?'高细节模式已载入':'精细场景已载入')
  }catch(e){this.status?.('增强资源下载失败，切换画质可重试');console.warn(e)}
  finally{this.enhancing=false}
 }
 resize(w,h){
  this.renderer.setPixelRatio(Math.min(this.ultra?Math.max(1.42,devicePixelRatio):devicePixelRatio,this.limit,Math.sqrt((this.ultra?6000000:2380000)/(w*h))))
  this.renderer.setSize(w,h,false);this.camera.aspect=w/h
  this.camera.fov=w/h<.88?72:59;this.camera.updateProjectionMatrix()
 }
 async load(done){
  const [meta,t0]=await Promise.all([unzip('parts').then(b=>JSON.parse(new TextDecoder().decode(b))),unzip('tier0')])
  const shrubs=meta.instances.filter(e=>e[2]===1).flatMap(e=>e[3].filter(v=>v[5]<.42))
  this.copies.push(new Copies(0,shrubs,2,0,smallBush(),this.ground,this.scene))
  for(let tier=0;tier<3;tier++){
   const data=tier===0?t0:await unzip('tier'+tier)
   for(let i=0;i<meta.blocks.length;i++){
    const block=meta.blocks[i]
    if(block[0]!==tier||block[10])continue
    const geo=decode(block,data)
    const g=splitGlass(geo)
    if(g){
     const o=new T.Mesh(g,this.glass);o.matrixAutoUpdate=false
     this.scene.add(o);this.fixed.push([o,tier,geo.boundingSphere])
     if(geo.index.count===0)continue
    }
    const o=new T.Mesh(geo,this.ground);o.receiveShadow=true;o.castShadow=geo.boundingSphere.center.y>.29&&geo.boundingSphere.radius<161
    o.matrixAutoUpdate=false
    this.scene.add(o);this.fixed.push([o,tier,geo.boundingSphere])
   }
   if(tier<2)for(const entry of meta.instances){
    const j=entry[tier];if(j==null)continue
    this.copies.push(new Copies(j,entry[3],entry[2],tier,decode(meta.blocks[j],data),this.ground,this.scene))
   }
   this.level=tier;this.dirty=true;done(tier);if(tier===2&&this.ultra)this.loadDetail()
   await new Promise(y=>setTimeout(y,100))
  }
 }
 draw(force=false){
  const cam=this.camera,p=cam.position,small=this.small
  this.dome.position.copy(p)
  const f=cam.getWorldDirection(new T.Vector3());f.y=0;f.normalize()
  const refresh=this.dirty||force||!this.prev||this.prev.distanceToSquared(p)>.6||Math.abs(this.prevX-f.x)+Math.abs(this.prevZ-f.z)>.04
  if(refresh){
   this.dirty=false;this.prev=p.clone();this.prevX=f.x;this.prevZ=f.z
   const quality=this.ultra?[520,259,101]:small?[223,109,29]:[361,181,62]
   for(const [mesh,t,b] of this.fixed){
    const dx=b.center.x-p.x,dz=b.center.z-p.z
    mesh.visible=dx*dx+dz*dz<(quality[t]+b.radius)**2
   }
   for(const ob of this.copies){
    const nearRange=this.ultra?37:small?16:28
    if(ob.forest===3&&!this.dense){ob.mesh.visible=false;continue}
    if(ob.forest===3){ob.refresh(p,f.x,f.z,23,0);continue}
    if(ob.forest===2){ob.refresh(p,f.x,f.z,small?44:68,this.dense?16.5:this.level>0?7.19:0);continue}
    let max=ob.forest?(ob.band?nearRange:this.ultra?184:small?88:142):ob.size>310?(this.ultra?28:16):(this.ultra?56:small?24:41)
    ob.refresh(p,f.x,f.z,max,this.level>0&&ob.forest&&ob.band===0?nearRange:0,this.dense?23:0)
   }
   const target=this.light.target.position;target.set(p.x+f.x*13,Math.max(0,p.y-1.7),p.z+f.z*13)
   this.light.position.copy(target).add(new T.Vector3(-53,76,42))
   this.renderer.shadowMap.needsUpdate=true
  }
  this.renderer.render(this.scene,cam)
 }
}
