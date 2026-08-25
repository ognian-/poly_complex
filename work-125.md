# Work 125 — proof- and countermodel-producing ETP micro-atlas

Work 125 constructs a deliberately tiny implication atlas for eight exact
one-operation equational laws.  Its main result is a separation theorem and
not a new universal implication: unrestricted globular-tower-relative
implication is exactly ordinary local implication, because every magma has a
constant identity-boundary tower.  A separately named, exhaustively finite
nondegenerate `1-2-3` tower panel exhibits three additional bounded edges.
Those edges are retained as discovery signals with local countermodels, never
promoted to unrestricted tower claims.  Experiment 140 completes with
`106 PASS, 0 FAIL` (`39` adversarial checks) in both ordinary and genuinely
fresh external caches.

The immutable campaign root remains the full Work-123 commit

```text
94f3f619047176746d0155f31ec6dce429e13dbd
```

Work 124 is the direct predecessor commit
`1d4eca08281b330a146ad95cfb87a5836c946d5a`.  Historical Audit 4,
Work 85/97, and Audit 8 bytes and statuses remain unchanged.

## 1. Exact frozen law panel

The panel uses the Equational Theories Project identifiers and the following
literal schemas for one binary operation `*`:

| law | exact schema |
|---|---|
| E3 | `x = x*x` |
| E4 | `x = x*y` |
| E5 | `x = y*x` |
| E40 | `x*x = y*y` |
| E43 | `x*y = y*x` |
| E46 | `x*y = z*w` |
| E3722 | `x*y = (x*y)*(x*y)` |
| E4512 | `x*(y*z) = (x*y)*z` |

The panel contains a left/right dual pair, commutativity and associativity,
two collapse laws, ordinary idempotence, and the weaker statement that every
product is idempotent.  Scope is metadata on implication evidence; it is not
part of any schema.

The source alignment is committed to the official
[`equational_theories`](https://github.com/teorth/equational_theories)
repository, its `arxiv_v2` release commit
`14cf5e235384d0aea262b8580892a783100b3daf`, and static SHA-256 commitments
recorded by the executable certificate.  The live dashboard comparison is an
induced `8 x 8` cross-check only.  It is not a local copy, proof, or
reproduction of the full ETP graph.

## 2. Exhaustive local finite atlas

All labeled binary operations are enumerated on carriers of sizes one, two,
and three:

```text
carrier size             1       2       3       total
labeled magmas           1      16   19,683      19,700
relabeling orbits        1      10    3,330       3,341
```

The exact law-model counts are:

```text
law       n=1   n=2   n=3
E3          1     4    729
E4          1     1      1
E5          1     1      1
E40         1     8  2,187
E43         1     8    729
E46         1     2      3
E3722       1     6  1,116
E4512       1     8    113
```

Across the complete carrier-`<=3` cut, exactly eleven nonreflexive ordered
implications hold:

```text
E3  -> E3722
E4  -> E3, E3722, E4512
E5  -> E3, E3722, E4512
E46 -> E40, E43, E3722, E4512
```

These eleven are also proved for arbitrary magmas.  Every other one of the
45 ordered nonreflexive pairs has a retained finite countermodel of size at
most three and a failing valuation.  Six exact profile witnesses suffice to
cover the 45 negative pairs; the certificate nevertheless materializes the
complete pair-indexed witness table.

At carrier bound two, two additional edges hold accidentally:

```text
E3    -> E4512
E3722 -> E4512
```

Both have explicit three-element countermodels, so the bound increase from
two to three is itself retained evidence rather than silently overwritten.
The transitive reductions are stored together with the full matrices; a
reduction is navigation data, not replacement evidence for an edge.

## 3. Unrestricted tower equality control

For any magma `A`, form the constant tower whose three levels are `A` and
whose four boundary maps are identities.  It is globular and every level has
the same theory.  Consequently, for any two laws `P` and `Q`,

```text
P locally implies Q
iff
P unrestricted-tower-relatively implies Q.
```

The Lean surface proves this equivalence.  Thus globular bookkeeping by
itself cannot create an unrestricted implication.

A nondegenerate equality control reaches the same conclusion for a large
explicit family.  From any finite magma `A`, take coordinatewise powers
`A`, `A^3`, and `A^4` with the Work-124 coordinate projections.  When
`|A| > 1`, the boundaries are surjective, noninjective, source and target are
distinct, and the tower is globular.  An identity holds in `A^k` exactly when
it holds in `A`, by coordinate projection and the diagonal embedding.  The
Work-124 XOR tower is one member of this family.

## 4. Exhaustive nondegenerate `1-2-3` panel

The discovery panel is separately and literally frozen:

```text
|A0| = 1, |A1| = 2, |A2| = 3;
s1 = t1 is the unique A1 -> A0 map;
s2,t2 : A2 -> A1 are distinct surjective magma homomorphisms;
source and target labels are preserved under isomorphism.
```

The exhaustive recount gives:

```text
labeled compatible tower records                         1,008
isomorphism orbits under S3 x S2 relabeling                 92
admissible labeled upper magmas                            446
admissible upper-magma isomorphism classes                  85
admissible labeled lower magmas                             12
admissible lower-magma isomorphism classes                   8
```

The source/target labels are not quotiented by boundary reversal.  Allowing
that extra symmetry would merge two more orbits and answer a different
question.

At both nontrivial ranks, the panel has exactly three edges beyond the
ordinary matrix at that exact carrier size:

```text
E43   -> E3722
E43   -> E4512
E4512 -> E3722
```

Every one carries scope
`bounded-nondegenerate-tower-1-2-3` and verdict `bounded-tower-only`.
Each has a small ordinary local countermodel, so none survives unrestricted
tower quantification.  Every panel law has premise support.  Every absent
edge retains a complete compatible countertower and a conclusion-failing
valuation rather than merely a magma that cannot occur in the panel.

Surjectivity makes theory descend along every panel boundary.  The recount
checks all `1,008 x 2 x 8 = 16,128` upper-to-lower law descents.  It does not
infer an upward theorem.

## 5. ETP cross-check

The pinned official general and finite outcome snapshots agree with the
local induced `8 x 8` matrix on all 64 entries in each mode.  The cross-check
binds the release and deployed-snapshot URLs, revisions, raw-data SHA-256
hashes, exact equation order, and expected matrices as static commitments.
Release replay performs no network access and claims no status for any of
the other ETP equations.

The agreement is useful in two directions: it checks the panel's syntax and
orientation against a primary source, and it checks that the tiny exhaustive
countermodels did not accidentally invert implication rows and columns.  It
does not turn the bounded enumeration into an independent proof of the full
project result.

## 6. Formal and release surface

The Lean module defines the exact eight law predicates, proves the eleven
arbitrary-magma implications, realizes the negative profiles with explicit
finite tables and kernel-checked false profiles, and proves the
constant-tower equivalence.  The executable certificate separately retains
the failing valuations.  Any `1-2-3` statement is named and typed as a
bounded finite panel result.

The executable report keeps separate certificates for law syntax, exhaustive
enumeration, general classification, tower controls/panel classification,
and ETP source alignment.  Generic constructors remain usable with other
law panels and magma tables; the aggregate report binds only the selected
evidence cut.  Digest-bearing release surfaces fail closed on altered types,
tables, matrices, witnesses, scope tags, source commitments, pins, or nested
children.

The exact release commitments are:

```text
apoly/equational_micro_atlas.py
  08f5801eb7cbcfef8b5a19da9714e01950020d3bea1d3c94f720df53e5d7a046
env-lean/EnvLean/EquationalMicroAtlas.lean
  b5ddbbff799f8fe4dbf879de3287ecffb50d4afc602910323b05cc9cf6192a0e
experiments/exp140_equational_micro_atlas.py
  353b839e210a2e405d3a9e1948136adf537038cfb7b953df794bf36c989f785f
```

```text
magma census
  35033afbfeb4c8b754e861d647e7c405b205adea513549d3b68b537d5b849582
Work-124 law adapter
  0c6b814aa3d2f302bf6af246e57f14edf4e2b2a0a5133be721f0e20f883a66ac
official ETP alignment
  5ba2f962e3de8b00a8b5f136df66877a2c5bac165bd6a690a236c63dfbf348a6
local atlas
  c5e8a72a97bbddddf4bd6baf73d656ff83b717fd6c07bb852404443afe34474e
unrestricted tower control
  af4f270dfd92402138aa1bebeae255fbc26bf07925443613ebd75a8aa05f7ca1
coordinate tower control
  8da2d7e3bc69b08fdf1a476a8fac6c653a84c426a131d82565a7ec2ff9d80421
nondegenerate tower panel
  1cdcc0c1070ee5330e42ca78e072c8d6a055cb99f653e37b6cfcbf3453618666
aggregate report
  cb98af8061cd366d7036e75bb923341b3013f8e21dc0ea1c13dd6ad0048f56f3
```

The initially absent Work-124 and Work-125 Lean targets rebuild with
warnings as errors.  Ten printed Work-125 declarations use only exact
subsets of `propext`, `Classical.choice`, and `Quot.sound`; no proof escape
occurs.

## 7. Review cycle and repaired blockers

1. The first bounded-tower recount omitted the valid upper
   `E4512 -> E3722` edge.  Independent enumeration restored it and separated
   eight rank-tagged extras versus the global matrix from the six
   rank-tagged selection effects versus the exact-size local controls.
2. The first source commitment used a historical 404 path for
   `Equations/Basic.lean` and omitted the `implications/` directory from the
   deployed graph URLs.  Both release and deployed snapshots now use literal
   checked paths and hashes.
3. The first coordinate adapter queried a nonexistent `OperationRow.defined`
   field.  It now checks the exact Work-124 `EvaluationStatus.DEFINED` value.
4. The first Phase-2 integration duplicated the Lean source in the
   predecessor pin tuple.  The release boundary now requires exactly three
   predecessor pins followed by one live Lean pin.
5. The first tower verifier repeated the full enumeration at every nested
   replay.  Exact-type and digest checks now precede a canonical cache; a
   fresh aggregate reconstruction remains exhaustive while repeat
   verification takes milliseconds and mutated warm-cache objects fail.
6. Cardinality-two accidents were initially folded into tower discoveries.
   The final certificate retains their size-three repairs, exact-size
   matrices, SCCs, and reductions before naming the three selection-induced
   edge types.
7. Independent release review found that a forged object inserted directly
   into the tower cache could validate itself, that ordinary Python equality
   allowed `bool` values to impersonate selected integers/Booleans in five
   child certificates, and that zero-weight distribution rows were not
   bound.  Cache hits now require the exact selected digest and a live payload
   hash; selected numeric structures use recursive exact-type equality; and
   all census/profile distributions are frozen literally.  Experiment 140
   attacks every repaired case.
8. A second release sweep found that `str`-valued enums could impersonate
   ordinary strings in independently resealed child certificates.  Every
   scalar string release field and every nested law/evidence identifier now
   requires the exact built-in `str` type; the gate sweeps all official
   metadata fields and representative nested certificate surfaces.

## 8. What Work 125 discovers

The strongest reusable result is negative in a productive sense: a genuinely
new tower-relative implication must use named restrictions or extra
structure.  Globularity alone cannot supply it.  The bounded panel then
identifies a precise candidate mechanism: two distinct surjective boundaries
can select a restricted class of upper/lower magmas in which commutativity,
associativity, and product-idempotence interact more tightly.

This gives Work 126 two honest tasks.  First, compile the eleven general
edges into contextual/substitution-aware derivations.  Second, examine the
three bounded discoveries as bounded witnesses, looking for parallel paths
or an exact obstruction without manufacturing a filler.  The coordinate
power family remains the equality control for any claimed tower mechanism.

## 9. Exact retained nonclaims

Work 125 does not reproduce the full ETP implication graph or finite graph.
It does not prove an unbounded finite-model theorem from enumeration through
size three.  It does not promote the three bounded panel edges to general or
unrestricted tower-relative claims.  It constructs no proof-relevant path,
substitution calculus, comparison cell, EML compiler, alternative-basis
optimality result, group-per-dimension model, rank-skip repair, phantom,
geometric realization, chain reconstruction, `Phi` theorem, or Work-97
reconnection.  It changes no historical audit status.
