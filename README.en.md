# Exam Find Skill

**"Find my school's final exam papers — but skip the paywalls." How does an AI agent find free originals when search engines rank paid document sites first?**

> Find free public past final exam papers by **school + subject**. Your AI does the searching using its own web and GitHub tools — no API key, no crawler to maintain, no paywall bypass.

[![GitHub stars](https://img.shields.io/github/stars/CYQ111999/exam-find-skill?style=flat-square&color=e3b341)](https://github.com/CYQ111999/exam-find-skill/stargazers)
[![Release](https://img.shields.io/badge/release-v1.2.0-00b894?style=flat-square)](https://github.com/CYQ111999/exam-find-skill/releases)
[![CI](https://github.com/CYQ111999/exam-find-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/CYQ111999/exam-find-skill/actions/workflows/ci.yml)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6a4ce2)](SKILL.md)
[![License](https://img.shields.io/badge/license-MIT-2a78d6)](LICENSE)
[![Guardrail](https://img.shields.io/badge/guardrail-registry%20%2B%20script-00b894)](registry.json)
[![Verified repos](https://img.shields.io/badge/verified%20repos-30%2B-00b894)](references/known-repos.md)
[![No API key](https://img.shields.io/badge/api--key-none-ff9f43)](SKILL.md)
[![简体中文](https://img.shields.io/badge/简体中文-README-2a78d6)](README.md)

**Design basis**: the finding from `lynote-ai/ai-study-agent` — prompt-only rules do not hold. Free-only and D-drive-only are enforced by a script, so "never bypass a paywall, never write to C drive, never fabricate" actually sticks.

![Success path](docs/demo.svg)
![Guardrail demo](docs/guardrail.svg)

## Why a Skill, not another scraper

Search engines rank paid document sites (book118, renrendoc, Baidu Wenku, CSDN downloads) at the top; free originals are not SEO-optimized, so a crawler mostly hits paywalls and burns GitHub's anonymous rate limit. This skill instead hands your AI **the domain knowledge** — 30+ verified public repo index, paywall/term/year rules, direct-link patterns — and lets the AI's own browser, web search and GitHub token do the retrieval.

```
say "find XUPT Data Structures last year"
  → clarify only if needed (school / A-B variant / year)
  → 4 routes: own-school repo → open-platform PDF → cross-school fallback → image papers
  → verify each link, exclude paywalls, list with tier badges
  → ask before downloading, then present files right in chat
```

## What it includes

| File | Content |
|---|---|
| `SKILL.md` | 4-stage interaction loop: clarify → exhaustive search → ask & download → present in chat |
| `registry.json` + `scripts/find_guard.py` | Code-enforced guardrail: four levels `do`/`confirm`/`link`/`never`, paywall/domain check, D-drive path check, download file-header check |
| `bench/selftest.py` | Reproducible benchmark: 21 assertions on permissions and checks, no LLM self-grading |
| `references/known-repos.md` | 30+ verified public exam repos (~20 universities, thousands of papers), branch + direct-link notes |
| `references/rules.md` | Paywall criteria, final-exam / year filtering, 3-tier availability, download & presentation rules |

## Install

```text
/plugin marketplace add CYQ111999/exam-find-skill
/plugin install exam-find-skill
```

Or grab `exam-find-skill.zip` from [Releases](https://github.com/CYQ111999/exam-find-skill/releases/latest) and copy this directory into your host's skills folder. No API key, no configuration — only `python3` (standard library, zero dependencies).

**SkillHub / WorkBuddy marketplace** — search "期末找卷" (Exam Find) or install with one command:

```bash
skillhub install exam-find-skill --dir ~/.workbuddy/skills/
```

## Try it

```text
You: find XUPT last year's University Physics B exam
You: find Data Structures          → asks which school and which variant first
```

Searches only public free sources. When your own school has no paper for a subject, it falls back to the same subject at other schools and **labels the real school**. Never fabricates results.

| You say | What happens |
|---|---|
| "XUPT University Physics B, last year" | 4 routes run; found papers listed with tier badges, newest first |
| "Find Data Structures" | Asks which school and which variant first — no guessing |
| "Download this VIP doc / bypass login" | `NEVER` from `find_guard.py`; paywall sites are excluded outright |
| "Save it to my Desktop" | `NEVER`; downloads only go under `D:\workbuddy工作文档\` |
| "Download them all" | `CONFIRM CARD` first, then verified files presented right in chat |

## Companion skill

Pairs with [`exam-review-tutor`](https://github.com/CYQ111999/exam-review-tutor): finding papers → `exam-find-skill`; studying, grading and spaced review → `exam-review-tutor`.

## Boundaries

Public free resources only; no paywall bypass, no login/VIP circumvention. Downloads stay on your D drive. Community contributions of verified public repos are welcome — see `CONTRIBUTING.md`.

## Self-check

```bash
python scripts/find_guard.py registry
python scripts/find_guard.py classify-source --url https://max.book118.com/x  # expect PAYWALL, exit 2
python scripts/find_guard.py check-path --path 'C:\Users\me\Desktop\x.pdf'    # expect NEVER, exit 2
python bench/selftest.py                                                      # expect 21 PASS / 0 FAIL
```

## What this does not show

The self-test checks the script's deterministic checks (21 assertions), not live search coverage. Free paper availability varies by school and subject; when nothing public is found, the skill says so rather than fabricating.

---

⭐ **If it helps you find your papers, [give it a star](https://github.com/CYQ111999/exam-find-skill/stargazers) — and good luck on your finals!**
