#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3 Expressive 3 演示配置生成器

为录制 ClassIsland 主题宣传片生成一份“演示课表 + 组件布局”：
  - Profiles/M3E-Demo.json     演示档案（当前时间前后各有一节正在上的课，七天的课表都已生成）
  - Config/ComponentLayouts/<当前配置>.json  组件布局：时钟 | 日期 | 课程表

用法（请先关闭 ClassIsland）：
  python generate_demo.py
  python generate_demo.py --data-dir "C:\\Users\\你\\AppData\\Roaming\\ClassIsland\\Data"
  python generate_demo.py --restore        # 恢复运行前的配置（利用 .m3demo.bak 备份）

只用 Python 标准库，Python 3.8+ 即可。
"""
import argparse
import copy
import datetime
import json
import os
import shutil
import sys
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILE_NAME = "M3E-Demo.json"
LAYOUT_DEMO = HERE / "ComponentLayout-Demo.json"
CLOCK = "9e1af71d-8f77-4b21-a342-448787104dd9"
SEPARATOR = "ab0f26d5-9df6-4575-b844-73b04d0907c1"
DATE = "df3f8295-21f6-482e-bada-fa0e5f14bb66"
SCHEDULE = "1db2017d-e374-4bc6-9d57-0b4adf03a6b8"
WEEKDAY_NAMES = ["周日", "周一", "周二", "周三", "周四", "周五", "周六"]


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def dump_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def backup(path):
    path = Path(path)
    bak = path.with_name(path.name + ".m3demo.bak")
    if path.exists() and not bak.exists():
        shutil.copy2(path, bak)
        print("  已备份 ->", bak)
    return bak


def find_data_dir(arg):
    if arg:
        p = Path(arg).expanduser()
        if not (p / "Config").is_dir() or not (p / "Profiles").is_dir():
            sys.exit(f"不是有效的 ClassIsland 数据目录（需要包含 Config/ 与 Profiles/）：{p}")
        return p
    candidates = []
    appdata = os.environ.get("APPDATA")
    if appdata:
        candidates.append(Path(appdata) / "ClassIsland" / "Data")
    xdg = os.environ.get("XDG_CONFIG_HOME")
    if xdg:
        candidates.append(Path(xdg) / "ClassIsland" / "Data")
    candidates.append(Path.home() / ".config" / "ClassIsland" / "Data")
    candidates.append(Path.home() / "Library" / "Application Support" / "ClassIsland" / "Data")
    candidates.append(Path.cwd() / "data")
    for c in candidates:
        if (c / "Config").is_dir() and (c / "Profiles").is_dir():
            return c
    sys.exit("找不到 ClassIsland 数据目录，请用 --data-dir 指定（包含 Config/ 与 Profiles/ 的目录）。\n"
             "Windows 通常在 %APPDATA%\\ClassIsland\\Data，Linux 在 ~/.config/ClassIsland/Data，便携版在程序目录的 data。")


def current_layout_name(data_dir):
    try:
        settings = load_json(data_dir / "Settings.json")
        name = str(settings.get("CurrentComponentConfig") or "Default").strip() or "Default"
        return name
    except Exception:
        return "Default"


def make_demo_profile(base_profile, now):
    prof = copy.deepcopy(base_profile)
    subjects = list((prof.get("Subjects") or {}).keys())
    if len(subjects) < 1:
        sys.exit("档案里没有科目（Subjects），请先在 ClassIsland 中新建一个档案/科目后再运行。")
    use_subjects = [subjects[i % len(subjects)] for i in range(6)]

    # 每节 45 分钟、课间 10 分钟。选一个“当前正在上”的节次 k，
    # 让当前时间处于第 k 节的第 20 分钟，且 6 节课整体落在当天 00:00–23:59 内。
    now_min = now.hour * 60 + now.minute
    anchor = None
    for k in (2, 1, 3, 0, 4, 5):
        start_k = now_min - 20
        t0 = start_k - 55 * k
        end_last = t0 + 55 * 5 + 45
        if t0 >= 0 and end_last <= 23 * 60 + 59:
            anchor = t0
            break
    if anchor is None:
        periods = [("08:00:00", "08:45:00"), ("08:55:00", "09:40:00"), ("09:50:00", "10:35:00"),
                   ("10:45:00", "11:30:00"), ("11:40:00", "12:25:00"), ("13:00:00", "13:45:00")]
        note = "当前时间过晚/过早，使用固定白天时间表（录制时可改白天再运行）"
    else:
        base = now.replace(hour=0, minute=0, second=0, microsecond=0)
        periods = []
        for i in range(6):
            start = base + datetime.timedelta(minutes=anchor + 55 * i)
            end = start + datetime.timedelta(minutes=45)
            periods.append((start.strftime("%H:%M:%S"), end.strftime("%H:%M:%S")))
        note = "课表围绕当前时间生成（当前正在上第 %d 节）" % ((now_min - 20 - anchor) // 55 + 1)

    tl_id = str(uuid.uuid4())
    prof["Name"] = "M3E 演示档案"
    prof["IsOverlayClassPlanEnabled"] = False
    prof["OverlayClassPlanId"] = None
    prof["TempClassPlanId"] = None
    prof["OrderedSchedules"] = {}
    prof["TimeLayouts"] = {
        tl_id: {
            "Name": "M3E 演示时间表",
            "Layouts": [{"StartTime": s, "EndTime": e, "TimeType": 0} for s, e in periods],
            "IsActivated": True,
        }
    }
    plans = {}
    for wd in range(7):
        cp_id = str(uuid.uuid4())
        plans[cp_id] = {
            "Name": f"M3E 演示 · {WEEKDAY_NAMES[wd]}",
            "TimeLayoutId": tl_id,
            "Classes": [{"SubjectId": s} for s in use_subjects],
            "TimeRule": {"WeekDay": wd, "WeekCountDiv": 0, "WeekCountDivTotal": 2},
            "AssociatedGroup": prof.get("SelectedClassPlanGroupId"),
            "IsEnabled": True,
        }
    prof["ClassPlans"] = plans
    return prof, periods, use_subjects, note


def cmd_install(data_dir):
    layout_name = current_layout_name(data_dir)
    layout_target = data_dir / "Config" / "ComponentLayouts" / (layout_name + ".json")
    profile_target = data_dir / "Profiles" / PROFILE_NAME

    print("数据目录：", data_dir)
    print("组件布局配置：", layout_name, "->", layout_target)

    base_profile_path = data_dir / "Profiles" / "Default.json"
    if not base_profile_path.exists():
        sys.exit(f"找不到 {base_profile_path}。请确认档案存在，或手动使用 Profile-Demo.json。")
    base = load_json(base_profile_path)
    now = datetime.datetime.now()
    prof, periods, subs, note = make_demo_profile(base, now)

    dump_json(profile_target, prof)
    print("已生成演示档案：", profile_target, "（" + note + "）")
    print("  今天的 6 节课：", " / ".join(f"{s[:5]}-{e[:5]}" for s, e in periods))
    print("  科目：", ", ".join(prof["Subjects"][s].get("Name", s) for s in subs))

    if not LAYOUT_DEMO.exists():
        sys.exit(f"找不到 {LAYOUT_DEMO}")
    layout_target.parent.mkdir(parents=True, exist_ok=True)
    backup(layout_target)
    shutil.copy2(LAYOUT_DEMO, layout_target)
    print("已写入组件布局：", layout_target)

    print("\n下一步：")
    print("  1. 启动 ClassIsland（建议先启用 Material Expressive 3 及想要的叠加主题）。")
    print("  2. 打开“档案编辑窗口”（主界面右键 / 托盘菜单中的“编辑档案…”），在上方档案下拉中选择“M3E 演示档案”。")
    print("  3. 若当前组件布局不是 " + layout_name + "，请在主界面编辑模式中切到该组件配置（或在设置里切换）。")
    print("  4. 录完后运行 `python generate_demo.py --restore` 可恢复原来的组件布局并移除演示档案。")


def cmd_restore(data_dir):
    layout_name = current_layout_name(data_dir)
    restored = 0
    for target in [data_dir / "Config" / "ComponentLayouts" / (layout_name + ".json")]:
        bak = target.with_name(target.name + ".m3demo.bak")
        if bak.exists():
            shutil.copy2(bak, target)
            bak.unlink()
            print("已恢复：", target)
            restored += 1
        else:
            print("没有找到备份：", bak)
    profile = data_dir / "Profiles" / PROFILE_NAME
    if profile.exists():
        profile.unlink()
        print("已删除演示档案：", profile)
    for suffix in (".m3demo.bak", ".bak"):
        bak = profile.with_name(profile.name + suffix)
        if bak.exists():
            bak.unlink()
    print("完成。" if restored or profile else "没有需要恢复的内容。")


def main():
    ap = argparse.ArgumentParser(description="为 ClassIsland 生成 / 恢复 M3E 演示课表与组件布局")
    ap.add_argument("--data-dir", default=None, help="ClassIsland 数据目录（包含 Config/ 与 Profiles/）")
    ap.add_argument("--restore", action="store_true", help="恢复运行前的配置并移除演示档案")
    args = ap.parse_args()
    data_dir = find_data_dir(args.data_dir)
    print("请确认 ClassIsland 当前已关闭，否则应用退出时可能覆盖这些文件。")
    if args.restore:
        cmd_restore(data_dir)
    else:
        cmd_install(data_dir)


if __name__ == "__main__":
    main()
