# Evidence

Everything in the skill comes from one real build: a private web app, made with Claude Code and Opus 5.6 on one Mac (8 cores, 16 GB) on December 23 and 24, 2026. The numbers below were counted from its git history and Claude Code's own logs.

It is one project, not a controlled experiment. The work changed from phase to phase, so read the ratios as what happened, not as a promise.

## Same project, two ways of working

| | One builder at a time, full report and review for each phase | Swarm, whole day | Swarm, last 2.6 hours |
|---|---|---|---|
| Hours | 10.5 | 9.3 | 2.6 |
| Commits per hour, without merges | 7.3 | 33.4 (4.6x) | 46.2 (6.3x) |
| Output tokens per hour | 198K | 940K (4.7x) | 1,906K (9.6x) |

The best single hour had 80 commits, 11 times the serial rate.

Releases went from 5 phases in 10.5 hours to 14 small releases in 4 hours and 4 minutes.

**What did not grow tenfold:** lines merged into main. That went from about 2,400 an hour to about 3,700 an hour, or 1.5x. Swarm commits and releases are smaller, and most of the last 90 minutes was a redesign that had not been released when this was counted.

## What made the fast stretch fast

1. 11 read-only agents were launched in one minute, each with one narrow question. Three judges followed 7 minutes later, when the pictures they needed were ready.
2. Their findings became 8 lists, one for each set of files.
3. 8 builders and fixers, each in its own worktree with 3 to 9 numbered pieces, started within 8 minutes of each other.
4. 9 designers, critics and bug hunters followed half an hour later, again in one minute.

At the peak, 23 agents were active within the same five minutes.

## What slowed the rest

**Empty lists.** The five long-lived builders were told to report and go on without waiting, and they did, until their lists ran out. Then they sat idle: 602 of 2,515 minutes, or 24%, with single gaps of 101, 104 and 128 minutes. The builder who kept getting new pieces was idle for 2%. The 8 builders of the fast stretch were idle for 7%.

**Waiting for full test suites.** Nothing was released between 8:14 AM and 12:10 PM, mostly because the architect held the build for a full browser run on an overloaded computer. Then the gate became check, deploy, smoke test, and 14 releases followed.

**One computer.** Agents ran 810 commands through the queue and spent 855 minutes in it, waiting and running together. The load average passed 260 once, when memory ran out. Tests failed falsely until they were repeated alone.

"Refill before empty" is the skill's answer to the first point. The idle time is measured. That refilling cures it over a whole day is a conclusion, not a measurement.

## What it burned

| | Agents | Tokens | At API list price |
|---|---|---|---|
| Whole project, 25 hours | 81 | 1.96 billion | about $1,100 |
| The swarm conversation alone, 10 hours | 56 | 1.53 billion | about $840 |

95% of the tokens were cache reads. The build ran on a paid plan, so nobody was billed this amount. It shows the size. Prices are those of Opus 5.6 on December 24, 2026: $4 input, $20 output, $5 to $8 cache write and $0.20 cache read for each million tokens ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)).

## How much it asked

Every conversation ran in Claude Code's auto mode. The architect never opened a question dialog. It put the few choices it wanted from the owner, such as which icon, into its updates and kept building meanwhile. A built-in safety check refused ten risky delete commands, and auto mode's classifier refused one action.

## What others measured

- Google Research: a central coordinator did 80.9% better than a single agent on a parallel finance task. On a sequential planning task, every multi-agent variant did 39 to 70% worse ([source](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)).
- CooperBench: coding agents working together had on average a 30% lower success rate than one agent doing both tasks ([source](https://arxiv.org/abs/2601.13295)).

That is why the skill starts by asking whether the work splits at all, and why every file has one owner.

## Lessons

| What happened | The rule it made |
|---|---|
| Builders ran out of pieces while the architect watched tests | Refill before empty, on every wake-up |
| The main view had its own judge from the first wave. The buttons had none, and the owner turned them down twice | Controls belong in the seam and in the judge's scenes |
| A step that cost money was named only inside the plan | Money is always the owner's, named in plain words first |
| A left and right swap passed every test | Test mirrored and swapped faults |
| Fifteen commands waited for one browser, and chance picked the next | A queue in order |
| Every feature passed its own tests. A reviewer who followed them being used together found two safety faults | A reviewer for combinations |
| New direction went into a file that "wins over" five others | Rewrite the plan in place |
| Two agents wrote to the same log file and emptied each other's results | Log files named by area |
| The architect's conversation was compacted 18 times in one day and carried on | State in the repo |

## Not proven

- Any kind of project other than a web app.
- Linux and Windows. The queue script was tried on macOS only.
- A swarm on any model other than Opus 5.6.
- This skill from start to finish. Its scripts and the install were tested, and its instructions were checked on paper. The build above used the method before it was a skill.
- YOLO mode. Nobody has run it end to end yet. The build above had an owner who answered now and then.
