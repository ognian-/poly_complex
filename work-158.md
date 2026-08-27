# Work 158 — dependent fibers and noncanonical faithful cores

Status: complete.

Date: 2026-08-27.

Second work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

Work 158 promotes two generic statements:

1. every total map (q:A\to S) has the canonical dependent-fiber
   presentation

   \[
   A\cong\coprod_{s\in S}q^{-1}(s);
   \tag{158.1}
   \]

2. when (q) is surjective, its sections correspond exactly to subsets of
   (A) meeting every fiber once—faithful cores.

The finite root and path controls satisfy the same literal hypotheses and
have complete section censuses.  Both admit multiple faithful cores, and
neither admits a section fixed by every automorphism acting independently
inside the fibers.

Thus existence and canonicity separate sharply:

\[
\boxed{
\text{surjective release}
\Longrightarrow
\text{sections exist}
\not\Longrightarrow
\text{a canonical section is selected}.}
\tag{158.2}
\]

## 2. Generic theorem

For (a\in A), the forward map in (158.1) is

\[
a\longmapsto(q(a),a,\operatorname{refl}_{q(a)}),
\]

and the inverse forgets the fiber witness.  The two composites are identities
without finiteness or surjectivity assumptions.

A section (sigma:S\to A) satisfies (q\sigma=\operatorname{id}_S).  It is
injective, and its range has exactly one point over every (s\in S).
Conversely, a subset with one point in each fiber defines a unique section.

For finite fibers, the number of sections is

\[
\prod_{s\in S}|q^{-1}(s)|.
\tag{158.3}
\]

This counts choices.  It does not turn them into a product coordinate or
prefer one core.

## 3. Root chart-label erasure

The exact profile is

\[
10\cdot[1]+4\cdot[2].
\]

Therefore:

```text
source / interface                    18 / 14
sections                                   16
distinct faithful cores                    16
core size                                  14
fiber-automorphism group order             16
section-action checks                     256
section orbits                               1
sections fixed by the full group             0
```

The four doubletons come from the (i) and (-i) overlap records after the
patch label is erased.  Independent transposition of those doubletons acts
freely and transitively on all sixteen sections.  No section is canonical
under this full release-preserving symmetry.

Five root relations were screened on every pair of lifts, for (18^2=324)
comparisons per relation:

| relation | descends? | disagreements |
|---|---:|---:|
| same named patch | no | 112 |
| same base sample | yes | 0 |
| same root amplitude | yes | 0 |
| deck partners in one chart | no | 8 |
| equal erased record | yes | 0 |

Patch membership and chart-local deck partnership are exactly the kinds of
arrangement that label erasure loses.

## 4. Path-to-sink summary

The path fiber profile is

\[
2\cdot[1]+1\cdot[2]+1\cdot[4].
\]

Its complete census is:

```text
source / interface                     8 / 4
sections                                    8
distinct faithful cores                     8
core size                                   4
fiber-automorphism group order              48
section-action checks                      384
section orbits                               1
sections fixed by the full group             0
```

The full fiber group has order (2!4!=48).  It acts transitively on the
eight sections; each section has stabilizer order six.

Four path relations received (8^2=64) lift comparisons each:

| relation | descends? | disagreements |
|---|---:|---:|
| same initial vertex | no | 24 |
| same terminal vertex | yes | 0 |
| vertex overlap | no | 14 |
| comparable vertex support | no | 16 |

The sink retains precisely the terminal equality relation among this tested
vocabulary.  Complete endpoints from Work 153 can reconstruct the path;
sinks cannot.

## 5. Relation descent criterion

For a surjection (q:A\to S), a binary source relation (R) is the pullback
of some relation on (S) exactly when

\[
q(a)=q(a'),\ q(b)=q(b')
\Longrightarrow
\bigl(R(a,b)\leftrightarrow R(a',b')\bigr).
\tag{158.4}
\]

Every failed screen stores a four-source counterexample witnessing two lift
pairs over the same interface pair with different relation values.

Across both sectors:

```text
source / interface points             26 / 18
sections / faithful cores             24 / 24
fiber-group action checks                 640
relations                                   9
relations descending                         4
relations not descending                     5
```

## 6. Formal theorem

`env-lean/EnvLean/DependentFiberCores.lean` proves without proof escapes:

- the canonical dependent-fiber equivalence;
- injectivity of a section;
- faithfulness of a section range;
- construction of a section from a faithful core;
- reconstruction of the original section from its range;
- obstruction to invariance from a fiber-preserving symmetry moving the
  chosen point; and
- the relation-descent criterion (158.4).

The theorem is fully generic.  The executable panels establish the repeated
finite hypotheses and complete choice spaces.

## 7. Independent reconstruction

The reviewer reconstructs both source tables without importing Work-158
production.  It independently enumerates all sections and fiber
automorphisms, computes the action orbits and fixed points, and rechecks all
nine relations.  Only after sealing the clean result does it compare 25
public projections and replay ten production mutations.

The frozen review digests are:

```text
clean     8e626b32c8d1bf17e9995591e7f86a0a82e560769c8a700c1a2e432bc4a3c1d9
public    f93472cd3615e4ac4723d0f21f8043e58fc5e119a125f20c6da94ae747de4425
combined  fb8eeada257d1c5926488c6e4cb97b1ee4e8588513a684b14383164a2a44429e
```

## 8. Frozen artifacts

- `apoly/dependent_fiber_cores.py` — exact finite constructions;
- `apoly/dependent_fiber_cores_review.py` — independent reconstruction;
- `env-lean/EnvLean/DependentFiberCores.lean` — generic formal theorem;
- `experiments/exp173_dependent_fiber_cores.py` — release gate; and
- this report.

The production cut is:

```text
Coh_poly/work158-dependent-fiber-cores/v1
866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48

source SHA-256
af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910

Lean SHA-256
8993a18c8c1222ddf4c7bce936b9279c8301a646324c49b44827ba2187721812

review SHA-256
330ac56de5d4c8cc73d4b2ec8059a3b721bcd0527f5d0d76f8c4430704ef9687

release-gate SHA-256
b856842eb23f099fbcaccd63f994caa98f762dfee1f7325e7d1e7f675596a2be
```

The release gate passes:

```text
127 passed, 0 failed; 19 attacks rejected
```

## 9. Retained nonclaims

Work 158 does not claim:

- a canonical section in either fixture;
- a structured product coordinate;
- that every source relation descends;
- that chart labels or path histories are dispensable;
- a global analytic root section;
- an arbitrary-DAG sink reconstruction theorem; or
- a global factorization system or defect ontology.

The next work asks whether additional algebraic structure can turn selected
finite choices into genuine product coordinates.
