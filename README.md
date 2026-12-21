# Material Expressive 3 · ClassIsland 主题

![Banner](banner.png)

一个为 [ClassIsland](https://github.com/ClassIsland/ClassIsland) 2.1 制作的
**Material Design 3 Expressive** 风格 XAML 主题。以 M3 baseline 紫色调为基准，
为主界面岛带来胶囊形状、色调渐变与弹性动效，并自动适配浅色 / 深色主题。

作者：[ZRL4142142](https://github.com/ZRL4142142)

**下载**：[最新 Release](https://github.com/ZRL4142142/ClassIsland-Theme-MaterialExpressive3/releases/latest) · `classisland.m3expressive.zip`

## 特性

- **M3 色调系统**：浅色 / 深色两套 Material 3 baseline 色板，跟随应用的明暗主题自动切换。
- **胶囊形主界面岛**：圆角半径按「圆角半径」设置缩放（默认 8 → 20px 胶囊），分体主界面中的每个岛同样是胶囊形。
- **色调渐变表面**：主界面岛使用表面容器色的柔和渐变，并配带主色倾向的投影。
- **Expressive 通知遮罩**：通知出现时使用 primaryContainer → secondaryContainer → tertiaryContainer 的渐变遮罩，文字使用对应的 onPrimaryContainer 色。
- **弹性动效**：岛宽度变化使用带轻微回弹的缓动曲线。
- **表达性排版**：时钟加粗、日期半粗；课程表选中项为 M3 胶囊（secondaryContainer）。
- **尊重应用设置**：强调色来源、背景不透明度、自定义背景色 / 前景色、自定义字号等设置都会继续生效。

## 兼容性

- 面向 ClassIsland **2.0.0.0 及以上**（2.0.x 与 2.1.x 的 XAML 主题系统）。
- 在 ClassIsland 2.1.2.1（ClassIsland Core 2.0.0.0 程序集）上实机验证：浅色主题、深色主题、分体主界面。
- 2.0.x 兼容性：
  - ClassIsland **2.0.4.0** 的主题相关代码（Fluent 模板、`MainWindowStylesAssist`、`XamlThemeService`）与 2.1.x 一致。
  - ClassIsland **2.0.0.x** 缺少 `MainWindowStylesAssist.MainWindowInEditMode` 属性，自 v1.1.0.0 起主题已移除对该属性的引用，可直接加载。
  - 2.0.x 未在本机实机运行验证（基于版本代码对比适配）；如遇到问题请开 issue。

## 安装

### 方式 A：zip 包自动安装（推荐）

1. 关闭 ClassIsland。
2. 把 `classisland.m3expressive.zip` 放进 ClassIsland 数据目录下的 `Cache/ThemePackages/` 文件夹。
3. 启动 ClassIsland，应用会自动解压安装该主题。
4. 打开 **设置 → 主题**，找到 **Material Expressive 3** 并打开开关；建议同时关闭其它主题。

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
3. 在其中新建 `classisland.m3expressive` 文件夹，把压缩包内的
   `manifest.yml`、`Styles.axaml`、`banner.png` 放进去。
4. 启动 ClassIsland → **设置 → 主题** 启用 **Material Expressive 3**。

> 提示：本主题通过 `avares://ClassIsland/XamlThemes/FluentTheme/Styles.axaml`
> 复用了 ClassIsland 内置 Fluent 主题的基础样式，因此可单独启用，无需同时启用 Fluent。
> 若同时启用多个主题，加载顺序靠后的主题会覆盖靠前的；请让本主题保持在靠后位置。

## 可调设置

以下应用设置都会被主题尊重，可按喜好调整：

- **应用主题**：浅色 / 深色 / 跟随系统。
- **主题色来源**：强调色（`AccentFill*`）仍由应用动态生成，可自行选择颜色来源。
- **背景不透明度**：控制岛的透明程度（`Settings.Opacity`，默认 0.5）。
- **圆角半径**：本主题会把该值按 1 / 0.4 放大，默认 8 即呈现完整胶囊。
- **分体主界面**：开启后每个组件位于独立的胶囊岛中。
- **自定义背景色 / 前景色、自定义字号**：继续覆盖主题配色。

## 文件结构

```text
classisland.m3expressive/
├── manifest.yml     主题清单（id、名称、版本、横幅等）
├── Styles.axaml     主题样式（Avalonia Styles）
├── banner.png       1920×350 主题横幅
├── README.md
└── LICENSE          GPL-3.0
```

## 打包

将 `manifest.yml`、`Styles.axaml`、`banner.png`（以及可选的 `README.md`、`LICENSE`）
放在压缩包**根目录**即可分发，例如：

```bash
zip classisland.m3expressive.zip manifest.yml Styles.axaml banner.png README.md LICENSE
```

这与 ClassIsland「打包主题」功能以及主题市场下载包的结构一致。

## 变更记录

- **v1.1.0.0**：移除对仅 2.0.1+ 才有的 `MainWindowInEditMode` 附加属性的引用，兼容 ClassIsland 2.0.0.x。
- **v1.0.0.0**：首个版本（ClassIsland 2.1.x）。

## 许可与致谢

- 本主题以 **GPL-3.0** 许可发布。
- 主界面行模板、遮罩动画等部分改编自 ClassIsland 内置 Fluent 主题
  （© ClassIsland contributors，GPL-3.0）。
- 配色基于 Material Design 3 baseline 紫色调。
