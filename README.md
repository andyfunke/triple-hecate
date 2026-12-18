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

**Default to EXPAND. Run all three tiers in each selected mode.** Activate hashkeys first. CONTRACT (REDUCE) still requires explicit authorization. Run the five invariants in sequence. Expansion assesses all six inference layers and selects relevant operations. Reduction applies the authorized transformations under its preservation contract. Tier 3 always governs admission and exhaustion, including on prose. Record all three outcomes even when work is blocked.

Optional corpus profiles supply domain evidence inside the tiers. Pin the selected profile and distinguish deriving one from applying it. No profile can turn off a tier, silently supply new authority or replace a required judgment.

## Make it specific to your corpus

The [software categories](skills/triple-hecate/references/legacy/three-tier-doctrine.md) are optional. Adapt them to the material under review.

> Expand this manuscript corpus, then contract redundant checks while preserving source distinctions. Name the profile Folios.

[Build a corpus profile](triple_hecate.md#21-build-a-profile-for-your-corpus).

## Start every pass with the hashkey doctrine

[Supergit](https://github.com/andyfunke/supergit) owns the [hashkey doctrine](https://github.com/andyfunke/supergit/blob/main/skills/supergit/references/doctrine.md). The installers below bring in Supergit automatically. In a chat, supply the doctrine alongside the operator specification. Marketplace use includes Supergit’s own scripts.

For the optional legacy Python commands, install the shared package in your virtual environment with `python3 -m pip install -r requirements.txt`.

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

Apply G1 Necessity, G2 Sufficiency, G3 Discrimination, G4 Composition, G5 Reconstruction and G6 Closure separately. Gate states are OPEN (untouched), PASS (established), FAIL (refuted), MISSING_EVIDENCE (examined but insufficiently supported) and STALE (lost currency). Require six current passes on one bounded claim. Preserve failed attempts and reopen affected consumers. NULLIFIED is a disposition after demonstrated absence of consequential meaning. Preserve a tombstone. Missing evidence or ambiguity never proves nullity. Contraction also requires preservation and strict cost improvement.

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
claude plugin install triple-hecate --marketplace andyfunke/supergit
```

This installs Supergit if missing and shares it across both consumers in the same scope. For an existing `triple-hecate@triple-hecate` installation, keep that plugin ID. Register `andyfunke/supergit` with `claude plugin marketplace add`, refresh the original marketplace and rerun the original install command. Avoid enabling two copies of the consumer.

**Codex project** · Run from the project root to install missing skills and maintain `skills-lock.json`.

```sh
npx --yes github:andyfunke/supergit triple-hecate
```

**Update with Supergit** · Choose the command for your installation. The updater checks for the newest stable release compatible with both installed consumers. This release accepts Supergit 1.1.0 through the rest of 1.x.

```sh
# Codex project
npx --yes github:andyfunke/supergit triple-hecate --update

# Claude Code
npx --yes github:andyfunke/supergit triple-hecate --update --claude
```

Use Node 20+ and Git. Restart Claude Code after updating. A plain consumer-only update can leave Supergit behind. See [how paired updates work](https://github.com/andyfunke/supergit#update-a-dependent-skill).

**claude.ai and the Claude desktop app**

Go to **Customize → Plugins → Add → Add marketplace** and enter `andyfunke/supergit`, then select Triple Hecate.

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

[Trismegistus](https://github.com/andyfunke/trismegistus) owns Testgen and bidirectional lowering. Triple Hecate examines coverage and repairs specification defects. Each operator works independently.

## Specification

[Operational doctrine — expansion, reduction, hashing and execution](triple_hecate.md)

[Shakespeare reference — Folger Shakespeare Library](https://www.folger.edu/explore/shakespeares-works/a-midsummer-nights-dream/read/)

## Licence

[CC BY 4.0](LICENSE): free to share and adapt, with attribution to andyfunke.
