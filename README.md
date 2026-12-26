# Triple Hecate

Triple Hecate is a method for examining and revising a bounded artifact so that every claim is either necessary or sufficient under an explicit charter. It does this by running five invariants in sequence, then applying one of two operators—amplification (expansion) or attenuation (reduction)—to the enumeration those invariants produce.

The five invariants are mandatory and ordered. Each consumes the output of the previous one on the same artifact:

1. **Decomposition** divides the artifact into obligations, units, interfaces and dependencies at the granularity required for evaluation.
2. **Enumeration** accounts for every relevant alternative, work item, predicate and unresolved obligation inside that decomposition, and justifies every exclusion.
3. **Recursion** re-applies the sequence only to the parts whose findings, assumptions, evidence or dependencies have changed; unaffected accepted work is inherited.
4. **Demarcation** uses the recursive findings to draw the boundary between what falls inside the charter and what is excluded or unresolved.
5. **Convergence** evaluates the declared acceptance predicates, stop conditions and residuals. Activity, agreement or an empty queue do not count as convergence.

The product is one progressively refined artifact, not five separate answers. The invariants are never posed or reported as independent questions.

## Amplifying and Attenuating Operators

The two operators act on the enumeration produced by the invariants. They are complementary and neither implies the other.

**Amplification (Expansion)** establishes sufficiency. It enumerates what is missing, then adds the research, inference, interpolation, evaluation, adjudication or synthesis required to close the gap. Default mode. Run all three tiers.

**Attenuation (Reduction / Contraction)** establishes necessity relative to a frozen preservation contract and a declared cost ordering. It enumerates admissible removals, consolidations and reconstructions, then applies only those that strictly improve cost while satisfying every preservation predicate. Requires explicit authorization. If no meaningful cost criterion exists, the reduction is blocked.

Both operators re-enter the five invariants. Expansion may create redundancy; reduction may expose a previously unknown obligation. A reduction that reveals a missing required predicate cannot be committed as successful reduction; the gap must be reported or an expansion pass authorized.

### Three tiers in each mode

| Tier | Expansion | Reduction |
|------|-----------|-----------|
| T1 | Five invariants (sequential pipeline) | Cascading reductive operations (R1 Elimination → R2 Consolidation → R3 Reconstruction), governed by the invariants |
| T2 | Six inference layers (Research, Logical inference, Interpolation, Evaluation, Adjudication, Synthesis); activate only those that change the result | Same five invariants, applied to the candidate under the preservation and cost criteria |
| T3 | Six judgments + exhaustion (mandatory admission) | Same six judgments + preservation + strict cost improvement + exhaustion |

Activation is sparse. Most cells on most units are excluded. Uniform traversal of every layer and domain is treated as an activation defect.

## Six Judgments (Tier 3)

Applied separately to each consequential claim, then joined at compatible revisions. Gate states: OPEN, PASS, FAIL, MISSING_EVIDENCE, STALE. Six current PASSes are required before admission. No averaging.

- **G1 Necessity**: name the parent obligation and what removal or substitution breaks. Challenge unnecessary restrictions. Apply the nullity test.
- **G2 Sufficiency**: demonstrate a reachable positive at the real consumer; record expected, observed and forbidden effects. Universal claims require proof or exhaustive coverage.
- **G3 Discrimination**: hold the easy proxy fixed while changing a decisive premise (and an irrelevant detail). Record the first divergence and require the correct effect in both directions.
- **G4 Composition**: exercise producer and consumer together. Check actual identity, scope, revision, order, multiplicity, authority and effects. A local pass that violates the joint promise fails.
- **G5 Reconstruction**: start from the observed effect and recover parent, scope, supporting and opposed inputs, rule, excluded alternatives and state change. Replay the decisive step independently. A label, hash or count cannot substitute for the premise.
- **G6 Closure**: follow changed facts and watched absences through shared readers and rejected alternatives. Recheck affected results and an unaffected control. Account for residuals and exhaustion.

**Nullity** (continuous in both modes): remove a proposition if and only if its absence changes no permissible interpretation, observable behavior, constraint, provenance obligation or dependent judgment. Record a tombstone. Missing evidence or ambiguity never proves nullity. Safety constraints, exceptions, scope boundaries and deliberate repetition with independent use are protected.

**Exhaustion**: reconcile expected and observed identities in both directions (including duplicates, missing items, exclusions and their proofs). Recheck affected consumers until a complete pass changes nothing material. A bounded claim must name its domain and unproved remainder.

## Dataflow

```
Charter (frozen)
    ↓
Hashkey / Supergit activation (identity, receipts, correspondence)
    ↓
Five invariants (sequential pipeline on one artifact)
    Decomposition → Enumeration → Recursion → Demarcation → Convergence
    ↓
Operator selection
    ├─ Amplification: enumerate missing obligations → six inference layers → six judgments
    └─ Attenuation: enumerate admissible reductions → R1/R2/R3 under preservation + cost → six judgments
    ↓
Commit gates (all must hold)
    → effective snapshot or residual
    ↓
Reopen reverse dependencies; repeat on remaining justified gap
```

Receipts are captured as immutable hashes before any synthesis or editing. Correspondence is checked in both directions. A change to a premise invalidates prior PASS, FAIL and MISSING_EVIDENCE judgments.

## Usage

Default is expansion. Ask for contraction only with an explicit preservation target and cost ordering.

Examples:

- “Apply Triple Hecate to this brief. Expand only.”
- “Authorize reduction. Preserve all source distinctions and the expiry rule. Cost is total number of checks.”
- “Expand into a sufficient specification, then reduce unnecessary complexity without losing requirements.”

To review tests before implementation changes, hand the intended behavior and unresolved distinctions to Trismegistus for Testgen. Triple Hecate examines the resulting suite and returns defects.

Optional corpus profiles supply domain evidence inside the tiers. They cannot disable a tier, supply silent authority, or replace a required judgment. Pin the selected revision.

## Installation

Depends on [Supergit](https://github.com/andyfunke/supergit) for identity, receipts and correspondence. Restart the client after install or update.

**Claude Code**
```sh
claude plugin install triple-hecate --marketplace andyfunke/supergit
```

**Codex**
```sh
codex plugin marketplace add andyfunke/supergit
codex plugin add triple-hecate@supergit
```

**Other loaders**  
Attach `triple_hecate.md` and the Supergit doctrine alongside the artifact. If the client loads `SKILL.md`, copy the entire `skills/triple-hecate` directory.

## Interoperation

- [Janus](https://github.com/andyfunke/janus) receives rival interpretations or a proposed reduction and its protected distinctions. Janus returns live alternatives, counterexamples and shared consequences. Recheck exclusions and their dependencies at the current revision.
- Daedalus, the architecture skill, receives a specific obstruction, parent duty and preservation conditions. It returns a proposed alteration, predicted local change, downstream use and adverse case. Apply Tier 3 separately to the consequential nodes and joins. Keep unobserved recipient effects open for investigation.

Superlativity asks whether a reasonable candidate moves in the intended direction from the present position. A person or a model may supply it. Relative direction suffices for proposal. Admission of a reduction still requires demonstrated improvement under the charter and preservation of its obligations.

## Specification

Operational doctrine: [`triple_hecate.md`](triple_hecate.md)  
Quick manual: [`MAN.md`](MAN.md)

The method makes the obligations of reasoning explicit, traceable and recursively actionable. It does not guarantee truth, global minimality or universal convergence.
