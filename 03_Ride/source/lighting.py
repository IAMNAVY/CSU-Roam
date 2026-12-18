"""Bake an irradiance field for roads with an orthographic, diffuse receiver.
Real geometry is invisible to primary rays only, retaining contact shadows and bounced light.
No edits are saved in the source blend."""
from pathlib import Path
import bpy as b, sys
s=b.context.scene
p=Path(__file__).resolve().parents[1].parent/'docs'/'scene'
pref=b.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.refresh_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
s.cycles.device='GPU';s.render.use_persistent_data=True
s.cycles.samples=16;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True
s.cycles.adaptive_threshold=.055;s.cycles.adaptive_min_samples=5;s.cycles.denoiser='OPENIMAGEDENOISE'
s.cycles.max_bounces=4;s.cycles.diffuse_bounces=3
s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=98
s.view_settings.view_transform='Standard';s.view_settings.look='None'
s.view_settings.exposure=0;s.view_settings.gamma=1
for o in s.objects:
 if o.type=='MESH':o.visible_camera=False
b.ops.mesh.primitive_plane_add(size=2)
plane=b.context.object;plane.visible_shadow=False;plane.visible_diffuse=False;plane.visible_glossy=False
m=b.data.materials.new('Diffuse irradiance probe');m.use_nodes=True
tree=m.node_tree
f=tree.nodes.new('ShaderNodeBsdfDiffuse');f.inputs[0].default_value=(.47,.47,.47,1)
tree.links.new(f.outputs[0],tree.nodes.get('Material Output').inputs[0]);plane.data.materials.append(m)
b.ops.object.camera_add(location=(0,0,85),rotation=(0,0,0))
c=b.context.object;c.data.type='ORTHO';s.camera=c
for label,x,y,w,h,z in [('bc',120,-129,252,48,.327),('bridge',-252,-132,324,36,.301)]:
 c.location=(x,y,85);c.data.ortho_scale=w
 plane.location=(x,y,z);plane.scale=(w*.51,h*.51,1)
 s.render.resolution_x=w*16;s.render.resolution_y=h*16
 s.render.filepath=str(p/(label+'-light.jpg'))
 print('LIGHT',label,flush=True)
 b.ops.render.render(write_still=True)
