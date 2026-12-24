# Agent Swarm for Opus 5.6

## ⚠️ WARNING: WILL BURN TOKENS

The build this comes from used **1.96 billion tokens in 25 hours**, about $1,100 at API list price. Its peak hour had 23 agents at once. On a paid plan, expect to hit your limits. On an API key, set a spending limit in the console first.

It only starts when you type its name. Claude never starts it by itself.

## What it does

One Claude Code conversation becomes the architect. It researches, writes the plan, splits the work so that every file has one owner, runs builders in parallel git worktrees, sends fresh agents to break the result, fixes what they find, merges and releases.

## Install

```bash
npx skills add wcgordon1/agent-swarm-for-opus-5.6 -g -a claude-code
```

Or by hand:

```bash
git clone https://github.com/wcgordon1/agent-swarm-for-opus-5.6.git
mkdir -p ~/.claude/skills
cp -R agent-swarm-for-opus-5.6/skills/agent-swarm-for-opus-5-6 ~/.claude/skills/
```

You need Claude Code with Opus 5.6, git, Python 3 and zsh. It was tried on macOS. Linux is untested.

## YOLO mode

It asks nothing and builds until it is done. It is new and has not been run from start to finish yet, so begin with something small. Open Claude Code in auto mode, in your project's folder:

```bash
claude --model claude-opus-5-6 --permission-mode auto
```

Then type:

```text
/agent-swarm-for-opus-5-6 yolo Build a booking site for my barbershop: services, open slots, confirmation email.
Beat: <a link to the best one you know>. deploy to: staging. deadline: 6 PM. cap: 300M tokens.
```

| It does without asking | It never does, and parks for you |
|---|---|
| Write files, install the free packages in the plan | Spend money or start a trial |
| Commit, branch, merge its own work on your computer | Change domains or DNS |
| Push, only to the remote and branch you name | Delete data or anything it did not make |
| Deploy, only to the place you name | Make something public or message people |
| Make every open product decision, and write it down | Touch passwords, keys, sign-ins or permission settings |

Parked items wait in `docs/STATUS.md` with the exact step left for you. The rest of the build goes on.

It stops when the plan is done, when only parked work is left, at your deadline, or near your token cap. The cap is an instruction to the architect, checked against local logs. It is not a hard limit, so set one with your provider too.

A skill cannot switch off Claude Code's own permission prompts. Auto mode is what the original build ran in: it approves routine work and blocks risky actions. Anthropic says to use `bypassPermissions` [only in a container or VM](https://code.claude.com/docs/en/permission-modes), and this skill does not need it.

## Normal mode

Leave out `yolo`. It researches, plans, shows you the plan in ten lines and waits for one go.

```text
/agent-swarm-for-opus-5-6 <what to build>
```

## Where the speed comes from

Not from more agents alone. In the original build, output tokens reached 9.6 times the one-builder rate and commits 6.3 times, but only while these held:

1. **Launch in bursts.** Eleven agents went out in one minute.
2. **Never let a list run out.** Builders carry 3 to 9 numbered pieces and get more before the last one. Empty lists had cost 24% of the long-lived builders' time.
3. **Find, then fix.** A wide burst of read-only reviewers feeds a burst of fixers who share no files.
4. **Light work runs wide, heavy work takes turns.** Reading and critique barely touch your computer. Builds and browsers wait in a queue.
5. **Release on a quick check.** Full suites run beside the releases, not in front of them.

Averaged over the whole day it was 4.6 times the commits, and 1.5 times the lines merged. [EVIDENCE.md](EVIDENCE.md) has the count, what went wrong, and what is not proven.

## When not to use it

One bug, one feature, or steps that each need the one before. The skill says so and does the work alone.

## What is inside

| Path | Holds |
|---|---|
| [`SKILL.md`](skills/agent-swarm-for-opus-5-6/SKILL.md) | The architect's instructions |
| [`references/assignments.md`](skills/agent-swarm-for-opus-5-6/references/assignments.md) | The forms for researchers, builders, finders, fact checkers and fixers |
| [`assets/project/`](skills/agent-swarm-for-opus-5-6/assets/project) | Templates for the plan, contracts, quality bar, team briefing and status |
| [`scripts/init.sh`](skills/agent-swarm-for-opus-5-6/scripts/init.sh) | Adds those files to a project and overwrites nothing |
| [`scripts/turn.sh`](skills/agent-swarm-for-opus-5-6/scripts/turn.sh) | The queue for heavy commands |
| [`scripts/swarm-stats.py`](skills/agent-swarm-for-opus-5-6/scripts/swarm-stats.py) | Who is idle, and how many tokens have burned. Reads local logs, sends nothing |

To stop a run, press `Esc` and tell it to stop all agents.

## License

[MIT](LICENSE)
