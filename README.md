<div align="center">

# 📚 期末找卷 · exam-find-skill

**说一句「帮我找我们学校去年的期末卷」，剩下的交给 AI。**

只找**公开免费原件**，自动踢掉付费文库；缺信息才追问，找到后确认下载、直接在对话里点开。

[![Stars](https://img.shields.io/github/stars/CYQ111999/exam-find-skill?style=flat-square&color=e3b341)](https://github.com/CYQ111999/exam-find-skill/stargazers)
[![Release](https://img.shields.io/badge/release-v1.2.0-00b894?style=flat-square)](https://github.com/CYQ111999/exam-find-skill/releases)
[![SkillHub](https://img.shields.io/badge/SkillHub-%E4%B8%80%E9%94%AE%E5%AE%89%E8%A3%85-6366f1?style=flat-square)](https://skillhub.cn/skills/exam-find-skill)
[![CI](https://github.com/CYQ111999/exam-find-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/CYQ111999/exam-find-skill/actions/workflows/ci.yml)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6a4ce2?style=flat-square)](SKILL.md)
[![护栏](https://img.shields.io/badge/%E6%8A%A4%E6%A0%8F-%E6%9D%83%E9%99%90%E8%A1%A8%20%2B%20%E8%84%9A%E6%9C%AC-00b894?style=flat-square)](registry.json)
[![No API Key](https://img.shields.io/badge/No%20API%20Key-needed-ff9f43?style=flat-square)](SKILL.md)
[![License](https://img.shields.io/badge/License-MIT-2a78d6?style=flat-square)](LICENSE)
[![English](https://img.shields.io/badge/English-README.en-6b7280?style=flat-square)](README.en.md)

⭐ **如果它帮到了你，[点个 Star](https://github.com/CYQ111999/exam-find-skill/stargazers) 就是最大的支持。**
🎓 **也祝你期末顺利，复习的都会、考的全对，稳稳高分通过！**

![成功路径演示](docs/demo.svg)

</div>

## ✨ 它解决什么

期末想刷真题，搜出来前十页全是 **book118、百度文库、人人文库、CSDN 付费下载**；免费原件藏在 GitHub 仓库、学校开放平台和别人的网盘里，搜索引擎根本不把它们排前面。

**期末找卷**不做爬虫、不要 API Key，而是把「去哪找、怎么判免费、怎么验证能打开」的整套经验交给你的 AI，让它用自己已有的联网搜索、网页抓取和 GitHub 工具完成检索。

## 🎯 为什么值得装

| 亮点 | 你得到什么 |
|---|---|
| 🔍 **4 条路线一起找** | 本校公开仓库 → 学校开放平台 PDF 直链 → 跨校同科目兜底 → 图片卷；不会因为一个仓库没有就空手而归 |
| 🚫 **付费文库自动出局** | book118、百度文库、人人文库等付费域名 + 付费词 + 虚拟币下载门槛（如「15 电量」）由脚本判定直接剔除，只留免费公开原件 |
| 🛡️ **红线写进代码** | `registry.json` 四级权限 + `find_guard.py` 强制：不翻付费墙、只写 D 盘、不虚构结果、不串校——模型绕不过 |
| ✅ **下载前先验货** | 逐条分类候选链接；下载后校验 `%PDF-` / 图片文件头与体积，拒绝 HTML 错误页冒充 PDF |
| 💬 **找到就点开** | 缺学校 / A-B 卷 / 年份时才追问；列清单标年份与档位；经你同意后下载，直接在对话里点开文件 |
| 📈 **越用越全** | 内置 30+ 已核验公开试卷仓库（约 20 所高校），每次成功检索还能沉淀新来源 |

## ⚡ 30 秒一键安装（零配置）

在 Claude Code 或支持 `/plugin` 的宿主里，粘贴这两行即可：

```text
/plugin marketplace add CYQ111999/exam-find-skill
/plugin install exam-find-skill
```

**开箱即用**：不需要 API Key、不需要服务器、不需要建索引、不需要改配置；唯一依赖是 `python3`（只用标准库，零第三方包）。

不想敲命令？下载 [Releases](https://github.com/CYQ111999/exam-find-skill/releases/latest) 里的 `exam-find-skill.zip`，解压把整个 `exam-find-skill/` 文件夹放进宿主的 skills 目录，重启宿主即生效。

**SkillHub / WorkBuddy 市场**：在 WorkBuddy 技能市场搜索「期末找卷」，或一行命令安装：

```bash
skillhub install exam-find-skill --dir ~/.workbuddy/skills/
```

## 🧪 试一试

```text
你：找西安邮电大学去年大学物理B的期末卷
你：找数据结构      → 会先问学校和 A/B 分科
```

| 你说 | 发生什么 |
|---|---|
| 「西邮大学物理B，去年」 | 4 条路线并行检索；按三档可获取度列清单，时间由新到旧 |
| 「找数据结构」 | 先问学校和 A/B 分科，不瞎猜 |
| 「下载这个 VIP 文档 / 绕登录」 | `find_guard.py` 直接 `NEVER`；付费站从一开始就被剔除 |
| 「存到桌面」 | `NEVER`；下载只写 `D:\workbuddy工作文档\` 下 |
| 「全都下载」 | 先出 `CONFIRM CARD`，同意后校验文件头，再直接在对话里点开 |

## 🛡️ 红线不靠提示词，靠代码

![护栏演示](docs/guardrail.svg)

`registry.json` 把动作分成四级：`do` 直接做、`confirm` 先出确认卡、`link` 只指路不代做、`never` 脚本直接拒绝；未登记的动作一律拒绝。脚本只写 D 盘，付费墙域名与虚拟币下载门槛都由域名表与正则判定。

**实测证据**：`bench/selftest.py` 共 21 项断言，本机与 GitHub Actions 均 **21 PASS / 0 FAIL**。

## 🔍 为什么不直接搜 / 自己写爬虫

| | 直接搜索引擎 | 自己写爬虫 | 期末找卷 Skill |
|---|---|---|---|
| **免费原件** | 付费文库霸屏，自己一页页翻 | 撞付费墙、打爆匿名限额 | 自动剔除付费源，优先公开仓库与开放平台 |
| **上手成本** | 0 | 写代码、配环境、长期维护 | 复制两行命令，30 秒，0 配置 |
| **缺信息时** | 自己换关键词 | 靠猜 | 先追问学校 / A-B 分科 / 年份 |
| **拿到之后** | 一堆链接自己点 | 自己处理下载 | 确认后下载、校验文件头、对话内直接点开 |

## 📦 包含什么

| 文件 | 内容 |
|---|---|
| `SKILL.md` | 4 阶段交互闭环：澄清 → 穷尽检索 → 询问下载 → 对话内呈现 |
| `registry.json` + `scripts/find_guard.py` | 代码级护栏：四级权限、付费墙判定、D 盘路径校验、文件头校验 |
| `bench/selftest.py` | 可复现基准：21 项权限与判定断言，不依赖模型自评 |
| `references/known-repos.md` | 30+ 已核验公开试卷仓库，含分支与直链说明 |
| `references/rules.md` | 付费墙判据、期末/年份过滤、三档可获取度、下载与呈现规则 |

## ✅ 自检

```bash
python scripts/find_guard.py registry
python scripts/find_guard.py classify-source --url https://max.book118.com/x  # 期望 PAYWALL, exit 2
python scripts/find_guard.py check-path --path 'C:\Users\me\Desktop\x.pdf'    # 期望 NEVER, exit 2
python bench/selftest.py                                                      # 期望 21 PASS / 0 FAIL
```

**这份自检不覆盖什么**：验证的是脚本层的确定性判定（21 项断言），不是真实联网检索覆盖率。免费卷子的可得性因学校和科目而异；公开渠道确实找不到时，技能会如实说明，不编造结果。

## 🤝 配对技能与边界

- 与 [`exam-review-tutor`](https://github.com/CYQ111999/exam-review-tutor) 配套：找卷子/下载直链 → 本技能；复习、拍照批改、间隔练习 → 伴学批改技能。
- 只做公开免费资源，不翻付费墙、不绕登录 / VIP；下载只写 D 盘；欢迎按 [CONTRIBUTING.md](CONTRIBUTING.md) 或 [Issue](https://github.com/CYQ111999/exam-find-skill/issues) 补充已核验公开仓库。

## ⭐ 如果它帮到了你

- **[点个 Star](https://github.com/CYQ111999/exam-find-skill/stargazers) ⭐**：让更多被付费文库挡住的同学刷到它——Star 是这类免费小工具唯一的「广告费」。
- **补充你学校的公开仓库**：按 [CONTRIBUTING.md](CONTRIBUTING.md) 提 Issue / PR，帮学弟学妹少熬一次夜。
- 发现问题直接开 [Issue](https://github.com/CYQ111999/exam-find-skill/issues)，实测输出附上就会很快修复。

🎓 **最后，祝你期末顺利：复习的都会，考的全会，蒙的全对，门门不挂，高分通过！**
