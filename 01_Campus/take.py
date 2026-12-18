import bpy as B, sys
from pathlib import Path
s=B.context.scene
base=Path(B.data.filepath).parent
scratch=base.parent/'Agent'/'B19'
pref=B.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.refresh_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
s.cycles.device='GPU';s.render.use_persistent_data=True
arg=sys.argv[sys.argv.index('--')+1:]
basew,spp=int(arg[0]),int(arg[1]);prefix=arg[2]
s.cycles.use_adaptive_sampling=spp>12;s.cycles.adaptive_threshold=.021
s.cycles.samples=spp;s.cycles.adaptive_min_samples=min(5,spp)
s.cycles.denoiser='OPENIMAGEDENOISE'
s.render.image_settings.color_depth='8' if spp<=12 else '16'
for index in arg[3:]:
 w=(2340 if index in ('01','04') else basew) if prefix=='CSU' else basew
 context=B.data.collections.get('80 · 校外背景 / 简化参照')
 if context:context.hide_render=index in ('04','01')
 s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(index+' '))
 s.render.resolution_x=w;s.render.resolution_y=round(w*(.938 if index=='04' else .736 if index=='01' else .63))
 s.render.filepath=str((base if prefix=='CSU' else scratch)/(prefix+index+'.png'))
 print('START',index,flush=True)
 B.ops.render.render(write_still=True)
