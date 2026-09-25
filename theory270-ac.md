# Theory270 AC — a target-stabilizer quotient with native continuations

Baseline `7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b`. The mathematical
construction below precedes the frozen experiment's execution. It changes
the symmetry, not the native goal: row swap alone does not fix `(x,y)`, but
simultaneously swapping the rows and ambient generator names does. This
allows a genuine state quotient while keeping every returned proof an
ordinary literal Andrews–Curtis certificate.

The AC attacker role is reused from Theory269 because the orchestration
thread limit prevented another fresh slot. Main separately staffs fresh
blind and source lanes; this reused attacker is not advertised as blind or
independent. No corpus input, sibling mutation, submission or automatic
promotion is used here.

## 1. The exact goal stabilizer

Work in the ordinary fixed-rank-two receiver with ordered freely reduced
words in `x^{+/-1},y^{+/-1}` and the actual fourteen native moves. Let
`sigma` exchange `x` and `y`, preserving signs and order in each word.
Define

```
rho(r,s) = (sigma(s),sigma(r)).
```

Both maps are involutions and they commute. Letter substitution preserves
free reduction: two adjacent letters cancel before substitution iff their
images cancel afterward. Consequently `rho` preserves total relator length,
and `rho(x,y)=(x,y)` as an **exact ordered tuple**. By contrast both row swap
alone and generator swap alone send `(x,y)` to `(y,x)`.

Conjugating a native operation by `rho` swaps its row addresses and replaces
its ambient conjugating letter by `sigma(letter)`; multiplication sign is
unchanged. In move IDs the involution is

```
0<->1, 2<->4, 3<->5, 6<->12, 7<->13, 8<->10, 9<->11.
```

For inversion this follows from `sigma(r^-1)=sigma(r)^-1`; for right
multiplication from `sigma(rs^{+/-1})=sigma(r)sigma(s)^{+/-1}`; for
conjugation from `sigma(a r a^-1)=sigma(a)sigma(r)sigma(a)^-1`.
The free-reduction observation gives the identity on actual receiver states:

```
rho(apply(s,m)) = apply(rho(s),rho(m)).
```

Thus transporting a native path by relabelling all fourteen allowed
operations gives another native path with exactly the same atom count and
statewise lengths, hence the same peak and work. **Neither row swap nor
generator renaming is inserted as a zero-cost native move.** They are used
to derive a new list of allowed native moves for a different suffix source.
No path between the two orbit representatives is assumed or needed.

The implementation rejects a folded request unless the supplied ordered
target satisfies `rho(T)=T`. Literal search accepts other legal targets.
The theorem needs no fixedness of the initial source. It excludes rank
changes and does not claim that arbitrary relabellings fix an arbitrary goal.

## 2. Nonfree orbits and witnessed path transport

The key is `min(s,rho(s))`; no orientation coordinate is appended. Distinct
states can therefore have the same key. A fixed state has the form
`(r,sigma(r))`; in particular the target itself is fixed. The action is not
free, and this proof never assumes a two-element fibre at a fixed point.

For completeness, a quotient edge can retain a native move at a chosen
representative. From an actual state `g*rep`, where `g` is identity or `rho`,
apply the relabelled move `g*m`. Equivariance gives an actual state in the
next orbit. Recompute its relation to the next representative, choosing
identity if the state is fixed. Induction lifts every finite witnessed
quotient path, preserving its step-by-step total lengths and number of
atoms. If its last orbit is the orbit of a fixed target, that orbit is the
singleton `{T}`, so every such lift ends at the exact ordered target.
There is no final alignment cost or alignment shortcut.

This is the changed guard relative to Theory268: its row-swap path lift was
valid but could end at the wrong ordered target. Theory269's orientation
key repaired that problem without compressing states. Here the target-fixed
symmetry makes nontrivial quotienting safe for the stated receiver.

An exact finite-state count illustrates the genuine reduction. Let
`n_0=1` and `n_k=4*3^(k-1)` for `k>0` count reduced rank-two words of length
`k`. At total-length cap `B`, there are

```
N_B = sum_{i+j<=B} n_i n_j
F_B = sum_{k<=floor(B/2)} n_k
(N_B+F_B)/2 rho-orbits.
```

The fixed-state count follows from the literal relation `s=sigma(r)`; the
orbit formula counts each nonfixed pair once. For `B=4`, these numbers are
865 states, 17 fixed states and 441 orbits, a reduction by 424 states.
This counts state keys, not proof histories, cost labels or interpreter
memory; the target and swapped target remain two different singleton orbits.

## 3. Target-fixed continuation dominance

Fix finite integer resource caps `(A,B,W)` for atoms, peak total relator
length and work. Work includes the starting state's length. Suppose native
prefixes `P:S->u` and `Q:S->v` are both admitted under these caps, lie in
the same `rho`-orbit, and satisfy

```
a(P)<=a(Q),     w(P)<=w(Q).
```

Choose `g` in `{identity,rho}` with `u=g(v)`. If `R:v->T` is any suffix
making `Q;R` feasible, equivariance supplies the actual native suffix
`g(R):u->g(T)=T`. Its statewise lengths equal those of `R`, so

```
a(P;g(R)) = a(P)+a(R),
w(P;g(R)) = w(P)+w(R)-length(v),
p(P;g(R)) = max(p(P),p(R)).
```

The atom/work bounds follow from their inequalities for `Q;R`.
The peak bound follows because both prefixes were separately admitted
under the **same fixed** `B`, and `p(R)<=B`. Therefore `P;g(R)` is a
certificate from the original literal source `S` to the original exact
target `T` within all caps. Only the suffix is transported, not the prefix
or the task's input source. This proves continuation-safe cross-orbit
dominance, not merely path lifting.

The proof generalizes to any group of native move-graph automorphisms that
preserves the state cost and fixes the exact target. The implementation here
uses only this explicit two-element subgroup. A group preserving a goal
orbit but not fixing the requested goal does not satisfy the premise.
The inherited Theory268 wrong-orientation example supplies its falsifier.

Historical peak is retained and checked, but it is not compared as a third
optimization coordinate. Theory269's `(atoms,peak,work)=(2,3,7)` versus
`(4,2,10)` same-endpoint example still forbids reusing a label table after
lowering the fixed peak cap. No new peak-optimality claim is made.

The search retains one Pareto frontier of `(atoms,work)` per orbit, together
with the actual native path and literal endpoint of each kept label. Every
expansion still applies all fourteen actual operations at that literal
state. The only terminal test is literal equality to `T`. The full proof
certificates and useful alternative returned paths are never identified
merely because states share an orbit.

## 4. Termination, finite capped completeness and budgets

The cap bounds the number of states and integer cost pairs. Once a label is
removed by a dominator, the dominator or a transitive successor continues to
dominate it in the same orbit. No removed pair can be reinserted. Hence an
online-unrestricted search terminates on the finite capped graph.
Repeated application of Section3 preserves existence of any feasible
continuation through pruning. Exhausting the queue without a target therefore
proves infeasibility under the exact supplied native caps.

Both `budget=None` and a run that actually exhausts its finite queue can
support that conclusion. An exhausted online call quota instead gives
`budget_stop`, including a partially expanded node; it is not mathematical
nonreachability. The theorem does not bound the required practical runtime,
prove general AC, optimize the returned certificate or guarantee success at
a fixed online quota. Reopening conditions retain the native receiver,
exact target, atom/peak/work caps and, for quota stops, the call budget/order.

## 5. Frozen experiment

The separately pinned implementation and raw input deck are in
`theory270-ac-freeze.json`. Experimental outcomes, native certification and
all-in accounting are appended below after the frozen run; none of the
mathematical statements above depends on a favorable empirical outcome.

The deck contains sixteen total-length-six freely reduced ordered inputs
with abelianization determinant `+/-1`. It takes the least salted hashes,
skipping already selected `rho`-orbits, from 992 eligible raw inputs in 500
orbits. It first excludes the `rho`-orbits of the five pinned predecessor
panels and the inherited orientation counterexample; at this new input
length all 992 candidates remain eligible. Selection uses neither solver
success nor native reachability. These are new literal/orbit inputs in an
existing mathematical family, not a whole-lineage or temporal holdout.

Both arms use fixed `(A,B,W)=(4,8,32)`, total-length/FIFO priority and native
move order `0..13`. Their online quota is 768 attempted native applications
per case, including loops and rejected endpoints. The frozen protocol also
runs both with `budget=None` under the same finite resource caps. The latter
runs are explicitly **outside the online quota**, not extra online successes.
There is no offline guide, precomputed native graph or transition cache.

| Fresh sixteen-input comparison | Literal | Target-stabilizer fold |
| --- | ---: | ---: |
| Online found / quota stops | 3 / 13 | 3 / 13 |
| Online native applications | 10,138 | 10,138 |
| Online retained keys, summed across cases | 4,336 | 4,274 |
| Online retained cost labels, summed | 4,343 | 4,282 |
| Online cross-literal dominance prunings | 0 | 66 |
| Unrestricted found / capped infeasible | 3 / 13 | 3 / 13 |
| Unrestricted native applications | 32,494 | 32,326 |
| Unrestricted retained keys, summed | 6,049 | 5,881 |
| Unrestricted retained cost labels, summed | 6,065 | 5,899 |
| Unrestricted cross-literal dominance prunings | 0 | 113 |

The fresh reduction is 168 native applications in the unrestricted runs,
all from `fresh-11` (154) and `fresh-15` (14); both are capped negatives,
not newly solved problems. The three positive fresh cases return identical
native paths under all four configurations: `fresh-00:[12,11]`,
`fresh-01:[8,4,4]`, `fresh-02:[8,2,4,3]`. Their respective
`(atoms,peak,work)` triples are `(2,6,12)`, `(3,6,15)`, `(4,6,18)`.
The fold is genuinely active even in the equal-quota runs, but it has no
online solve-rate or native-call improvement on this fresh deck. Summed
retained-key counts are not a measurement of peak heap or memory use.

Three separate controls and one inherited calibration remain separately
typed in the evidence. The controls are the wrong ordered target `(y,x)`,
the nonunimodular `(x^2,y^2)`, and the fixed nonterminal `(x^-1,y^-1)`.
The inherited Theory268/269 source `(x^-1,xy)` uses its own frozen
`(A,B,W)=(3,5,600)` and quota 2,000. It is not a fresh success.

| Separate case | Literal unrestricted calls | Fold unrestricted calls | Exact bounded answer |
| --- | ---: | ---: | --- |
| Wrong ordered target | 8,120 | 4,088 | infeasible at `(4,8,32)` |
| Nonunimodular control | 4,172 | 2,114 | infeasible at `(4,8,32)` |
| Fixed nonterminal | 42 | 28 | `[0,1]`, `(2,2,6)` |
| Inherited calibration | 112 | 112 | `[11,4,0]`, `(3,3,10)` |

Across all twenty inputs, unrestricted calls fall from 44,940 to 38,668,
but 6,104 of the 6,272 saved calls belong to those controls, not the fresh
panel. Both online arms still find five cases; their all-case call reduction
is only fourteen, entirely from the fixed-nonterminal control. The strongest
bounded savings occur when source symmetry makes both orientations readily
available. The theorem does not require this source symmetry, and the fresh
deck supplies no evidence of a comparably large practical gain.

## 6. Verification and full cost ledger

An independently implemented literal path-tree enumerator, inherited and
pinned from the Theory269 independent review, visits all native words through
the supplied caps without state deduplication or dominance. All forty
unrestricted arm outcomes agree with its twenty bounded feasibility answers.
The twenty returned certificates across online/unrestricted configurations
are independently replayed by the pinned read-only sibling verifier. All
literal endpoints, state histories, atom counts, peaks and work agree; these
are repetitions of five successful input cases, not twenty independent
mathematical families. No sibling file is written and no certificate is
submitted to the competition.

The separate finite symmetry audit checks the equivariance identity on
865 states of total length at most four and all fourteen native moves:
12,110 identities costing 24,220 native applications. It verifies 17 fixed
states and 441 orbits, and confirms that `(x,y)` and `(y,x)` occupy distinct
orbits. This finite audit corroborates, but does not replace, the algebraic
proof on every finite freely reduced word in Section1.

| Cost category, one complete frozen build | Count |
| --- | ---: |
| Search-native calls, all four configurations/all cases | 107,250 |
| Search preprocessing-native calls | 0 |
| Separate finite symmetry audit, local native calls | 24,220 |
| Final local certificate replay, native calls | 56 |
| Total local native calls | 131,526 |
| Independent read-only sibling native calls | 56 |
| Independent unpruned path-tree native calls | 344,274 |
| Symbolic orbit canonicalizations in searches | 38,928 |
| Additional symbolic `rho` dominance checks | 916 |

There are additionally forty initial folded-target fixedness checks.
Canonicalization and guard/heap/proof-history work are real overhead; this
ledger does not identify them with native application costs. In particular,
the cost of saving a few transitions may exceed their runtime value. The
search's event lists retain histories for auditing; the mathematical state
quotient is not a claim that this instrumented implementation halves memory.

Seven tests pass, including independent move equivariance at length cap three,
all 49 sources at length cap two compared with an unpruned oracle under
`(A,B,W)=(2,4,12)`, actual suffix transport from a nonfixed source, zero-atom
wrong-target rejection, nonfixed-target rejection, the inherited counterexample,
and typed budget/rank guards. A second complete instrumented build exactly
reproduced the frozen JSON after JSON normalization and counted 131,526 local,
344,274 independent-tree and 56 sibling native applications, matching every
native category above. Its seven-test rerun counted 9,691 local and 16,366
independent scratch-native calls. `theory270-ac-accounting.json` records this
additional validation separately. The two named complete builds plus two
named unit suites cost 282,434 local, 721,280 independent scratch and 112
sibling native applications in total; neither rerun is hidden inside the
768-call online budget. Independent review costs are separate again.

Reproduction from the repository root, with the working Python environment:

```sh
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory270_ac.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory270_ac_experiment.py
```

The experiment verifies the stored freeze against current code and source
digests before execution. A changed dependency requires a new evidence
revision, not overwriting this frozen result. Key SHA-256 pins are:

- Freeze: `9ddbaa00c93eca3dccc4c8d842620fb0574caf52cfb3260d129d5945e068a289`.
- Frozen result: `e0d5e2e7162a0f2959f5665e78c714fa4166d7e9b82dbd24d2c1e8c36331ce99`.
- Search implementation: `b2456c761702ec10aabcac58cac7c01b422814b4a78143a7320c6df5b7738185`.

## 7. Authority, limits and successor

This lane supplies a mathematical target-fixed continuation theorem, an
explicit ordinary rank-two instantiation, and computational validation of a
frozen bounded implementation. It is advisory until main adjudication;
independent review is separately authored. There is no automatic promotion,
training, default-policy change, general AC result, optimal-certificate claim,
rank-changing transport, finite-quota completeness or measured runtime speedup.
The nonfree action and fixed-target guard are essential to the proof, not
optional annotations. The earlier row-swap obstruction remains valid.

The useful positive is real state-key compression with exact ordered-target
and native-resource semantics. Its fresh empirical benefit is small. A
successor should freeze a larger resource deck and explicit wall-clock/
allocation accounting, or examine a larger **proved exact-target stabilizer**
before querying outcomes. It must not enlarge the symmetry merely because
an orbit is convenient, nor count this campaign's finite negatives as global
obstructions. The current guard permits reopening with larger native caps,
different exact receivers/targets that satisfy a freshly proved stabilizer,
or larger online quotas; it does not silently reuse frontiers across peak caps.
