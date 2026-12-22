#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3 Expressive 3 · 自定义配色主题生成器

输入任意一种主色，生成一份完整的“配色叠加主题”（与紫/蓝/绿/橙/粉预设同结构）：
  - 自动派生浅色 / 深色调，并重新计算通知遮罩文字、强调色文字等颜色
  - 按 WCAG AA（≥4.5:1）校验文字对比度，不达标会报错退出
  - 同时覆盖强调色画刷、ProgressBarForeground，使岛着色、选中项、进度条颜色统一

用法（在仓库根目录或本文件所在目录运行）：
  python make_palette.py --color "#00897B" --name "青" --slug teal
  python make_palette.py --color "#7C4DFF" --name "靛紫" --slug indigo --zip --out ./dist

生成后：
  1. 把生成的 zip 放进 ClassIsland 数据目录的 Cache/ThemePackages/，重启应用；
     或把生成的文件夹放进 Config/Themes/。
  2. 在 设置 → 主题 里启用基础主题 Material Expressive 3，再启用刚生成的配色主题（顺序在后，覆盖基础主题）。
只用 Python 标准库；可选 Pillow 用来在横幅上画角标（没有也能生成）。
"""
import argparse
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE_BANNER = HERE / "banner-template.png"
THEME_VERSION = "2.1.2.0"

def hex_to_rgb(h):
    h = h.strip().lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    if not re.fullmatch(r'[0-9a-fA-F]{6}', h):
        raise ValueError(f"颜色格式不正确（需要 #RRGGBB）：{h!r}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return '#%02X%02X%02X' % tuple(rgb)

def mix(a, b, t):
    a, b = hex_to_rgb(a), hex_to_rgb(b)
    return rgb_to_hex(tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)))

def rel_lum(h):
    r, g, b = [x / 255 for x in hex_to_rgb(h)]
    def f(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

def pick_text(cands, bgs, need=4.5):
    for c in cands:
        if all(contrast(c, b) >= need for b in bgs):
            return c
    best = max(cands, key=lambda c: min(contrast(c, b) for b in bgs))
    raise ValueError(f"找不到满足对比度 {need}:1 的文字色；背景 {bgs}，最佳候选 {best} "
                     f"({min(contrast(best, b) for b in bgs):.2f}:1)。请换一个更亮或更暗的主色。")

def alpha(h, a):
    return f"#{a}{h.lstrip('#')}"

def build_styles(base, zh):
    white, black = '#FFFFFF', '#000000'
    tint1, tint2, tint3 = mix(base, white, 0.28), mix(base, white, 0.55), mix(base, white, 0.80)
    shade1, shade2, shade3 = mix(base, black, 0.22), mix(base, black, 0.45), mix(base, black, 0.65)
    L_stops, D_stops = [tint3, tint2, tint1], [shade3, shade2, shade1]
    try:
        on_alert_L = pick_text([shade1, shade2, shade3, '#1D1B20', '#FFFFFF'], L_stops)
        on_alert_D = pick_text([tint3, tint2, tint1, '#E6E0E9', '#FFFFFF'], D_stops)
        acc_text_L = pick_text([shade1, shade2, shade3, '#1D1B20', '#000000'], ['#FEF7FF'])
        acc_text_D = pick_text([tint3, tint2, tint1, base, '#E6E0E9', '#FFFFFF'], ['#141218'])
        on_accent_L = pick_text(['#FFFFFF', '#1D1B20', '#000000'], [base])
        on_accent_D = pick_text(['#FFFFFF', '#1D1B20', '#000000'], [tint1])
    except ValueError as e:
        raise SystemExit(f"对比度校验失败：{e}")
    report = {
        '主色': base,
        '浅色遮罩文字对比度': round(min(contrast(on_alert_L, c) for c in L_stops), 2),
        '深色遮罩文字对比度': round(min(contrast(on_alert_D, c) for c in D_stops), 2),
        '浅色强调文字对比度': round(contrast(acc_text_L, '#FEF7FF'), 2),
        '深色强调文字对比度': round(contrast(acc_text_D, '#141218'), 2),
        '浅色强调色上文字对比度': round(contrast(on_accent_L, base), 2),
        '深色强调色上文字对比度': round(contrast(on_accent_D, tint1), 2),
    }
    styles = f'''<!--
  Material Expressive 3 · {zh}色配色（自定义配色叠加主题，由 make_palette.py 生成）
  主色：{base}
  需在基础主题 classisland.m3expressive 之后启用。
  固定使用该配色，并同步调整强调色画刷与 ProgressBarForeground，使进度条、选中项、岛着色一致。
  文字色对比度已按 WCAG AA（≥4.5:1）校验。
-->
<Styles xmlns="https://github.com/avaloniaui"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">
    <Styles.Resources>
        <ResourceDictionary>
            <ResourceDictionary.ThemeDictionaries>
                <ResourceDictionary x:Key="Default">
                    <Color x:Key="SystemAccentColor">{base}</Color>
                    <Color x:Key="SystemAccentColorLight1">{tint1}</Color>
                    <Color x:Key="SystemAccentColorLight2">{tint2}</Color>
                    <Color x:Key="SystemAccentColorLight3">{tint3}</Color>
                    <Color x:Key="SystemAccentColorDark1">{shade1}</Color>
                    <Color x:Key="SystemAccentColorDark2">{shade2}</Color>
                    <Color x:Key="SystemAccentColorDark3">{shade3}</Color>
                    <SolidColorBrush x:Key="M3AccentTintBrush" Color="{base}" Opacity="0.10"/>
                    <SolidColorBrush x:Key="M3SelectedChipBrush" Color="{base}" Opacity="0.20"/>
                    <SolidColorBrush x:Key="ListViewItemBackgroundSelected" Color="{base}" Opacity="0.20"/>
                    <SolidColorBrush x:Key="ListViewItemBackgroundSelectedPointerOver" Color="{base}" Opacity="0.26"/>
                    <SolidColorBrush x:Key="ListViewItemBackgroundSelectedPressed" Color="{base}" Opacity="0.32"/>
                    <SolidColorBrush x:Key="ListViewItemSelectionIndicatorPointerOverBrush" Color="{base}"/>
                    <SolidColorBrush x:Key="ListViewItemSelectionIndicatorPressedBrush" Color="{base}"/>
                    <LinearGradientBrush x:Key="M3AlertBrush" StartPoint="0%,0%" EndPoint="100%,100%">
                        <GradientStop Color="{tint3}" Offset="0"/>
                        <GradientStop Color="{tint2}" Offset="0.55"/>
                        <GradientStop Color="{tint1}" Offset="1"/>
                    </LinearGradientBrush>
                    <SolidColorBrush x:Key="M3OnAlertBrush" Color="{on_alert_L}"/>
                    <SolidColorBrush x:Key="AccentFillColorDefaultBrush" Color="{base}"/>
                    <SolidColorBrush x:Key="AccentFillColorSecondaryBrush" Color="{shade1}"/>
                    <SolidColorBrush x:Key="AccentFillColorTertiaryBrush" Color="{shade2}"/>
                    <SolidColorBrush x:Key="AccentFillColorDisabledBrush" Color="{alpha(base, '66')}"/>
                    <SolidColorBrush x:Key="AccentFillColorSelectedTextBackgroundBrush" Color="{alpha(base, '4D')}"/>
                    <SolidColorBrush x:Key="AccentTextFillColorPrimaryBrush" Color="{acc_text_L}"/>
                    <SolidColorBrush x:Key="AccentTextFillColorSecondaryBrush" Color="{acc_text_L}"/>
                    <SolidColorBrush x:Key="AccentTextFillColorTertiaryBrush" Color="{acc_text_L}"/>
                    <SolidColorBrush x:Key="TextOnAccentFillColorPrimaryBrush" Color="{on_accent_L}"/>
                    <SolidColorBrush x:Key="TextOnAccentFillColorSecondaryBrush" Color="{on_accent_L}"/>
                    <SolidColorBrush x:Key="ProgressBarForeground" Color="{base}"/>
                </ResourceDictionary>
                <ResourceDictionary x:Key="Dark">
                    <Color x:Key="SystemAccentColor">{base}</Color>
                    <Color x:Key="SystemAccentColorLight1">{tint1}</Color>
                    <Color x:Key="SystemAccentColorLight2">{tint2}</Color>
                    <Color x:Key="SystemAccentColorLight3">{tint3}</Color>
                    <Color x:Key="SystemAccentColorDark1">{shade1}</Color>
                    <Color x:Key="SystemAccentColorDark2">{shade2}</Color>
                    <Color x:Key="SystemAccentColorDark3">{shade3}</Color>
                    <SolidColorBrush x:Key="M3AccentTintBrush" Color="{base}" Opacity="0.16"/>
                    <SolidColorBrush x:Key="M3SelectedChipBrush" Color="{base}" Opacity="0.28"/>
                    <SolidColorBrush x:Key="ListViewItemBackgroundSelected" Color="{base}" Opacity="0.28"/>
                    <SolidColorBrush x:Key="ListViewItemBackgroundSelectedPointerOver" Color="{base}" Opacity="0.34"/>
                    <SolidColorBrush x:Key="ListViewItemBackgroundSelectedPressed" Color="{base}" Opacity="0.40"/>
                    <SolidColorBrush x:Key="ListViewItemSelectionIndicatorPointerOverBrush" Color="{tint1}"/>
                    <SolidColorBrush x:Key="ListViewItemSelectionIndicatorPressedBrush" Color="{tint1}"/>
                    <LinearGradientBrush x:Key="M3AlertBrush" StartPoint="0%,0%" EndPoint="100%,100%">
                        <GradientStop Color="{shade3}" Offset="0"/>
                        <GradientStop Color="{shade2}" Offset="0.55"/>
                        <GradientStop Color="{shade1}" Offset="1"/>
                    </LinearGradientBrush>
                    <SolidColorBrush x:Key="M3OnAlertBrush" Color="{on_alert_D}"/>
                    <SolidColorBrush x:Key="AccentFillColorDefaultBrush" Color="{tint1}"/>
                    <SolidColorBrush x:Key="AccentFillColorSecondaryBrush" Color="{tint2}"/>
                    <SolidColorBrush x:Key="AccentFillColorTertiaryBrush" Color="{base}"/>
                    <SolidColorBrush x:Key="AccentFillColorDisabledBrush" Color="{alpha(tint1, '66')}"/>
                    <SolidColorBrush x:Key="AccentFillColorSelectedTextBackgroundBrush" Color="{alpha(base, '4D')}"/>
                    <SolidColorBrush x:Key="AccentTextFillColorPrimaryBrush" Color="{acc_text_D}"/>
                    <SolidColorBrush x:Key="AccentTextFillColorSecondaryBrush" Color="{acc_text_D}"/>
                    <SolidColorBrush x:Key="AccentTextFillColorTertiaryBrush" Color="{acc_text_D}"/>
                    <SolidColorBrush x:Key="TextOnAccentFillColorPrimaryBrush" Color="{on_accent_D}"/>
                    <SolidColorBrush x:Key="TextOnAccentFillColorSecondaryBrush" Color="{on_accent_D}"/>
                    <SolidColorBrush x:Key="ProgressBarForeground" Color="{tint1}"/>
                </ResourceDictionary>
            </ResourceDictionary.ThemeDictionaries>
        </ResourceDictionary>
    </Styles.Resources>
</Styles>
'''
    return styles, report

def make_banner(path, zh, color):
    if TEMPLATE_BANNER.exists():
        shutil.copy2(TEMPLATE_BANNER, path)
    else:
        Image = None
    try:
        from PIL import Image, ImageDraw, ImageFont
        rgb = hex_to_rgb(color)
        img = Image.open(path).convert('RGB')
        d = ImageDraw.Draw(img)
        label = f'{zh}色配色 · 自定义'
        font = None
        for fp, idx in [('/system/fonts/NotoSansCJK-Regular.ttc', 2), ('C:/Windows/Fonts/msyh.ttc', 0),
                        ('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 2)]:
            try:
                font = ImageFont.truetype(fp, 22, index=idx); break
            except Exception:
                continue
        if font is None:
            font = ImageFont.load_default()
        tw = d.textlength(label, font=font)
        x1 = 1900 - int(tw) - 44
        d.rounded_rectangle([x1, 22, 1900, 62], radius=20, fill=rgb)
        d.text((x1 + 22, 29), label, font=font, fill=(255, 255, 255))
        img.save(path, 'PNG', optimize=True)
    except Exception:
        pass  # 没有 Pillow 或字体时直接用模板横幅

def main():
    ap = argparse.ArgumentParser(description='生成 M3 Expressive 3 自定义配色叠加主题')
    ap.add_argument('--color', required=True, help='主色，例如 #00897B')
    ap.add_argument('--name', default='自定义', help='中文配色名，例如 青（显示为“青色配色”）')
    ap.add_argument('--slug', default=None, help='英文短名，用作主题 id 后缀；默认 custom')
    ap.add_argument('--out', default='.', help='输出目录（默认当前目录）')
    ap.add_argument('--zip', action='store_true', help='同时打成可直接放进 Cache/ThemePackages/ 的 zip')
    args = ap.parse_args()
    base = rgb_to_hex(hex_to_rgb(args.color))
    slug = re.sub(r'[^a-z0-9-]', '', (args.slug or 'custom').lower()) or 'custom'
    theme_id = f'classisland.m3expressive.palette.{slug}'
    zh = args.name
    styles, report = build_styles(base, zh)
    out_dir = Path(args.out).resolve() / theme_id
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'Styles.axaml').write_text(styles, encoding='utf-8')
    manifest = f'''id: {theme_id}
name: M3 Expressive · {zh}色配色
description: 叠加主题：自定义配色（主色 {base}），岛着色、通知遮罩、选中项、进度条与强调色画刷统一配色，文字对比度已按 WCAG AA 校验。需先启用 Material Expressive 3 基础主题，并在其后加载。
version: {THEME_VERSION}
author: ZRL4142142
url: https://github.com/ZRL4142142/ClassIsland-Theme-MaterialExpressive3
banner: banner.png
verticalSafeAreaPx: 0
'''
    (out_dir / 'manifest.yml').write_text(manifest, encoding='utf-8')
    make_banner(str(out_dir / 'banner.png'), zh, base)
    print('已生成配色主题：', out_dir)
    print('主题 id：', theme_id)
    for k, v in report.items():
        print(f'  {k}: {v}')
    if args.zip:
        zip_path = Path(args.out).resolve() / f'{theme_id}.zip'
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
            for name in ('manifest.yml', 'Styles.axaml', 'banner.png'):
                z.write(out_dir / name, name)
        print('已打包：', zip_path)
    print('\n下一步：')
    print('  1. 关闭 ClassIsland，把 zip（或主题文件夹）安装到数据目录：')
    print('     zip 放进 Cache/ThemePackages/；文件夹放进 Config/Themes/。')
    print('  2. 启动 ClassIsland → 设置 → 主题，先启用 Material Expressive 3，再启用本配色主题。')
    print('  3. 若想随时在 ClassIsland 里改色，可改用「跟随主题色」叠加主题（设置 → 外观 → 主题色来源）。')

if __name__ == '__main__':
    main()
