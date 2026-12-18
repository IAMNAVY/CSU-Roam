# Materials use metre-scale coordinates. Joint scale stays fixed across separate mesh batches.
def pavingSurface(label,col,asset,size,rough,detail,amplitude):
 m=tex(mat(label,col,rough),asset,size,detail,amplitude)
 t,p=surface(m)
 uv=next(a for a in t.nodes if a.bl_idname=='ShaderNodeTexCoord')
 # Multiscale soiling and wear: coarse damp areas, fine aggregate, plus the measured height map.
 oldcolor=p.inputs['Base Color'].links[0].from_socket
 oldrough=p.inputs['Roughness'].links[0].from_socket
 oldnormal=p.inputs['Normal'].links[0].from_socket
 p.location=(648,155);t.nodes.get('Material Output').location=(975,142)
 mac=node(t,'ShaderNodeTexNoise',-927,-718);mac.inputs['Scale'].default_value=.183;mac.inputs['Detail'].default_value=5.4;mac.inputs['Roughness'].default_value=.735
 link(t,uv,'Object',mac,0)
 ramp=node(t,'ShaderNodeValToRGB',-540,-671)
 ramp.color_ramp.elements[0].position=.293;ramp.color_ramp.elements[0].color=(.315,.288,.24,1)
 ramp.color_ramp.elements[1].position=.635;ramp.color_ramp.elements[1].color=(1,.986,.96,1)
 link(t,mac,0,ramp,0)
 # Retain mineral pattern in the light concrete and the grooves between slabs.
 if asset in ('clean_asphalt','concrete_pavement','concrete_pavement_02','granite_tile_03','grass_ground','brick_pavement_04','asphalt_02'):
  tx=next(a for a in t.nodes if a.bl_idname=='ShaderNodeTexImage' and 'Diffuse' in a.image.name)
  mix9=mix(t,'MULTIPLY',.43,12,576)
  t.links.new(oldcolor,mix9.inputs[1]);link(t,tx,0,mix9,2)
  oldcolor=mix9.outputs[0]
 tint=mix(t,'MULTIPLY',.61,113,331);t.links.new(oldcolor,tint.inputs[1]);link(t,ramp,0,tint,2);link(t,tint,0,p,'Base Color')
 wet=node(t,'ShaderNodeMath',192,-16);wet.operation='MULTIPLY_ADD';wet.inputs[2].default_value=.143
 t.links.new(oldrough,wet.inputs[0]);link(t,ramp,0,wet,1);link(t,wet,0,p,'Roughness')
 dust=node(t,'ShaderNodeTexNoise',-617,-1030);dust.inputs['Scale'].default_value=115;dust.inputs['Detail'].default_value=2.85
 link(t,uv,'Object',dust,0)
 bump=node(t,'ShaderNodeBump',260,-321);bump.inputs['Strength'].default_value=.31;bump.inputs['Distance'].default_value=.0017 if asset!='grass_ground' else .016
 t.links.new(oldnormal,bump.inputs['Normal']);link(t,dust,0,bump,'Height');link(t,bump,0,p,'Normal')
 return m
asphalt=pavingSurface('车道 · 沥青骨料','686b70','clean_asphalt',3.8,.67,.58,.01)
plaza=pavingSurface('浅灰花岗石 · 方铺','d9d5cb','concrete_pavement_02',3.96,.66,.63,.007)
pathstone=pavingSurface('灰石条板 · 错缝','d3cfc6','concrete_pavement',3.34,.62,.64,.006)
grass=pavingSurface('草坪 · 草芯及裸土','92a353','grass_ground',7.48,.81,.63,.04)
greenroof=pavingSurface('屋顶绿化','8e9e5b','leafy_grass',5.4,.75,.37,.025)
granite=pavingSurface('深灰花岗石 · 踏步','9b9790','granite_tile_03',1.76,.52,.42,.005)
rustbrick=pavingSurface('陶土铺地','bb836c','brick_pavement_04',2.65,.68,.52,.008)
worn=pavingSurface('施工便道','77797a','asphalt_02',4.8,.78,.57,.014)
sandbed=pavingSurface('硬化地面','b9b1a1','concrete_floor_02',3.1,.67,.35,.006)
walkedge=tex(mat('路缘石','c7c2b6'),'granite_tile_03',1.92,.28,.006)
grate=mat('铸铁盖板','454641',.58,.54)

