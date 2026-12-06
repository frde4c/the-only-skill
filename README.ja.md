<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="140" height="140" alt="the-only-skill: an empty box and a blinking cursor">
  </picture>
</p>

<h1 align="center">the-only-skill</h1>

<p align="center">
  <strong>で、何がしたいの？</strong>
</p>

<p align="center">
  <a href="https://github.com/frde4c/the-only-skill/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/the-only-skill/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/the-only-skill/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/the-only-skill?style=flat-square&color=6E6A64"></a>
  <a href="skills/the-only-skill/SKILL.md"><img alt="Skill: 1 line" src="https://img.shields.io/badge/skill-1_line-C8553D?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Dependencies: 0" src="https://img.shields.io/badge/dependencies-0-6E6A64?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-C8553D?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-6E6A64?style=flat-square"></a>
  <br>
  <a href="README.md">English</a> · <a href="README.ko.md">한국어</a> · <strong>日本語</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a>
</p>

---

エージェントが思いどおりに動くスキルです。本文をすべて公開します。

```markdown
Write what you want.
```

## 主な機能

- 指示は1行。業界最小です。
- 依存関係は0。こちらも業界最小です。
- あなたの好みを100%反映します。ただし、あなたが書く必要があります。

## しくみ

1. インストールする。
2. `SKILL.md` を開く。
3. したいことを書く。

以上。正直、1と2はやらなくても大丈夫です。全体の設計は [ARCHITECTURE.md](docs/ARCHITECTURE.md) にあります。

## なぜ必要なのか

ルールは、誰かが昔くだした判断を凍らせたものです。他人のスキルを入れると、その人が経験した事故とその人の好みが、あなたのエージェントの正解になります。入れるほど正解は増えて、あなたが本当にしたいことは見えなくなっていきます。

やり方はもうモデルが知っています。これからもっと上手くなるでしょう。最後までモデルが知らないのはひとつだけ、あなたが何をしたいか。それはどのマーケットでも売っていません。

正解はありません。全部好みで、その結果を引き受けるのはあなたです。だから他人の正解ではなく、あなたの好みを書いてください。

## よくある質問

**1行で足りますか？**
したいことが1行で書けないなら、まだ何がしたいか分かっていないということです。それはスキルでは解決しません。

**もっと長く書いてもいいですか？**
どうぞ。あなたのスキルですから。ただ、このリポジトリに PR で送ると CI が止めます。

**安全面は？**
取り返しのつかないことはスキルに書かず、権限とテストで防いでください。それは好みではなく柵なので。

**これも結局、他人のスキルでは？**
そうです。だから消して、あなたのを書いてください。

## インストール

```bash
claude plugin marketplace add frde4c/the-only-skill
claude plugin install the-only-skill@the-only-skill
```

あるいはファイルを自分で作ってください。実はそれが要点です。

## ライセンス

MIT
