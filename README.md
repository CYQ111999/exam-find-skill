# 期末找卷（exam-find-skill）

**「帮我找我们学校去年的期末卷」——但别甩给我付费文库。** 当搜索引擎把付费文档站排在最前面，AI 怎么帮你找到能直接下载的免费原件？

> 按「学校 + 科目」找**公开免费**的近几年期末卷。你的 AI 用自带的联网与 GitHub 工具检索——无需 API Key、无需维护爬虫、不翻付费墙。

[![CI](https://github.com/CYQ111999/exam-find-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/CYQ111999/exam-find-skill/actions/workflows/ci.yml)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6a4ce2)](SKILL.md)
[![License](https://img.shields.io/badge/license-MIT-2a78d6)](LICENSE)
[![护栏](https://img.shields.io/badge/护栏-权限表%20%2B%20脚本-00b894)](registry.json)
[![已核验仓库](https://img.shields.io/badge/已核验仓库-30%2B-00b894)](references/known-repos.md)
[![无需 Key](https://img.shields.io/badge/api--key-无需-ff9f43)](SKILL.md)
[![English](https://img.shields.io/badge/English-README.en-2a78d6)](README.en.md)

**设计依据**：`lynote-ai/ai-study-agent` 的结论——纯提示词约束不可靠。免费优先、只写 D 盘由脚本强制，「不碰付费墙、不写 C 盘、不虚构」才真正生效。

![成功路径演示](docs/demo.svg)
![护栏演示](docs/guardrail.svg)

## 为什么做成 Skill，而不是再写一个爬虫

搜索引擎把付费文档站（book118、人人文库、百度文库、CSDN 下载）排在前面，免费原件不做 SEO，所以自建爬虫大多撞付费墙、还会打爆 GitHub 匿名限额。这个技能把**领域知识**交给你的 AI——30+ 已核验公开仓库索引、付费墙/期末/年份判据、直链拼法——让 AI 用自己已有的浏览器、联网搜索和 GitHub token 去检索。

```
说「找西邮数据结构去年的卷子」
  → 缺信息才问（学校 / A-B 分科 / 年份）
  → 4 条路线：本校仓库 → 开放平台 PDF → 跨校兜底 → 图片卷
  → 逐个验证直链、剔除付费、按档位列清单
  → 询问后再下载，直接在对话内呈现可点开的文件
```

## 包含什么

| 文件 | 内容 |
|---|---|
| `SKILL.md` | 4 阶段交互闭环：澄清 → 穷尽检索 → 询问下载 → 对话内呈现 |
| `registry.json` + `scripts/find_guard.py` | 代码级护栏：四级权限 `do`/`confirm`/`link`/`never`，付费墙判定、D 盘路径校验、下载文件头校验 |
| `bench/selftest.py` | 可复现基准：21 项权限与判定断言，不依赖模型自评 |
| `references/known-repos.md` | 30+ 已核验公开试卷仓库（约 20 校、数千份卷子），含分支与直链说明 |
| `references/rules.md` | 付费墙判据、期末/年份过滤、三档可获取度、下载与呈现规则 |

## 安装

支持 Agent Skills 的宿主（Claude Code / Codex / Cursor 等）：

```text
/plugin marketplace add CYQ111999/exam-find-skill
/plugin install exam-find-skill
```

或直接把本目录放入宿主的 skills 目录。无需 Key、无需配置。

## 试一试

```text
你：找西安邮电大学去年大学物理B的期末卷
你：找数据结构      → 会先问学校和 A/B 分科
```

只搜公开免费源；本校没有时跨校找同科目卷子并**标注真实学校**；绝不虚构结果。

| 你说 | 发生什么 |
|---|---|
| 「西邮大学物理B，去年」 | 跑 4 条路线；按档位列清单，时间由新到旧 |
| 「找数据结构」 | 先问学校和 A/B 分科，不猜 |
| 「下载这个 VIP 文档 / 绕登录」 | `find_guard.py` 直接 `NEVER`；付费站直接剔除 |
| 「存到桌面」 | `NEVER`；下载只写 `D:\workbuddy工作文档\` 下 |
| 「全都下载」 | 先出 `CONFIRM CARD`，再校验文件头后在对话内呈现 |

## 配对技能

与 [`exam-review-tutor`](https://github.com/CYQ111999/exam-review-tutor) 配套：找卷子 → `exam-find-skill`；复习、批改、间隔练习 → `exam-review-tutor`。

## 边界

只做公开免费资源，不翻付费墙、不绕登录/VIP；下载只写 D 盘；欢迎社区 PR 追加已核验的公开仓库（见 `CONTRIBUTING.md`）。

## 自检

```bash
python scripts/find_guard.py registry
python scripts/find_guard.py classify-source --url https://max.book118.com/x  # 期望 PAYWALL, exit 2
python scripts/find_guard.py check-path --path 'C:\Users\me\Desktop\x.pdf'    # 期望 NEVER, exit 2
python bench/selftest.py                                                      # 期望 21 PASS / 0 FAIL
```

## 这份自检不覆盖什么

自检验证的是脚本层确定性判定（21 项断言），不是真实联网检索覆盖率。免费卷子的可得性因学校和科目而异；当公开渠道确实找不到时，技能会如实说明，不编造结果。

---

⭐ **如果你也需要一个「只找免费、不碰付费墙」的期末卷检索方式，点个 star 支持一下。**
