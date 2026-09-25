# Theory272 AC — paid signed transport and peak-filtered reachability

Baseline `a436032b688980c514780ae6f0e5e21968ab7c75`. This fresh attacker
uses the unchanged ordinary rank-two fourteen-move receiver, exact ordered
target `T=(x,y)`, and no corpus, sibling writes, submissions or commits.
The prospective panel and implementation were frozen before any new unit
or solver runs in `theory272-ac-freeze.json`. Admission belongs to main;
`automatic_promotions=0`.

## 1. Scope, inherited obstruction, and the changed conclusion

Theory271 classifies the 64 natural signed row/ambient transformations:
eight fix `T`, but only identity and the unsigned simultaneous row/generator
swap preserve native edges. All six other target-fixed transforms have
literal one-edge-to-nonedge counterexamples. That obstruction remains true.
This lane does **not** invent a same-cap signed quotient.

The new result is instead a uniformly and exactly costed path transport.
It preserves peak total relator length while generally increasing atom and
work costs. Consequently, all eight transformations preserve native
**peak-capped reachability**, and preserve the minimum attainable peak.
This filtered-reachability statement is stronger than a collection of
endpoint repairs, but weaker than native-edge or all-resource symmetry.

The executable comparison asks whether the resulting paid left-multiplication
macros help as proposals under unchanged native caps. Success would be a
fresh online improvement after charging every native application. The
observed result is negative; that does not affect the path theorem.

## 2. Exact native transport for every signed edge

Write a target-fixed signed transformation as `g=(p,e)` with row
permutation `p` and signs `e_i`. Its ambient signed substitution satisfies
`alpha_g(x_{p(i)})=x_i^{e_i}` and

```
F_g(r)_i = alpha_g(r_{p(i)})^{e_i}.
```

Each `F_g` preserves freely reduced total length. A source move in row
`p(i)` is transported as follows, writing `R=F_g(r)` and `j=1-i`:

| Source native move | Transported native word |
| --- | --- |
| invert row `p(i)` | invert row `i` |
| conjugate row `p(i)` by signed letter `a` | conjugate row `i` by `alpha_g(a)` |
| right multiply row `p(i)` by row `p(j)^s`, `e_i=+1` | right multiply row `i` by row `j^(s e_j)` |
| same multiplication, `e_i=-1` | invert `i`; right multiply `i` by `j^(s e_j)`; invert `i` |

In the last line the desired transformed endpoint is
`R_j^(-s e_j) R_i`. The actual native path is

```
R_i -> R_i^-1 -> R_i^-1 R_j^(s e_j) -> R_j^(-s e_j) R_i.
```

All words are freely reduced after native application. Let `L` and `L'`
be the total lengths before and after the source edge. The three new
endpoints have lengths `L,L',L'`: the first inversion preserves length,
and the last inversion identifies the preceding length with the final one.
Thus this expansion never exceeds the original edge's endpoint peak,
even with cancellations, empty rows, or unequal row lengths. No relator
conjugation or left multiplication has been inserted as a free atom.

For a native path `P=(m_1,...,m_A)` with states `s_0,...,s_A`, put
`L_k=length(s_k)` and let `D_g(P)` mark those multiplication edges whose
output row under `g` has negative sign. With `b=|D_g(P)|`, literal expansion
`E_g(P)` has the exact cost formulas

```
A(E_g P) = A(P) + 2b,
B(E_g P) = B(P),
W(E_g P) = W(P) + sum_{k in D_g(P)} (L_{k-1}+L_k).
```

Work includes the initial state once. For example `g=((0,1),(-1,+1))`
maps native move2 at `T` to `[0,2,0]`, with cost `(3,3,10)` instead of
the source edge's `(1,3,5)`. Theory271's special two-atom endpoint repair
has `(2,3,8)` and remains shorter: this new uniform macro is not claimed
optimal at every state. In particular it does not remove any of the six
one-edge obstructions or authorize same-resource dominance.

The resource corridor, valid without additional hypotheses, is

```
A(E_g P) <= 3 A(P),
W(E_g P) <= 3 W(P) - L_0 - L_A,
B(E_g P) = B(P).
```

The work inequality uses the sum over **all** edge endpoints,
`sum_k(L_{k-1}+L_k)=2W-L_0-L_A`. The exact defect, not only the loose
bound, is retained by the executable certificate transport.

## 3. Signed action, non-strict path coherence, and the peak theorem

With `g=(p,e)` applied after `h=(q,d)`, the group law is

```
g*h = (q o p, (e_i d_{p(i)})_i),     F_g F_h = F_{g*h}.
```

The eight actions form the signed permutation group on two positions.
On path words, `E_g E_h` is generally not literally `E_{g*h}`. For
inversion and conjugation edges the two words agree. For multiplication,
the only discrepancy occurs when both transported row signs are negative:
double expansion inserts two adjacent equal inversion pairs around the
middle multiplication. Deleting those pairs yields `E_{g*h}`. This proves
coherence on paths modulo the relation `I_i I_i = empty`; concatenate the
edgewise identities for arbitrary paths. Transport sends any such pair to
another such pair, so this equivalence is respected.

This quotient of path words is **not** a quotient of costed certificates.
Deleting an adjacent inversion pair at a state of length `L` removes two
atoms and `2L` work, while preserving the peak. For the negative first-row
action applied twice to move2, the expanded word is `[0,0,2,0,0]`, not
`[2]`. At `T` the costs are `(5,3,15)` and `(1,3,5)`. Thus strict group
coherence at zero resource cost would be false. Native histories are kept,
not silently normalized during the measured search.

**Peak-filtered reachability theorem.** For any legal states `S,U`, signed
element `g`, and integer peak cap `B`, a native path `S -> U` exists with
peak at most `B` iff a native path `F_g(S) -> F_g(U)` does. Forward
transport is Section2. Apply the inverse group element for the converse.
In particular, since every `F_g(T)=T`, the minimum peak required to reach
the exact ordered target is signed-invariant, with infinity assigned when
no path exists. This is a proved receiver-local statement about native
paths; it neither proves that arbitrary inputs reach `T` nor computes an
uncapped answer.

At fixed `B` there are finitely many literal rank-two states, so this
is equivalently a signed symmetry of connected components of the
peak-filtered native graph. It is not a symmetry of its native adjacency
relation. Introducing finite atom/work caps changes the receiver question
and invalidates an unqualified signed-orbit identification.

## 4. Prospective experiment and unchanged authority boundary

The frozen raw deck selects 12 distinct signed orbits of freely reduced
length-eight unimodular ordered sources by salted hashes, excluding every
predecessor signed orbit from Theory265–271 and the inherited calibration.
There are 10,560 raw sources, 10,360 eligible literals and 1,333 eligible
signed orbits. No solver success or reachability filter is used. Signed
orbits serve input exclusion only, never search pruning.

All three arms use `(A,B,W)=(5,10,42)`, total endpoint length/FIFO priority,
and online quota 2,048 attempted native applications. Literal and `C2` use
native move IDs 0–13; `C2-paid-left` first proposes the four explicitly
expanded words `[0,3,0]`, `[0,2,0]`, `[1,5,1]`, `[1,4,1]`, then all
fourteen singleton native moves. This order was frozen before outcomes.
All arms retain actual literal paths. Only the proved unsigned `C2`
action can identify state keys.

Every attempted macro atom is charged, including partial macro rejection
and quota stops. Every intermediate state contributes its actual work and
is checked against the peak cap. Macro proposals exceeding the remaining
atom cap are skipped without native computation. Because all singleton
native proposals remain, exhaustive completeness is unchanged: literal/C2
continuation dominance is already proved; extra native paths add no new
endpoint beyond the native graph. Online quota stops are separately typed
from finite capped infeasibility. No transition cache or offline guide is
used, and measured replay/replicate costs are not free.

## 5. Frozen outcomes, including the negative practical result

All 48 exhaustive arm decisions on 12 fresh cases and 4 controls agree with
the inherited independent-kernel literal exact-depth/minimum-work oracle.
The ten unsuccessful fresh cases are capped negatives only in exhaustive
mode; online they are quota stops. The recorded histories retain every
case, including all negatives.

| Fresh 12 aggregate | Literal | C2 | C2 + paid left |
| --- | ---: | ---: | ---: |
| Online found / quota stops | 2 / 10 | 2 / 10 | 2 / 10 |
| Online native calls | 21,390 | 21,390 | 21,615 |
| Exhaustive found / capped negatives | 2 / 10 | 2 / 10 | 2 / 10 |
| Exhaustive native calls | 65,982 | 65,296 | 70,237 |
| Online retained keys, summed | 7,037 | 6,921 | 6,809 |
| Exhaustive retained keys, summed | 8,716 | 8,444 | 8,508 |
| Online sum per-case plain median seconds | 0.4573 | 0.5654 | 0.5673 |
| Exhaustive sum plain seconds | 1.2514 | 1.4355 | 1.5140 |
| Online Python allocation peak sum, bytes | 22,965,360 | 25,001,796 | 24,348,527 |
| Exhaustive Python allocation peak sum, bytes | 28,721,962 | 30,807,862 | 31,543,560 |

The paid arm uses 225 extra online and 4,941 extra exhaustive native calls
relative to `C2`, with no additional solves. Its fresh exhaustive macro
count is 2,004 starts and 241 completed proposals; failed partial attempts
remain charged. Peak sums are separate-search Python allocation peaks,
not simultaneous memory usage or RSS. Timing is descriptive shared-host
evidence, with no CPU isolation and no stable speedup claim.

The two fresh solutions are identical in every arm, phase and repeat:
`fresh-06:[2,5,10,2,1]` has `(5,8,27)` and
`fresh-08:[2,6,5,3]` has `(4,8,23)`. Full native certificates and inherited
independent traces are retained, including per-repeat certificate digests.

Controls remain separate. Wrong order is genuinely repaired in five native
atoms, never by zero-cost target identification. The nonunimodular control
is capped-negative. The negative target uses `[0,1]`. On the inherited
left-counteredge source `((y^-1 x),y)`, the paid arm reaches the same
three-atom certificate `[0,3,0]` in 26 calls versus 42; this is a control
scheduling improvement, not a fresh success or a minimum-path claim.
Its two-atom alternative from Theory271 remains valid and shorter.

## 6. Validation, accounting, and bounded successor

Five tests passed in one instrumented invocation. They check every native
edge on every state of total length at most 3 under all eight actions;
independently replay all expanded paths; test all 64 action compositions
and all 14 move coherences; reject free transport; compare all cap-two
states with an independent literal bounded oracle; check partial macro
budgets 0–3 and inherited baseline agreement. The independent word kernel
is inherited from Theory270, not advertised as a newly independent lineage.
The all-word proof in Sections2–3 is the mathematical authority; finite
testing is supplemental and no Lean verification is claimed.

The one frozen build ran 240 measured searches: two plain online passes,
one plain exhaustive pass, and one separate memory pass per phase, for
three arms and 16 cases. The complete ledger is:

| Category | Calls |
| --- | ---: |
| All measured native search attempts | 748,305 |
| All measured final native replays | 285 |
| Eight full-history signed transport receipts | 80 |
| Inherited independent exhaustive oracle | 370,272 |
| Inherited independent returned-certificate replay | 114 |
| Unit suite author-native applications | 98,012 |
| Unit suite inherited-independent applications | 54,586 |
| All measured C2 canonicalizations | 272,546 |
| Search preprocessing native applications | 0 |

Thus the build and unit suite together cost 846,682 author-native and
424,972 inherited-independent applications. The build takes 48.0892s
before serialization, including 46.4447s in measured searches; the unit
suite takes 4.2446s. Initial raw freeze creation is separate and uses zero
native calls. A fresh review has its own ledger and must not overwrite this
one. There were no unsuccessful unrecorded test/build executions.

Reproduce read-only with the audited interpreter wrapper and absolute paths:

```bash
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory272_ac.py -v
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory272_ac_experiment.py --freeze
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory272_ac_experiment.py
```

The generator checks pinned dependencies and reconstructs the raw freeze
before search. Numerical decisions and event digests are deterministic;
wall/allocation measurements are original execution receipts. Freeze digest
is `ce4b619fffbd60030000d0d951372b940065dafb6a3c43f64c35dcdb3fe6f2af`;
evidence digest is `7c104b0bdca9159970b24b239834d4a983c5a81f73de9dfdbe52f55d2d9fdc26`.

The strongest successor is a peak-filtered signed-component construction
with explicitly lifted native paths, or state-adaptive paid macros tested
on another prospective deck. No default policy change is supported here.
The failed macro-first order is frozen, not universal evidence against
all macro policies. Reopen finite negatives only after changing the stated
caps/receiver/goal, and online stops also after changing quota or order.

This is one AC mathematical family. Repeated profiles, eight transforms,
and signed-orbit companions are not independent learning examples. The
trajectory lane supplies exact typed expansion/rejection traces and a cheap
symbolic baseline; training and reinforcement learning remain off. Temporal
and whole-lineage holdouts are not supplied by this within-family panel.
Main owns the broader blind halo, corpus lane, independent review and
authoritative atlas/grammar integration; this attacker used no literature
and made no changes outside its owned AC files.

## 7. Post-experiment alternate proof: endpoint alignment telescopes

The frozen proposal order and all measurements above are unchanged. A
subsequent proof audit gives a stronger **global** transport bound, without
new search, native runs, or evidence rewriting. Retain the edgewise
construction as a local compositional route, but do not mistake its
per-edge overhead for a necessary cost of signed transport.

Factor `F_g = I_e B_g`, where `B_g` applies the row permutation and ambient
signed substitution, without output row inversion; `I_e` inverts each
negative output row. Let `q` be the number of negative output signs, at
most two. Crucially, `B_g` is a native move-graph automorphism, although
generally it does **not** fix the exact target. Its transported move
permutes row addresses, substitutes the conjugating letter, and keeps
right-multiplication signs unchanged. This follows directly from the
product, inverse and conjugation identities of the ambient automorphism.
It preserves every state length and all path costs.

For any original native path `P:S -> U`, the following is a fully paid
native path with the required signed endpoints:

```
F_g(S) --q row inversions--> B_g(S)
       --B_g(P)-----------> B_g(U)
       --q row inversions--> F_g(U).
```

The two alignment blocks invert the same addressed rows; different-row
inversions commute and each has order two. Therefore the path has exactly

```
A_boundary = A(P) + 2q,
B_boundary = B(P),
W_boundary = W(P) + q(L_0 + L_A).
```

Every alignment state has the corresponding endpoint length. In
particular, a path ending at `T` yields a path ending at the literal
`F_g(T)=T` with overhead at most four atoms and `2(L_0+2)` work.
There is no free row inversion, no target-orbit identification, and still
no same-cap signed dominance. Applying the inverse signed action proves
the peak-filtered theorem by this independent alternative route as well.

The global bound can be much better than expanding every affected edge;
the edgewise route can be better when it has few bad edges. Neither is
claimed optimal. A future signed portfolio must compare and charge these
concrete candidate paths under its actual caps. The frozen macro-first
experiment did **not** test this boundary-alignment portfolio, so its
negative outcome cannot adjudicate that successor.
