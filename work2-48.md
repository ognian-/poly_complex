# Work 2-48 — Hard flip-overlap completion and the failed disjoint-history quotient

Status: complete.  Forty-sixth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6**, **P11** and **P12(v)**; execution
of the recommendation in `work2-47.md` §8).  The 52 hard descendant
`2-2/2-2` signatures left by Work 2-47 all close at residual depth at most
two, and their selected templates replay on all 146 concrete members.  This
completes the entire 182,604-pair census on the declared root/one-star/two-
star chain.  A conservative, constructor-natural stellar-history contraction
does not improve depth saturation at all, however: the reduced comparison is
still 225 versus 656 law types with only 63 shared.  Thus bounded pair
joinability succeeds while finite descendant reduction remains false.

Date: 2026-08-25

Artifacts:

- `apoly/graded_hard_overlap_history.py` — targeted exact depth-two search,
  canonical template transport to all raw members, and the conservative
  stellar-history quotient;
- `apoly/graded_constructor_pair_registry.py` — extended with an exact
  canonical vertex-map/pair-swap witness used for template transport;
- `experiments/exp247_graded_hard_overlap_history.py` — cold exhaustive
  fail-fast gates;
- `experiments/review247_probe.py` — independent arithmetic, source-contract
  and theorem-boundary review without importing the Work-2-48 module;
- `work2-48.md` (this log);
- `theorem-ledger.json` — additive computed row
  `coherence.graded-hard-overlap-history-probe`.

The complete certificate digest is
`f5414dc2a53c4972c0ab276ec21aff2d5f5ff0c7d77085b614e21d0838171cdd`.

---

## 0. Executed scope and verdict

Work 2-47 ended with two sharply separated questions.

1. Do the 52 shallow-search misses actually join under the Work-2-35
   residual-depth-two search?
2. Does deleting stellar history that is literally disjoint from a peak
   collapse the rapidly growing carrier-germ inventory?

Work 2-48 answers the first **yes** and the second **no**.

```text
hard law signatures                                        52
raw hard peaks                                             146
resolved signatures / raw peaks                        52 / 146
remaining bounded pair misses                               0

all declared Work-2-47 raw peaks                       182,604
all declared peaks with a literal resolution            182,604

history witnesses                                          900
strict conservative history contractions                    72
depth-one reduced law types                                 225
depth-two reduced law types                                 656
intersection / new depth-two types                     63 / 593
history-reduced saturation                                false
```

The important conceptual change is that local pair joinability is no longer
the obstruction on the bounded chain.  The obstruction is now **naturality
of the chosen pair cells across an overlapping stellar-history edge**, a
critical-triple/higher-coherence problem.

## 1. Exact hard input and search discipline

### 1.1 Reconstructing all raw members

The Work-2-47 parent digest is pinned.  Its 52 unresolved law witnesses have
the exact profiles

```text
source generation                                  one:16, two:36
closed support size                                   5:36, 6:16
active births in support                           0:47, 1:4, 2:1
raw multiplicity per type                   1:7, 2:24, 3:9, 4:4, 6:8
move kind                                                2-2/2-2
```

The raw-member reconstruction does not repeat the complete 182,604-pair
census.  It enumerates only the 27 and 29 legal flip menus at generations
one and two—`C(27,2)+C(29,2)=757` candidate flip pairs—and groups them by the
exact Work-2-47 parameterized law tuple.  Every witness recovers its published
multiplicity, 146 concrete members total.

### 1.2 Exact oriented endpoint BFS

For each representative and each branch:

1. replay the initial flip;
2. enumerate every guarded residual descriptor at depths one and two inside
   the exact union support;
3. quotient paths reaching the same complete oriented labelled carrier,
   while retaining the number generated before folding;
4. bucket possible meetings by the compact birth-provenance key;
5. accept a meeting only after the public old-fixed endpoint map preserves
   all oriented faces and labels and both complete defect sums agree;
6. escalate an exact miss to the closed source one-ring, never blending the
   two tiers.

This is stricter than retaining one path per compact Work-2-35 bucket.  The
orientation collision found in Work 2-47 cannot create a false meeting here:
`cr.carrier_key` decides endpoint folding, while the compact key only locates
candidate cross-branch comparisons.

Eight forked workers execute disjoint search representatives.  This changes
wall time only; row order, canonical selection and all stream seals are
deterministic.

## 2. Complete depth-two closure

### 2.1 Tiers and minimal depths

Every hard representative joins:

```text
exact-support closures                                     21
source-one-ring closures                                   31
bounded unresolved                                          0

minimal residual depth pair (2,1)                           5
minimal residual depth pair (2,2)                          47
```

The complete search generated 8,900,662 guarded depth-two paths across all
branches before exact endpoint folding.  Retained depth-two endpoint counts
range from 3,937 per branch in the smallest exact-support cases to roughly
145,000 in the largest one-ring cases.  The large 31-row one-ring sector
explains why shallow resolution alone missed these peaks.

Every selected endpoint map is identity on the complete final vertex tuple.
Thus no promoted hard cell relies on a hidden birth permutation.

### 2.2 Only four residual kind words survive

Although the local carrier contexts are numerous, deterministic first
meeting selects only four branch-kind profiles:

| left residual word | right residual word | templates |
|---|---|---:|
| `1-3 ; 2-2` | `1-3 ; 2-2` | 16 |
| `2-2 ; 2-2` | `2-2 ; 2-2` | 22 |
| `2-2 ; 2-2` | `2-2` | 5 |
| `3-1 ; 2-2` | `3-1 ; 2-2` | 9 |

The five asymmetric-depth rows are exactly the third profile.  The removal
profile is legal because source births are old relative to the critical
peak; its branches do not return to the source and do not make an adjacent
provenance backtrack.

This four-word collapse is encouraging for a symbolic theory, but move-kind
words alone are not yet a proof that all 52 geometric templates are instances
of four universal polygon constructors.

### 2.3 Dependence on source births

The selected residual steps have profile

```text
no source birth mentioned                                   37
one source birth mentioned                                  15
```

The 15 dependent templates include the removal-based paths.  This reinforces
the distinction between active support of the initial two flips and birth
dependence of a chosen joining path.

## 3. Exact transport to all 146 raw peaks

### 3.1 Canonical isomorphism witnesses

Work 2-47's canonicalizer now optionally returns the actual vertex-to-
canonical map and whether unordered-pair minimization reversed the two
descriptors.  For each representative/member pair, Work 2-48 composes the
representative map with the inverse member map, then checks that both initial
flip descriptors transport literally.  Path births retain their deterministic
branch-local numbering.

Twelve member transports reverse the two branches; 134 preserve their order.
This swap is retained in the certificate and applied to the selected residual
steps rather than silently normalizing the member.

### 3.2 Fresh guarded replay

Every transported member branch is rebuilt move by move.  Source returns and
adjacent provenance backtracks are screened again, and final carriers,
endpoint maps, `Phi_M` payloads and XOR defects are recomputed.

```text
member replays                                             146
closed / failed                                        146 / 0
identity endpoint maps                                      146
branch order preserved / swapped                       134 / 12
```

The complete total-defect profile is

```text
0000:43  0001:58  0011:6  0101:2
0110:3   0111:2   1011:16 1111:16
```

Nonzero entries are expected.  A joining cell requires the two branch totals
to agree, not either total to vanish.  Every row satisfies the telescoping
identity from the common source to the common endpoint.

## 4. Complete bounded pair resolution

Work 2-47 had already supplied

```text
direct/inherited/shallow closed peaks                   182,458
hard peaks deferred to Work 2-48                            146
```

Work 2-48 supplies literal cells for the second row, hence

```text
root/one-star/two-star chain peaks enumerated           182,604
peaks with a literal guarded resolution                 182,604
bounded pair misses                                           0
```

This is a genuine complete pair-resolution theorem for the three named
sources.  It includes all disjoint squares, same-face births, mixed
pentagons, inverse/unit whiskers and overlap diamond/long cases in their
complete menus.

It is not an arbitrary-descendant theorem: the depth-one and depth-two
sources are one canonical nested stellar chain, not all possible descendants.

## 5. Conservative stellar-history contraction

### 5.1 A fail-closed erasure rule

For a peak at generation `g>0`, let `v_g` be the newest source birth and let
`Star(v_g)` be the complete set of vertices in its incident faces.  The newest
history edge may be erased only when

```text
(S(left) union S(right)) intersect Star(v_g) = empty
```

and both descriptors replay with their exact guards on the parent source.
The rule is iterated newest-first.  Because the peak support and stellar star
are disjoint, the erased history is a literal square/identity whisker; no
unproved overlapping stellar slide is hidden in the quotient.

### 5.2 All 900 law witnesses

The rule is applied to every Work-2-47 generation-law witness, not only the
hard overlaps:

```text
original -> reduced generation
0 -> 0                                                    19
1 -> 0                                                     9
1 -> 1                                                   216
2 -> 0                                                     9
2 -> 1                                                    54
2 -> 2                                                   593

zero / one / two births erased                   828 / 63 / 9
strictly decreased histories                              72
total history births erased                               81
```

Every one of the 72 nontrivial reductions replays both descriptors on every
intermediate parent.  The conservative contraction is therefore natural on
its declared domain.

### 5.3 The quotient changes no saturation statistic

Despite 72 strict reductions, the type comparison is exactly unchanged:

```text
                                     original   history-reduced
depth-one law types                       225               225
depth-two law types                       656               656
intersection                               63                63
new depth-two types                       593               593
saturation                              false             false
```

The contraction maps are injective on the distinct law types present at each
depth and merge no new depth-two type with a depth-one type.  All 593 new
depth-two types overlap the newest stellar star strongly enough to defeat
literal disjoint erasure.

This is the central negative finding.  Vertex/birth renaming was too weak in
Work 2-47; disjoint history deletion is also too weak in Work 2-48.  The next
quotient must transport a peak **through an overlapping stellar step** using
the already constructed pair cells.

## 6. Implications for a global theory

### 6.1 What became substantially stronger

- There is no bounded pair-joinability defect on the declared three-source
  chain.
- The hard residue is not a sixth constructor family.  It uses four short
  residual kind words and exact identity endpoints.
- All 146 concrete presentations transport from 52 parameterized templates,
  so the law-germ quotient is operational, not merely a counting device.
- One-ring dependence is explicit: 31 of 52 hard schemas require it.  Any
  exterior-context theorem must account for that closed neighborhood.

### 6.2 What remains genuinely global

The growing law inventory is caused by a stellar refinement overlapping the
peak neighborhood.  Removing it requires a diagram of the form

```text
parent peak/resolution
        | stellar-history transport
        v
child peak/resolution
```

where the two side transports themselves are filled by square, mixed,
inverse or long cells.  Equality between the two pasted resolutions is a
critical-triple/3-cell statement.  Pair confluence alone cannot supply it.

Thus Work 2-48 moves the main bottleneck from missing 2-cells to coherence
between 2-cells under stellar history.

## 7. Candidate measure and theorem boundary

The bounded hard paths terminate at depth at most two, and the conservative
history rule strictly decreases generation on 72 witnesses.  But 593
depth-two witnesses do not decrease, so the proposed lexicographic measure

```text
(active support size, newest unresolved birth depth, branch length)
```

is not established for the full inventory.  Accordingly the certificate
records

```text
hard-overlap completion                                true
complete declared bounded pair resolution              true
conservative history contraction natural               true
history-reduced saturation                            false
complete exterior-context resolution factorization    false
lexicographic history measure decreases                false
finite descendant critical taxonomy exhausted         false
finite descendant reduction                           false
global theorem                                        false
```

## 8. Verification

Verification layers:

- `experiments/exp247_graded_hard_overlap_history.py`: **PASS 67** in
  `28m09.840s`; cold reconstruction of Work 2-47, 8,900,662 depth-two paths,
  52 exact templates, 146 transported member replays and 900 history rows;
- `experiments/review247_probe.py`: **PASS 47**, without importing the
  Work-2-48 module; independent seal
  `700e1e68c6a03e23510ec66cf5a576e4a9e3e657a55b0382cb9dd15e72b1e676`;
- exact Work-2-47 parent digest is pinned;
- every compact-key meeting is promoted only through a complete oriented
  labelled endpoint map;
- every canonical transport checks both mapped initial descriptors before
  replaying its residual branches;
- all row digests and the three complete streams are sealed:

```text
search   ebbfb2ff6cca2876c1c25bcf773aaa7d41b8e9d9cad4fcc0a60497b2981b77ca
members  a8f11ccb4923bebae94db6c9cfa2353f48f400f634769d2d35e4307e62f7b3c2
history  a773655b8c148de8b63e6c89b8bed064a830fded852389cec926564b153e02e7
```

- Python compilation, JSON parsing, unique-ledger-id checks and
  `git diff --check` are included in the final verification pass.

## 9. Scope limits

This work does **not** prove:

- that the 182,604-pair census covers any descendant beyond the declared
  root/one-star/two-star canonical chain;
- that the four residual move-kind words are four complete universal
  geometric schemas;
- that the 31 one-ring templates factor through an arbitrary exterior
  context without retaining the full closed one-ring;
- that the 52 new cells are consequences of a smaller symbolic cell list or
  of the old root polygon presentation;
- saturation of the exact, parameterized or conservative history-reduced
  inventories;
- a natural transport of pair resolutions across an overlapping stellar
  history edge;
- the required critical-triple/3-cell coherence or a globally decreasing
  measure;
- finite descendant reduction, global coherent completion, confluence,
  termination, a normal form or Church--Rosser;
- contractibility or integral higher-homology acyclicity;
- invariance or repair of `Phi_M`, merger with the integral lineage, or a
  theorem for other carriers, manifolds, covers, embeddings or dimension
  three;
- recovery or succinctness.

All finite arithmetic remains on the named labelled torus.  The direct
constructor laws are generic only wherever their exact guards replay.

## 10. Recommended next scope

The next scope should be a **relative stellar-transport graph and
critical-triple audit**, not another descendant pair census.

1. For each of the 593 depth-two law types that survives disjoint history
   contraction, construct the two side diagrams comparing its two child
   moves with the newest stellar history edge.  Resolve those history/move
   pairs using the now complete bounded pair-cell inventory.
2. Paste the two side cells with the child resolution and search for a parent
   peak/resolution.  Record an edge from the child law germ to the resulting
   parent or depth-one germ only after exact endpoint, defect and guard replay.
3. Build the quotient graph on all 900 generation-law witnesses generated by
   disjoint erasures and these overlapping stellar transports.  Test whether
   every depth-two component meets depth zero or one.  This is the meaningful
   replacement for raw isomorphism saturation.
4. For every successful transport square, compare the two pasted 2-cell
   boundaries.  Classify the resulting critical triples into prism/cube or
   genuinely new 3-cell schemas and verify a decrease in newest unresolved
   history depth.
5. Only if the relative transport quotient saturates and its 3-cell pastings
   are coherent should a third stellar depth be used as a falsification audit
   for finite descendant reduction.

The high-value theorem is now a stellar pseudonaturality lemma: pair
resolutions should be stable not by deleting overlapping history, but by
**sliding them across it through coherent 2-cell pastings**.
