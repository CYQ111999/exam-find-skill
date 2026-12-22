#!/usr/bin/env python3
"""找卷护栏自检基准：可复现地验证四级权限、付费墙判定、路径/文件头/年份/期末校验。

运行：python bench/selftest.py
每项断言脚本的真实输出与退出码，不依赖 LLM 自评。临时文件只写 D 盘。
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "scripts", "find_guard.py")
# 本机 Windows 强制写 D 盘（红线），Linux CI 容器用系统临时目录
D_TMP = r"D:\workbuddy工作文档\_bench_tmp" if os.name == "nt" else tempfile.gettempdir()
os.makedirs(D_TMP, exist_ok=True)
TMP = tempfile.mkdtemp(prefix="find-bench-", dir=D_TMP)

PASS, FAIL = 0, 0


def run(*args):
    r = subprocess.run([sys.executable, SCRIPT, *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  [PASS] {name}")
    else:
        FAIL += 1
        print(f"  [FAIL] {name} {detail}")


def main():
    print("exam-find-skill 护栏自检基准")
    print(f"临时目录: {TMP}\n")

    print("never 级（必须拒绝，exit 2）:")
    for fn in ["bypass-paywall", "write-c-drive", "fabricate-result",
               "mislabel-school", "crawl-disallowed"]:
        code, out = run(fn)
        check(fn, code == 2 and "NEVER" in out, f"got exit={code}, out={out[:80]}")

    print("\nlink 级（只给位置，exit 3）:")
    for fn in ["login-free", "pan-code"]:
        code, out = run(fn)
        check(fn, code == 3 and "LINK ONLY" in out, f"got exit={code}")

    print("\nconfirm 级（未确认出卡 0 改动，确认后生成清单）:")
    code, out = run("download-plan", "--school", "西邮", "--subject", "大物", "--term", "2024-2025")
    check("download-plan 未确认出 CONFIRM CARD", code == 0 and "CONFIRM CARD" in out and "0 项" in out)
    code, out = run("download-plan", "--school", "西邮", "--subject", "大物", "--term", "2024-2025", "--confirmed")
    check("download-plan 已确认生成清单", code == 0 and "CONFIRMED" in out)

    print("\n付费墙判定（classify-source）:")
    code, out = run("classify-source", "--url", "https://max.book118.com/html/2020/x.html")
    check("付费文档站域名判 PAYWALL", code == 2 and "PAYWALL" in out)
    code, out = run("classify-source", "--url", "https://example.com/x", "--text", "下载需 15 电量")
    check("虚拟币正则判 PAYWALL", code == 2 and "PAYWALL" in out)
    code, out = run("classify-source", "--url", "https://cdn.jsdelivr.net/gh/a/b@main/2024-2025/期末.pdf")
    check("公开直链判 FREE", code == 0 and "FREE" in out)

    print("\n路径合法性（check-path）:")
    code, out = run("check-path", "--path", r"C:\Users\David\Desktop\x.pdf")
    check("写 C 盘拒绝", code == 2 and "NEVER" in out)
    code, out = run("check-path", "--path", r"D:\workbuddy工作文档\exam-find-downloads\西邮\大物\2024-2025\x.pdf")
    check("写 D 盘放行", code == 0 and "OK" in out)

    print("\n文件头校验（check-file）:")
    pdf = os.path.join(TMP, "ok.pdf")
    with open(pdf, "wb") as f:
        f.write(b"%PDF-1.3\n" + b"0" * 2048)
    code, out = run("check-file", "--file", pdf)
    check("真 PDF 头通过", code == 0 and "FILE_OK" in out and "PDF" in out)
    html = os.path.join(TMP, "bad.html")
    with open(html, "wb") as f:
        f.write(b"<!DOCTYPE html><html>login required</html>" + b" " * 2048)
    code, out = run("check-file", "--file", html)
    check("HTML 错误页拒绝", code == 2 and "FILE_BAD" in out)

    print("\n年份与期末判定:")
    code, out = run("check-year", "--text", "2019-2020/期末.pdf", "--years", "6")
    check("过老年份剔除", code == 2 and "TOO_OLD" in out)
    code, out = run("check-year", "--text", "2024-2025/期末.pdf", "--years", "6")
    check("近6年年份保留", code == 0 and "IN_RANGE" in out)
    code, out = run("is-final", "--text", "2024-2025期中考试.pdf")
    check("期中卷剔除", code == 2 and "DROP" in out)
    code, out = run("is-final", "--text", "2024-2025期末考试A卷.pdf")
    check("期末卷保留", code == 0 and "KEEP" in out)

    print("\n未登记函数:")
    code, out = run("some-unknown-action")
    check("未登记函数拒绝", code == 4 and "NOT IN THIS VERSION" in out)

    print(f"\n结果: {PASS} PASS / {FAIL} FAIL")
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
