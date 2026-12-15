# Lain Room VR — 岩仓玲音的房间与街区（Blender 写实 PBR 场景集）

基于动画《Serial Experiments Lain》制作的第一人称可漫游 Blender 3D 场景合集（Blender 5.2.2 LTS）。涵盖从 **Layer 09 玲音卧室** 初版、精修版、原作分集场景研究版、动画美术版、动画背景绘制版，一直扩展到 **完整公寓楼与室外街区** 的连续漫游场景。

所有 `.blend` 主工程均已内置打包全部 PBR 贴图与天空环境，**无需安装 VR SDK、头显驱动或额外插件**，直接用 Blender 打开即可第一人称漫游与渲染。

![公寓与街区连续漫游总览](views-district/District%20walkthrough.jpg)

---

## 快速开始（Blender 第一人称漫游）

1. 使用 **Blender 5.2.2 LTS**（或兼容版本）打开任意主 `.blend` 文件，打开时保留 **Load UI（载入界面）**。
2. 默认从门内约 **1.55 m** 眼高的自由透视视图开始，默认 Solid / 材质预览模式以保证流畅移动。
3. 将鼠标停留在 3D 视图中，选择 **View → Navigation → Walk Navigation（视图 → 导航 → 行走导航）**：
   - `W / A / S / D` 移动，鼠标环顾，滚轮调节移速，左键确认位置，`Esc` 回到启动前站位。
   - 若切到预设相机（小键盘 `0`）浏览，建议退出相机视图后再行走，避免改动预设机位。
4. 站定后按 `Z` 切换 **Rendered（渲染）** 查看完整 Cycles 光影与材质，或按 `F12` 渲染当前相机。

---

## 工程版本总览

仓库内 6 份主 `.blend` 工程相互独立、互不覆盖，可直接单独打开：

| 工程文件 | 版本说明 | 渲染预览目录 | 详细说明 |
| --- | --- | --- | --- |
| `Lain Room - Connected District.blend` | **公寓与街区扩建版**：从卧室推门经走廊、厨房、浴室、折返楼梯、门厅走出到完整雨夜街区与小公园 | [`views-district/`](views-district/) | [`README - 公寓与街区.txt`](README%20-%20%E5%85%AC%E5%AF%93%E4%B8%8E%E8%A1%97%E5%8C%BA.txt) |
| `Lain Room - Painted Background.blend` | **动画背景绘制版**：完整保留精修版全部 12,751 个网格，重做光影分区与三维笔触材质 | [`views-painted/`](views-painted/) | [`README - 动画背景绘制版.txt`](README%20-%20%E5%8A%A8%E7%94%BB%E8%83%8C%E6%99%AF%E7%BB%98%E5%88%B6%E7%89%88.txt) |
| `Lain Room - Animation Art Direction.blend` | **动画美术版**：重做设备比例与构图，内置「墨蓝夜景 / 黄赭窗光」双 Scene | [`views-animation/`](views-animation/) | [`README - 动画美术版.txt`](README%20-%20%E5%8A%A8%E7%94%BB%E7%BE%8E%E6%9C%AF%E7%89%88.txt) |
| `Lain Room - Scene Studies.blend` | **场景研究版**：单工程内通过顶部 Scene 下拉菜单切换 8 套原作分集状态与原创灯光 | [`views-studies/`](views-studies/) | [`README - 场景研究版.txt`](README%20-%20%E5%9C%BA%E6%99%AF%E7%A0%94%E7%A9%B6%E7%89%88.txt) |
| `Layer 09 - Lain - Refined.blend` | **精修版**：逐件细化 CRT、日文键帽、冷却管法兰与软装，消除线缆互穿与共面闪烁 | [`views-refined/`](views-refined/) | [`README - 精修版.txt`](README%20-%20%E7%B2%BE%E4%BF%AE%E7%89%88.txt) |
| `Layer 09 - Lain.blend` | **初版（Layer 09 · 23:48）**：首版写实 PBR 玲音卧室与窗外雨夜场景 | [`views/`](views/) | [`README - 从这里开始.txt`](README%20-%20%E4%BB%8E%E8%BF%99%E9%87%8C%E5%BC%80%E5%A7%8B.txt) |

---

## 视觉预览

### 1. 公寓与街区扩建版（Connected District）

在绘制背景版卧室基础上，向外完整建模上层走廊、厨房用餐区、浴室、两段折返楼梯、带信箱与雨伞架的门厅、共用洗衣服务房，以及室外雨夜街区、书店橱窗、贩卖机、电线杆与街角小公园；卧室窗外直接可见真实街区几何。

![公寓与街区细节合集](views-district/District%20details.jpg)

> 完整 15 张高分辨率 PNG 漫游机位（`01`、`04`、`D01`–`D13`）见 [`views-district/`](views-district/)。

---

### 2. 动画背景绘制版（Painted Background）

保留精修版全部设备、线缆、螺丝与铭牌细节，通过三维材质笔触、定向色层与局部受光压暗天花板和窗外对比，突出 CRT 磷光、圆口冷却机与控制台焦点。

![绘制背景版门口主图](views-painted/Painted%20doorway.jpg)

![与精修版同机位前后对照](views-painted/Matched%20doorway.jpg)

| 冷却机近景 | 控制台近景 |
| :---: | :---: |
| ![冷却机近景](views-painted/Cooler%20detail.jpg) | ![控制台近景](views-painted/Console%20detail.jpg) |

> 16-bit PNG 原图见 [`views-painted/`](views-painted/)。

---

### 3. 场景研究版（Scene Studies）

同一 `.blend` 工程内可通过顶部 **Scene** 菜单切换：第 2 话初开机、第 3 话地面拆机、第 9 话黄窗逆光 / 冷蓝夜景、第 12 话管线占据，以及两套原创灯光（银灰晨光、琥珀暖灯）。

![场景研究版索引总览](views-studies/Scene%20index.jpg)

![原作设定参考房间对照](views-studies/Reference%20rooms.jpg)

![同机位不同灯光对照](views-studies/Same%20room%20-%20different%20light.jpg)

<details>
<summary>展开查看全部 7 个分场景预览图</summary>

| 01 · Layer 02 New NAVI | 01B · Layer 03 Open cases |
| :---: | :---: |
| ![01 Layer 02](views-studies/01%20preview.jpg) | ![01B Layer 03](views-studies/01B%20preview.jpg) |

| 02 · Layer 09 Backlit window | 03 · Layer 12 Landscape |
| :---: | :---: |
| ![02 Layer 09 Backlit](views-studies/02%20preview.jpg) | ![03 Layer 12](views-studies/03%20preview.jpg) |

| 04 · Layer 09 Phosphor night | 05 · Silver morning |
| :---: | :---: |
| ![04 Layer 09 Night](views-studies/04%20preview.jpg) | ![05 Silver morning](views-studies/05%20preview.jpg) |

| 06 · Last warm lamp | |
| :---: | :---: |
| ![06 Warm lamp](views-studies/06%20preview.jpg) | |

</details>

> 全部 16-bit PNG 原图见 [`views-studies/`](views-studies/)。

---

### 4. 动画美术版（Animation Art Direction）

重做设备比例、前景粗管构图与阶梯式绘制材质，提供 `PROTOCOL · phosphor and ink`（墨蓝夜景）与 `PROTOCOL · ochre window`（黄赭窗光）两套 4:3 构图场景。

| 墨蓝夜景主镜头 | 黄赭窗光主镜头 |
| :---: | :---: |
| ![墨蓝夜景主镜头](views-animation/Key%20frame.jpg) | ![黄赭窗光主镜头](views-animation/Ochre%20window.jpg) |

![动画美术版选片](views-animation/Art%20direction%20sheet.jpg)

![同机位 4:3 对照](views-animation/Matched%20doorway.jpg)

> 完整 4:3 PNG 原图见 [`views-animation/`](views-animation/)。

---

### 5. 精修版（Layer 09 - Refined）

在初版基础上逐件细化 CRT 弧面玻璃、JIS 日文键帽、机柜导轨、冷却管法兰与压接环，重新走线并清理穿模（抽检区域地面线缆互穿 `171 → 0`，求值网格同向近共面重叠 `268 → 0`）。

![精修版门口主视角](views-refined/Doorway.jpg)

![原版与精修版同机位对照](views-refined/Before%20and%20after.jpg)

| 8 视角索引 | 近景细节合集 |
| :---: | :---: |
| ![精修版8视角索引](views-refined/Contact%20sheet.jpg) | ![精修版细节合集](views-refined/Detail%20sheet.jpg) |

| 日文键帽与 CRT 玻璃 | 冷却管法兰与表头 |
| :---: | :---: |
| ![键帽与CRT](views-refined/Keyboard%20and%20bezel.jpg) | ![冷却管接头](views-refined/Coolant%20unions.jpg) |

> 13 张 16-bit PNG 原图见 [`views-refined/`](views-refined/)。

---

### 6. 初版（Layer 09 · 23:48）

首版按 1:1 实体比例（4.12 m × 4.88 m × 2.54 m）构建的写实 PBR 玲音房间，含 11,412 个网格对象、110 种材质与 41 张打包贴图。

| 门口全景 | 8 视角索引 |
| :---: | :---: |
| ![初版门口全景](views/Doorway.jpg) | ![初版8视角索引](views/Contact%20sheet.jpg) |

> 8 张 16-bit PNG 原图见 [`views/`](views/)。

---

## 目录结构

```text
.
├── Lain Room - Connected District.blend     # 卧室 + 公寓楼 + 室外街区整合版
├── Lain Room - Painted Background.blend     # 第 09 话动画背景绘制版
├── Lain Room - Animation Art Direction.blend# PROTOCOL 动画美术版
├── Lain Room - Scene Studies.blend          # 多分集与多灯光场景研究版
├── Layer 09 - Lain - Refined.blend          # Layer 09 精修版
├── Layer 09 - Lain.blend                    # Layer 09 初版
├── district-modules/                        # 公寓室内与街区室外独立模块 .blend
├── assets/                                  # 原创印刷/屏幕贴图及 Poly Haven 实测 PBR 素材
├── src/                                     # 各版本 Blender MCP 建模、渲染与校验脚本
├── views*/                                  # 各版本成片 JPG 预览与 16-bit PNG 原图
├── checks/                                  # 构建日志、几何抽检报告与过程样张
└── README - *.txt                           # 各版本原始中文说明文档
```

---

## 素材与参考

- **外部 PBR 扫描贴图与 HDRI**：[Poly Haven](https://polyhaven.com/)（`oak_veneer_01`、`grey_oak_veneer_01`、`wood_table_worn`、`white_plaster_02`、`cotton_jersey`、`rough_linen`、`brown_leather`、`terry_cloth`、`qwantani_dusk_2_puresky`）
- **动画与设定参考**：《Serial Experiments Lain》第 2、3、4、9、12 话房间与设备线索及原始美术设定（参考图仅用于构图与空间研究，未用作室内贴图）
- **Blender 行走导航文档**：[Walk/Fly Navigation — Blender 5.2 Manual](https://docs.blender.org/manual/en/5.2/editors/3dview/navigate/walk_fly.html)
