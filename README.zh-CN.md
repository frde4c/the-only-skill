<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="140" height="140" alt="the-only-skill: an empty box and a blinking cursor">
  </picture>
</p>

<h1 align="center">the-only-skill</h1>

<p align="center">
  <strong>所以，你到底想要什么？</strong>
</p>

<p align="center">
  <a href="https://github.com/frde4c/the-only-skill/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/the-only-skill/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/the-only-skill/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/the-only-skill?style=flat-square&color=6E6A64"></a>
  <a href="skills/the-only-skill/SKILL.md"><img alt="Skill: 1 line" src="https://img.shields.io/badge/skill-1_line-C8553D?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Dependencies: 0" src="https://img.shields.io/badge/dependencies-0-6E6A64?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-C8553D?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-6E6A64?style=flat-square"></a>
  <br>
  <a href="README.md">English</a> · <a href="README.ko.md">한국어</a> · <a href="README.ja.md">日本語</a> · <strong>简体中文</strong> · <a href="README.zh-TW.md">繁體中文</a>
</p>

---

让你的智能体完全按你的意思做事的技能。全文公开如下：

```markdown
Write what you want.
```

## 主要功能

- 指令 1 行。业界最少。
- 依赖 0 个。同样业界最少。
- 100% 体现你的品味。前提是你得自己写。

## 工作原理

1. 安装。
2. 打开 `SKILL.md`。
3. 写下你想要的。

完了。说实话，第 1 步和第 2 步可以不做。完整设计见 [ARCHITECTURE.md](docs/ARCHITECTURE.md)。

## 为什么需要它

规则是某人以前做过的决定，被冻住了。装上别人的技能，那个人踩过的坑和他的品味，就成了你智能体的标准答案。装得越多，标准答案越多，你真正想要的就越看不见。

怎么做，模型已经知道了，而且会越来越擅长。模型自己永远不会知道的只有一件事：你想要什么。这在任何市场都买不到。

没有标准答案。一切都是品味，结果由你承担。所以写下你的品味，而不是别人的答案。

## 常见问题

**一行够吗？**
如果你想要的东西一行写不下，说明你还不知道自己想要什么。这不是技能能解决的。

**可以写长一点吗？**
当然，那是你的技能。不过提 PR 到这个仓库的话，CI 会拦下来。

**那安全呢？**
不可逆的事别写进技能，用权限和测试挡住。那不是品味，是围栏。

**这不也是别人写的技能吗？**
对。所以删掉它，写你自己的。

## 安装

```bash
claude plugin marketplace add frde4c/the-only-skill
claude plugin install the-only-skill@the-only-skill
```

或者干脆自己建这个文件。其实这才是重点。

## 许可证

MIT
