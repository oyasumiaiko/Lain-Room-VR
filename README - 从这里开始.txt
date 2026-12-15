LAYER 09    /    23:48
岩仓玲音的房间 · 雨后夜色
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

先看成片
• views\Doorway.jpg     从房门看进去的全景
• views\Contact sheet.jpg     八个视角的索引
• views\01.png 至 08.png     16 位 PNG 原图

打开与漫游
主文件是 Layer 09 - Lain.blend。使用 Blender 5.2.2 LTS 制作和复检。
材质贴图及天空环境均已打包，单独复制主文件也能打开。查看不需要安装 MCP、VR SDK 或其他附加组件。

打开文件时保留「载入界面 / Load UI」，就从门内约 1.55 米眼高的自由透视开始。默认使用实体/纹理显示，以便移动；这不是最终光影。看真实的窗景、CRT 光和材质，请在 3D 视图按 Z 选择「渲染 / Rendered」，或按 F12 渲染当前场景相机。
高精度 Cycles 渲染比实体视图费时，移动时会重新采样。也可先在实体视图选位置，再切换。

第一人称行走：将鼠标停在 3D 视图，选「视图 → 导航 → 行走导航 / View → Navigation → Walk Navigation」。用鼠标转头，W/A/S/D 移动，滚轮调整速度；单击左键确认，Esc 回到启动导航前的位置。若已在相机视图，先用数字键盘 0 退出，避免直接改动相机。默认隐藏了叠加信息；编辑时可用 Shift + Alt + Z 恢复。
这是按实物比例建模的可编辑房间，并非游戏或 VR 运行程序。通道按观察动线留空，未用游戏碰撞系统限制穿墙，也未接入头显 SDK。建议从门口朝椅子走，在打开的手册右侧停下，然后转向窗台。

观察点 / 相机
01  门口     从显示器、地面手册到窗台和床的关系         2688 × 1792
02  线束间   主控台、压缩机及悬吊导管                2040 × 1360
03  主机前   CRT 曲面、日文键帽、软盘和耳机           2040 × 1360
04  窗台     五只玩偶、雨珠、电线杆和邻居的灯         2040 × 1360
05  回望     床、夜灯、收音机闹钟和门缝暖光           2040 × 1360
06  检修口   开放式电路板、散热结构和接头             1920 × 1280
07  放学后   摊开的手册、工具和内存条                1920 × 1280
08  回水侧   冷却罐、维修箱和旁路终端                1920 × 1280

在「场景属性 → 相机」选择对应编号，即可切换 F12 的出图位置。相机位于 90 • Observation 集合。场景中的灯光分为窗外散射、局部 CRT 溢光、走廊漏光与床头夜灯。打印界面、扫描线和旧电路图是原创静态贴图，不是交互式操作系统。

制作记录
按《Serial Experiments Lain》后期 NAVI 扩张阶段做写实转译，组合了多幅原作中的空间线索，并非某一帧的比例测绘。室内净宽 4.12 米，长 4.88 米，净高 2.54 米；1 Blender 单位 = 1 米。
11,412 个网格对象，2,442 份网格数据，重复螺丝、机箱部件和软管接头等复用网格。对象数量包含窗外建筑零件，不代表上万个不同的家具或电器。110 种在用材质，41 张打包的图像，18 个灯光，8 个相机。近景物体为独立网格或组件；小型铭牌、屏幕图文和细小的印刷资料用贴图呈现。木饰面、抹灰墙、棉布、亚麻、毛圈织物、皮革采用实测表面贴图；塑料、线缆、橡胶、金属等另配程序化粗糙度和微表面。
通过独立的 Blender MCP 会话构建，没有使用或覆盖原来打开的场景。检查了重新载入、打包资源、相机前方遮挡、门口至座椅的通道采样，并以 Cycles / OptiX 输出和检查八个视角。检查不等于人工实机行走或逐一排查每一处几何相交。

工程结构
assets\print       原创 CRT、键盘、印刷物、标贴及表面污迹图
assets\scans       外部实测表面与天空原始素材，主文件已内嵌
src                场景生成、渲染和检查源文件
checks             制作时的试片、控制台日志与可追溯的验证记录；不是成片
views              最终成片与浏览用 JPG

若需从头生成，请先复制整个项目到另一目录。src\mcp_build.py build 将重建同名主文件；不要对已手工修改的唯一副本执行重建。普通查看和编辑不需要执行脚本。

素材和参考
外部扫描与 HDRI：Poly Haven
https://polyhaven.com/a/oak_veneer_01
https://polyhaven.com/a/grey_oak_veneer_01
https://polyhaven.com/a/wood_table_worn
https://polyhaven.com/a/white_plaster_02
https://polyhaven.com/a/cotton_jersey
https://polyhaven.com/a/rough_linen
https://polyhaven.com/a/brown_leather
https://polyhaven.com/a/terry_cloth
https://polyhaven.com/a/qwantani_dusk_2_puresky
房间摆位参考：Serial Experiments Lain，第 4、9、12 话的设备、窗台与散热回路线索。没有把剧照用作室内背景或成片。
行走导航说明：https://docs.blender.org/manual/en/5.2/editors/3dview/navigate/walk_fly.html
