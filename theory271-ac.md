# Theory271 AC — maximality of the natural signed stabilizer

Baseline `5ae54e5242d25db93bb6edf98750a9483f1044e6`. This fresh attacker
lane has no corpus input, source downloads, sibling writes or submissions.
It sharpens the receiver-local theorem before running the new panel. All
admission remains with main; `automatic_promotions=0`.

## 1. The natural class and exact classification

Keep the ordinary rank-two receiver's fourteen moves: relator inversion,
**right** multiplication by another relator or its inverse, and conjugation
by one signed ambient generator. Let `T=(x_1,x_2)` be the exact ordered
target. Consider transformations

```
F(r)_i = alpha(r_{pi(i)})^{epsilon_i},
```

where `pi` permutes the two rows, each `epsilon_i` is `+1` or `-1`, and
`alpha` is a signed permutation of the two ambient generators. There are
`2*4*8=64` such natural transformations. Word exponent `-1` means group
inverse, including reversal of letter order. Fixedness `F(T)=T` forces

```
alpha(x_{pi(i)}) = x_i^{epsilon_i}.
```

Thus exactly eight members fix the ordered target. Among them, **exactly
two are automorphisms of the actual native move graph**: identity and
Theory270's combined unsigned row/generator swap `rho`.

Proof of the exclusion, not a search inference: suppose `epsilon_i=-1`,
put `j=1-i`, and apply one positive right-multiplication move to row `pi(i)`
of `T`. Its other row remains a singleton. Under `F`, the changed row is

```
(x_i^{-1} x_j^{epsilon_j})^{-1} = x_j^{-epsilon_j} x_i.
```

This is a freely reduced word of length two beginning in generator `j`.
No native move from `T` has that endpoint. Inversion leaves row lengths
one; right multiplication creates a length-two word **beginning in its
own row generator**; single-letter conjugation is a loop or gives length
three in the changed row. Therefore a native edge at `T` maps to a
nonedge. This excludes all six target-fixed signed members with a negative
row sign, even if move relabeling were allowed to depend on the state.
The two all-positive members are identity and `rho`; Theory270's all-word
equivariance proof supplies sufficiency for the unchanged receiver.

This is maximality **inside this explicit 64-member natural class**, not a
classification of arbitrary native-graph automorphisms. It is also not a
claim that signed generator substitution alone fails equivariance:
ambient signed substitutions alone do preserve right multiplication, but
the negative target signs must be repaired by row inversions to fix `T`.
Those row inversions cause the obstruction.

## 2. A minimal cost witness and the changed guard

Every forbidden image above does have a native two-atom repair from `T`.
Writing `k=-epsilon_j`, right-multiply row `i` by row `j` to exponent `k`,
then conjugate row `i` by `x_j^k`:

```
x_i -> x_i x_j^k -> x_j^k (x_i x_j^k) x_j^{-k} = x_j^k x_i.
```

Its statewise total lengths are `(2,3,3)`, hence `(atoms,peak,work)=(2,3,8)`.
The nonadjacency proof makes two atoms minimal. The transformed original
one-atom edge would falsely claim `(1,3,5)`. Thus this obstruction already
breaks cap-preserving transport at `(A,B,W)=(1,3,5)`; supplying a correct
endpoint macro does not restore Theory270's same-resource dominance rule.
All six original edges and all six minimal repairs are retained as literal
native certificates. No row operation is inserted as a free atom.

The operational conclusion is to keep the proved `C2` quotient, not invent
a signed search arm. Reopen after a genuinely changed native move set (for
example explicitly costed left multiplication), or a proved different
target-fixed graph symmetry. Merely enlarging the sample does not reopen
this exact obstruction. A cost-inflating signed macro theorem would be a
different guarded construction, not a same-cap quotient.

## 3. Prospective larger comparison

The new raw deck and protocol are frozen in `theory271-ac-freeze.json`
before any deck search. The mathematical obstruction above does not depend
on its outcomes. The only compared arms are the identical pinned T270
literal and `C2` engines. They use native paths, exact ordered targets,
unchanged priority and move order, and fixed atom/peak/work caps. Online
quota stops and genuine finite-queue exhaustion remain separately typed.

Wall-clock profiling, canonicalization timings and Python allocation peaks
are separate passes, not equal-native-budget performance surrogates.
Every repeat is charged in all-in accounting. No search transition cache,
offline guide, training or default policy promotion is introduced.

## 4. Validation and authority

The exact classification has a receiver-local written proof and executable
hostile witnesses, not a Lean verification or a general AC conclusion.
The inherited independent native kernel supplies an exact-depth literal
minimum-work dynamic-programming oracle. At fixed depth, retaining the
least work for one literal state is sound because continuation depends
only on that state and adds the same suffix costs; historical peaks have
already passed the same fixed peak cap. The new oracle is checked against
the unmerged path tree on all cap-two states, and is never given a symmetry
key. Its code lineage is explicitly inherited, not advertised as a new
independent family. Main will arrange a fresh independent review.

## 5. Frozen outcomes and real overhead

The deck selects 24 new `rho`-orbits at exact total length eight from
10,560 raw unimodular tuples. Excluding historical orbits leaves 10,556
literals in 5,278 orbits. Selection uses salted raw-input hashes, never
success. Both pinned T270 engines use `(A,B,W)=(5,10,42)`, native IDs
`0..13`, total-length/FIFO priority, and an online quota of 2,048 attempts.
The exhaustive phase disables only that online quota. All 54 exhaustive
answers, including controls, agree with the independent literal DP oracle.

| Fresh 24-case measure | Literal | Proved C2 fold |
| --- | ---: | ---: |
| Online found / budget stops | 4 / 20 | 4 / 20 |
| Online native applications | 43,368 | 43,368 |
| Exhaustive found / capped infeasible | 4 / 20 | 4 / 20 |
| Exhaustive native applications | 138,796 | 138,782 |
| Online retained keys, summed | 13,928 | 13,853 |
| Exhaustive retained keys, summed | 17,211 | 17,108 |
| Online cross-literal prunings | 0 | 88 |
| Exhaustive cross-literal prunings | 0 | 111 |
| Online sum of per-case median plain wall seconds | 1.2595 | 1.4922 |
| Exhaustive sum of single-pass plain wall seconds | 3.5531 | 3.9786 |
| Online sum of per-case traced Python peaks, bytes | 30,883,772 | 32,554,210 |
| Exhaustive sum of per-case traced Python peaks, bytes | 47,412,206 | 49,408,716 |
| Online maximum per-case traced Python peak, bytes | 2,180,258 | 2,322,316 |
| Exhaustive maximum per-case traced Python peak, bytes | 3,762,744 | 3,920,852 |

The entire fresh native-call saving is 14 calls on capped-negative
`fresh-22` (6,594 versus 6,580). The fresh plain wall measurements favor
literal search: fold wall is about 18.5% higher online and 12.0% higher
exhaustively. The traced peak sums are about 5.4% and 4.2% higher for the
fold. These are actual measurements of this instrumented engine, not an
asymptotic claim. Each peak is a separate search's Python allocation peak;
their sum is **not simultaneous peak memory or RSS**. In-memory path/event
histories are included, so this is not a pure state-table space census.

The canonicalization-only profiling passes time 34,165 online and 56,465
exhaustive key calls for the fresh fold, totaling 0.2848 and 0.4723 seconds.
They include the existing `rho` state validation. Their timed-wrapper
overhead is not mixed into the plain wall samples; separate tracemalloc
passes have their own, substantially larger instrumentation overhead.
The whole run used a shared host with no CPU/frequency isolation, and one
small validation suite overlapped execution. Therefore the results are
descriptive local overhead evidence, not a stable cross-machine speed ratio.

All four fresh solutions use identical native paths across literal/fold,
online/exhaustive and every measured repeat:

| Case | Native move list | (atoms, peak, work) |
| --- | --- | --- |
| fresh-00 | `[11,11,4,4]` | `(4,8,23)` |
| fresh-02 | `[1,5,5,13,11]` | `(5,8,35)` |
| fresh-18 | `[12,4,8,2,4]` | `(5,8,31)` |
| fresh-19 | `[10,5,10,3,4]` | `(5,8,31)` |

The full certificates and independently replayed literal traces are in the
evidence, with per-repeat certificate digests pointing to those identical
stored outcomes. No unsuccessful bounded search is a general AC obstruction.

Controls are kept separate. The wrong-order source `(y,x)` becomes genuinely
solvable with the enlarged five-atom cap: `[2,5,6,2,1]` has `(5,3,15)` and
the exhaustive oracle has no depth below five. This is a literal five-move
repair, **not** a zero-cost identification with `T`. Its calls are 686 versus
392. The nonunimodular source remains capped-infeasible, at 30,618 versus
15,358 exhaustive calls. The fixed negative target has its inherited
`[0,1]` solution at 42 versus 28 calls. Of the 15,582 all-case exhaustive
calls saved, 15,568 belong to these controls, not the fresh panel.

## 6. Complete execution ledger and successor

One complete frozen build performed 432 measured search invocations:
three plain online repeats, one plain exhaustive pass, and separate
canonicalization and memory passes for each arm/phase on all 27 cases.
Every repeated native computation is charged, rather than treating the
profiles as free execution. The build's ledger is:

| Category | Cost |
| --- | ---: |
| Native search applications, all measured repeats | 1,434,006 |
| Native final-certificate replay, all repeats | 416 |
| Signed-class adjacency/certificate validation | 32 |
| Inherited-independent-kernel literal DP oracle applications | 398,860 |
| Independent returned-certificate replay applications | 104 |
| Symbolic search canonicalizations, all repeats | 380,246 |
| Search preprocessing native applications | 0 |
| All measured search wall seconds, profiling included | 104.5175 |
| Whole build wall seconds before serialization | 107.9613 |

Whole-build time additionally includes raw selection reconstruction,
pre-run garbage collection, classification, independent oracle and trace
replay. Initial freeze creation and unit validation are separate. Five unit
tests passed twice; the second run instrumented exact call counts. The two
identical suites together cost 56,612 author-native and 296,744 inherited
independent-native applications (first-suite counts inferred from the
unchanged deterministic suite, explicitly recorded in the unit receipt).
The instrumented suite's wall was 1.2097 seconds. Thus all named build and
unit executions cost 1,491,066 author-native and 695,708 independent-native
applications. Any separately authored review has its own cost ledger.

Reproduce without modifying the frozen files:

```sh
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory271_ac.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory271_ac_experiment.py --freeze
PYTHONDONTWRITEBYTECODE=1 python apoly/theory271_ac_experiment.py
```

The runner checks every dependency digest and reconstructs the frozen raw
selection before search. Numerical outcomes and event/certificate digests
are deterministic; wall and allocation measurements are execution receipts,
not expected byte-identical rerun values. Freeze SHA-256 is
`d34453e979efe9dc5226fce4618832500817a2ad6b898564a77062841ed91b8b`;
evidence SHA-256 is
`1f453027c0b044ecc3c83f2c56aa5a136d9fe35e93462b1c3bce55d3f5cc00a6`.

The outcome is a proved separator plus bounded overhead evidence: the natural
signed extension cannot preserve the native costs, while the valid `C2`
quotient has genuine but small fresh state reduction and no fresh practical
gain here. The successor is a symmetry **outside** the classified natural
class, a separately costed macro theorem, or an implementation improvement
tested under the same exact proof guards. No signed quotient, changed native
move set, general AC theorem, global optimum, learned policy, or automatic
promotion is authorized. This lane is one AC family; its repeated profiles,
eight transforms and six obstruction witnesses are not independent lineages.
Fresh benchmark/corpus/trajectory campaign integration remains main's work;
this attacker used no corpus and changed no authoritative atlas or grammar.
