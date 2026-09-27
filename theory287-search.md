# Theory287: native multi-object separation and construction feedback

The new receiver is a literal finite weighted quiver with monomial relations,
not the Theory286 word algebra renamed. It retains vertices, orthogonal
idempotents, all four source-quiver corners, zero-weight arrows and actual
left/right projective actions. `automatic_promotions = 0`.

The proof supplies exact surviving-path bases, zero-DAG local finiteness,
faithfulness by evaluation on vertex idempotents, quotient compatibility,
all-degree separation, and Nat(F_s,F_t)=e_t A_N e_s with its contravariance
made explicit. For the source quiver, dim A_N=3(2^(N+1)-1), while its Phi
corner has dimension2^N. Imposing vc=0 changes that corner to Q plus a
square-zero space, of truncated dimensionN+1. The relation is an authored
algebraic specialization, not a new assertion about source Hodge data.

The pure function is `apoly/theory287_search.py:check_path_defect(value)`.
It returns a full sparse operator, a native path witness, a bound-and-coverage
zero, or explicit debt/rejection. It does not load sources or atlas objects,
write files, bind native objects from literature, or change a ranker. Its
opt-in CLI is:

```sh
python apoly/theory287_search.py --workload theory287-search-design.json
python -m unittest discover -s tests -p 'test_theory287_search.py' -v
```

## Frozen authored panel

Ten literal questions and five recipes were frozen before implementation or
outcomes. Nine questions are mathematical; Q9 deliberately contains a
noncomposable path. Each arm pays ten checker calls, including rejections.

| Recipe | Native decisive | Partial | Orientation rejected | Input rejected | Basis extensions | Product attempts | Composition products |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cutoff zero | 2 | 7 | 0 | 1 | 36 | 39 | 0 |
| Single E projective | 8 | 1 | 0 | 1 | 186 | 120 | 1 |
| Wrong right variance | 8 | 0 | 1 | 1 | 186 | 190 | 1 |
| Erase vertices | 0 | 0 | 0 | 10 | 0 | 0 | 0 |
| Guarded projectives | 9 | 0 | 0 | 1 | 186 | 190 | 2 |

Equal checker calls are not equal computational work. These operation counts
are partial cost diagnostics, not runtime complexity measurements. Vertex
erasure changes the receiver and makes c a zero-weight loop: the guard
rejects a genuinely infinite degree-zero free basis. No erased answer is
transported back to the original question.

The three predeclared feedback calls preserve their first-round receipts.
Q8 repairs same-order right action to opposite composition, giving an exact
zero law. Q10 increases cutoff0 to the supplied bound3, detecting n^3.
Q3's planned projective repair is a no-op: v was already visible on P_E
because L_v(c)=[c,v] in the free receiver. It is not counted as a gain.
Separately, the relation [c,v]=0 makes v invisible on P_E but visible on
P_Phi. That exact counterexample shows the generic coverage debt can be
real while coverage of literal support vertices remains only sufficient.

## Source, checks, and authority boundary

The post-blind exact-source intake reads Markarian2609.21356v1's explicit
two-vertex projective argument and preserves its weights, N1=-vc sign,
matrix/traversal convention, and complex algebraic versus native Hodge
distinction. The source/historical receipt gives pins, anchors, transported
and forgotten data, falsifiers, and reopening conditions. The mirror stayed
read-only. Theory286's missing path/corner realization is supplied in this
declared receiver; source analytic comparisons are not reconstructed.

Seventeen author tests pass: fifteen initial tests and two later Hilbert/
square-zero companions. A separate three-vertex quotient checks a hand-built
full operator. These remain one agent's computational companions, not an
independent-agent review or the all-degree proof. All source/code/design/
result pins and detailed counts are in `theory287-search.json`.

This is useful local construction, with two paid feedback repairs and one
honest no-op. It is one new literal receiver family in the same regular-
detection lineage, not independent training evidence, a blind holdout,
learned ranking gain, global native benchmark advance, or default search
improvement. Remaining debt includes arbitrary nonmonomial normal forms,
zero-cycle quotients beyond the conservative guard, supplied completed
coefficients, and actual Hodge/other native receiver actions.
