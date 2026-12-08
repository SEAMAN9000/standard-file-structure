# -*- coding: utf-8 -*-
"""
structure_guard —— standard-file-structure 标准的检查脚本。

检查五件事（对应《目录结构规范》（references/structure-spec.md）第二至五节）：
  1. 项目里有没有 output/ 文件夹；
  2. 项目最外层有没有名单以外的文件或文件夹；
  3. 项目最外层的文件夹是否都登记在 PROJECT.md 的 index 里；
  4. output/ 下的成品版本（v1、v2…）是否都登记在 index 里；
  5. AI 说明文件是否连到了结构规则：AGENTS.md 里有没有规则，CLAUDE.md 有没有用一行
     @AGENTS.md 引用它（规则直接写在 CLAUDE.md 里的旧做法同样算合格）。

两种用法：
  * 手动：python structure_guard.py <项目文件夹>
          把检查结果打印出来。
  * 自动：作为 Claude Code 的 Stop hook（对话结束时自动运行），不带参数。
          发现问题时拦住一次，把问题交给 AI 处理。

安全边界：
  * 只检查"采用了本标准"的项目：最外层有 PROJECT.md，且它开头的登记区里有
    format_version 一项。其它任何文件夹一律放行。换电脑、换位置、换命名习惯都不受影响。
  * 本脚本不改动任何文件。
  * 自动模式下：任何异常一律放行；拦过一次后问题仍在也放行，绝不卡住对话；
    位于另一个标准项目内部的文件夹（如 output/ 下的副本）不检查。
"""
import sys
import os
import json
import re

# 最外层允许的名字（规范第三节，全部按小写比较）
ALLOWED_DIRS = {"output", "brief", "plan", "resource", "work", "log", "backup"}
ALLOWED_FILES = {"project.md", "readme.md", "agents.md", "claude.md",
                 "license", "license.md", "license.txt"}
CONFIG_EXTS = {".yaml", ".yml", ".toml", ".json", ".ini", ".cfg"}


def read_front_matter(project_md):
    """读 PROJECT.md 开头两行 --- 之间的登记区，返回行列表；没有则返回 None。"""
    try:
        with open(project_md, "r", encoding="utf-8-sig") as f:
            lines = f.read().splitlines()
    except Exception:
        return None
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i]
    return None


def has_marker(front):
    return any(re.match(r"^format_version\s*:", ln) for ln in front)


def clean(s):
    return s.strip().strip("'\"").strip().rstrip("/").lower()


def read_block(front, key):
    """取顶层某一项下面缩进的内容行；同一行写了内容的也一并返回。"""
    inline, body, inside = "", [], False
    for ln in front:
        if re.match(r"^\S", ln):
            m = re.match(r"^%s\s*:(.*)$" % re.escape(key), ln)
            inside = bool(m)
            if m:
                inline = m.group(1).split(" #")[0].strip()
            continue
        if inside and ln.strip() and not ln.strip().startswith("#"):
            body.append(ln)
    return inline, body


def read_allow_root(front):
    inline, body = read_block(front, "allow_root")
    names = set()
    if inline.startswith("[") and inline.endswith("]"):
        names.update(clean(x) for x in inline[1:-1].split(","))
    for ln in body:
        m = re.match(r"^\s*-\s*(.+)$", ln)
        if m:
            names.add(clean(m.group(1).split(" #")[0]))
    names.discard("")
    return names


def read_index_keys(front):
    """index 里登记过的全部位置（小写、正斜杠、去掉末尾斜杠）。"""
    _, body = read_block(front, "index")
    keys = set()
    for ln in body:
        m = re.match(r"^\s+([^:#]+?)\s*:", ln)
        if m:
            keys.add(clean(m.group(1).replace("\\", "/")))
    keys.discard("")
    return keys


def is_adopted(folder):
    front = read_front_matter(os.path.join(folder, "PROJECT.md"))
    return front if (front is not None and has_marker(front)) else None


def inside_another_project(folder):
    """上面某一层文件夹也是标准项目 → 说明这是项目内部的副本，不检查。"""
    cur = os.path.abspath(folder)
    while True:
        parent = os.path.dirname(cur)
        if parent == cur:
            return False
        if is_adopted(parent) is not None:
            return True
        cur = parent


def check(folder, front):
    """返回 (名单以外的名字, 没登记的文件夹, 是否缺 output)。"""
    allow_extra = read_allow_root(front)
    keys = read_index_keys(front)
    registered = {k.split("/")[0] for k in keys}
    outside, unregistered = [], []
    out_dir = None
    has_output = False
    for e in sorted(os.listdir(folder)):
        if e.startswith("."):
            continue
        low = e.lower()
        is_dir = os.path.isdir(os.path.join(folder, e))
        if is_dir:
            if low == "output":
                has_output = True
                out_dir = os.path.join(folder, e)
            if low in ALLOWED_DIRS or low in allow_extra:
                if low not in registered:
                    unregistered.append(e + "/")
            else:
                outside.append(e + "/")
        else:
            ext = os.path.splitext(low)[1]
            if low in ALLOWED_FILES or ext in CONFIG_EXTS or low in allow_extra:
                continue
            outside.append(e)
    # 成品版本：output/ 下名字是"v 加数字"的文件夹，每一个都要登记
    if out_dir:
        for v in sorted(os.listdir(out_dir)):
            if re.match(r"^v\d+$", v.lower()) and os.path.isdir(os.path.join(out_dir, v)):
                if "output/" + v.lower() not in keys:
                    unregistered.append("output/" + v + "/")
    return outside, unregistered, (not has_output)


# 模板第一行是一条带 skill 名字的注释；只认这条注释，正文里碰巧提到 skill 名字的不算
RULES_MARK = re.compile(r"<!--.*standard-file-structure", re.I)


def read_text(folder, name):
    """按不分大小写的名字读最外层的一个文件；不存在返回 None。"""
    try:
        for e in os.listdir(folder):
            if e.lower() == name and os.path.isfile(os.path.join(folder, e)):
                with open(os.path.join(folder, e), "r", encoding="utf-8-sig", errors="replace") as f:
                    return f.read()
    except Exception:
        pass
    return None


def has_import_line(text):
    """有没有单独一行 @AGENTS.md（写在代码块里的不算，Claude 不会读它）。"""
    fenced = False
    for ln in text.splitlines():
        t = ln.strip()
        if t.startswith("```") or t.startswith("~~~"):
            fenced = not fenced
            continue
        if not fenced and re.match(r"^@(\./)?agents\.md\s*$", t, re.I):
            return True
    return False


def check_agent_files(folder):
    """AI 说明文件是否连到了结构规则。返回提醒语列表。"""
    agents = read_text(folder, "agents.md")
    claude = read_text(folder, "claude.md")
    agents_ok = agents is not None and bool(RULES_MARK.search(agents))
    claude_has_rules = claude is not None and bool(RULES_MARK.search(claude))
    notes = []
    if not agents_ok and not claude_has_rules:
        notes.append("· 项目里没有结构规则说明：把 standard-file-structure skill 的 "
                     "agent-rules-template.md 写进（或追加进）最外层的 AGENTS.md。")
    if claude is not None and not claude_has_rules and not has_import_line(claude):
        notes.append("· CLAUDE.md 没有连到结构规则：在 CLAUDE.md 里加上单独一行 @AGENTS.md"
                     "（只加这一行，不改其他内容）。")
    return notes


def build_message(outside, unregistered, no_output, notes=()):
    parts = list(notes)
    if no_output:
        parts.append("· 缺少 output/ 文件夹（成品的唯一去处）。")
    if outside:
        parts.append("· 项目最外层有名单以外的文件或文件夹：\n"
                     + "\n".join("    - " + v for v in outside))
    if unregistered:
        parts.append("· 这些文件夹或成品版本还没有登记在 PROJECT.md 的 index 里：\n"
                     + "\n".join("    - " + v for v in unregistered))
    return "\n".join(parts)


GUIDE = (
    "\n\n该放哪（按内容性质）：\n"
    "  · 最终成品 → output/vN/（v1、v2…）\n"
    "  · 草稿、脚本、中间产物、整套程序 → work/\n"
    "  · 外来素材、参考资料、原始数据（只读）→ resource/\n"
    "  · 目标、需求、规格 → brief/\n"
    "  · 工作计划、任务分解 → plan/\n"
    "  · 日志、进度记录 → log/\n"
    "  · 某个工具硬性要求放在最外层的 → 把名字登记进 PROJECT.md 的 allow_root\n"
    "每建一个文件夹、每出一个成品版本（output/v1、v2…），在 PROJECT.md 的 index 里登记一行。"
)

HOOK_RULE = (
    "\n\n处理方式：\n"
    "  · 本次对话里刚建的：直接放到正确位置，或补上登记。\n"
    "  · 对话开始前就已经存在的：不要移动、改名或删除，告诉用户发现了什么，询问是否整理，"
    "用户同意前不动。"
)


def manual(folder):
    front = is_adopted(folder)
    if front is None:
        print("这个文件夹没有采用标准结构（最外层没有带 format_version 的 PROJECT.md），不检查。")
        return
    outside, unregistered, no_output = check(folder, front)
    notes = check_agent_files(folder)
    if not (outside or unregistered or no_output or notes):
        print("检查通过：有 output/，最外层干净，文件夹和成品版本都已登记，AI 说明文件已连到规则。")
        return
    print("发现以下不符合标准结构的地方：\n"
          + build_message(outside, unregistered, no_output, notes) + GUIDE)


def hook():
    try:
        raw = sys.stdin.buffer.read().decode("utf-8-sig")
        data = json.loads(raw) if raw.strip() else {}
        cwd = data.get("cwd") or os.getcwd()
        if bool(data.get("stop_hook_active", False)):
            return
        front = is_adopted(cwd)
        if front is None or inside_another_project(cwd):
            return
        outside, unregistered, no_output = check(cwd, front)
        notes = check_agent_files(cwd)
    except Exception:
        return
    if not (outside or unregistered or no_output or notes):
        return
    reason = ("【结构检查】本项目有不符合标准结构的地方：\n"
              + build_message(outside, unregistered, no_output, notes) + GUIDE + HOOK_RULE)
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if len(sys.argv) > 1:
        manual(sys.argv[1])
    else:
        hook()
    sys.exit(0)
