<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="140" height="140" alt="the-only-skill: an empty box and a blinking cursor">
  </picture>
</p>

<h1 align="center">the-only-skill</h1>

<p align="center">
  <strong>所以，你到底想要什麼？</strong>
</p>

<p align="center">
  <a href="https://github.com/frde4c/the-only-skill/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/the-only-skill/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/the-only-skill/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/the-only-skill?style=flat-square&color=6E6A64"></a>
  <a href="skills/the-only-skill/SKILL.md"><img alt="Skill: 1 line" src="https://img.shields.io/badge/skill-1_line-C8553D?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Dependencies: 0" src="https://img.shields.io/badge/dependencies-0-6E6A64?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-C8553D?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-6E6A64?style=flat-square"></a>
  <br>
  <a href="README.md">English</a> · <a href="README.ko.md">한국어</a> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <strong>繁體中文</strong>
</p>

---

讓你的代理完全照你的意思做事的技能。全文公開如下：

```markdown
Write what you want.
```

## 主要功能

- 指令 1 行。業界最少。
- 相依套件 0 個。同樣業界最少。
- 100% 反映你的品味。前提是你得自己寫。

## 運作原理

1. 安裝。
2. 打開 `SKILL.md`。
3. 寫下你想要的。

完了。老實說，第 1 步和第 2 步可以不做。完整設計見 [ARCHITECTURE.md](docs/ARCHITECTURE.md)。

## 為什麼需要它

規則是某人以前做過的決定，被凍住了。裝上別人的技能，那個人踩過的坑和他的品味，就成了你代理的標準答案。裝得越多，標準答案越多，你真正想要的就越看不見。

怎麼做，模型已經知道了，而且會越來越擅長。模型自己永遠不會知道的只有一件事：你想要什麼。這在任何市集都買不到。

沒有標準答案。一切都是品味，結果由你承擔。所以寫下你的品味，而不是別人的答案。

## 常見問題

**一行夠嗎？**
如果你想要的東西一行寫不下，代表你還不知道自己想要什麼。這不是技能能解決的。

**可以寫長一點嗎？**
當然，那是你的技能。不過發 PR 到這個儲存庫的話，CI 會擋下來。

**那安全呢？**
不可逆的事別寫進技能，用權限和測試擋住。那不是品味，是圍欄。

**這不也是別人寫的技能嗎？**
對。所以刪掉它，寫你自己的。

## 安裝

```bash
claude plugin marketplace add frde4c/the-only-skill
claude plugin install the-only-skill@the-only-skill
```

或者乾脆自己建這個檔案。其實這才是重點。

## 授權

MIT
