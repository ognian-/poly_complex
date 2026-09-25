# Theory266 — acquiring normal-closure witnesses from bare words

Baseline: `7f8af1f48d5d5d54c1e6497b3935e9834229eb29`. The input-only
producer below acquires the missing witness on a restricted rank-two class;
it does not receive geometry, a normal-closure factor list, a quotient oracle,
or an authored AC path. The raw prospective inputs and acquisition/native
budgets are in [the freeze](theory266-ac-freeze.json). The complete final
[v2 receipt](theory266-ac-v2.json) retains the initial
[receipt](theory266-ac.json); v2 strengthens the acquisition length cap to
cover the initial target and defining word, and retains a growth-rejected
proposal. No frozen input, acquired factor, certificate, or comparison outcome
changed. `automatic_promotions = 0`; main-campaign integration owns atlas and
grammar authority. No challenge is accessed or submitted, and no sibling is
modified.

## Scope and acquisition theorem

Let `(r,q)` be any ordered freely reduced rank-two tuple with exponent-sum
determinant `±1`. Suppose a generator `g` occurs literally exactly once in
one row, so that row is `r = u g^epsilon v`, `epsilon in {±1}`, with `u,v`
words in the other generator `x`. Rows and generators may have either
address. Then an input-only scan acquires an unchanged-row normal-closure
witness converting the other row into `x` or `x^-1`. Its native realization,
followed by checked singleton clearing and deletion, is a stable AC
certificate to the empty tuple. Sufficient finite budgets are required in
the executable receiver. This is a written proof, not a Lean-verified
algorithm or a general AC theorem.

The defining word is derived, not supplied:

```
h = u^-1 v^-1   if epsilon = +1,
h = v u         if epsilon = -1.
```

The producer scans rows first, then generators `1,2`, and takes the first
unique-occurrence pair. For the first remaining occurrence in the other row,
write `q_k = p g^delta s` and derive `q_(k+1) = reduce(p h^delta s)`.
The right correction has the following single-factor witness:

| Occurrence | Conjugator `c` | Factor `f` |
| --- | --- | --- |
| `delta = epsilon` | `reduce(s^-1 v)` | `c r^-1 c^-1` |
| `delta != epsilon` | `reduce(s^-1 u^-1)` | `c r c^-1` |

Direct expansion in the **ambient free group** gives
`f = s^-1 g^-delta h^delta s = q_k^-1 q_(k+1)`. For example, when both
signs are positive,

```
(s^-1 v) (u g v)^-1 (s^-1 v)^-1
  = s^-1 g^-1 u^-1 v^-1 s.
```

When `epsilon=+1,delta=-1`, the other row gives
`(s^-1 u^-1)(u g v)(u s) = s^-1 g v u s`; replacing `g` by `g^-1`
gives the two negative-helper cases. These are equalities before quotient
or abelianization. Every individual correction and the aggregate ordered
product are freely checked. The helper row is never changed by the
completed factor operation, so the product telescopes to
`q_0^-1 q_final`; every factor addresses the original unchanged helper.

Each rewrite removes an occurrence of `g`, inserts none, and free reduction
cannot create one. Thus at most the initial `N` occurrences are rewritten.
The final reduced word is `x^e`. If the helper has exponent vector `(k,epsilon)`
and the other row `(a,b)` in coordinates `(x,g)`, then
`e = a - epsilon*k*b`, while the determinant is `-epsilon*e` up to row/column
order. Its absolute value is one, hence the final row is a signed singleton.

Theory265's native unchanged-row compiler realizes every acquired factor in
`2|c|+1` atoms, restoring the helper after each factor. Once the singleton
`x^±1` exists, its inverse if necessary and addressed singleton clearings
remove all `x` letters from the helper, leaving `g^epsilon`. Only after a
generator is absent from every other row is native destabilization used.
The actual row addresses and generator renumberings are checked. Rank never
increases; the path goes from rank two to one to zero. We do not infer an
ordinary rank-two trivialization from this stable path, nor grant arbitrary
Tietze deletion.

### Explicit acquisition and native costs

Let `m=|r|`, `l=|q|`, and
`B = l + N max(m-2,0)`. Since `|h|<=m-1`, every completed projected row
has length at most `B`. An acquired conjugator has length at most
`B+m-2`. There are at most four row/generator scans and `N` occurrence
rewrites. The named scans, free reductions and equality checks are counted
individually in the receipt; their elementary word-processing size is
`O(l+m+N(B+m))`. This is not a CPU or all-instruction count.

A convenient conservative bound for the complete native certificate is

```
A <= N(2B+2m+1) + (m-1)(2m-1) + 4,
P <= 3(B+m)+1,
W <= (A+1)P.
```

Indeed each acquired factor uses at most `2B+2m-3` atoms; during its
letter-conjugation expansion the helper grows by at most twice the
conjugator length. Singleton clearing makes at most `m-1` corrections,
each of length at most `2m-1`, followed by at most two inversions and two
deletions. Every intermediate native word, including partially conjugated
helpers, is charged. The cumulative-work convention includes the initial
state. The displayed bounds are deliberately coarse; the receipt checks
them against every actual certificate.

Input validation, copying/arithmetic, the compiler's independent witness
check, final native replay, and independent audits are outside the named
acquisition counters. All native apply attempts inside construction/search
consume the separate native quota. Native limits remain enforced even when
acquisition succeeds. Zero/one-rewrite partial acquisitions and two forms of
word-cap rejection are retained; no partial attempt is promoted to a complete
certificate.

## Prospective panel and actual result

Before implementing or running acquisition, a solver-free script enumerated
freely reduced words of lengths four and five in alphabet `(1,-1,2,-2)`,
formed the 22,592 ordered pairs with determinant `±1`, and selected the
twelve smallest SHA256 digests of their raw spellings. Four extra explicitly
spelled pairs calibrate helper signs and offsets. None was generated by
applying AC moves. The selection criterion did not test for the producer's
unique-occurrence guard. The algorithm is informed by the mathematical
class, so this is not a blind whole-lineage generalization claim.

Both producer and baseline receive the same **literal ordered tuple**, no
additional structural witness. Both have 4,096 native probes and native
`(path, total-length, work)` caps `(300,180,20000)`. Acquisition adds the
explicitly counted word-processing phase, so this is not an equal-CPU or
equal-total-checker-budget comparison. The frozen baseline is Theory264's
length-priority/FIFO-tie search with its full 257-move enumeration, including
invalid rank/deletion attempts. It is not a tuned symbolic solver.

| Input | Acquired atoms | Peak | Work | Atomic baseline |
| --- | ---: | ---: | ---: | --- |
| reservoir-00 | 43 | 21 | 415 | bounded stop |
| reservoir-01 | — | — | — | bounded stop |
| reservoir-02 | — | — | — | found, 10 atoms / 2,827 probes |
| reservoir-03 | 37 | 12 | 252 | found, 7 / 1,799 |
| reservoir-04 | 35 | 12 | 213 | found, 11 / 3,341 |
| reservoir-05 | — | — | — | bounded stop |
| reservoir-06 | 28 | 13 | 185 | found, 5 / 1,285 |
| reservoir-07 | 36 | 15 | 261 | found, 9 / 3,598 |
| reservoir-08 | 29 | 11 | 170 | found, 9 / 2,827 |
| reservoir-09 | — | — | — | bounded stop |
| reservoir-10 | — | — | — | found, 10 / 3,598 |
| reservoir-11 | 55 | 12 | 371 | found, 7 / 1,799 |
| spelled-nonmonotone-positive | 26 | 20 | 267 | found, 8 / 3,341 |
| spelled-nonmonotone-negative | 21 | 16 | 157 | found, 10 / 3,855 |
| spelled-offset-positive | 30 | 14 | 191 | found, 6 / 1,542 |
| spelled-offset-negative | 36 | 14 | 242 | found, 8 / 2,056 |

Acquisition succeeds on **11/16**, baseline on **12/16**. Their union has
13 successes. The baseline finds shorter paths whenever both return a
certificate, and it solves two tuples outside this acquisition grammar.
Conversely reservoir-00 is acquired but not returned by the frozen baseline.
These mixed outcomes support complementarity on this panel, not superiority
or a general speedup. Every baseline bounded stop consumed 4,096 probes;
the five acquisition misses exhausted their four row/generator scans and
made zero native probes. All accepted baseline arcs, including duplicates,
are losslessly retained. Failed searches are not reclassified as negative
mathematical results.

The distinguishing acquired example is the raw tuple

```
(y x^-2 y^-1 x, x^2 y x^2).
```

The scan discovers `y=x^-4`; the other row projects through
`x^-6 y^-1 x` to `x^-1`, with lengths **5 → 8 → 1**. The two acquired
factors use conjugators `x^-1 y x^4` with negative sign and `x^-3` with
positive sign, both on helper row 1. Their aggregate witness word is
`x^-1 y x^2 y^-1 x^-1`. Acquisition costs are 4 row/generator scans
(20 letter visits), 3 occurrence scans (14 visits), 2 rewrites, 12 free
reductions processing 129 letters, 2 factor equality checks and one aggregate
check; exponent extraction visits another 20 letters. The full certificate
has 43 atoms, peak length 21, and work 415. Allowing exactly checked growth,
not a monotone length assumption, is essential to this route.

## Hostile controls and validation

`(x^2,y^2)` is rejected by the determinant guard and has abelianization
`Z/2 × Z/2`. More strongly, the unimodular tuple

```
(x^2 y^-3, x^2 (y x^-1)^5)
```

has determinant `+1` but is nontrivial. The receipt checks the permutation
images `x=(1,0,3,2,4)` and `y=(0,2,4,3,1)` on zero-based five points,
with `(a b)(i)=a(b(i))`. Both relators map to the identity; `x` does not.
Direct closure enumeration has order 60. Thus this is an exact nontrivial
finite-image witness, not an inference from failed AC search or from an
asserted group name. The acquisition scan correctly finds no unique
occurrence. No triviality claim follows from determinant one.

Seven unit-test suites cover the prospective freeze, 2,576 exhaustive
acquisitions with helper sign, generator/row address and prefix/suffix
variation, 69 systematically sampled native replay paths from that loop,
all frozen successes/stops, genuine intermediate growth, acquisition caps,
retained partials, malformed words/ranks/budgets, forged factors and costs,
native exhaustion, and the nontrivial finite image. Independent read-only
sibling replay and ambient integral free-group-ring Fox transport audit all
23 returned producer/baseline certificates: **476 exact atomic transports**.
Endpoints, native costs, full traces and trace digests agree. These are
transport checks, not Fox invariants proving AC.

The sibling remains the Theory265-pinned `Andrews-Curtis` verifier; its exact
implementation and move-data files are digested in the receipt. Only these
necessary receiver dependencies are replayed. No historical training corpus
is reaudited. Retained development failures include an unavailable unrelated
`sympy` package import, a mistaken expected enumeration count, and a growth
test initially aimed at a shortening example; they are disclosed in the
receipt. All were harness assumptions, not hidden changes to frozen inputs.

Reproduce with:

```
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory266_ac.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory266_ac_experiment.py
```

## Authority boundary, policy lane and successor

The new mathematical increment is an explicit **input-only witness acquisition
and native realization theorem for the rank-two unique-occurrence class**.
The exact finite-image obstruction has independent computational authority.
Neither class membership nor mere determinant one promotes an arbitrary
presentation. The frozen output paths have exact computational authority;
the class theorem has the written derivation above; no new formal proof or
Python-to-Lean bridge is claimed. Theory265's unchanged-row group kernel is
reused as a necessary dependency, not replayed as a trust ritual.

The receipt exports typed native trajectories, acquisition evidence, rejected
guards and bounded partial constructions. They constitute at most **one**
independent successful mathematical family, not eleven independent training
examples. Temporal and whole-lineage holdouts are absent, and no model or
return-conditioned/RL training is enabled. The equal-native-budget symbolic
baseline is reported with its additional-processing limitation. Main-campaign
agents own fresh halo, corpus intake, recurrent-policy integration and
authoritative publication; this lane does not import a literature theorem.

The strongest local successor is checked preliminary native transformations
that expose a unique-occurrence row, with the search cost and provenance
included. Reservoir-02 and -10 already have generic native certificates but
not this grammar's acquired witnesses; reservoir-01, -05 and -09 remain
unreturned by both frozen arms. Reopening requires a changed acquisition
grammar, native ordering, budget or limits—not a claim of non-reachability.
General normal-closure witness discovery, general disk/embedding acquisition,
arbitrary presentation thickenability, Pachner/handle compilation and the
ordinary/stable AC conjectures remain open to this work. No result is
inferred for unchanged benchmark clients.
