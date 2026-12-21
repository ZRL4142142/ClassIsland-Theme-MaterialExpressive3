# Material Expressive 3 · 宣传片素材

为录制 ClassIsland 主题宣传片准备的片头片尾、封面图与演示配置。

## 一、宣传图片

| 文件 | 尺寸 | 用途 |
| --- | --- | --- |
| `title-1920x1080.png` | 1920×1080 | 片头（约 3–4 秒） |
| `end-1920x1080.png` | 1920×1080 | 片尾（仓库链接、安装方法、许可证） |
| `cover-16x9-1920x1080.png` | 1920×1080 | 视频封面（B 站等 16:9 平台） |
| `cover-9x16-1080x1920.png` | 1080×1920 | 竖屏封面（抖音、小红书等 9:16 平台） |

图片中的主界面岛体取自真实运行截图（浅色 / 深色），背景与文字为合成排版。

### 分镜素材（`scenes/`，均为 1920×1080）

| 文件 | 内容 |
| --- | --- |
| `01-capsule-island-1920x1080.png` | 胶囊形主界面岛（整条 + 分体主界面） |
| `02-light-dark-1920x1080.png` | 浅色 / 深色双主题 |
| `03-palettes-1920x1080.png` | 5 种预设配色（紫/蓝/绿/橙/粉） |
| `04-accent-color-1920x1080.png` | 颜色跟随主题色 |
| `05-liquid-glass-1920x1080.png` | 液态玻璃叠加主题 |
| `06-acrylic-glass-1920x1080.png` | 亚克力玻璃叠加主题 |
| `07-notification-1920x1080.png` | 通知遮罩与弹性动效 |
| `08-typography-1920x1080.png` | 排版层次与圆角进度条 |

这些分镜可以直接导入必剪/剪映作为演示素材，也可配合真实录屏一起使用。

## 二、演示配置

| 文件 | 说明 |
| --- | --- |
| `demo/ComponentLayout-Demo.json` | 组件布局：一行「时钟 ｜ 分隔线 ｜ 日期 ｜ 分隔线 ｜ 课程表」 |
| `demo/Profile-Demo.json` | 静态演示档案：「M3E 演示档案」，白天 08:00–17:50 六节课，一周七天都有课表 |
| `demo/generate_demo.py` | 按**当前时间**生成演示档案与布局（推荐用于录屏），支持 `--restore` 恢复 |

### 方式 A：用生成脚本（推荐，保证录屏时有“正在上的课”）

需要电脑上安装 Python 3.8+（只用标准库）。

1. **关闭 ClassIsland**。
2. 在终端运行（脚本会自动查找数据目录，也可用 `--data-dir` 指定）：

   ```bash
   python generate_demo.py
   # 或
   python generate_demo.py --data-dir "C:\Users\你\AppData\Roaming\ClassIsland\Data"
   ```

   脚本会：
   - 以当前档案的科目为基础，生成 `Profiles/M3E-Demo.json`（6 节课，每节 45 分钟、课间 10 分钟，当前时间正好在某节课的第 20 分钟，七天都有课表）；
   - 把演示布局写入当前组件配置 `Config/ComponentLayouts/<配置名>.json`（原文件备份为 `.m3demo.bak`）；
   - **不会**修改你原来的档案。
3. 启动 ClassIsland，打开 **档案编辑窗口**（主界面右键或托盘菜单中的「编辑档案…」），在档案下拉中选择 **M3E 演示档案**。
4. 确认当前组件配置是脚本提示的名字（通常为 `Default`），主界面会变成「时钟 ｜ 日期 ｜ 课程表」的演示布局。
5. 录完后再次**关闭 ClassIsland**，运行 `python generate_demo.py --restore` 即可恢复原来的组件布局并删除演示档案。

> 如果晚上太晚（23 点后）或凌晨运行，脚本会自动退回固定白天课表（此时没有“正在上的课”）；
> 建议在录制时段运行，或白天录制。数据目录位置：Windows `%APPDATA%\ClassIsland\Data`，
> Linux `~/.config/ClassIsland/Data`，便携版 `程序目录/data`。

### 方式 B：手动使用静态文件

1. 关闭 ClassIsland。
2. 把 `Profile-Demo.json` 复制到数据目录的 `Profiles/M3E-Demo.json`。
3. 把 `ComponentLayout-Demo.json` 复制到 `Config/ComponentLayouts/ComponentLayout-Demo.json`；
   然后在主界面**编辑模式**的组件配置下拉里选择 `ComponentLayout-Demo`。
   （或先备份原 `Config/ComponentLayouts/Default.json`，再把 `ComponentLayout-Demo.json` 覆盖为 `Default.json`。）
4. 启动 ClassIsland，在档案编辑窗口选择 **M3E 演示档案**。
5. 静态档案是白天 08:00–17:50 的课表；如果在晚上录制，请用方式 A 的脚本或自行调整时间。

## 三、录制小贴士

- 用 OBS Studio 录制 1080p / 60fps，分段录素材再剪辑。
- 桌面换一张有色差的壁纸，能体现透明岛与玻璃叠加主题（液态 / 亚克力）的效果。
- 可以先装好基础主题 + 叠加主题（跟随主题色 / 预设配色 / 液态玻璃 / 亚克力玻璃），
  录「设置 → 主题」里切换开关、以及在「设置 → 外观」调整主题色与背景不透明度的过程。
- 通知遮罩的动效需要触发一次通知（可用自动化的「显示提醒」动作定时触发，或等到上下课时间）。
- 字幕与配乐请使用可商用 / 无版权素材。
