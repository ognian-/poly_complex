# Repository Campaign Protocol

This file gives the default operating requirements for agents working in this
repository. It is intentionally short. The linked protocol documents remain
the detailed authorities.

## Scope

Apply this protocol to every **substantial research campaign**: work that opens
or extends a theory/work series, changes the atlas or grammar, ingests a source
into the mathematics, or advances a standing benchmark. Ordinary questions,
read-only status checks, and small maintenance edits do not require a campaign.

The governing rule is:

> **Freeze evidence, not ontology.**

Preserve proved results, computations, counterexamples, residuals, guards, and
provenance. Do not freeze today's taxonomy, preferred lineage, or failed bounded
search as the final shape of the theory.

## Required campaign shape

1. Pin the baseline: repository commit, relevant atlas and grammar versions,
   source versions or digests, and inherited open obligations.
2. State a coherent mathematical scope, success criteria, hostile controls,
   and explicit non-claims. If the user explicitly requests a `/goal`, create
   it before execution and close it only when the requested scope is complete.
3. Advance the primary discovery frontier. Benchmarks and literature must
   stress and enrich that frontier, not replace it.
4. Run the recurrent benchmark halo, corpus-observatory, and verifier-
   constrained trajectory-policy lanes described below. Reserve at least 25%
   of substantive campaign research and implementation effort for paper-to-
   execution under the research-continuity protocol; distinguish native
   composition, separately callable checkers, and written results.
5. Adjudicate candidates with receiver-local mathematics. Search, agreement
   among agents, and source proximity never promote a claim automatically.
6. Validate in proportion to the claim: exact checks, hostile examples,
   independent reconstruction, source verification, and selective formal proof
   where each is useful.
7. Publish typed, append-only deltas to every affected work record, evidence
   manifest, atlas, grammar, coordinate registry, benchmark record, and roadmap.
8. Close with a synthesis that states discoveries, obstructions, authority
   levels, unchanged clients, remaining debt, and the strongest successor
   frontier.

Every accepted discussion lead and unfinished research facet is a persistent
commitment under [`research-continuity-protocol.md`](research-continuity-protocol.md).
Carry the complete commitment view into the successor scope; execution batches
sequence work without dropping questions. Give every carried commitment a
substantive pass, keep partial or blocked questions pending, and revisit them
when another lineage supplies a watched producer or changes a guard. A local
example cannot close its broader parent. Run the commitment coverage/closure
checker before campaign closure. The searchable typed atlas remains the main
deliverable; benchmark clients stress and connect its research lines.
An explicit user-authorized detour may defer unrelated substantive passes under
the continuity protocol's detour rules; preserve those commitments and their
return conditions without claiming their execution or closure.

## Fresh recurring subagent lanes

Every substantial campaign uses fresh, bounded subagent work for both the
benchmark halo and literature intake. If execution slots are limited, sequence
or combine roles rather than silently omitting a lane.

- Run a blind benchmark pass before exposing agents to the campaign's expected
  conclusions or literature suggestions. All four standing clients receive at
  least a cheap sentinel pass; only typed triggers justify deep attacks.
- Assign roles rather than desired conclusions: sentinel, attacker, skeptical
  reviewer, exact-source reader, atlas-adapter reader, or cross-paper/surprise
  reader.
- Keep an orthogonal-surprise or historical-reopening role active often enough
  to resist benchmark tunnel vision.
- After the blind packet is frozen, corpus readers may consume pinned material
  mirrored under `../poly-assist`. This repository's agents treat that mirror
  as read-only: they do not redownload, rewrite, or manage its corpus.
- Subagents return advisory packets with hypotheses, guards, falsifiers,
  residuals, provenance, and bounded conclusions. The main agent performs the
  integration and is solely responsible for authoritative atlas or grammar
  changes.
- Unaffected benchmark clients receive compact no-change receipts; do not
  manufacture connections or repetitive essays.

## Authority and search discipline

- `automatic_promotions = 0`.
- Keep candidate, source-scoped, computational, independently reconstructed,
  proved, and formally verified authority classes distinct.
- Retain full derivations and useful alternate proof paths, not only shortest
  routes. Preserve negative results with their exact bounds and reopening
  conditions.
- Record coefficient, domain, branch, orientation, grading, variance,
  effectivity, functoriality, and native-realization guards whenever relevant.
- Heuristic, spectral, multiscale, automata, and abductive searches expose
  candidates; exact local checkers and mathematical arguments decide them.
- Maintain `search-manual.md` and `search-current.json` when search entry
  points, data, defaults or authority boundaries change. Test the documented
  recipes against the actual current backend; distinguish defaults, callable
  services, historical pilots and planned capabilities. Freeze campaign-local
  manual/configuration snapshots so later maintenance preserves old evidence.
- For substantial search-facing campaigns, use reviewed portable mechanism
  contracts and a frozen question → proposal → probe → feedback record when
  applicable. A changed receiver or missing producer is a guarded research
  question, not a theorem or an executable construction.
- Do not replay old work merely as a trust ritual. Replay only after a changed
  dependency, schema migration, explicit audit request, concrete failure
  signal, or when an old result is a necessary input to a new proof.
- Formalize selectively in Lean: prioritize stable, reusable kernels and honest
  authority boundaries. A computational receipt or formal shadow is not a
  kernel-checked proof of deeper analytic or geometric claims.

## Recurring trajectory-policy lane

Every substantial campaign advances or at least evaluates the verifier-
constrained Atlas Trajectory Synthesis lane.  The learned component ranks
typed construction actions; it never proves, promotes, or mutates the atlas.

- Export canonical, version-pinned trajectories from proof forests, search
  traces, hostile controls, and manual adjudications.  Generated companion
  receipts are one mathematical family, not independent training examples.
- Run deterministic typed execution and exact guard rejection around every
  learned proposal.  Manual receiver-local adjudication remains the only
  promotion boundary and `automatic_promotions = 0` remains invariant.
- Report temporal and whole-lineage holdouts, hostile abstention, useful
  partial constructions, effective sample size, leakage audits, and equal-
  checker-budget comparisons with symbolic baselines.  Candidate volume and
  model confidence are not success criteria.
- Start with cheap baselines and supervised ranking.  Return-conditioned or
  reinforcement training requires an explicit campaign-local readiness gate;
  it is never enabled merely because the lane is recurring.
- Keep schemas, code, model cards, digests, and evaluation receipts in this
  repository.  Store weights and large training artifacts under
  `/home/ogi-agent/poly-ml`, addressed by content hash; do not commit large
  binary checkpoints to the mathematical repository.
- A no-path output is always bounded by the frozen atlas, grammar, visible
  slice, model, and search budget, and must record reopening conditions.

## Records and commits

- Keep individual `work-*.md` records and evidence artifacts as the fine-grain
  recovery layer.
- Preserve append-only manifests and existing history; never rewrite old
  evidence to make a new ontology appear retrospective.
- Commit at coherent, validated mathematical phase boundaries, not once per
  work item. Prefer descriptive semantic commit messages and finish a campaign
  with a synthesis/closure commit.
- Before closing, report which recurrent lanes ran, which were no-ops, which
  were intentionally deferred, and why.

## Detailed authorities

- [`research-continuity-protocol.md`](research-continuity-protocol.md): persistent
  discussion commitments, facet conservation, substantive attempts and complete
  successor coverage.
- [`benchmark-halo-protocol.md`](benchmark-halo-protocol.md): standing clients,
  blind/conditioned passes, role packets, authority rules, and cadence.
- [`corpus-observatory.md`](corpus-observatory.md): read-only 2026-corpus intake,
  recurring reader roles, and the literature authority pipeline.
- [`atlas-trajectory-synthesis-protocol.md`](atlas-trajectory-synthesis-protocol.md):
  recurring learned proposal lane, deterministic environment, data and
  leakage rules, evaluation, storage, and authority boundary.
- [`mechanism-discovery-protocol.md`](mechanism-discovery-protocol.md): reviewed
  portable techniques, visibility, typed investigation feedback, and
  first-origin evaluation without automatic promotion.
- [`search-manual.md`](search-manual.md): maintained operational entry points,
  mode selection, typed inputs, current-data routing and execution boundaries.
- [`global-relation-complex-roadmap.md`](global-relation-complex-roadmap.md):
  long-range mathematical direction and the current global-atlas program.

When these documents evolve, update this summary only if a repository-wide
operating default changes. Do not copy transient frontier claims into this file.
