// Multi-level contact strips in the local metre frame of courts.py and dining.py.
// Only the connected surface within one step of the feet may become the support.
const runs=[[65.2,1],[65.2,-1],[135,1],[180.7,1]]
const range=(v,lo,hi)=>v>=lo&&v<=hi
export function floorAt(base,x,y,z){
 // Two structural piers at the bridge mouths flank the through route.
 if(z>5.52&&z<6.46&&Math.abs(y+157.84)<.42&&Math.abs(Math.abs(x-111)-17.37)<.36)return Infinity
 // Isolated dining gallery, accessible as a viewing stop from the map.
 if(range(z,13.66,14.53)&&range(x,-57,-11)&&range(y,-164,-148)){
  if(!range(x,-54.6,-13.95)||!range(y,-157.62,-152.79))return Infinity
  for(let j=0;j<10;j++){
   if(Math.abs(x+52.61-j*4.039)<.296&&Math.abs(y+155.74)<.31)return Infinity
  }
  return 14.09
 }
 // Sample bay only. Furniture, balcony glazing and rear wall bound this aisle.
 if(Math.abs(z-4.063)<.45&&Math.abs(x+497.0935)<1.97&&range(y,23,31.5)){
  return Math.abs(x+497.0935)<.585&&range(y,25.53,30.81)?4.063:Infinity
 }
 const extra=base.layer?.(x,y,z)
 if(Number.isFinite(extra))return extra
 // A missing strip at an upper gallery is an edge, never a route to the ground.
 if(z>1.22&&range(x,104.9,117.1)&&range(y,-15.3,1.9))return Infinity
 if(z>1.09&&range(x,87.35,134.77)&&range(y,-276.2,-168.15))return Infinity
 // Elevation alone cannot connect a bridge to the lane underneath.
 if(z>1.05&&x>=24&&x<=218&&y<=-95.32&&y>=-168.2&&
    (y<=-147.83||y>=-108.11||Math.abs(x-93.36)<2.6||Math.abs(x-128.64)<2.6)
    &&!(x>=103.5&&x<=118.5&&y>=-113))return Infinity
 let best=Infinity,d=.48,inside=false
 function add(h){let t=Math.abs(z-h);if(t<d){best=h;d=t}}
 if(range(x,37.86,207)&&range(y,-95.34,-76.96)){
  // The open lower courtyard has no classrooms at street level.
  for(const [origin,sign] of runs){
   const u=(x-origin)*sign
   if(u< -1.9||u>12.59)continue
   if(range(y,-91.92,-89.88)&&u>=1.89){
    inside=true
    if(sign===1&&u>=6.412){
     add(.11+Math.min(14,1+Math.floor((u-6.412)/.295))*2.28/14)
    }else if(z<.58)add(.11)
    const tread=u<5.637?Math.max(1,Math.ceil((u-1.9045)/.311)):u<6.8565?12:Math.min(24,12+Math.ceil((u-6.8565)/.311))
    for(let i=0;i<4;i++)add(2.39+4.04*(i+tread/24)+.005)
   }
   if(range(y,-92.5,-91.92)&&u>=1.89){
    inside=true
    if(sign===1&&u<6.415)add(.11)
    if(u>=11.18)for(let i=0;i<=4;i++)add(2.39+i*4.04+.016)
   }
  }
  for(const [l,r,c] of [[37.86,90,65.2],[133,207,180.7]]){
   if(!range(x,l+.24,r-.24))continue
   if(range(y,-95.23,-92.34)||[l+2,c,r-2].some(u=>Math.abs(x-u)<1.905)&&range(y,-92.35,-77.24)){
    for(let j=0;j<5;j++)add(2.416+4.04*j)
   }
   if(range(y,-78.01,-77.2))add(18.605)
  }
 }
 if(range(x,-53.4,-16.71)&&range(y,-159.25,-148.36)){
  if(range(x,-28.26,-17.22)&&[ -154.54,-156.34 ].some(v=>Math.abs(v-y)<.65)){
   inside=true
   add(.312+Math.min(26,Math.max(0,1+Math.floor((-x-18.6)/.34)))*4.639/26)
  }
  if(x<=-27.6&&y< -150.23&&![ -30.76,-38.63,-46.51 ].some(u=>Math.abs(u-x)<.78&&Math.abs(y+151.83)<.78))add(4.947)
 }
 // Existing road heightfield remains valid beneath galleries and landings.
 if(Number.isFinite(best))return best
 if(inside||z>1.84&&((x>37.6&&x<207.3&&y< -76.8&&y> -95.56)||(x< -16&&x> -53.7&&y> -159.6&&y< -148)))return Infinity
 return base.at(x,y)
}
export function levelName(x,y,h){
 if(range(x,-55,-13)&&range(y,-158,-152)&&h>13.8)return '一食堂 · 临窗餐区示意'
 if(Math.abs(x+497.0935)<1.7&&range(y,25,31)&&h>3.7)return '样板间示意 · 用地图离开'
 if(range(x,428,435)&&range(y,-194,-154))return '中南讲堂 · 后门'
 if(range(x,-437,-357)&&range(y,358,380))return h>3.76?'体育馆 · 南平台':'体育馆 · 南阶梯'
 if(range(x,462,548)&&range(y,-354,-264)){
  const u=(x-505)*.930418+(y+310)*.366501,v=(y+310)*.930418-(x-505)*.366501
  if(Math.abs(u)<10&&range(v,-32.6,39.3))return '生命科学大楼 · '+(v>34.9?'入口台阶':v>11.35?'门厅':v>8.47?'内阶':v> -12?'内庭':'南侧通道')
 }
 if(x>105&&x<117&&y>=-15&&y<6&&h>.43)return 'A 座'+(y< -4.63&&Math.abs(x-111)>2.1?(x<111?'西梯':'东梯'):'')+' · '+Math.max(1,Math.round((h-.83)/4.44)+1)+' 楼'
 if(y< -189&&y>=-251.6&&x>87.52&&x<134.64){
  for(const [c,side] of [[89.96,'西'],[132.18,'东']]){
   for(const y0 of [-199.8,-237.61]){
    if(Math.abs(x-c)<2.22&&y>=y0-1.4&&y<y0+6.06){
     const level=(h-.26)/5.763,near=Math.abs(level-Math.round(level))<.02
     return 'D 座'+side+'侧'+(y0> -210?'北梯':'南梯')+' · '+(near?(1+Math.round(level))+' 楼':'折返梯')
    }
   }
  }
  if(y< -198.4||h>10)return 'D 座 · '+(h>10?'三楼':h>5.7?'二楼':'一楼')
 }
 if(h>5.7&&y< -167.9&&y>=-256.3&&x>92&&x<130&&(y>-247.7||x<102||x>120))return 'C–D · '+(x<111?'西':'东')+'连廊'
 if(x>=102&&x<=120&&y< -247.7&&y>=-283.4&&h>.32)return 'D 座 · '+(h>5.88?'二层回廊':y< -266?'南入口':'一层侧廊')
 if(h>5.7&&y< -107&&y> -152.15&&Math.min(Math.abs(x-128.64),Math.abs(x-93.36))<2.43)return 'B–C · '+(x>111?'东':'西')+'连廊'
 if(y< -148.5&&y> -167.91&&x>19&&x<212&&h>.55)return 'C 座 · '+Math.max(1,Math.round((h-1.97)/4.04)+1)+' 楼'
 if(x>360&&x<383&&y< -86&&y> -111&&h>1.3)return '图书馆 · 西门厅'
 if(x>25&&x<217&&y< -92.1&&y> -107.8&&h>1.07){
  const floor=Math.max(1,Math.round((h-2.416)/4.04)+1)
  if(y< -95.42){
   for(const [c,side] of [[34.8,'西梯'],[96.3,'西连廊梯'],[125.7,'东连廊梯'],[210.1,'东梯']]){
    if(Math.abs(x-c)<2.72)return 'B 座'+side+' · '+(h<2.34?'架空层':floor+' 楼')
   }
  }
  if(x>=99.26&&x<=122.74&&h>5.94&&y> -95.42)return 'B 座中廊 · '+floor+' 楼'
 }
 if(y>=-92.1&&y< -83.4&&Math.min(Math.abs(x-93.54),Math.abs(x-129.37))<2.19&&h>2.1)return 'B 座北侧'+(x<111?'西梯':'东梯')+' · '+(1+Math.round((h-2.416)/4.04))+' 楼'
 if(y< -76&&y> -107.4&&x>=25&&x<=217&&h>.56)return 'B 座 · '+Math.max(1,Math.round((h-2.39)/4.04)+1)+' 楼'
 if(x< -16&&x> -54&&y< -148&&y> -160&&h>1)return '一食堂 · '+(h>4.82?'二楼':'扶梯')
 return ''
}
