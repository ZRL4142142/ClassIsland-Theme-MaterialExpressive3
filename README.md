# Material Expressive 3 · ClassIsland 主题

![Banner](banner.png)

一个为 [ClassIsland](https://github.com/ClassIsland/ClassIsland) 2.x 制作的
**Material Design 3 Expressive** 风格 XAML 主题。以 M3 baseline 紫色调为基准，
为主界面岛带来胶囊形状、色调渐变与弹性动效，并自动适配浅色 / 深色主题。

作者：[ZRL4142142](https://github.com/ZRL4142142)

**下载**：[最新 Release](https://github.com/ZRL4142142/ClassIsland-Theme-MaterialExpressive3/releases/latest)

主题由 **1 个基础主题 + 8 个可选叠加主题** 组成：

| 主题 | 包名 | 作用 |
| --- | --- | --- |
| **Material Expressive 3**（基础） | `classisland.m3expressive.zip` | M3E 原版外观：胶囊岛、M3 紫色调、渐变通知遮罩、弹性动效 |
| **M3 Expressive · 跟随主题色**（叠加） | `classisland.m3expressive.accent.zip` | 颜色自定义：岛着色、通知遮罩、选中项跟随 ClassIsland 的「主题色」 |
| **M3 Expressive · 紫色配色**（叠加） | `classisland.m3expressive.palette.purple.zip` | 固定紫色配色（#6750A4） |
| **M3 Expressive · 蓝色配色**（叠加） | `classisland.m3expressive.palette.blue.zip` | 固定蓝色配色（#0B57D0） |
| **M3 Expressive · 绿色配色**（叠加） | `classisland.m3expressive.palette.green.zip` | 固定绿色配色（#2E7D32） |
| **M3 Expressive · 橙色配色**（叠加） | `classisland.m3expressive.palette.orange.zip` | 固定橙色配色（#EF6C00） |
| **M3 Expressive · 粉色配色**（叠加） | `classisland.m3expressive.palette.pink.zip` | 固定粉色配色（#C2185B） |
| **M3 Expressive · 液态玻璃**（叠加） | `classisland.m3expressive.liquid.zip` | 把岛背景换成通透的液态玻璃（高光渐变 + 内发光描边） |
| **M3 Expressive · 亚克力玻璃**（叠加） | `classisland.m3expressive.acrylic.zip` | 把岛背景换成偏乳白的磨砂亚克力玻璃 |
| **M3 Expressive · 元旦特别版**（叠加，版本号 `20270101`） | `classisland.m3expressive.newyear.zip` | 2027 元旦限定：朱红 × 鎏金配色、金边岛体与金红通知遮罩 |
| **M3 Expressive · 春节特别版（预览）**（叠加，版本号 `20270206rc`） | `classisland.m3expressive.springfestival.zip` | 2027 春节预览：中国红 × 亮金、宣纸暖白 / 绛红夜色岛体与金杏桃遮罩 |

> **保留 M3E 原版外观**：基础主题 `classisland.m3expressive` 的 id、名称与紫色调外观保持不变；
> 「跟随主题色」和玻璃效果都是独立的叠加主题，**只有在你启用它们时才会生效**。

## 特性（基础主题）

- **M3 色调系统**：浅色 / 深色两套 Material 3 baseline 色板，跟随应用的明暗主题自动切换。
- **胶囊形主界面岛**：圆角半径按「圆角半径」设置缩放（默认 8 → 20px 胶囊），分体主界面中的每个岛同样是胶囊形。
- **色调渐变表面**：主界面岛使用表面容器色的柔和渐变，并配带主色倾向的投影。
- **Expressive 通知遮罩**：通知出现时使用 primaryContainer → secondaryContainer → tertiaryContainer 的渐变遮罩，并带弹性缩放弹入 / 收起动效。
- **弹性动效**：岛宽度变化使用带轻微回弹的缓动曲线。
- **表达性排版**：时钟加粗并略微增加字距、日期半粗；倒计时与天气文字加半粗；课程表精选课名加粗；课程表选中项为 M3 胶囊。
- **圆角进度条**：通知倒计时进度条与课程进度条改为 M3 胶囊形（4px 高、2px 圆角），轨道加粗到 2px。
- **进度条颜色**：基础主题与「跟随主题色」叠加主题下跟随 ClassIsland 的强调色；启用预设配色叠加主题时使用该预设色，与岛、选中项保持一致。
- **尊重应用设置**：强调色来源、背景不透明度、自定义背景色 / 前景色、自定义字号等设置都会继续生效。

## 颜色自定义（三种方式，选其一）

先启用基础主题 **Material Expressive 3**，再启用下面任意一个**配色叠加主题**（同一个主题系统下启用多个时，后加载的会覆盖先加载的）。

### 方式 A：预设配色（推荐，对比度有保证）

启用 **紫 / 蓝 / 绿 / 橙 / 粉** 任意一个配色叠加主题即可固定该配色。
每个预设都会同时覆盖强调色画刷（进度条、选中项、岛着色、通知遮罩统一配色），
文字色按 WCAG AA（≥ 4.5:1）计算并校验过。

### 方式 B：跟随应用主题色

启用 **M3 Expressive · 跟随主题色**，然后在 ClassIsland 的 **设置 → 外观 → 主题色来源**
选择「自定义颜色」并挑选任意颜色（或壁纸 / 系统主题色）。

启用后，以下部位会随主题色动态变化：

- 主界面岛的强调色着色层
- 通知遮罩的渐变与文字色（取自主题色的浅色 / 深色调）
- 课程表选中项与列表选中状态

> 方式 B 的颜色取自 FluentAvalonia 的 `SystemAccentColor*` 调色；对极亮 / 极暗的强调色，
> 遮罩与选中项的文字对比度无法在纯 XAML 中自动计算，可能不如预设配色稳妥。
> 若文字不易辨认，换用预设配色或关闭该叠加主题即可回到 M3E 原版紫色。

### 方式 C：任意颜色 → 生成自己的配色主题

预设配色（紫/蓝/绿/橙/粉）是固定色；想用任意颜色又想要“生成好的配色主题”，
可以用自带工具 `palettes/tools/make_palette.py`（只需 Python 3，无需安装依赖）：

```bash
python palettes/tools/make_palette.py --color "#00897B" --name "青" --slug teal --out ./dist --zip
```

生成的内容：

- 一个完整的配色叠加主题 `classisland.m3expressive.palette.teal`（zip：`classisland.m3expressive.palette.teal.zip`）
- 由主色自动派生的浅色 / 深色调，并重新计算通知遮罩文字、强调色文字、强调色上文字的颜色
- 按 WCAG AA（≥4.5:1）校验文字对比度，不达标会直接报错并提示
- 同时覆盖强调色画刷与 `ProgressBarForeground`，岛着色、选中项、进度条颜色统一

生成的 zip 放进 `Cache/ThemePackages/` 重启安装，在主题列表里会以
**M3 Expressive · 青色配色** 出现；先启用基础主题 Material Expressive 3，再启用它。
预设配色的 `Styles.axaml` 头部也注明了这个工具，直接改里面的颜色值同样可行。

> 想“开任意颜色主题后还能在 ClassIsland 设置里实时改色”，用 **方式 B（跟随主题色）**：
> 预设配色 / 方式 C 生成的主题是固定色，不会随强调色变化。

## 玻璃背景（叠加主题「液态玻璃」/「亚克力玻璃」）

1. 启用基础主题 **Material Expressive 3**。
2. 再启用 **液态玻璃** 或 **亚克力玻璃** 之一（二选一，也可与「跟随主题色」同时启用）。

- 玻璃透明程度由 ClassIsland 的 **背景不透明度**（`Opacity`，默认 0.5）控制，调低更通透。
- 需要系统有窗口合成器（Windows 默认支持；Linux 需要 picom / xcompmgr / KWin 等合成器）才能看到桌面透过的效果。
- 说明：ClassIsland 普通模式下主窗口透明等级为 `Transparent`（逐像素透明），**并不会对背景做系统级模糊**；
  因此本主题的玻璃效果由半透明渐变、高光与内发光描边构成，桌面壁纸会透过岛体显示，但不会被模糊处理。
  主题无法修改窗口的透明等级，这一点受应用限制。
- 启用多个叠加主题时，加载顺序以主题页的排序为准：**基础主题必须在最前**，
  颜色 / 玻璃叠加主题放在其后（后加载的会覆盖先加载的）。

## 元旦特别版（2027 限定）

限定叠加主题 `classisland.m3expressive.newyear`，版本号按日期命名为 **20270101**；春节预览版 `20270206rc` 也使用日期 + `rc` 后缀命名。

- **朱红 × 鎏金**：浅色为暖米白岛体 + 鎏金渐变描边 + 红金柔光投影，深色为暖褐夜色岛体 + 鎏金边。
- **金红通知遮罩**：浅色 `金 → 桃 → 玫`，深色 `深红 → 暗朱 → 琥珀`，文字对比度 ≥ 5.8:1。
- **金色进度条**：浅色用朱红 `#C1192B`，深色用鎏金 `#E8C46A`；选中项为朱红胶囊。
- 全站 Fluent 表面色一并替换为暖色系，设置页与弹出层同样保持元旦氛围。
- 文字对比度按 WCAG AA（≥4.5:1）校验：浅色遮罩文字 ≥ 9.6:1，深色 ≥ 5.8:1，强调色上文字 ≥ 6.1:1。

启用方式：先启用基础主题 **Material Expressive 3**，再启用 **M3 Expressive · 元旦特别版**（在其后加载）。

## 春节特别版（预览，2027）

预览（RC）叠加主题 `classisland.m3expressive.springfestival`，版本号按 2027 春节（正月初一 **2 月 6 日**）日期 + 预览后缀命名为 **20270206rc**。

- **中国红 × 亮金**：主色 `#C8102E`、亮金 `#F2C230`；浅色为宣纸暖白岛体 + 金红渐变描边，深色为绛红夜色岛体 + 亮金边。
- **金杏桃通知遮罩**：浅色 `金 → 杏 → 桃`，深色 `绛红 → 朱红 → 暗金`，文字对比度 ≥ 6.4:1。
- **亮金进度条**：浅色用中国红 `#C8102E`，深色用亮金 `#F2C230`；选中项为朱红胶囊。
- 全站 Fluent 表面色替换为暖色系（宣纸暖白 / 绛红夜色）。
- 文字对比度按 WCAG AA（≥4.5:1）校验：浅色遮罩文字 ≥ 8.5:1，深色 ≥ 6.4:1，强调色上文字 ≥ 5.8:1。

启用方式：先启用基础主题 **Material Expressive 3**，再启用 **M3 Expressive · 春节特别版（预览）**（在其后加载）。

## 兼容性

- 面向 ClassIsland **2.0.0.0 及以上**（2.0.x 与 2.1.x 的 XAML 主题系统）。
- 在 ClassIsland 2.1.2.1（ClassIsland Core 2.0.0.0 程序集）上实机验证：浅色主题、深色主题、分体主界面、
  跟随主题色、液态玻璃、亚克力玻璃。
- 2.0.x 兼容性：
  - ClassIsland **2.0.4.0** 的主题相关代码（Fluent 模板、`MainWindowStylesAssist`、`XamlThemeService`）与 2.1.x 一致。
  - ClassIsland **2.0.0.x** 缺少 `MainWindowStylesAssist.MainWindowInEditMode` 属性，自 v1.1.0.0 起基础主题已移除对该属性的引用。
  - 2.0.x 未在本机实机运行验证（基于版本代码对比适配）；如遇到问题请开 issue。

## 安装

### 方式 A：zip 包自动安装（推荐）

1. 关闭 ClassIsland。
2. 把要用的 zip 放进 ClassIsland 数据目录下的 `Cache/ThemePackages/` 文件夹（可一次放多个）。
3. 启动 ClassIsland，应用会自动解压安装这些主题。
4. 打开 **设置 → 主题**，启用 **Material Expressive 3**；
   需要颜色自定义 / 玻璃效果时，再按需启用对应的叠加主题（基础主题保持最前）。

数据目录位置（取决于安装方式）：

| 平台 / 安装方式 | 数据目录 |
| --- | --- |
| Windows 安装版 | `%APPDATA%\ClassIsland\Data` |
| Linux 安装版（deb / AppImage） | `~/.config/ClassIsland/Data` |
| folder 包（便携版） | 程序目录下的 `data` |
| 从源码运行 | 运行目录（`Config/` 与 `Cache/` 所在处） |

### 方式 B：手动放入主题文件夹

1. 关闭 ClassIsland。
2. 在主题设置页点击「打开主题文件夹」（即 `Config/Themes/`）。
3. 为每个主题新建文件夹并把压缩包内容放进去，例如：
   - `Config/Themes/classisland.m3expressive/` ← 基础主题（`manifest.yml`、`Styles.axaml`、`banner.png`）
   - `Config/Themes/classisland.m3expressive.accent/` ← 跟随主题色
   - `Config/Themes/classisland.m3expressive.liquid/` ← 液态玻璃
   - `Config/Themes/classisland.m3expressive.acrylic/` ← 亚克力玻璃
4. 启动 ClassIsland → **设置 → 主题** 启用需要的主题。

> 提示：基础主题通过 `avares://ClassIsland/XamlThemes/FluentTheme/Styles.axaml`
> 复用了 ClassIsland 内置 Fluent 主题的基础样式，因此可单独启用，无需同时启用 Fluent。
> 若同时启用多个主题，加载顺序靠后的主题会覆盖靠前的；请让基础主题保持在最前。

## 可调设置

- **应用主题**：浅色 / 深色 / 跟随系统。
- **主题色来源**：强调色（`AccentFill*`）由应用动态生成；配合「跟随主题色」叠加主题还可影响岛与遮罩配色。
- **背景不透明度**：控制岛的透明程度（默认 0.5）。
- **圆角半径**：本主题会把该值按 1 / 0.4 放大，默认 8 即呈现完整胶囊。
- **分体主界面**：开启后每个组件位于独立的胶囊岛中。
- **自定义背景色 / 前景色、自定义字号**：继续覆盖主题配色。

## 文件结构

```text
.
├── manifest.yml                基础主题清单（classisland.m3expressive）
├── Styles.axaml                基础主题样式
├── banner.png
├── accent/                     「跟随主题色」叠加主题
│   ├── manifest.yml
│   ├── Styles.axaml
│   └── banner.png
├── palettes/                   5 个预设配色叠加主题 + 自定义配色生成工具
│   ├── purple/  ├── blue/  ├── green/  ├── orange/  └── pink/
│   │   ├── manifest.yml
│   │   ├── Styles.axaml
│   │   └── banner.png
│   └── tools/
│       ├── make_palette.py     任意颜色生成配色叠加主题
│       └── banner-template.png
├── promo/                      宣传素材与演示配置（片头/片尾/封面/8 张分镜/演示脚本）
└── glass/
    ├── liquid/                 「液态玻璃」叠加主题
    │   ├── manifest.yml
    │   ├── Styles.axaml
    │   └── banner.png
    └── acrylic/                「亚克力玻璃」叠加主题
        ├── manifest.yml
        ├── Styles.axaml
        └── banner.png
├── special/
│   ├── newyear/                「元旦特别版」限定叠加主题（版本号 20270101）
│   │   ├── manifest.yml
│   │   ├── Styles.axaml
│   │   └── banner.png
│   └── springfestival/         「春节特别版（预览）」叠加主题（版本号 20270206rc）
│       ├── manifest.yml
│       ├── Styles.axaml
│       └── banner.png
```

## 打包

每个主题分别打成 zip，`manifest.yml`、`Styles.axaml`、`banner.png` 位于压缩包**根目录**：

```bash
# 基础主题
zip classisland.m3expressive.zip manifest.yml Styles.axaml banner.png README.md LICENSE
# 叠加主题
(cd accent && zip ../classisland.m3expressive.accent.zip manifest.yml Styles.axaml banner.png)
for p in purple blue green orange pink; do
  (cd palettes/$p && zip ../../classisland.m3expressive.palette.$p.zip manifest.yml Styles.axaml banner.png)
done
(cd glass/liquid && zip ../../classisland.m3expressive.liquid.zip manifest.yml Styles.axaml banner.png)
(cd glass/acrylic && zip ../../classisland.m3expressive.acrylic.zip manifest.yml Styles.axaml banner.png)
# 元旦特别版（2027 限定）
(cd special/newyear && zip ../../classisland.m3expressive.newyear.zip manifest.yml Styles.axaml banner.png)
# 春节特别版（预览，2027）
(cd special/springfestival && zip ../../classisland.m3expressive.springfestival.zip manifest.yml Styles.axaml banner.png)
```

这与 ClassIsland「打包主题」功能以及主题市场下载包的结构一致。

## 宣传素材与演示配置

`promo/` 目录提供录制主题宣传片的素材：

- 片头 `title-1920x1080.png`、片尾 `end-1920x1080.png`
- 视频封面 16:9 `cover-16x9-1920x1080.png`、竖屏封面 9:16 `cover-9x16-1080x1920.png`
- 演示课表档案 `Profile-Demo.json`、组件布局 `ComponentLayout-Demo.json`
- 按当前时间生成演示配置的脚本 `generate_demo.py`（支持 `--restore` 恢复）

详细使用方法见 [promo/README.md](promo/README.md)。
也可以在最新 Release 页面下载 `m3-expressive3-promo-assets.zip`。

## 变更记录

- **v20270206rc（春节特别版 · 预览）**：新增 2027 春节预览叠加主题「M3 Expressive · 春节特别版（预览）」——
  中国红 × 亮金配色、宣纸暖白 / 绛红夜色岛体、金红渐变描边与金杏桃通知遮罩；版本号按春节日期（2 月 6 日）+ `rc` 后缀命名。
- **v20270101（元旦特别版）**：新增 2027 元旦限定叠加主题「M3 Expressive · 元旦特别版」——朱红 × 鎏金配色、
  鎏金渐变描边、暖色 Fluent 表面、金红通知遮罩与金色进度条；本版为限定版，版本号按日期命名。
- **v2.1.2.0**：新增自定义配色生成工具 `palettes/tools/make_palette.py`——输入任意主色即可生成配色叠加主题
  （含浅/深色调派生、WCAG AA 文字对比度校验、`ProgressBarForeground` 覆盖），无需再局限于 5 个预设色。
- **v2.1.1.0**：修复进度条前景色未跟随「跟随主题色」与预设配色变化的问题（补上 `ProgressBarForeground` 覆盖）；
  基础主题与「跟随主题色」下进度条跟随 ClassIsland 强调色，预设配色下使用预设色。
- **v2.1.0.0**：新增 5 个预设配色叠加主题（紫 / 蓝 / 绿 / 橙 / 粉，文字对比度按 WCAG AA 校验）；
  基础主题增加排版层次（时钟字距、倒计时 / 天气半粗、精选课名加粗）、通知遮罩弹性缩放动效、圆角进度条。
- **v2.0.0.0**：新增三个可选叠加主题——「跟随主题色」（颜色自定义）、「液态玻璃」、「亚克力玻璃」；基础主题 M3E 外观保持不变。
- **v1.1.0.0**：移除对仅 2.0.1+ 才有的 `MainWindowInEditMode` 附加属性的引用，兼容 ClassIsland 2.0.0.x。
- **v1.0.0.0**：首个版本（ClassIsland 2.1.x）。

## 许可与致谢

- 本主题以 **GPL-3.0** 许可发布。
- 主界面行模板、遮罩动画等部分改编自 ClassIsland 内置 Fluent 主题
  （© ClassIsland contributors，GPL-3.0）。
- 配色基于 Material Design 3 baseline 紫色调；强调色取自 FluentAvalonia 的 `SystemAccentColor*` 资源。
