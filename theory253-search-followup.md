# Theory 253 — bounded Astra-II feedback follow-up

Status: implemented diagnostic and test receipt, **not** a search discovery or
new atlas theorem. `automatic_promotions=0`. The frozen
[`theory253-global-search-preprobe.json`](theory253-global-search-preprobe.json)
(SHA-256 `c6c347d922677b70532494ab17fdc722a4c84171586daf3ac58e0fe765c2715a`)
is untouched. Its four questions each had zero typed two-hop grammar paths and
one generic missing-producer card. The bounded negative is relative to its
atlas/grammar/coordinate/library pins, two grammar hops, two alias suggestions,
and a four-card portfolio; it is not a universal no-path result. Q253-A, C,
and D received no new receiver-local probe in this follow-up.

The executable loop is
[`apoly/theory253_search_followup.py`](apoly/theory253_search_followup.py).
It first checks the sealed Theory218 JSON against SHA-256
`e033ff005256a7851db77dd22201cac891c49ca4c8856b5cc8a54a3f40d7b297`
and its constructor against
`12ad2d3697198e060a262a3be276b5a30e4b013a3a88eabbe04ae3c8df0bdd8c`.
The actual loop independently recomputes finite atom totals, moments, and
ordered Fox sectors before registering A/B as **source-scoped calibration**,
not as the frozen Q253-B receiver. The reviewed
`spectral.finite-fox-sectorization.v1` contract then produces a specific
relational goal: a missing `Fox-receiver` for the finite trace measure and a
missing `fox_candidate_for(measure, target)` fact. Its finite-atom and
zero-mode guards remain debt. Contract-only retrieval at the same calibrated
state produces no candidate; relational elaboration produces four raw cards,
two family-diverse reviewed cards. Source-scoped goal cards do not construct
objects or maps.

The subsequent `ProbeOutcome` uses the independently **manual-originated**
Q253-B receiver in [`theory253-mellin-probe.md`](theory253-mellin-probe.md)
(SHA-256 `6a3a878ed09038fac8bb9293754f49ff4d2b3e792a52f98105741224082bd9b7`),
rechecked by [`apoly/theory253_mellin_probe.py`](apoly/theory253_mellin_probe.py)
(SHA-256 `189b6768f992b0fbd19c26ca1fc04c94501262d75a2fd829d7a26dbb4f5cf28a`).
The zero atom has weight 5 and is rejected unless projected. Positive atoms
`e1=(2,1/2)`, `e2=(2,3/2)`, and `e3=(3,1)` yield moments
`3, 7, 17, 43` and rational Gamma-pole residue coefficients
`3, -7, 17/2, -43/6`. The λ=2 fold retains both addresses and aggregate
weight 2. The event appends a named finite spectrum, positive atomic measure,
finite coefficient observer, and finite Fox-sector sum candidate with inherited
ordered sectors, positive-real principal branch, and a source-scoped symbolic
heat/Mellin identity. This last identity is checked against the Theory218
constructor, not promoted to a general Fox-H theorem. The event and bound
guard certificates retain both the Theory218 JSON and constructor digests.
It **refutes** the conflation “two spectral occurrences imply a double Gamma
pole”; the simple-pole law and analytic contour requirements are sourced to
the separate manual argument, not proved by the finite Python checker.

The full frozen preprobe bytes are checked against SHA-256
`c6c347d922677b70532494ab17fdc722a4c84171586daf3ac58e0fe765c2715a`;
an altered portfolio or spend field cannot silently pass. The original
preprobe used the pre-review index implementation (Git blob
`597d26d92514bfdce5f50a425555fe9203f2b882`, SHA-256
`5e5882561c4a2868a8ffd7086b67e251e5f14837f44da2bdcd8bc13b27d8d9f1`).
After fixing its circular first-input accounting, an in-memory rerun with
index SHA-256 `a5e84aa94a8ef06a70c6c0c6a020b70a3330afd5f72eab2486aec08cf5a6c24e`
still returned one generic card and zero typed two-hop paths for each of the
four frozen questions. The original receipt remains unchanged; this is a
changed-dependency regression, not a ritual replay. Binding-cap losses in
the follow-up now count unexamined bindings, not merely capped contracts.

Feedback reruns only services dependent on changed objects, relations, guards,
and source versions. A reviewed finite-sector recipe becomes applicable only
after guard certificates are explicitly bound to the manual finite measure,
Fox-sum object, and exact source digests. Controlled changes to that object,
an incident map, an incident relation, or a source pin each invalidate the
certificates. The hard multiplicity mismatch stays `refuted`. No map to the
desired `ContourResiduePacket` is added. The post-feedback no-path is still
bounded: a named contour line and shift, Gamma decay/analytic justification,
branch, and source-native comparison remain to be checked.

The actual code-run arms had equal **one-request caps**, not equal realized
checker use: frozen metadata and contract-only used zero; goal elaboration
used zero; feedback used one batched exact finite request. The runtime records
service/checker and JSON-parse wall times on each run. Manual review and source
reading are not timed by this code; the separate manual Q253-B packet reports
approximately 45 seconds of calculation (15:10:42–15:11:27 UTC) and about
2 seconds of DLMF lookup. A later targeted, read-only re-audit of the Gildea
and Boffo–Fiorenza source theorem anchors was timed 15:27:18–15:27:32 UTC
(14 seconds); this is **not** a timing for the original six-paper corpus
reading, whose wall time was not recorded. Arms are source-calibrated and unblinded, so their
candidate counts do not establish improved discovery rate or time efficiency.
**First origin belongs to the manual Q253-B calculation; search gets no
first-origin credit.**

Validation:

- `PYTHONPATH=apoly python apoly/test_theory253_search_followup.py` — 7 passed.
- `PYTHONPATH=apoly python apoly/test_theory253_mellin_probe.py` — 3 passed.
- `PYTHONPATH=apoly python apoly/test_theory253_global_index.py` — 5 passed.
- `PYTHONPATH=apoly python apoly/test_mechanism_discovery.py` — 12 passed.

No atlas, grammar, evidence manifest, or benchmark record was edited by this
bounded implementation. The parent campaign integrator decides any later
authoritative publication or promotion.
