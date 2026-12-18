"""Offline Cycles equirectangular nodes for the sports-to-teaching route.
Run via Blender with the campus file open. Arguments may select camera numbers."""
from pathlib import Path
from math import pi,atan2
import bpy as b,sys
s=b.context.scene
p=Path(__file__).resolve().parents[1].parent/'docs'/'panorama'
p.mkdir(exist_ok=True)
pref=b.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.refresh_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
s.cycles.device='GPU';s.render.use_persistent_data=True
s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.052
s.cycles.samples=13;s.cycles.adaptive_min_samples=4;s.cycles.use_denoising=True
s.cycles.denoiser='OPENIMAGEDENOISE'
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
s.render.resolution_percentage=100
s.render.resolution_x=5120;s.render.resolution_y=2560
for v in sys.argv[sys.argv.index('--')+1:]:
 cam=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(v+' '))
 d=cam.data;direction=cam.matrix_world.to_3x3().col[2]
 y=atan2(-direction.x,-direction.y)
 d.type='PANO';d.panorama_type='EQUIRECTANGULAR'
 cam.rotation_euler=(pi/2,0,-y);s.camera=cam
 s.render.filepath=str(p/('view'+v+'.jpg'))
 print('START PANO',v,list(cam.location),y,flush=True)
 b.ops.render.render(write_still=True)
 print('READY',v,flush=True)
