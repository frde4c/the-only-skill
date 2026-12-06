<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="140" height="140" alt="the-only-skill: an empty box and a blinking cursor">
  </picture>
</p>

<h1 align="center">the-only-skill</h1>

<p align="center">
  <strong>그래서, 원하는 게 뭡니까?</strong>
</p>

<p align="center">
  <a href="https://github.com/frde4c/the-only-skill/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/the-only-skill/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/the-only-skill/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/the-only-skill?style=flat-square&color=6E6A64"></a>
  <a href="skills/the-only-skill/SKILL.md"><img alt="Skill: 1 line" src="https://img.shields.io/badge/skill-1_line-C8553D?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Dependencies: 0" src="https://img.shields.io/badge/dependencies-0-6E6A64?style=flat-square"></a>
  <a href=".claude-plugin/plugin.json"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-C8553D?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-6E6A64?style=flat-square"></a>
  <br>
  <a href="README.md">English</a> · <strong>한국어</strong> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a>
</p>

---

에이전트가 원하는 대로 정확히 일하게 만드는 스킬입니다. 본문 전체를 공개합니다.

```markdown
Write what you want.
```

## 주요 기능

- 지시 1줄. 업계 최소입니다.
- 의존성 0개. 역시 업계 최소입니다.
- 당신의 취향을 100% 반영합니다. 단, 당신이 적어야 합니다.

## 작동 원리

1. 설치합니다.
2. `SKILL.md`를 엽니다.
3. 원하는 것을 적습니다.

끝입니다. 사실 1번과 2번은 안 해도 됩니다. 전체 설계는 [ARCHITECTURE.md](docs/ARCHITECTURE.md)에 있습니다.

## 왜 이게 필요한가

룰은 누군가 예전에 내린 결정을 얼려 둔 것입니다. 남이 만든 스킬을 깔면 그 사람이 겪은 사고와 그 사람의 취향이 당신 에이전트의 정답이 됩니다. 많이 깔수록 정답은 늘어나고, 당신이 원하는 것은 점점 안 보입니다.

어떻게 하는지는 모델이 이미 압니다. 앞으로 더 잘 알게 될 것입니다. 모델이 끝까지 모르는 것은 하나, 당신이 무엇을 원하는지입니다. 그건 어느 마켓에서도 팔지 않습니다.

정답은 없습니다. 결국 다 취향이고, 그 결과는 당신이 집니다. 그러니 남의 정답 말고 당신의 취향을 적으십시오.

## 자주 묻는 질문

**한 줄로 충분합니까?**
원하는 것이 한 줄로 안 써진다면, 아직 무엇을 원하는지 모르는 것입니다. 그건 스킬로 해결되지 않습니다.

**더 길게 써도 됩니까?**
됩니다. 당신의 스킬이기 때문입니다. 다만 이 저장소에 PR로 보내면 CI가 막습니다.

**안전은 어떻게 합니까?**
되돌릴 수 없는 일은 스킬에 적지 말고 권한과 테스트로 막으십시오. 그건 취향이 아니라 울타리입니다.

**이것도 결국 남이 만든 스킬 아닙니까?**
맞습니다. 그러니 지우고 당신의 것을 적으십시오.

## 설치

```bash
claude plugin marketplace add frde4c/the-only-skill
claude plugin install the-only-skill@the-only-skill
```

아니면 파일을 직접 만드십시오. 사실 그게 요점입니다.

## 라이선스

MIT
