group('90 · 摄影机及日照')
world=B.data.worlds.new('薄云 · 午后');s.world=world;world.use_nodes=True;t=world.node_tree
env=node(t,'ShaderNodeTexEnvironment',-450,130);env.image=B.data.images.load(str(assets/'kloofendal_48d_partly_cloudy_puresky_hdri.hdr'))
uv=node(t,'ShaderNodeTexCoord',-920,100);turn=node(t,'ShaderNodeMapping',-716,100);turn.inputs['Rotation'].default_value[2]=3.56
link(t,uv,'Generated',turn,0);link(t,turn,0,env,0);bg=t.nodes['Background'];link(t,env,0,bg,0);bg.inputs[1].default_value=.824
def sun():
 d=B.data.lights.new('斜阳','SUN');o=obj('斜阳',d);d.energy=2.08;d.color=rgb('ffe4c0')[:3];d.angle=.077
 o.rotation_euler=V((.8,.64,-1.15)).to_track_quat('-Z','Y').to_euler()
sun()
s.view_settings.exposure=.56
def cam(name,p,q,lens,ortho=0):
 d=B.data.cameras.new(name);o=obj(name,d);o.location=p;o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
 d.lens=lens;d.clip_start=.17;d.clip_end=8000;d.passepartout_alpha=1
 if ortho:d.type='ORTHO';d.ortho_scale=ortho
 return o
cams=[
cam('01 全景 · 东南', (1640,-1650,1840),(-13,235,0),51,2480),
cam('02 教学组团', (202,-425,158),(110,-158,3),32),
cam('03 体育场馆',(-890,16,248),(-544,369,4),43),
cam('04 总平面',(48,405,2350),(48,405,0),52,2200),
cam('05 中南讲堂南面',(405,-261,5.7),(401,-188,6.65),41),
cam('06 图书馆前坪',(173,-112,36),(382,-112,17),39),
cam('07 B座南立面',(111,-140,23.7),(111,-104,14.82),28),
cam('08 场馆北侧',(-596,656,73),(-503,365,11),35),
cam('09 东大门',(1140,47.32,25),(991,17.81,7.51),31),
cam('10 宿舍与玉带路',(-148,-530,326),(-438,-133,0),42),
cam('11 医学与理工组团',(311,-165,152),(506,-349,0),44),
cam('12 中庭大道',(297,-133,65),(83,-132,8),39),
cam('13 体育区北段',(-310,485,358),(-715,836,0),39),
cam('14 一食堂与西区',(-306,-341,209),(-32,-105,0),41)]
cams.append(cam('15 立面与平台',(-19,-103,8.2),(-46,-165,11),30))
cams.append(cam('16 A座正门',(101,33,2.24),(111,0,9.52),28))
cams.append(cam('17 鸟巢 · 看台',(-577,303,19),(-698,309,12),28))
cams.append(cam('18 中南讲堂 · 后侧',(452,-202,6),(418,-170,4.8),31))
cams.append(cam('19 C座',(111,-117,23.8),(111,-157,14.22),27))
cams.append(cam('20 C至D · 向东看双廊',(56,-215,55),(114,-178.8,6),33))
cams.append(cam('21 教学区 · 东向上',(115,-136,720),(115,-136,0),48,417))
cams[-1].rotation_euler=(0,0,-pi/2)
cams.append(cam('22 图书馆东面',(624,-112,46),(398,-112,16),39))
cams.append(cam('23 D座 · 双扇屋顶',(169,-387,99),(112,-237,3),26))
cams.append(cam('24 东向林荫道',(132,-129,12.8),(206,-129,10.6),29))
cams.append(cam('25 西侧上馆台阶',(321.5,-103.6,2.72),(368,-103,11),26))
cams.append(cam('26 图书馆总览',(239,33,87),(394,-110,12),40))
cams.append(cam('27 双廊下方',(64,-178.95,2.2),(139,-178.95,4.1),27))
cams.append(cam('28 B座南入口 · 斜角',(122.4,-129,3.41),(102,-105,11),20))
cams.append(cam('29 东门校名',(*gp(27,20),4.6),(*gp(1,20.48),4.48),43))
cams.append(cam('30 D座东侧入口',(245,-225,13.9),(211,-213.7,4.6),28))
cams.append(cam('31 C到D · 桥面',(94.32,-171.24,7.67),(94.32,-189.99,7.06),23))
cams.append(cam('32 B西院 · 地面人眼',(81.36,-88.36,1.68),(72.66,-84.03,3.56),21))
cams.append(cam('33 B西院 · 架空层',(78.11,-96.31,1.41),(80.1,-81.22,1.51),21))
cams.append(cam('34 B西院 · 从五楼向下',(82.06,-92.17,20.21),(77.33,-80.17,11.02),22))
cams.append(cam('35 B东院 · 敞开梯',(182.56,-85.92,16.12),(191.36,-89.6,16.01),24))
cams.append(cam('36 B座 · 五楼回廊',(82,-93.87,20.16),(67,-93.21,19.73),24))
cams.append(cam('37 B座 · 俯看东西两翼',(111,-86.15,225),(111,-86.15,2),42,227))
cams.append(cam('38 C至D · 北望',(127.82,-225,7.6),(127.82,-168,7.3),28))
cams.append(cam('39 B座 · 五层看长庭',(136.98,-86.29,20.07),(178.8,-86.89,12.84),30))
cams.append(cam('40 B座 · 五层向西',(178.82,-87.25,20.12),(151.71,-86,13.42),33))
run('survey_views')
s.camera=cams[1];s.render.resolution_x=2400;s.render.resolution_y=1512
s.render.filepath='//../Agent/B19/View-'
for scr in B.data.screens:
 for a in scr.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.region_3d.view_perspective='CAMERA';v.overlay.show_overlays=False;v.clip_end=8500;v.shading.color_type='MATERIAL'
s['数据来源']='© OpenStreetMap contributors · ODbL 1.0 / 中南大学招生在线 / 校园VR / 实拍与规划图'
s['说明']='米制。北向 +Y。高程、幕墙模数、施工进度为视觉推定。'
# Convert labels to native geometry so font files do not need to travel with the scene.
B.ops.object.select_all(action='DESELECT')
words=[ob for ob in s.objects if ob.type=='FONT']
for ob in words:ob.select_set(True)
if words:
 B.context.view_layer.objects.active=words[0];B.ops.object.convert(target='MESH');B.ops.object.select_all(action='DESELECT')
B.ops.file.pack_all()
B.ops.wm.save_as_mainfile(filepath=str(home/'Xiaoxiang-Detail.blend'),compress=True)
stamp('Saved')
if arg:run('take')


