LAYER 09 / 23:48
岩仓玲音 · 雨后的房间 | Blender 精修版

打开
  双击 Layer 09 - Lain - Refined.blend。原版 Layer 09 - Lain.blend 和 views 没有覆盖。
  场景按米建模，开始时在门口约 1.55 米眼高。贴图已嵌入工程，浏览不需要安装额外组件。
  默认是自由透视和 Solid/Texture，方便移动。View → Navigation → Walk Navigation，
  用鼠标转头，WASD 移动，Esc 退出并还原站位。别先进入相机视图，这样可以保留各机位。
  Z → Rendered 看实际光照、玻璃和 PBR；F12 渲染当前相机。采样较重时可以先看预渲染图。
  本工程为 Blender 第一人称观察，不包含 VR SDK、游戏式碰撞或交互。

先看哪些图
  views-refined\Doorway.jpg               门口站位
  views-refined\Contact sheet.jpg         8 个观察角度
  views-refined\Detail sheet.jpg          机柜、CRT、纸页、布料、液位和滑窗近照
  views-refined\Before and after.jpg      同一机位、镜头与渲染参数的对照
  views-refined\Keyboard and bezel.jpg    JIS 键帽、CRT 玻璃及接头
  views-refined\Coolant unions.jpg        储液罐、表头、金属螺纹和压接环
  01–08 为原有场景观察点，09–13 为特写检查位。13 张 PNG 为 16-bit。

改动
  1. 桌面：键帽曲面刻度与日文油墨合一；CRT 弧玻璃和面框留开装配间隙。
     细化了主机进风口、控制器、鼠标外壳、面板旋钮和耳机；数据线进入实际开孔和插座。
  2. 主机：打开风扇孔、错开机柜门和铸件；检修侧有独立的导轨、实装焊点、
     底板与插件扣。铜管绕过框体并进入承载式接头，检查线也有对接座。
  3. 散热：六条主管重新做了弯曲半径、支路间隔、吊点和 12 个压接端。
     储液管有独立管壁、液面留空和玻璃表头；高温软管由侧面下行。
  4. 地面与木作：成束地线按端口重新走向，没接线的端口有防尘帽；
     转弯处错层，清理了相互贯穿的地线。重做了装订、活页和连续绕线的卷盘；
     拆下的机箱盖有独立支架，离开空机壳、风扇和软管。踢脚线斜接、门止口和
     金属门槛也做了实物式接缝。椅子略移开，保留门口到桌前的路线。
  5. 软装：被面、衬里、床体和电脑脚垫分别调整；窗有关闭止挡、
     滑轮和实接轨，玩偶重新落座错开，并加贴合毛面缝线和可见雨痕。

怎么验证
  第二版用隔离的 Blender MCP 写出，并用 Blender 5.2.2 LTS 工厂启动重开。
  checks\refined\verification.json 记录内嵌贴图、物体数、13 个机位、
  0.44 米宽主过道的 671 个射线采样，以及主要地面线束的 BVH 三角面检查。
  checks\refined\patch.json 保存各区前后测量，checks\refine-planar 保存共面排查，
  checks\refine-coolant 保存六条主管与其他非接合零件的检查。
  抽查的地面区域内，线缆相交对象对从 171 降为 0；求值网格的同向近共面筛查
  （平面间隔不超过 10 微米、投影重叠至少 25 平方毫米）是 268 → 0。
  这些是针对主要可见接口和可走区域的检查，不是对所有螺丝、垫圈、织物与零件
  做穷举碰撞认证；压入插头、密封圈和底座的咬合是有意保留的。

维护
  src\refine 下是独立的精修补丁和检验工具，读取已验证的原版，不改 src 的原版场景脚本。
  assets\refined\desk 保存字形和面板图源，在交付 .blend 中已打包。
  rescan/rebuild: 在原本项目目录内用 src\refine\mcp_refine.py candidate 重建候选，
  源文件注释中有模块入口；重新出图可用 src\refine\render_views.py。
  原参考、原材质来源和 Blender 导航说明见 README - 从这里开始.txt。
