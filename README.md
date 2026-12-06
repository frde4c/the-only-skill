<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="140" height="140" alt="the-only-skill: an empty box and a blinking cursor">
  </picture>
</p>

<h1 align="center">the-only-skill</h1>

<p align="center">
  <strong>So what do you want?</strong>
</p>

<p align="center">
  <a href="https://github.com/frde4c/the-only-skill/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/the-only-skill/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/the-only-skill/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/the-only-skill?style=flat-square&color=6E6A64"></a>
  <a href="skills/the-only-skill/SKILL.md"><img alt="Skill: 1 line" src="https://img.shields.io/badge/skill-1_line-C8553D?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Dependencies: 0" src="https://img.shields.io/badge/dependencies-0-6E6A64?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-C8553D?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-6E6A64?style=flat-square"></a>
  <br>
  <strong>English</strong> · <a href="README.ko.md">한국어</a> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a>
</p>

---

The skill that makes your agent do exactly what you want. Full source below:

```markdown
Write what you want.
```

## Features

- 1 line of instruction. Industry-leading.
- 0 dependencies. Also industry-leading.
- Reflects 100% of your taste. You have to write it, though.

## How it works

1. Install it.
2. Open `SKILL.md`.
3. Write what you want.

That's it. Honestly, you can skip steps 1 and 2. The full design is in [ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Why

A rule is a decision someone made once, frozen. Install someone else's skill and their old incidents and their taste become your agent's right answers. The more you install, the more right answers you have, and the harder it gets to see what you actually want.

The model already knows how, and it keeps getting better at it. The one thing it will never know on its own is what you want. No marketplace sells that.

There is no right answer. It's all taste, and you're the one who lives with the result. So write down your taste, not someone else's answers.

## FAQ

**Is one line enough?**
If what you want doesn't fit in one line, you don't know what you want yet. No skill fixes that.

**Can I write more?**
Sure. It's your skill. Send it here as a PR, though, and CI will stop you.

**What about safety?**
Don't put irreversible things in a skill. Block them with permissions and tests. That's not taste, that's a fence.

**Isn't this just someone else's skill, too?**
Yes. So delete it and write yours.

## Install

```bash
claude plugin marketplace add frde4c/the-only-skill
claude plugin install the-only-skill@the-only-skill
```

Or just make the file yourself. That's sort of the point.

## License

MIT
