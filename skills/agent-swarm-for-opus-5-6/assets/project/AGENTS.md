# <Project>

<What it is, for whom, and the one quality that beats all others. Two sentences.>

## Read first

1. `docs/TEAM.md`
2. `docs/PLAN.md`
3. `docs/CONTRACTS.md`
4. `docs/BAR.md` for anything that is seen

## Rules

- <Safety, privacy and legal lines that hold whatever happens>
- <Allowed dependencies. Anything new needs the architect's yes>
- <Words and design rules>
- Claim only what was tried. Say "not tried on <device>" where that is true.

## Commands

| Command | Does |
|---|---|
| `<check>` | Types, lint, unit tests, build |
| `<end-to-end tests>` | |
| `<smoke>` | Checks the running or live product in under a minute |
| `<release>` | |
| `scripts/turn.sh <lane> <command>` | One heavy command per lane at a time. Lanes: `check`, `browser`, `look` |

## Git

- Builders commit every working step to their own branch and hand back the commit.
- Only the architect pushes, merges, deploys and edits `docs/`. Researchers add files to `docs/research/`.
