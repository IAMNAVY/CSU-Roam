# 参与 CSU Roam

从 main 创建分支。提交 PR 时请说明改动位置、地图起点、行进方向和验证方法。建筑差异建议附可公开的来源链接与同视角截图。请先清除照片定位信息，避免出现人脸、车牌、聊天记录和账号信息。

## 通行与界面

```sh
node 03_Ride/tests/navigation.mjs
node 03_Ride/tests/passages.mjs
```

第一组测试覆盖速度、转向、草地、台阶、碰撞、上下车和中庭楼梯。第二组测试覆盖图书馆侧与西侧折返梯、桥下两幅车道、二层连廊、C 座、图书馆西门和脱困。改动前后请都运行。在手机窄屏和桌面浏览器上检查摇杆、地图和视角控制。

## 重新生成建筑

建议使用 Blender 5.3。已有网页可以独立运行，只有改建筑时才需要重建。先提交或备份本地修改，下面的命令会覆盖生成文件。Blender 使用其自带的 Python。非 Windows 环境可将 CSU_FONT 指向支持中文的本地字体文件。

```sh
blender -b --python-exit-code 1 -P 01_Campus/campus.py --
blender -b 01_Campus/Xiaoxiang-Detail.blend --python-exit-code 1 -P 03_Ride/source/export.py
python -m pip install numpy pillow "shapely>=2"
python 03_Ride/source/roads.py
python 03_Ride/source/ground.py
python 03_Ride/source/ultra.py
```

图集机位在 `01_Campus/light.py` 和 `01_Campus/survey_views.py`。额外的全景、烘焙与高清渲染脚本按 OptiX 环境编写，没有对应设备时可直接使用仓库中的现成数据。若只预览新模型，可把环境变量 CSU_STAGE 设为其他场景输出目录，并先复制 docs/scene 中的资源到那里。

## 许可

提交内容需有相应的再发布权限。原创贡献沿用项目许可。底图及独立素材请保留署名和授权信息。请勿提交密钥、缓存、原始实拍、个人目录、整份 .blend 或 .glb。
