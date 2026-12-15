---
name: triple-hecate
license: CC-BY-4.0
description: Use when the user requests Triple Hecate, Hecate or ECTA, or explicitly asks for its expansion, reduction or profile derivation method. Activate hashkeys first. Default to EXPAND Tiers 1 and 2. CONTRACT and Tier 3 each require explicit invocation. Supports replaceable corpus profiles and Trismegistus handoffs.
---

# Triple Hecate (v0.3.0)

**Default invocation = EXPAND, Tiers 1 and 2.** Activate hashkeys first. Tier 1 runs all five invariants in order. Tier 2 is active with selective use of its six inference layers. If no target is available, request the artifact or objective.

- **CONTRACT** (also REDUCE or reduction) requires an explicit request. It runs R-T1 and R-T2. Run both modes only when both are requested, in the requested order. Scope recursion to authorized modes.
- **Tier 3 requires its own explicit request.** Software subject matter, an installed profile, prior use and a request to contract do not activate it. An unqualified Tier 3 request in expansion selects the supplied software engineering profile for software. For another corpus, resolve a named profile or request one. Never silently apply software categories to unrelated material.
- Deriving a profile and applying it are separate operations. Record the modes, selected tiers and any profile revision in the charter. Carry evidence across passes without inheriting permission to change modes. These instructions supersede legacy tier selection.

## First action on every invocation (§0)

**Activate hashkeys before reasoning, including on every restart.** This applies to expansion, lowering, reduction and handoff. Sparse tier selection never switches it off.

1. **Open the ledger.** For new work, capture the inputs before interpretation and initialize the registry and keyed table of contents. For continued work, load the named snapshot, registry, receipts, rulings and unresolved items. Verify the inherited references before reuse. Record missing history as a gap.
2. **Make the work searchable.** Repeat each literal key in the ledger's table of contents, its node record and every entry referring to it. Pin the full revision. A receipt keeps its own key and names its subjects in the index. Leave the captured bytes untouched.
3. **Carry evidence forward.** Record what each transformation retained, changed, merged or dropped, why, and where each obligation now lives. Keep counterexamples and rejected alternatives. Before acceptance, trace from the index to the selected node and its evidence, then back from each receipt to the affected judgments.

Record activation in the ledger with the parent or fresh start, index locator, capture references, verification result and gaps. If hashing is unavailable, use temporary `UNHASHED` identifiers and mark integrity incomplete. Provisional work may continue. Verified acceptance requires successful checks.

Continuity lets a later reduction check the original source and every earlier counterexample. Exact search lets a new operator recover that evidence without guessing which heading or summary to trust.

> And we fairies, that do run
> By the triple Hecate's team …
> (*A Midsummer Night's Dream*, V.i)

The method has two modes, and they share one ledger:

- **Expansion establishes sufficiency.** Is everything required present, supported and current?
- **Reduction establishes necessity.** Can anything be removed, merged or rebuilt more cheaply without breaking the preservation contract?

Neither mode implies the other. Expansion can create redundancy. Reduction can expose an obligation nobody knew about, and then it must report the gap. Execute expansion only if authorized.

Triple Hecate is a method. It does not guarantee truth or global optimality.

## Reference files

Always apply §§0 and 6. Load other sections as needed. Section numbers (§) refer to the file named in each item.

- `references/triple_hecate.md` is the **governing specification**. Where it conflicts with anything else, it wins.
  - §1.1 proportionate application
  - §2 charter
  - §3 expansion tiers
  - §4 reduction tiers
  - §5 shared protocol
  - §6 hashkeys, receipts and correspondence
  - §7 status axes and commit gates
  - §9 convergence
  - §10 worked example
  - §11 deliverable and §11.1 output discipline
- `references/legacy/ecta-spec.md` is the earlier ECTA specification. v0.2 inherits its §7 and §13–16 for identity, the control loop and termination. Consult it for detail that v0.2 summarizes.
- `references/legacy/three-tier-doctrine.md` is the authoritative source for the **E-T3 software profile**: ten domains, each with a stable `th:` key. Use §3 only for explicitly selected software Tier 3. Keep its identifiers. The current §0 supersedes legacy activation rules.
- `assets/cell-catalogue.tsv` lists the 300 software-only E-T3 addresses (pillar × layer × domain). It holds addresses only and records no decisions. Use it for planning only. Never reproduce it in the output.
- `scripts/hecate_hash.py` computes keys, revision digests and receipt digests deterministically (§6.1). Use it rather than writing digests by hand.

The legacy documents describe the invariants as unordered. v0.3.0 supersedes that: they run in sequence.

## The grid is for reasoning, not the output (§11.1)

The tiers, layers and domains are a checklist for the reasoner. **They are never the outline of the deliverable.** The most common way this method fails is matrix-filling. Every unit gets every invariant, layer and domain as a subheading, and every slot gets a sentence whether or not anything belongs there. The result looks rigorous and says little.

**Proportion (§1.1).** Rungs are instruments, not quotas. Rungs and work map many-to-many: one operation can discharge several rungs, and one rung can need many passes. For a given unit, most rungs go unused. The five invariants are a sequential pipeline on one artifact (see E-T1 below), not five questions per unit. Spend effort where uncertainty, consequence or contradiction is greatest. If every rung was applied once to every unit, treat that as an activation defect.

These rules are mandatory:

1. **The deliverable takes the shape its reader needs.** A spec reads like a spec, a review like a review, a proof like a proof. Don't use pillar, layer or domain names as headings unless the deliverable is itself about this method.
2. **Activation is sparse and justified.** For each unit, activate only the cells that change what you will write or decide. `EXCLUDE` is the normal case. **If every cell comes out `ACTIVATE`, the activation has failed.** Stop and redo the activation before writing anything.
3. **Apply the swap test.** Imagine an entry under a different domain or layer label. If it reads just as well there, it's filler. Either it belongs elsewhere or it goes.
4. **Never generate prompts or questions by template.** A list of questions that differ only by a substituted noun ("Which *X* rule must…") is not enumeration.
5. **Write sentences.** Don't compress the five invariants into slash-delimited tuples such as `scope / units / alternatives / trigger / closure`. An operation you can't state as a sentence hasn't been performed.
6. **Use names verbatim from the `th:` registry:** Topology, not "Interfaces". Recoverability, not "Recovery". A renamed domain is identity drift.
7. **Put the ledger after the artifact, never woven through it.** The activation accounting, exclusions with reasons, receipts, and convergence axes go in a short closing appendix, or in a separate file for large runs.
8. **Don't print keys, digests, rulings or receipt links you didn't compute,** or links that point to files that don't exist.
9. **Spend caveats once.** State each limitation where it applies. A stream of "X is not Y" disclaimers is noise, not rigor.

## 1. Admit a charter (§2)

Freeze the following before doing any work:

- the problem, scope and exclusions
- the source manifest
- the parent snapshot
- the correctness predicates and acceptance evidence
- who has authority to accept changes
- the domain constraints
- the permissible transformations
- the finite execution bounds
- the stop policy

**For reduction, also declare:**

- the preservation obligations
- a comparable cost function, or an ordered cost vector

If no meaningful cost exists, record that reduction as `BLOCKED`.

A charter change starts a new, separately authorized epoch. It never quietly relaxes correctness. If a request is informal, derive a minimal charter and mark which constraints you inferred.

## 2. Choose the mode and activate tiers

For corpus customization read §2.1. Explicitly EXPAND then CONTRACT using Tiers 1 and 2 only to derive a versioned matrix of atomic facts and checks. Preserve source links and discriminating exceptions. The resulting matrix may modify or replace the software categories. Apply it only when separately invoked. For comparison handoffs follow §11.2.

### Expansion (§3)

- **E-T1: five invariants, mandatory and sequential.** They run in order on one artifact, and each consumes what the previous produced:
  1. Demarcation bounds the artifact.
  2. Decomposition divides the bounded artifact.
  3. Enumeration accounts for what that decomposition contains.
  4. Recursion reapplies the sequence to the parts that changed or remain open, not to the whole.
  5. Convergence evaluates the result.

  The product is one progressively processed artifact, not five answers. Never pose, answer or report an invariant as a standalone question. The sequence runs at every activated layer.
- **E-T2: six layers, selective.** L0 Research, L1 Logical inference, L2 Interpolation, L3 Evaluation, L4 Adjudication and L5 Synthesis.
  - Mark each layer's applicability.
  - Every consequential contribution gets a vertical comparison against the charter and the parent, even when nothing collides with it horizontally.
- **E-T3: opt-in corpus profile.** Apply only the explicitly invoked profile. Software engineering is the supplied option.
  - Import the ten domains from the legacy doctrine.
  - Freeze the intended behavior before making changes.
  - Verify the actual execution path.

### Reduction (§4)

- **R-T1: cascading reductive operations.**
  - **R1 Elimination:** remove a constituent. A group of deletions can be admissible, but individual removability does not imply joint removability.
  - **R2 Consolidation:** merge, subsume, abstract or substitute.
  - **R3 Reconstruction:** build an alternative architecture against the same contract. The parent gets no special standing.
  - Escalate from R1 to R2 to R3 only when the lower order can't reach a relevant source of complexity *and* the higher order is authorized.
  - After a commit, reopen the lower orders.
- **R-T2: five invariants.** These run in the same sequence on the same candidate as E-T1. They govern R-T1 throughout, not as a later pass.
  - Demarcation freezes preservation and cost.
  - Decomposition identifies the removable units.
  - Enumeration accounts for transformations and how they interact.
  - Recursion re-examines the changed dependencies.
  - Convergence establishes that no further justified reduction exists within the search window.
- **R-T3: opt-in preservation profile.** Require a contraction-capable profile when invoked. Otherwise use the declared contract and authorized, evaluable transformations. No reductive profile is bundled.

**Commit rule for reduction:** exploration branches may temporarily cost more. An *accepted* reductive commit MUST strictly improve the declared cost ordering and pass every preservation predicate. When costs conflict, use the predeclared ordering or ask the owner. Never trade one cost for another without saying so.

## 3. Run the shared protocol (§5, §8)

1. Check the activation record, admit the charter and freeze the parent. Verify the source and registry digests.
2. Enumerate the remaining gap. That is unmet obligations for expansion, or admissible reduction opportunities for reduction. Record work that is excluded, inherited, deferred or blocked.
3. Mint keyed commissions. Each states its reads, expected outputs, predicates, budget and runner exposure.
4. **Capture every submission as an immutable receipt *before* interpreting it.** That means before synthesis, editing, deduplication or normalization. Hash the exact bytes. Register claims separately from the receipts they came from.
5. Compare each contribution vertically, against the parent and the contract. Compare horizontally where scopes intersect. A singleton still gets an explicit vertical disposition.
6. Evaluate with the appropriate oracle. Capture evaluation and execution receipts, failures included. Resolve each issue with the lowest sufficient mechanism, in this order: inspection, then targeted reasoning, alternative decomposition, an independent challenger, authoritative evidence, and finally an owner decision.
7. Adjudicate. Build a candidate snapshot with a correspondence map, and check every commit gate before it becomes effective.
8. Follow reverse dependencies and negative watches to a fixed point. Reopen stale judgments, including rejected and deferred ones. Recheck composition.
9. Declare the stop. Freeze the handoff with manifests, residuals and the next smallest sufficient commission.

## 4. Check the commit gates (§7)

All of these must hold before any effective commit:

- Every in-scope table of contents entry resolves to one selected node at the pinned revision. Required receipts resolve and reverse lookup returns the same subjects. Check the actual meaning against source spans and earlier counterexamples. Block promotion on broken links or stale revisions.
- Every receipt is present, or explicitly recorded as missing.
- Digests recompute.
- Revision references resolve.
- Source spans match their captured artifacts.
- Every commission and every contribution is accounted for.
- Every required obligation has current support and effective correspondence.
- No invalidating contradiction is unresolved.
- The authority is valid.
- Joint composition meets the target.

Reductive commits must also show strict cost improvement and preservation. Missing evidence blocks acceptance even when the ledger is otherwise complete.

**Keep the status axes separate. Never substitute one for another:**

| Axis | Values |
|---|---|
| Applicability | `ACTIVATE` `INHERIT` `EXCLUDE` `BLOCKED` `DEFER` |
| Execution | `NOT_RUN` `RUNNING` `COMPLETE` `FAILED` `INTERRUPTED` |
| Disposition | `INCORPORATED` `SUBSUMED` `COMPOSED` `SUPERSEDED` `REJECTED` `NOT_APPLICABLE` `DEFERRED` `BLOCKED` |
| Per-axis result | `PASS` `FAIL` `UNKNOWN` `BLOCKED` `NOT_APPLICABLE` `NOT_RUN` |

## 5. Declare convergence (§9)

- **Expansion converges** when every required obligation is adjudicated, fulfilled and current at the declared scope.
- **Reduction converges** when preservation passes and no further admissible improvement was found within the declared search coverage.
- **Combined convergence** requires both. It never implies global optimality.

Report one primary outcome:

`CONVERGED_AT_SCOPE` · `BOUNDED_HANDOFF` · `BLOCKED` · `BUDGET_STOP` · `STAGNATION` · `OSCILLATION` · `EMPTY_SCOPE` · `INTEGRITY_FAILURE`

Also report coverage and the opportunities left unexamined.

## Hard rules

- **Never fabricate a hash.** Run `scripts/hecate_hash.py`. If you can't hash, use `UNHASHED` temporary IDs and mark integrity as incomplete.
- **A digest only proves integrity.** It does not prove authorship, that a run happened, or semantic fidelity. Record unknown provenance as unknown.
- **No orphan output gets accepted.** No required obligation may become unmapped after a reduction. Removed or merged constituents keep a tombstone or alias, with its reason and old revision.
- **Shortening an artifact cannot fix a support gap.** That is expansion's job (§10).
- **Neither mode may redefine its own acceptance criteria.** A deficient contract needs a new, authorized epoch.
- **Finishing is not the same as converging.** A finite budget alone does not establish irreducibility. An empty work window is not success. Stop rather than manufacture closure.
- **Claims, evidence, judgments and decisions stay distinct.** One AI writing two roles is a labelled self-challenge, not independent corroboration.
- **Keep existing keys.** Imported keys, such as the `th:` keys, keep their original scheme. Link them with crosswalks and never rehash them in place.

## Deliverable (§11)

The primary output is the artifact that was asked for, in its natural form. Alongside it, every run returns the ledger below, kept separate from the artifact as the "grid" rules above require. Small runs can consolidate the ledger into one closing table.

- the charter and source manifest
- activation record, keyed table of contents, registry and receipt references, and lookup results
- the activation accounting
- typed relations, with reverse lookup
- the correspondence and disposition ledger
- evaluation evidence
- the effective and candidate manifests
- the convergence axes
- the residuals
- the next commission
