# Contributing

欢迎贡献。这个项目的价值来自社区协作，两条主线：

## 1. 补充公开免费试卷仓库 / 直链

编辑 `references/known-repos.md`，在对应表格追加一行，字段：
- 学校（含常见别名）
- 仓库 `owner/repo`
- 分支（`main` / `master`，务必核实）
- 试卷数量与科目说明

**核验标准（必须实测，不臆造）**：
1. 仓库真实存在、含公开试卷文件（PDF/Word/图片）
2. 分支正确、`cdn.jsdelivr.net/gh/<repo>@<branch>/<path>` 直链可访问
3. 只收公开免费资源，不含付费墙/需登录/侵权搬运

也可直接开 [Add a verified public exam repo](.github/ISSUE_TEMPLATE/add-repo.md) issue 提交线索。

## 2. 改进护栏与判据

- 改权限：编辑 `registry.json`，`level` 只能是 `do`/`confirm`/`link`/`never`；新增函数需在 `scripts/find_guard.py` 实现并补自检。
- 改判据：付费墙域名/付费词/虚拟币正则在 `scripts/find_guard.py` 与 `references/rules.md` 两处保持一致。
- 提交前跑自检：
  ```bash
  python -m py_compile scripts/find_guard.py
  python bench/selftest.py                                   # 期望 21 PASS / 0 FAIL
  python scripts/find_guard.py bypass-paywall                # 期望 NEVER, exit 2
  ```

## 红线

- 只做免费公开资源，不翻付费墙、不绕登录/VIP。
- 不上传用户记忆与作答图片（`exam-memory/` 永不入库）。
- 所有实测数据必须可追溯到真实命令/链接，不虚构。

## 配套仓库

复习批改与长期记忆见 [`exam-review-tutor`](https://github.com/CYQ111999/exam-review-tutor)。
