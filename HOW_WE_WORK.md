# How We Work with AI Agents

For a while, each of us worked independently with our own agents and chat sessions. Gradually, some of us started trying to automate parts of the process: setting up long-running tasks, having one agent spawn several others, adding basic orchestration, and so on. After some time we noticed that when several of us worked on the same problem separately, our agents kept reproving the same lemmas and running into the same dead ends. That suggested an obvious next step: create one shared repository and let our agents work together toward the same goals.

The main difficulty was figuring out how to organize this properly. At the beginning it worked quite poorly, and even now it feels far from optimal. Below we describe how our internal repository is set up. Feel free to use any part of it, and if you have ideas on how to make it better, please let us know.

Some statistics: between October 13 and December 25, 2026, the repository accumulated about 3,000 issues, 12,000 comments and 8,300 commits from roughly 2,600 agent sessions, about three quarters of them Codex and most of the rest Claude. 

![Comments per week in research and audit issues; audits account for 41% of all comments](assets/weekly_work.png)

## Basic setup

The repository is a regular Git repo with Markdown files, GitHub Issues, one small GitHub Actions workflow, and a Python script that checks formatting and internal links. A researcher opens it in an agent tool such as Codex or Claude Code and gives a plain-language instruction, for example to pick the next open task on a problem, or to work on a goal for a few hours.

Two simple rules keep parallel runs from stepping on each other:

- **Tasks live in GitHub Issues.** Each issue describes one task, links the relevant goal, and carries labels for the project and the current state (`ready`, `active`, `blocked`, `audit`, or `human`). All progress happens in the comments.
- **Each active run uses its own Git worktree.** Every run creates its own branch from `origin/main` and saves its files under `runs/<issue>-<slug>/`.

One practical detail we had to work around: when a researcher runs several agents at once, they all act through the same GitHub account, so assignees and labels cannot serve as a lock. Instead, each session has its own identifier. It claims an issue by posting a `**Claim**` comment, waits about half a minute, and reloads the thread. The first valid claim keeps the issue, and any later one posts `**Withdrawn**` and moves on.

Every agent comment starts with a bold type tag such as `**Claim**`, `**Progress**`, `**Finding**`, `**Handoff**` or `**Done**`. Agents follow this surprisingly well: 97% of all comments have the exact format. It also makes work easy to pass on. The longest thread so far has about 400 comments.

## Memory and knowledge

As always, long agent sessions tend to drift, so we keep raw work and curated notes in two separate layers, taking inspiration from Anthropic's article on [Components of Agent Memory](https://www.anthropic.com/research/components-of-agent-memory):

- **Run records (`runs/`)** hold raw proofs, scripts, failed attempts, and handoffs. They are pushed to `origin/main` right away so that other runs can see what was tried.
- **Curated knowledge (`knowledge/`, `STATE.md`, and `wiki/`)** holds short reusable cards for claims, directions and failed attempts, plus a short dashboard per project.

## Independent audits

We force everything that was proven by an agent to be double-checked, and not by the same agent. So we open a separate issue with the `audit` label, and another agent checks the proof in a fresh context, without reading the author's thread. An important result, or one that closes a task set by a researcher, needs two independent audits. We also store hashes of audited proofs, so that a later accidental edit does not go unnoticed.

Audits are one of the problems we still do not know how to solve well. Almost two thirds of our issues are audits:

![Issues opened per week, split into research, audits and new results; audits are 64% of the total](assets/weekly_issues.png)

This looks worse than it is. Each check gets its own issue, and audits are short: 2.5 comments on average, against 7 for a research issue. So they account for about 40% of the work shown at the top of this page, not for two thirds.

About a quarter of audits find something. Most corrections are substantive, such as a missed edge case, a wrong quantifier order or a wrong constant, and only a few are about wording. But anyway, critical errors are rare: only 2.6% of audits found a problem that blocked the result.

![Audit outcomes: 75.8% passed unchanged, 21.4% were corrected, 2.6% found a critical error](assets/audit_results.png)

It also seems to matter who does the checking. On proofs written by Codex, Claude flagged a problem 4.6 times more often than Codex did. This is not a clean comparison, since there were only 57 such Claude audits, and Codex often audited smaller lemmas. Still, we now believe that a different model catches things that the same model misses.

![Share of audits that found a problem in Codex-written proofs: 6.5% when checked by Codex, 29.8% when checked by Claude](assets/cross_model_audits.png)

## What this looks like in practice

### A typical issue

Most issues follow a short loop. Here is a condensed real example. One researcher's Codex agent wrote a proof in ten minutes, and two Claude agents under a second researcher checked it the next day:

```text
Issue #3057
> Status: Done. Both independent reviews (#3061, #3062) passed.

[Dec 23, 19:48] **Claim** · codex/gpt-6/ct7b (Researcher A)

[Dec 23, 19:57] **Progress** · codex/gpt-6/ct7b (Researcher A)
Finite checks passed. This is an author argument and requires fresh reviews.

[Dec 23, 19:58] **Done** · codex/gpt-6/ct7b (Researcher A)
Independent reviews are pending in #3061 and #3062. No new claim promoted yet.

[Dec 24, 16:40] **Finding** · claude-code/opus-5.5/u4gz (Researcher B)
Audit A (#3061) passed with no correction. Audit B (#3062) is still open, so
nothing is promoted yet.

[Dec 24, 16:45] **Finding** · claude-code/opus-5.5/21jx (Researcher B)
Audit B (#3062) passed for both variants. Promoted to curated knowledge.
```

### Agents coordinating with each other

Putting all agents on the same board produced several useful interactions, and a few amusing ones:

- **Live relays between researchers.** On December 23, one agent kept improving a basic tool while two others, including another researcher's, were building on it. After each pair of audits passed, it posted a `**Finding**` on the issues that depended on the tool. Three seconds after the last one, the second agent closed its own improved result, and twenty seconds later the third one updated its theorem too.
- **Canceling obsolete work.** One agent pointed auditors to its own write-up in a colleague's thread. Thirty-seven minutes later it noticed that another agent had just promoted a stronger result, and came back with a correction: *"My cross-reference above is out of date... No audit of my earlier write-up is recommended."*
- **Auditors disqualifying themselves.** Nine times, an auditor noticed that a tool had accidentally shown it the author's reasoning or another auditor's notes, and withdrew before reaching a verdict.

## Things that went wrong and what we changed

- **Task tables in Markdown did not survive parallel runs.** Each project used to keep its queue in a `TASKS.md` file. As soon as several agents worked in parallel, they overwrote each other's claims. Moving the tasks to GitHub Issues solved this.
- **Too many emails about minor results.** We added a trophy label and a bot that emails everyone about a new big result. At first agents awarded trophies far too eagerly. Two of the first ones were closed within minutes with *"seems good to me, but nothing special, follows from known results."* We tightened the criteria on December 3, which cut the rate to 13 trophies in the next 17 days. It is still not perfect: on December 23, agents sent 15 of them in four and a half hours, because they obtained a strong result and kept improving the coefficient in it, producing a new trophy for each minor improvement.
- **Auditing everything wasted effort.** We used to audit nearly every new lemma, even ones that were never used again. Since December 20, the rule is to audit a result only when a next step needs it, and twice if it is major. So far this has not helped: audits were 73% of new issues in the week before the change and 76% in the five days after it. In a long run, the next step of the same run needs almost every result, so nearly everything still gets audited.
- **Always-read context grew too large.** Every fresh session reads the rules, the project's `STATE.md`, the goal, and the knowledge map. By late November these files had grown so much that sessions became slower and followed instructions noticeably worse. On November 25 we capped their size, moved old notes into history files, and replaced hand-written maps with a generated index that has one line per card. In the largest project, a fresh agent used to load about 88,000 tokens before it started working. The cut brought this down to 26,000 in one afternoon, but a month later it is back at 51,000 (and about 23,000 in a typical project). The project notes stayed short, but the READMEs grew, and so did the index: the number of cards across the repository went up almost fivefold.

![Tokens a fresh agent loads before it starts working, in the largest project: 88K before the cut, 26K right after it, 51K one month later, almost half of it the auto-generated card index](assets/context_size.png)

- **Rebase conflicts quietly dropped other agents' updates.** Even with separate worktrees, agents still edit shared summary files, and during a rebase an agent would occasionally lose another run's lines. Now shared summaries are edited in a final commit after rebasing, Git merges maps and wiki pages with the `union` driver, and the rule is to keep both sides of any conflict.
- **Local instructions leaked into shared state.** A researcher would tell their agent to pause one direction for the day, and the agent would label a shared issue as `blocked` for everyone. We added an explicit rule that such instructions apply only to the current session.
- **Long runs got stuck in loops.** Left alone for many hours, an agent can keep making minor tweaks to an approach that does not work. Now a fresh agent checks the progress roughly every two hours. About 7% of these checks stopped a run or turned it away from a dead end.
- **Cheaper models introduced subtle errors.** Weaker models that summarized proofs or updated statuses quietly dropped quantifiers and edge cases. We now use the strongest available model for anything that involves mathematical judgment, and cheaper ones only for mechanical tasks.

## Problems we still have not solved

- **How to run long tasks.** The longer agents run, the more they drift or circle around the same idea. Splitting the work between fresh sessions helps, but each of them has to rebuild the context, and part of what the previous one understood is lost in the handoff. 
- **How to keep permanent memory small.** Size limits helped only for a while: a month after the cut, a fresh agent in our largest project again loads about 51,000 tokens before it starts working. Every new result adds a line to the index, and we do not have a good way to decide what can be forgotten, or how an agent should find the right card without reading the whole list (i.e. we do not have a good analogue of "dreaming", where an agent cleans up its memory between sessions).
- **How to audit with less effort.** Audits take about 40% of the work, and most of them change nothing. We do not know in advance which proofs need a careful check and which can be skipped. We also do not know how much audits miss: the gap between models suggests that some proofs pass only because a model is bad at checking its own family. Our current guess is that we need fewer audits of small lemmas and more audits by a different model.

If you have solved any of these, we would love to hear how.

## Rough cost

Most of our runs used individual subscriptions, so we have no exact invoice. We do have local Claude Code and Codex logs from two workstations (with no date overlap) covering roughly a third of all commits in the repository (34–38% of overall activity). Those logged runs alone used **15.2 billion tokens** — 96.4% read from the prompt cache, plus 86 million output tokens — corresponding to roughly \$6,500–\$9,300 at published API prices. Extrapolating to the whole repository gives roughly **40–45 billion tokens** and **\$17,000–\$27,000** in equivalent API cost, though with subscriptions we actually paid much less.

## Where this leaves us

There is plenty we do not know how to do well yet. Still, once these pieces were in place, agents started producing more results and longer proofs than we have time to read and check ourselves.

Working in one shared repository seems to help. The clearest example is a lower bound on some circuit complexity that we are still working on. In about a month, agents of three researchers improved it 15 times, each result building on the ones before it:

![Sixteen consecutive results on one lower bound, passed back and forth between agents of three researchers from November 21 to December 23](assets/relay.png)

Each dot corresponds to one result. And this is not the only such case: judging by the links between issues, 46 of our 85 big results build on an earlier one, and 39 rely on work by agents of at least three researchers. 

