# Triple Hecate

> And we fairies, that do run  
> By the triple Hecate’s team  
> From the presence of the sun,  
> Following darkness like a dream.
>
> — William Shakespeare, *A Midsummer Night’s Dream*, Act V

**Give Triple Hecate a draft and ask what is missing.** It can also simplify the draft when you specify what must survive and what should get cheaper.

[Quick manual](MAN.md) · [Full specification](triple_hecate.md) · [Lower a specification with Trismegistus](https://github.com/andyfunke/trismegistus)

> Triple Hecate this project brief.

That runs **EXPAND Tiers 1 + 2**, even on software. **CONTRACT** and **Tier 3** each require an explicit request. Hashkeys are always active.

## Make it specific to your corpus

Tier 3 supplies domain-specific checks. The included [software engineering categories](skills/triple-hecate/references/legacy/three-tier-doctrine.md) can be edited or replaced entirely. Build your own matrix from the material you actually work with.

> EXPAND then CONTRACT this manuscript corpus using Triple Hecate Tiers 1 and 2 only. Derive a Tier 3 called Folios. Minimize duplicate checks while preserving every source-backed distinction.

Save the versioned profile. Then ask “EXPAND with Tier 3 Folios on this page.” [See the worked distinction between line starts and paragraph starts](triple_hecate.md#21-build-a-tier-3-for-your-corpus).

## Start every pass with the hashkey doctrine

**Open or inherit the keyed ledger before reasoning.** A single pass can work without it. Recursive reduction depends on being able to recover the evidence behind each decision.

- **Preserve meaning across passes.** A requirement becomes a design, a test or a shorter rule. Keep its original receipt, every revision, the reason for each change and the surviving obligation. A failed reduction leaves a counterexample the next pass can test. This is how the evidence grows while the artifact shrinks.
- **Find the evidence by exact key.** Copy one key from the table of contents. Search for it to find the node and all referring entries, including receipt associations from earlier passes. Match the pinned revision to distinguish current work from history. Follow the links in reverse to see what must reopen when a source changes.

Try searching for `demo:a3496f998d659bf8fd3e` in the [operational specification](triple_hecate.md). It connects an expiry rule to its source and a test that a proposed reduction would lose.

Capture before interpretation. Verify the index in both directions before accepting changes. Hashes establish integrity relative to a recorded digest. Check meaning separately. Without verified hashing, mark temporary identities `UNHASHED` and the result provisional.

## The algorithm

Five invariants govern every execution: **demarcation, decomposition, enumeration, recursion and convergence.**

Triple Hecate operates in two complementary modes:

| Expansion | Reduction |
|---|---|
| Identify what is missing. | Identify what is unnecessary. |
| Research, infer, interpolate, evaluate, adjudicate and synthesize. | Eliminate, consolidate and reconstruct. |
| Establish sufficiency. | Establish necessity within declared bounds. |

Operations activate selectively; the five invariants do not. Apply the Tier 3 matrix only on explicit invocation. Reduction must preserve the correctness contract and improve a declared cost criterion. When both modes are requested, one can reopen work in the other.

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

## Working with Trismegistus

Triple Hecate enhances reasoning. [Trismegistus](https://github.com/andyfunke/trismegistus) lowers software requirements into code and tests. To use both, pass a specification and any keyed evidence to Trismegistus. A builder can return a counterexample that exposes a missing requirement or a faulty decomposition. Each operator works independently.

## Specification

[Operational doctrine — expansion, reduction, hashing and execution](triple_hecate.md)

[Shakespeare reference — Folger Shakespeare Library](https://www.folger.edu/explore/shakespeares-works/a-midsummer-nights-dream/read/)

## Licence

[CC BY 4.0](LICENSE): free to share and adapt, with attribution to andyfunke.

