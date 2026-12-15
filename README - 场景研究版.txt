Lain Room · 场景研究版
======================

打开 Lain Room - Scene Studies.blend。
原来的 Layer 09 - Lain.blend、Layer 09 - Lain - Refined.blend 及各自的渲染图都未覆盖。

在 Blender 顶部 Scene（场景）下拉列表选择：
  00  Refined · previous edition   旧精修版的内置参照。
  01  Layer 02 · New NAVI          开箱和首次开机。靠窗的单独 NAVI、低床、旧红色设备；
                                  暖中性室内光和钴蓝窗外。
  01B Layer 03 · Open cases        拆机的暖光片刻。桌面空置，双列驱动器、开盖机箱、
                                  插拔部件放在木地板上，而非后期装满天花板。
  02  Layer 09 · Backlit window    黄赭窗和蓝屏。偏左的矮栈 CRT、偏右肋板机柜、
                                  窗台剪影及低位分线盒。默认场景。
  03  Layer 12 · Landscape          苍金窗、偏冷暗部。三级鼓仓与床面线束重新布置，
                                  进入窗缝的线有固定点。窗台不再摆整排玩偶。
  04  Layer 09 · Phosphor night     同一机房的夜间参考灯光。色彩集中在小冷屏、
                                  绿色检修光和少量指示灯。
  05  Study · Silver morning       沿用精修版模型的原创光色：银灰雨后晨光。
  06  Study · Last warm lamp        沿用精修版模型的原创光色：和纸台灯暖木板，
                                  保留蓝色磷光和窗外冷色。

第一人称与近景
  开档是自由透视（Solid/Texture）。View → Navigation → Walk Navigation，
  用鼠标看、WASD 移动，Esc 退出并还原站位。选择场景后可先看它的
  Active Camera（小键盘 0），再次退出相机视图再走，避免改动策划机位。
  Z → Rendered 查看实际 PBR 和灯光。本工程不需要 VR SDK，不是带物理碰撞的游戏。

渲染在 views-studies。
  Scene index.jpg                   各版本并排
  Reference rooms.jpg               参考版本的门口和特写
  Same room - different light.jpg   原精修版、银晨、暖灯三个同一门口机位
  每个编号的 -1.png 是该场景的主要观察位，-2.png 是近景；两版另有 -3.png。
  数字编号与 Scene 下拉列表一致。所有交付 PNG 为 16 位。

镜头与设定从哪里来
  原始 A8/A9 决定稿给出浅色百叶柜墙、右侧窗和并行低床、靠窗桌、地面与窗台的双层玩偶，
  以及两块浅矩形顶灯。编号 28 的决定稿手写「増殖するNAVI #9」；
  第 29 号较密集，但它本身没写是哪一话：
  https://lainarchive.com/books/inside-restore/pages/0223.jpg
  https://lainarchive.com/books/inside-restore/pages/0224.jpg
  https://lainarchive.com/books/inside-restore/pages/0165.jpg
  https://lainarchive.com/books/inside-restore/pages/0166.jpg

  第 2 集开箱核对的是实际动画帧，另核对了日文分集说明。第 3 集的拆机版本
  结合了正式图册第 16–17 页和动画拆机镜头：
  https://serial-experiments-lain.com/layer/layer_2.php
  https://lainru.org/storage/gallery/Screenshots/layer_02_00055.jpg
  https://serial-experiments-lain.com/assets/images/layer/3/8.jpg
  https://www.fukkan.com/fk/CartSearchDetail?i_no=68321439

  第 9 集逆光看第 00004、00006、00009 格，夜间看第 00013 格及日文分集图。
  Anique C27 只提供冷屏反光信息，不能从人物特写推断整个空间：
  https://lainru.org/shots.php#layer-09
  https://serial-experiments-lain.com/assets/images/layer/9/8.jpg
  https://digitalart.anique.jp/works/42

  第 12 集查阅了编剧小中千昭公开的正片剧照、分集剧照及原画册的布局/机器稿：
  https://yamaki-nyx.hatenablog.com/entry/2018/07/04/004309
  https://serial-experiments-lain.com/assets/images/layer/12/7.jpg
  https://lainarchive.com/books/visual-experiments-lain-600dpi/pages/0066.jpg

  期别、机位用料与可见位置的具体出处在本工程 Text Editor 内的
  「00 / Source notes and viewing」和 src/studies/source_notes.txt。
  不把未出镜部分当作已知尺寸；透视外的靠墙部分、设备管路接口和尺度为合理重建。
  没有把剧照、设定稿或参考图用在贴图、屏幕或预览图里。
  05、06 不对应正片特定镜头。

检查记录
  场景由隔离的 Blender MCP 会话写出，之后通过 Blender 工厂设置重新打开，
  校验各场景相机/合成指向、贴图嵌入和主路线的几何采样。
  可查 checks/studies/verification.json、render-manifest.json 和各场景记录。
  这些是抽样与重点结构验证，不是对所有零件进行穷举碰撞认证。
