---
layout: post
title: "Software Engineering in the AI Era (Part 3): Working With AI Like a Software Engineer"
subtitle: "A four-step human-in-the-loop workflow that replaces vibe coding with engineering discipline"
excerpt: "Part 3 of my UKH Software Engineering Design guest lecture: Docs-First specs, Mermaid and SKILL.md blueprints, separating Coding and QA agents with two human gates, and the Sizing Rule."
date: 2026-12-17 10:00:00 +0300
background: '/img/posts/2026-12-17-software-engineering-in-the-ai-era-part-3-working-with-ai/background.svg'
categories: [AI, Software Engineering]
author: "Dr. Polla Fattah"
---

*This is Part 3 of a three-part series from my December 15, 2026 guest lecture in Software Engineering Design at the University of Kurdistan Hewler (UKH). Catch up on [Part 1: The Job Market]({% post_url 2026-12-15-software-engineering-in-the-ai-era-part-1-the-job-market %}) and [Part 2: Engineering Past Day 14]({% post_url 2026-12-16-software-engineering-in-the-ai-era-part-2-engineering-past-day-14 %}).*

The last part of my UKH lecture was the most hands-on: **stop treating AI like magic autocomplete.** Treat it like a fast, literal junior team that needs written contracts, clear boundaries, and independent review.

**Vibe coding** lets AI guess edge cases and architecture, pastes errors back without understanding why they happened, and trusts code simply because ten sample rows worked. An **engineered workflow** replaces that guesswork with four concrete habits.

## 1. Docs-First: Written Contracts Before Anyone Prompts

The cheapest bug you will ever fix is a wrong sentence in Markdown. Before asking an agent to touch code, write a short one-page specification covering:

- **Bounded context:** AI forgets unstated intent across sessions. One concise Markdown spec inside `docs/` replaces twenty messy chat turns with a single source of truth.
- **Explicit Non-Goals:** Without clear walls, AI invents extra features and bloated abstractions. Writing down what *not* to build keeps the output tightly scoped.
- **Objective acceptance criteria:** Specs turn testing from guesswork into clear contract checks. Fixing a bad assumption in a spec takes 30 seconds; fixing it after 1,500 lines of migrations and UI costs hours.

**Real-world guardrail (Silent Doc Drift):** Docs-First works until a 4 PM production hotfix leaves the spec behind. Humans sense stale documentation; AI does not, and it can silently overwrite your hotfix to match an old spec. The practical fix is to **freeze dated feature specs after shipping**, keep only a tiny one-page living system map, and enforce one rule: current code and tests always beat old docs.

## 2. Living Blueprints: Mermaid and `SKILL.md`

Traditional binary UML diagrams rot inside forgotten folders because neither humans nor AI agents can diff them in Git. Keeping plain-text **Mermaid** diagrams inside Markdown solves both sides: humans review architecture line-by-line in pull requests, and AI agents read the diagram before coding and update it when the architecture changes.

Alongside architecture diagrams, put repeatable project workflows (SDK rules, database migration conventions, required build and test commands, layer boundaries) into small, focused **`SKILL.md` runbooks** instead of cramming everything into one bloated system prompt. Load only the runbook needed for the current task, and update `SKILL.md` inside the same pull request whenever build scripts or frameworks change so runbooks never silently rot.

## 3. Never Let the Coder Grade Its Own Homework

An AI agent reviewing its own code suffers from confirmation bias. Separating **Coding** from **Testing / QA** across two fresh contexts fixes that immediately:

- **Role 1 (Coding Agent):** Reads the approved spec and `SKILL.md`, builds clean core logic and UI, and runs baseline checks. Passing here means *ready for QA*, not done.
- **Role 2 (Testing / QA Agent):** Starts in a **fresh session** with only the spec and the diff, writes adversarial and edge-case tests, and is never allowed to silently patch production code to hide a failing test.

![Human-in-the-Loop Agent Workflow](/img/posts/2026-12-17-software-engineering-in-the-ai-era-part-3-working-with-ai/workflow.svg){:class="img-fluid"}

*The full loop: AI handles the heavy typing, while the human holds the two highest-leverage gates.*

Humans stay firmly at two gates:

1. **Gate 1 (Before coding):** Approve the 1-page spec, Non-Goals, and Mermaid blueprint. If the blueprint is wrong, fast code only gets you lost faster.
2. **Gate 2 (Before merging):** Do not just trust a green PASS badge. Read the actual test assertions to verify QA did not mock away the hard production cases.

**The 3-Loop Escalation Rule:** If the Coding Agent and QA Agent bounce back and forth more than 2 or 3 times, **stop.** A stuck loop almost always means your requirement or spec is ambiguous, not that the AI needs one more retry. Step in, clarify the spec, and restart cleanly.

## 4. The Sizing Rule: Match Process to Risk

Discipline collapses when teams turn a 10-minute UI copy tweak into a seven-step waterfall. Match the workflow to the risk:

- **Fast track (low risk):** UI copy, styling tweaks, and small isolated bug fixes -> *Prompt -> Code -> Test -> Diff*.
- **Full pipeline (high risk):** Database schemas, authentication, payments, offline sync, concurrency, and architecture -> *Spec + Mermaid -> Coding Agent + Fresh QA Agent -> Human Gate*.

## Four Habits for Your Next Project

I closed the lecture at UKH with a Monday-morning checklist:

1. Write a 1-page spec with explicit Non-Goals.
2. Sketch architecture in Mermaid inside Git.
3. Verify in a fresh QA session and read the assertions.
4. Size the process to the risk.

AI is a multiplier. Multiply engineering discipline, not chaos.
