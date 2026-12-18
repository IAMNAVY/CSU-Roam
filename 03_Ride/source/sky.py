from pathlib import Path
import bpy as b
root=Path(__file__).resolve().parents[2]
s=b.context.scene;s.view_settings.view_transform='AgX';s.view_settings.exposure=-.15
im=b.data.images.load(str(root/'01_Campus/assets/kloofendal_48d_partly_cloudy_puresky_hdri.hdr'))
im.scale(3072,1536)
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=94
im.save_render(str(root/'docs/scene/sky.jpg'),scene=s)
im=b.data.images.load(str(root/'01_Campus/assets/bark_willow_02_Diffuse.jpg'))
im.scale(1024,1024)
s.render.image_settings.quality=88
im.file_format='JPEG'
im.filepath_raw=str(root/'docs/scene/bark.jpg')
im.save()