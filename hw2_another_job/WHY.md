# Why some jobs are harder to hand over

Background for homework 2. Read it if you want to.

## Why programming was the easy case

AI is good at code partly because of what programmers built long before AI:

| What programmers have | What it does for you | In homework 1 |
|---|---|---|
| Tests | Tell you quickly that something is wrong | `python -m pytest` |
| Undo | Makes a mistake cheap | Paper money, git |
| Written instructions | Put what is in your head where the AI can read it | `AGENTS.md` |

Many jobs have weaker versions of these, or none. So the useful question is
rarely "Is the AI smart enough?" It is "What does this job have instead of
tests, undo and instructions?"

## What happens when something is missing

- **Nobody ran the check.** By November 2026 a public database listed 2,305 court
  decisions involving material that AI made up, such as cases that do not exist.
  Looking up a case takes a minute.
  https://law-tech.ai/knowledge/ai-hallucination-cases-court-2026-data/
- **Fast, but less stable.** Google's 2025 survey of nearly 5,000 technology
  workers linked AI use to delivering more software, and also to less stable
  software.
  https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- **Skills fade when you stop thinking.** Nearly 1,000 high school students in
  Turkey practiced math with or without GPT-4. With free use of it, practice
  scores were 48% higher. On the exam, without it, those students did 17% worse
  than students who never had it. A version with teacher-designed limits mostly
  avoided the harm. https://doi.org/10.1073/pnas.2422633122

## What goes wrong in code, by type

Even in the easy case, trouble has a shape. Look for the same shapes in the job
you pick.

| Type | What was found | Keep in mind |
|---|---|---|
| Wrong logic, missing error handling | In 470 open source pull requests, the ones written with AI had 75% more logic problems and nearly twice the gaps in error handling. [CodeRabbit, 2025](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) | The company sells code review |
| It piles up | Projects that adopted Cursor sped up for a while. Complexity and warnings rose and stayed, and later slowed them down. [He and others, 2026](https://arxiv.org/abs/2511.04427) | Open source projects only |
| One change reaches everything | An Amazon incident in March 2026 cost nearly 120,000 orders. An engineer had followed advice that an AI tool took from an outdated internal wiki. [CIO](https://www.cio.com/article/4143381/amazon-is-linking-site-hiccups-to-ai-efforts-2.html), [summary](https://vibegraveyard.ai/story/amazon-ai-code-retail-outages/) | Amazon says no AI-written code was involved |

The last one is about instructions as much as AI. An out-of-date page was
treated as true. Who keeps the written instructions current in the job you pick?
