# 更新日志

## 1.2.0

- 上架 SkillHub 元数据：补齐 `slug`、`displayName`、`version`、`summary`、`description_zh/en`、`tags`、`license`、`homepage`、`author`、`examples_zh/en`，通过 `skillhub publish --dry-run` 预检。
- 宣传口径统一：GitHub 描述、README、插件元数据与 SkillHub 列表保持一致（中文优先，突出「自动剔除付费墙 / 4 路检索 / 确认后下载并在对话内点开」）。
- 已提交 SkillHub 发布（`exam-find-skill@1.2.0`）；README 增加 SkillHub 徽章与 `skillhub install exam-find-skill` 安装指引。

## 1.1.0

- 新增代码级护栏：`registry.json`（14 个动作，四级权限 `do`/`confirm`/`link`/`never`）+ `scripts/find_guard.py`（纯标准库，只写 D 盘）。
- `classify-source` 剔除付费墙域名、付费词与虚拟币下载门槛；`check-path` 拦截写 C 盘；`check-file` 校验 `%PDF-`/图片文件头与体积；`check-year` 与 `is-final` 强制近 6 年与只收期末卷。
- `download-plan` 先打印 `CONFIRM CARD`，未加 `--confirmed` 前改动 0 项。
- 新增可复现基准 `bench/selftest.py`（21 项断言）与明暗自适应演示图（`docs/demo.svg`、`docs/guardrail.svg`）。
- 新增 CI 工作流、Issue/PR 模板、双语 README、插件市场元数据与 MIT 许可证；默认门面改为中文。
- 强化宣传门面：居中首屏、高信号徽章、30 秒一键安装、亮点对照表、Star 引导与考试祝福；`SKILL.md` / `CONTRIBUTING.md` / CI 等所有标题中文化；GitHub Release 提供 zip 直下。
- `references/known-repos.md` 收录 30+ 已核验公开试卷仓库。

## 1.0.0

- 初始 4 阶段交互闭环：澄清 → 4 路线穷尽检索 → 询问并下载 → 对话内呈现。
