# Triple Hecate

> And we fairies, that do run  
> By the triple Hecate’s team  
> From the presence of the sun,  
> Following darkness like a dream.
>
> — William Shakespeare, *A Midsummer Night’s Dream*, Act V

Triple Hecate is a general-purpose, bidirectional reasoning and artifact compilation algorithm. It systematically expands, evaluates, reconciles and reduces a problem or artifact against explicit conditions of correctness.

It can enumerate a prompt, compile research, develop a specification, adjudicate competing proposals, refine an existing artifact or govern software development. Enumeration is one operation, not the entirety of the algorithm.

No particular model, application, programming language or infrastructure is required.

## The algorithm

Five invariants govern every execution: **demarcation, decomposition, enumeration, recursion and convergence.**

Triple Hecate operates in two complementary modes:

| Expansion | Reduction |
|---|---|
| Identify what is missing. | Identify what is unnecessary. |
| Research, infer, interpolate, evaluate, adjudicate and synthesize. | Eliminate, consolidate and reconstruct. |
| Establish sufficiency. | Establish necessity within declared bounds. |

Operations activate selectively; the five invariants do not. Domain-specific constraints apply where appropriate. Reduction must preserve the correctness contract and improve a declared cost criterion. Expansion and reduction can recursively invoke one another.

## The hashkey doctrine

Hashing is part of the execution mechanism, not an optional logging feature.

Consequential obligations, contributions, judgments and artifacts receive stable identities and immutable revision hashes. Capture raw receipts before interpretation or synthesis. Maintain correspondence from commissioned work to receipts, extracted claims, adjudications and effective artifacts.

When a dependency changes, reopen affected judgments rather than restarting the entire problem. When a constituent is removed or consolidated, retain its provenance and account for its obligations.

Hashes establish integrity and addressability, not semantic truth. Fidelity and correctness must be evaluated. Without verified hashing, temporary identifiers must be marked `UNHASHED`; do not certify an unverified registry.

## How to use the specification

Download [triple_hecate.md](triple_hecate.md), the operational specification.

- Paste it into a chat or upload it alongside the task.
- Add it to a Claude or ChatGPT project's reference files.
- Save it in a repository and reference it from `CLAUDE.md` or `AGENTS.md`.
- Install it as a Claude plugin or skill (see below).
- Execute it manually.

### Install as a Claude plugin

This repository is also a Claude plugin and its own marketplace. The skill is in [`skills/triple-hecate/`](skills/triple-hecate/SKILL.md).

**Claude Code**

```bash
claude plugin marketplace add andyfunke/triple-hecate
```

```bash
claude plugin install triple-hecate@triple-hecate
```

**claude.ai and the Claude desktop app**

Go to **Customize → Plugins → Add → Add marketplace** and enter `andyfunke/triple-hecate`.

The skill bundles a copy of this specification. It adds two rules that matter in practice:

- The tiers are a checklist for reasoning, not the outline of the output.
- Activation is sparse: exclusions are the normal case.

## Expansion and contraction

Run Triple Hecate multiple times, using the previous artifact and registry as the starting point. Invoke expansion or reduction independently, or alternate between them to tune the result. Expand for greater coverage, depth or specificity; contract for concision, simplicity or lower cost without sacrificing required content or correctness.

Specify the desired mode, scope and stopping conditions for each pass. For example:

- “Apply Triple Hecate to this prompt. Expand only.”
- “Apply Triple Hecate to this artifact. Reduce only.”
- “Expand into a sufficient specification, then reduce unnecessary complexity without losing requirements.”

Preserve receipts, identities and prior adjudications; reopen affected work rather than restarting.

## Convergence

A run terminates when the declared acceptance conditions have been satisfied, justified work has been exhausted within scope, or a blocker or execution bound has been reached. These are distinct outcomes. Agreement, repeated activity and an exhausted budget do not establish correctness.

The result is an artifact, its evidence and correspondence records, and an explicit account of what remains unresolved.

Triple Hecate does not guarantee truth, global minimality or universal convergence. Its purpose is to make the obligations of reasoning explicit, traceable and recursively actionable.

## Specification

[Operational doctrine — expansion, reduction, hashing and execution](triple_hecate.md)

[Shakespeare reference — Folger Shakespeare Library](https://www.folger.edu/explore/shakespeares-works/a-midsummer-nights-dream/read/)

## Licence

[CC BY 4.0](LICENSE): free to share and adapt, with attribution to andyfunke.

