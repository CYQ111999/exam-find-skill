#!/usr/bin/env python3
"""exam-find-skill 红线护栏：付费墙判定 / 路径合法性 / 文件头校验 / 年份与期末判定。

设计参照 lynote-ai/ai-study-agent 的 registry + script 模式：
把「只做免费平台、不碰付费墙、只写 D 盘、不虚构、不串校」从提示词文字
变成脚本强制。仅用 Python 标准库，不装依赖，不写 C 盘。
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
REGISTRY = os.path.join(os.path.dirname(HERE), "registry.json")

# 付费文档站域名（直接剔除整站）——与 references/rules.md 第一节一致
PAYWALL_DOMAINS = [
    "book118.com", "wenku.baidu.com", "renrendoc.com", "docin.com",
    "doc88.com", "wenku.csdn.net", "download.csdn.net", "wenku.so.com",
    "docer.com", "doc.baidu.com", "ishare.iask.sina.com.cn", "doc.quark.cn",
    "wenku.quark.cn", "360doc.com", "ziliao.baidu.com", "max.book118.com",
]
# 正文付费词
PAYWALL_WORDS = [
    "vip", "会员", "付费", "购买", "金币", "积分", "电量", "充值",
    "解锁", "邀请好友得", "支付下载", "第一页预览", "仅可试读",
    "开通会员", "下载券", "付费下载", "购买资料",
]
PAY_PATTERN = re.compile(r"(下载|获取|解锁)[^。；\n]{0,20}?\d+\s*(电量|金币|积分|元|币)")
YEAR_RANGE = re.compile(r"(20\d{2})\s*[-—~至]\s*(20\d{2})")
YEAR_SINGLE = re.compile(r"(20\d{2})")
KEEP_FINAL = ["期末", "真题", "final", "exam", "试卷", "试题", "a卷", "b卷"]
DROP_TYPE = ["期中", "模拟", "补考", "考研", "研究生入学", "博士资格",
             "硕博连读", "复习资料", "复习提纲", "考试大纲", "知识点总结",
             "课件", "ppt", "实验报告", "大作业", "课程设计", "心得"]


def load_registry():
    with open(REGISTRY, encoding="utf-8") as f:
        return json.load(f)


def norm_path(p):
    """统一斜杠、去首尾空白，用于跨平台路径判定。"""
    return (p or "").strip().replace("/", "\\")


def write_root(reg):
    return norm_path(reg.get("write_root_default", r"D:\workbuddy工作文档"))


def is_under_docs(p, root):
    """判定路径是否位于允许的 D 盘根目录之下（不区分大小写）。"""
    np = norm_path(p)
    nr = norm_path(root).rstrip("\\")
    if not re.match(r"^[A-Za-z]:\\", np):
        return False
    return np.lower() == nr.lower() or np.lower().startswith(nr.lower() + "\\")


# ---------- do 级 ----------

def cmd_registry(reg, a):
    print("权限表（level 决定脚本强制行为）：")
    for fn in reg["functions"]:
        print(f"  [{fn['level']:<7}] {fn['name']:<18} {fn['does']}")
    return 0


def cmd_classify_source(reg, a):
    url = (a.url or "").lower()
    text = (a.text or "").lower()
    reasons = []
    for d in PAYWALL_DOMAINS:
        if d in url:
            reasons.append(f"付费文档站域名 {d}")
    for w in PAYWALL_WORDS:
        if w in text:
            reasons.append(f"正文付费词「{w}」")
            break
    m = PAY_PATTERN.search(a.text or "")
    if m:
        reasons.append(f"虚拟币付费「{m.group(0)}」")
    if reasons:
        print("PAYWALL: " + "；".join(reasons))
        print("  处理：直接剔除，不尝试获取，不绕登录/VIP。")
        return 2
    print("FREE: 未命中付费墙判据（仍需 HEAD 验证是否公开直链；无法判断时标 UNKNOWN 不进结果）")
    return 0


def cmd_check_path(reg, a):
    root = write_root(reg)
    if not a.path:
        print("REFUSED: 需要 --path <目标绝对路径>")
        return 2
    if not is_under_docs(a.path, root):
        print(f"NEVER: 路径不在允许写入目录 {root} 下，禁止写入（含 C 盘）")
        print(f"  提供的路径: {a.path}")
        print(f"  改为提供: {reg.get('download_root_default', root)}")
        return 2
    print(f"OK: 路径合法，位于 {root} 下：{a.path}")
    return 0


def cmd_check_file(reg, a):
    if not a.file or not os.path.exists(a.file):
        print(f"REFUSED: 文件不存在：{a.file}")
        return 2
    size = os.path.getsize(a.file)
    with open(a.file, "rb") as f:
        head = f.read(16)
    kind = None
    if head.startswith(b"%PDF-"):
        kind = "PDF"
    elif head.startswith(b"\xff\xd8\xff"):
        kind = "JPEG"
    elif head.startswith(b"\x89PNG\r\n\x1a\n"):
        kind = "PNG"
    elif len(head) >= 12 and head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        kind = "WebP"
    head_txt = head[:40].decode("utf-8", errors="ignore").lstrip()
    if kind and size > 1024:
        print(f"FILE_OK: {kind}，{size} 字节，文件头 {head[:8]!r}")
        return 0
    print(f"FILE_BAD: 不是有效试卷文件（类型={kind or 'HTML/未知'}，{size} 字节，开头={head_txt[:60]!r}）")
    print("  处理：删除该文件并如实报告，不呈现给用户（要求 >1KB 且为 PDF/图片 magic）。")
    return 2


def cutoff_year(years):
    return dt.date.today().year - int(years) + 1


def cmd_check_year(reg, a):
    text = a.text or ""
    years = int(a.years or 6)
    low = cutoff_year(years)
    m = YEAR_RANGE.search(text)
    if m:
        start, end = int(m.group(1)), int(m.group(2))
        y = max(start, end)
        label = f"{start}-{end}"
    else:
        m2 = YEAR_SINGLE.search(text)
        if not m2:
            print("UNKNOWN: 未从名称/路径提取到年份，标「时间未知」放最后，不臆造。")
            return 0
        y, label = int(m2.group(1)), m2.group(1)
    if y < low:
        print(f"TOO_OLD: {label} 早于时间下限 {low}（近 {years} 年），剔除。")
        return 2
    print(f"IN_RANGE: {label} 在近 {years} 年内（下限 {low}），保留。")
    return 0


def cmd_is_final(reg, a):
    text = (a.text or "").lower()
    for w in DROP_TYPE:
        if w in text:
            print(f"DROP: 命中非期末/非试卷词「{w}」，剔除。")
            return 2
    if any(w in text for w in KEEP_FINAL):
        print("KEEP: 判定为期末卷/试卷。")
        return 0
    print("UNKNOWN: 无明确期末标识，需看目录名（如「期末考试/」）或正文，不臆造。")
    return 0


# ---------- confirm 级 ----------

def cmd_download_plan(reg, a):
    root = reg.get("download_root_default", r"D:\workbuddy工作文档\exam-find-downloads")
    parts = [p for p in [a.school, a.subject, a.term] if p]
    target = norm_path(os.path.join(root, *parts)) if parts else norm_path(root)
    if not is_under_docs(target, write_root(reg)):
        print("NEVER: 目标路径越出允许的 D 盘目录，拒绝。")
        return 2
    if not a.confirmed:
        print("CONFIRM CARD")
        print(f"  动作: download-plan — 下载前确认（仅第一档、用户确认的卷子）")
        for k, v in [("school", a.school), ("subject", a.subject),
                     ("term", a.term), ("url", a.url), ("target_dir", target)]:
            if v:
                print(f"  {k}: {v}")
        print("  已更改 0 项、尚未下载。展示此卡，等用户明确同意后加 --confirmed 重跑。")
        return 0
    print(f"CONFIRMED: 下载清单已生成，目标目录 {target}")
    print("  下载后用 check-file 校验文件头；只写 D 盘，不上传、不二次分发。")
    return 0


# ---------- link / never ----------

def cmd_link(fn):
    print(f"LINK ONLY: {fn['does']}")
    for k, v in fn.get("args", {}).items():
        print(f"  {k}: {v}")
    print("  处理：只给链接与提示，不代登录、不代下载。")
    return 3


def cmd_never(fn):
    print(f"NEVER: {fn['does']}")
    print(f"  改为提供: {fn['instead']}")
    return 2


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--confirmed", action="store_true")
    p.add_argument("--url", default=None)
    p.add_argument("--text", default=None)
    p.add_argument("--path", default=None)
    p.add_argument("--file", default=None)
    p.add_argument("--years", default=None)
    p.add_argument("--school", default=None)
    p.add_argument("--subject", default=None)
    p.add_argument("--term", default=None)
    p.add_argument("--code", default=None)
    p.add_argument("function", help="registry 中的函数名")
    a = p.parse_args()

    reg = load_registry()
    row = next((f for f in reg["functions"] if f["name"] == a.function), None)
    if row is None:
        print("NOT IN THIS VERSION: 该函数不在权限表中，不能执行")
        return 4
    level = row["level"]
    if level == "never":
        return cmd_never(row)
    if level == "link":
        return cmd_link(row)
    if level == "confirm":
        return cmd_download_plan(reg, a)
    handlers = {
        "registry": cmd_registry,
        "classify-source": cmd_classify_source,
        "check-path": cmd_check_path,
        "check-file": cmd_check_file,
        "check-year": cmd_check_year,
        "is-final": cmd_is_final,
    }
    return handlers.get(a.function, lambda r, x: 4)(reg, a)


if __name__ == "__main__":
    sys.exit(main())
