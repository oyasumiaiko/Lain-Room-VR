玲音的房间｜PROTOCOL 动画美术版
================================

工程：Lain Room - Animation Art Direction.blend
打开后默认在门槛处，保留自由的第一人称视图，而不是锁在取景相机里。本版没有 VR SDK，也不需要下载贴图。保存时设为材质预览并使用场景灯光和世界，可直接看配色。切换到 Rendered 或看随附渲染可见最终光晕；Solid 可快速编辑，但不会呈现这套色指定。

从上方 Scene 下拉菜单选择：
  01 / PROTOCOL · phosphor and ink — 主版。夜蓝、近黑和微紫组织画面；几处显像管冷光补亮设备。门口的粗管组成前景，深处的不等高机器和床边绿色机柜分开读。
  02 / PROTOCOL · ochre window — 同一套房间与实体设备的黄赭逆光，改用窗、架空线和玩偶轮廓来讲画面。此场景不显示夜间的投影图形。

在 3D 视图中选 View > Navigation > Walk Navigation（或按 F3 搜索 Walk Navigation）。鼠标转头，WASD 前后左右，Esc 回到进入行走前的位置。默认视点约 1.55 米。按小键盘 0 可看当前场景的保存镜头；在相机视图里确认移动可能改动相机，请在自由透视视图里开始走。
详见 Blender 文档：https://docs.blender.org/manual/en/5.2/editors/3dview/navigate/walk_fly.html

views-animation：
  Key frame.jpg         夜间门口主镜头
  Ochre window.jpg     窗边逆光主镜头
  Matched doorway.jpg  上一版与新版用相同门口机位、镜头与 4:3 画幅作对照
  Art direction sheet.jpg  夜间和窗光的选片
  N1 / N2 / N3、W1 / W2、M0 / M1.png  全尺寸 4:3 渲染原图

怎么重做的
----------
本版不是沿用旧模型后加一层滤镜。重新制作了白色圆进气口压片和深腔、错落的设备轮廓、侧向 CRT、床边独立绿色机柜、粗管和接头、玩偶及房间百叶/窗。用阶梯式的绘制材质建立主要明暗块，再给面与棱边少量画材颗粒。屏幕线条单独建模，夜间空间投影用原创程序绘制的图形，三张图均已打包。旧工程和原渲染不需要替换。

参考和边界
----------
• Layer 09 第 13 张正片帧：暗分区、倾斜的空间图形和少量局部冷光。
  https://lainru.org/storage/gallery/Screenshots/layer_09_00013.jpg
• 同话第 04、09 张正片帧：黄色窗外、深色管线与小型玩偶。
  https://lainru.org/storage/gallery/Screenshots/layer_09_00004.jpg
  https://lainru.org/storage/gallery/Screenshots/layer_09_00009.jpg
• 印刷设定 A8/A9 与增长中的 NAVI 布局：百叶、天花、窗、低床和设备比例。
  https://lainarchive.com/books/inside-restore/pages/0223.jpg
  https://lainarchive.com/books/inside-restore/pages/0224.jpg
  https://lainarchive.com/books/inside-restore/pages/0165.jpg
• Anique 授权原画 C27 / C101：显像管照明与画面分层的对照。
  https://digitalart.anique.jp/works/42
  https://digitalart.anique.jp/works/43

这是根据正片与设定完成的可行走三维再创作。没入镜的位置、机器接口和投影内容是本版补全，不是逐帧或精确尺寸复刻；参考图没有用作任何贴图或最终渲染。零件分组仍可编辑。构建源代码在 src/animation，检查报告在 checks/animation。
