# Architecture

```mermaid
flowchart LR
  you([You]) -- what you want --> skill[SKILL.md]
  skill --> agent([Agent])
  agent -- how --> done([Done])
```

The agent already knows the "how". The only component you have to supply is the arrow on the left.
