# Work 57 — exact modular, tube/center, FS, surgery, and closed state sums

Status: complete and independently convention/certificate reviewed; findings
fixed (2026-08-14).  The Work-56 dependency is independently reviewed as
well.  No shared ledger or coverage file is edited here; integration remains
with the root owner.

This stage executes Work 57 of `audit-3.md` for exactly the twelve ribbon
gauge orbits fixed in Work 56.  It also makes the associated spherical closed
state sum executable, so the modular and Turaev--Viro layers are not conflated:

- `apoly/modular.py` — exact direct `S,T`, the nondegeneracy/Verlinde gate,
  premodular quotients, tube/center profiles, FS indicators, framed trefoil and
  Poincare surgery values, closed-manifold TV panels, and a finite oriented
  state-sum evaluator;
- `experiments/exp72_modular_tube.py` — the deterministic fail-fast gate;
- this work record.

The implementation uses SageMath `10.7` and the exact Work-56 field.  `QQbar`
is used only for the positive embedded square root, normalized `S`, and its
projective-anomaly relation; every determinant, center, indicator, state sum,
Galois identity, and normalized surgery value is calculated in the declared
number field.  There is no floating-point comparison.

## 1. Fixed input and the three invariant layers

The input is not an arbitrary rank-two based ring.  It is precisely:

```text
two normalized pointed Z/2 associators lambda=+1,-1,
Fibonacci,
Yang--Lee,
```

with the six Work-56 pivotal/spherical structures, eight braidings, and twelve
ribbon orbits.  The following three constructions have different hypotheses.

1. Every row is spherical and therefore enters the oriented state sum.
2. Every spherical row has a modular Drinfeld center, constructed below.
3. Direct Verlinde and Reshetikhin--Turaev surgery are enabled only after the
   row's direct Hopf-link matrix is proved nonsingular.

Thus the four `lambda=+1` rows remain premodular/degenerate even though their
centers and TV invariants exist.  Work 57 never uses the existence of a
modular center to relabel the original braided category modular.

Work 43 supplies the positive Fibonacci normalization and the first exact
Pachner panel.  Work 56 supplies the Yang--Lee branch, all pivotal roots,
braidings, twists, gauge stabilizers, and reverse/Galois transformations.
Works 44 and 52 were inspected for evidence-boundary consistency but are not
mathematical or code dependencies of this invariant package.

## 2. Convention-correct spherical state sum

For an oriented tetrahedron in ordered local vertices `[0123]`, retain the
Work-56 edge convention

```text
(a,b,c,d,e,f)=(g01,g12,g23,g03,g02,g13).
```

For positive orientation the weight is

```text
Tet+(g) = F^{abc}_d[e,f]/(q_e q_f).
```

For negative orientation it is the corresponding inverse-associator entry,

```text
Tet-(g) = (F^{abc}_d)^-1[f,e]/(q_e q_f).
```

This distinction is invisible in the symmetric/involutive representative but
is load-bearing after a generic trivalent vertex-basis gauge.  If
`u_ab^c` is the normalized multiplicity-free gauge, then

```text
F'[e,f]
 = (u_ab^e u_ec^d)/(u_bc^f u_af^d) F[e,f].
```

The four factors are exactly the two positively and two negatively oriented
faces of `[0123]`.  Adjacent tetrahedra induce opposite face orientations, so
the factors cancel on a closed coherently branched triangulation.  Exp72
checks that generic exact gauges change individual tetrahedral coordinates
but leave all six closed subdivided sums unchanged.

For a finite oriented closed triangulation `K`, the implemented normalization
is

```text
TV_C(K)
 = Dim(C)^(-|K_0|)
   sum_(edge colorings i)
     product_(edges e) d_(i_e)
     product_(oriented tetrahedra t) Tet_t(i|_t),

Dim(C)=sum_i d_i^2.
```

The six distinct spherical inputs pass all

```text
6*512 = 3,072  dimension-weighted 2<->3 identities,
6*64  =   384  vertex-normalized 1<->4 identities.
```

The independent review additionally evaluates the oriented identities
componentwise after the generic exact gauge `(u_0,u_1)=(2,3)`.  With coherent
tetrahedron signs, every Fibonacci and Yang--Lee component again vanishes.
If every tetrahedron is incorrectly reused as positive, exactly 13 of the
512 `2<->3` components and 11 of the 64 `1<->4` components fail in each
branch.  This negative control makes the inverse-associator convention
load-bearing rather than relying only on aggregate closed sums.

The closed finite test starts with the five-tetrahedron boundary of the
oriented 4-simplex.  All twelve ribbon rows are evaluated by an explicit
`2^10=1,024`-color sum and give `TV(S3)=Dim(C)^-1`.  Subdividing one
tetrahedron gives six vertices, fourteen edges, eight tetrahedra, and
`2^14=16,384` colorings.  All six spherical inputs retain the same exact
value.  A non-order-preserving relabeling and a generic exact gauge retain it
again.  The unnormalized subdivided sum differs by exactly one factor
`Dim(C)`, showing that the new-vertex normalizer is essential.  Omitting the
internal-edge dimension breaks exactly 40 Fibonacci and 40 Yang--Lee
`2<->3` instances.

The public evaluator validates a connected oriented closed pseudomanifold,
coherent face branching, exact gauge coordinates, and an explicit finite
coloring cap.  It does not recognize arbitrary input complexes as
3-manifolds; the two supplied carriers have construction certificates for
`S3`.

## 3. Direct modular and premodular data

The unnormalized Hopf-link matrix is calculated directly from the Work-56
braiding:

```text
s_hat(i,j)
 = Tr(c_(j,i)c_(i,j))
 = sum_(k in i*j) d_k R_k^{ij} R_k^{ji}.
```

The displayed modular matrices are

```text
S = s_hat/sqrt(Dim(C)),
T = diag(theta_i),
```

where `sqrt(Dim(C))` is the positive root in the fixed embedding and `T` has
no hidden anomaly scalar.  Balancing independently reproduces every entry as

```text
s_hat(i,j)=sum_k N_ij^k d_k theta_k/(theta_i theta_j).
```

The exact classification is:

| fixed associator | ribbon rows | `rank(s_hat)` | `det(s_hat)` | result |
|---|---:|---:|---:|---|
| pointed `lambda=+1` | 4 | 1 | `0` | degenerate/premodular |
| pointed `lambda=-1` | 4 | 2 | `-2` | modular |
| Fibonacci | 2 | 2 | `-(phi+2)` | modular |
| Yang--Lee | 2 | 2 | `-(1+phi^-2)` | modular |

For the eight modular rows,

```text
s_hat^2 = Dim(C) I,
S^2 = I,
p_+ p_- = Dim(C),
p_+/- = sum_i d_i^2 theta_i^(+/-1),
(S T)^3 = (p_+/sqrt(Dim(C))) S^2,
```

and the normalization-free exact Verlinde formula recovers the supplied
fusion rule entry for entry.  The API rejects the other four rows before
division by a singular `S` matrix.

The four premodular rows have transparent sector `(1,X)`.  They are recorded
separately:

- the unique row with trivial self-braiding and trivial twist has the rank-one
  Tannakian ribbon modularization;
- the other trivial-self-braiding row has twist `-1`, so the chosen ribbon
  structure does not descend through that bosonic quotient;
- the two self-braiding `-1` rows are super-transparent, and no ordinary
  bosonic modular quotient is asserted.

## 4. Tube/center data and the direct comparison

For pointed `Vec_(Z/2)^omega`, center simples are enumerated as projective
half-braidings `(g,t)`.  They obey

```text
t^2=lambda^g,
d_(g,t)=p^g,
theta_(g,t)=p^g t^g,
s_hat((g,t),(h,u))=d_(g+h) t^h u^g.
```

This gives four exact tube simples for both cocycles and both pivotal signs.
For `lambda=-1`, the explicit result is also compared with
`C x C^rev`; dimensions, twists, and the full center `S` agree under a unique
permutation.

The product comparison now counts all 24 permutations and requires exactly
one match; merely finding a first match is not accepted as a uniqueness
certificate.  Every center also passes its anomaly-free modular relation

```text
(S_Z T_Z)^3=S_Z^2,
p_+(Z(C))=p_-(Z(C))=Dim(C),
```

in addition to `s_hat_Z^2=Dim(Z(C)) I`.

For Fibonacci and Yang--Lee, direct nondegeneracy permits the Müger product
presentation

```text
Z(C) = C x C^rev.
```

Its four simples `(i,j)` have

```text
d_(i,j)=d_i d_j,
theta_(i,j)=theta_i/theta_j,
s_hat_Z=s_hat_C tensor s_hat_(C^rev),
Forget(i,j)=i tensor j*.
```

The direct braided embedding `i -> (i,1)` preserves dimensions, twists, and
the relevant full `S` submatrix in every one of the twelve rows, including the
degenerate pointed rows whose centers were constructed independently.
Center Verlinde gives all 64 nonnegative integral fusion coefficients in every
row, and the complete embedded rank-two fusion table agrees with the source.

The tube-vector-space dimension is independently enumerated as

```text
sum_(i,j,k,l) N_(ij)^l N_(jk)^l.
```

It is `4` for either pointed rule, with four one-dimensional blocks, and `7`
for either `1+X` rule, with block sizes `(1,1,1,2)`.  In every case the squares
of the four block sizes exhaust the tube dimension.  This is explicit center
and Wedderburn-size data; no multiplication table for an arbitrary tube
algebra and no Morita classification is claimed.

## 5. Frobenius--Schur indicators

Let `F:Z(C)->C` be the forgetful functor.  Exp72 uses the center/tube trace
formula

```text
nu_2(V)
 = Dim(C)^-1 sum_(Z simple)
     dim Hom_C(F(Z),V) d_Z theta_Z^2.
```

The results are:

| spherical input | `nu_2(1)` | `nu_2(X)` | FS exponent |
|---|---:|---:|---:|
| pointed `lambda=+1`, `p=+1/-1` | `1` | `+1/-1` | `2` |
| pointed `lambda=-1`, `p=+1/-1` | `1` | `-1/+1` | `4` |
| Fibonacci | `1` | `1` | `5` |
| Yang--Lee | `1` | `1` | `5` |

Thus in the pointed rows `nu_2(X)=p_X lambda`.  On all eight direct modular
rows, the independently evaluated Ng--Schauenburg formula

```text
nu_2(X_j)
 = Dim(C)^-1 sum_(i,k) N_(ik)^j d_i d_k (theta_i/theta_k)^2
```

agrees exactly.  It is not applied to the four degenerate rows.  The center
twist orders give the displayed FS exponents.

## 6. Trefoil and normalization-fixed surgery

The right-handed trefoil is fixed graphically as the closure of the positive
two-braid `sigma_1^3`.  For simple color `i`, its Seifert-zero-framed value is

```text
J_i(T_RH,0)
 = theta_i^-3 sum_(k in i*i) d_k (R_k^{ii})^3.
```

The left-handed value uses exponent `-3` and correction `theta_i^3`.  These
link values exist for all twelve ribbon rows.

For a direct modular row, the `+/-1` surgery invariant normalized by
`tau(S3)=1` is

```text
tau_C(S3_(+/-1)(K))
 = [sum_i d_i theta_i^(+/-1) J_i(K,0)] / p_(+/-).
```

The API refuses this operation on the four degenerate rows.  The closed TV
normalization used elsewhere is related by

```text
RT_C^TQFT(M)=tau_C(M)/sqrt(Dim(C)),
TV_C(M)=tau_C(M) tau_(C^rev)(M)/Dim(C)
```

when the direct category is modular.

The Poincare orientation in this file is *defined* by `+1` surgery on the
positive-braid right-handed trefoil.  Its normalized value is independently
recomputed from all `2^8=256` colorings of the uniform `+2` E8 plumbing link.
The two presentations agree in every one of the eight modular rows.  The
uniform `-2` E8 value equals the `+2` value in the reverse ribbon category.
Equivalently, orientation reversal carries `+1` right-trefoil surgery to
`-1` left-trefoil surgery.  This pins the otherwise easy-to-reverse
Poincare/trefoil convention explicitly.

The plumbing graph is also certified directly: its exact integral linking
matrix has diagonal `+/-2`, the seven declared E8 edges have linking `+1`,
its determinant is `1`, and the signed leading principal minors satisfy
Sylvester's criterion for signature `+/-8`.  This is a linking-lattice and
invariant-presentation certificate, not a new written Kirby-move derivation
of the standard trefoil/E8 topology identification.

Complex mirror sends every coefficient and invariant to the Work-56 mirror
orbit.  The named Galois automorphism carries `S,T`, FS data, trefoil values,
surgery values, and the entire nonpointed TV panel around the Work-56
four-cycle.

## 7. Closed-manifold TV panel

Every row receives the same six named entries.  Rows with the same spherical
input have the same TV panel; chirality is intentionally forgotten here even
though it is detected by the oriented direct RT value.

Put `r=sqrt(5)`.  The exact values are:

| spherical input | `S3` | `S2xS1` | `RP3` | `L(5,1)` | `T3` | Poincare |
|---|---:|---:|---:|---:|---:|---:|
| pointed `lambda=+1` | `1/2` | `1` | `1` | `1/2` | `4` | `1/2` |
| pointed `lambda=-1` | `1/2` | `1` | `0` | `1/2` | `4` | `1/2` |
| Fibonacci | `(5-r)/10` | `1` | `(5+r)/10` | `1` | `4` | `1+2/r` |
| Yang--Lee | `(5+r)/10` | `1` | `(5-r)/10` | `1` | `4` | `1-2/r` |

The pointed `RP3` value separates the two cocycles.  The Poincare value gives
the nontrivial exact Fibonacci/Yang--Lee separator

```text
1+2/sqrt(5) != 1-2/sqrt(5).
```

These are TV/center values and are orientation-independent.  The direct RT
Poincare values remain oriented and distinguish Fibonacci chirality.

## 8. Adversarial controls and evidence boundary

Exp72 additionally rejects:

- constructor-rejected and constructor-bypassed forged ribbon data;
- attempts to mutate cached direct or center matrices;
- Verlinde, trefoil surgery, or E8 surgery on a degenerate direct category;
- zero, Boolean, or non-`+/-1` framings and unknown trefoil handedness;
- Boolean simple labels and invalid E8 signs;
- open, inconsistently oriented, repeated-vertex, mutable, or malformed
  tetrahedral carriers;
- incomplete/noninjective relabelings and invalid stellar vertices;
- a state sum exceeding its declared finite coloring cap;
- zero, Python-floating, Sage-real/double, incomplete, or rule-incompatible
  gauge coordinates; and
- manifold names not present in the explicit panel.

The exact positive controls cover all twelve Work-56 orbits, all six spherical
inputs, the two finite `S3` triangulations, both adjacent orientation choices,
and the Work-56 reverse/mirror/Galois maps.

The indicator convention, center trace, and exponent are checked against Ng
and Schauenburg, “Frobenius--Schur Indicators and Exponents of Spherical
Categories,” Theorems 4.1, 5.5, and 7.5
([arXiv:math/0601012v3](https://arxiv.org/abs/math/0601012)).  The equality of
the spherical state sum with the RT invariant of the center is used in exactly
the fixed finite setting of Turaev and Virelizier, “On two approaches to
3-dimensional TQFTs”
([arXiv:1006.3501v5](https://arxiv.org/abs/1006.3501)).  These theorems do not
turn the four fixed associators into an arbitrary modular-category
classification.

## 9. Reproduction

Run:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work57-pycache \
  sage -python -m py_compile \
    apoly/modular.py experiments/exp72_modular_tube.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work57-pycache \
  sage -python -u experiments/exp72_modular_tube.py
```

The independently reviewed implementation gate passes `110 PASS, 0 FAIL`.
The independently reviewed
Work-56 predecessor passes `104 PASS, 0 FAIL`, and the Work-43 spherical/DW
predecessor passes `48 PASS, 0 FAIL`:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work57-pycache \
  sage -python -u experiments/exp71_rank2_ribbon.py
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work57-pycache \
  sage -python -u experiments/exp58_spherical_dw.py
```

Work 44's finite rewrite fiber and Work 52's AC completion do not enter the
import graph and are not used as evidence for a categorical invariant.

## 10. Proposed ledger disposition after review

After independent review of both Works 56 and 57, the integration owner may
replace `category.rank-two-ribbon-modular` by:

```json
{
  "id": "category.rank-two-ribbon-modular",
  "status": "computed",
  "object": "fixed-rule braided, ribbon, modular/premodular, center, FS, and closed-invariant package",
  "hypotheses": [
    "the two normalized pointed Z/2 associators and the fixed Fibonacci and Yang-Lee associators",
    "the exact Work-56 fields, pivotal roots, gauge groups, braidings, twists, and equivalence relation",
    "the convention-fixed oriented tetrahedral and RT surgery normalizations recorded in Works 56-57"
  ],
  "quantifiers": "all 12 ribbon gauge orbits over the four fixed associators, their six spherical inputs, and every entry of the explicitly named finite local-move/link/manifold panels",
  "scope": "8 direct rows are modular and 4 pointed lambda=+1 rows remain degenerate/premodular; every row has an exact four-simple Drinfeld-center/tube profile, second FS indicators, right/left trefoil values, and a closed TV panel; direct Verlinde and RT surgery are used only on the 8 nonsingular rows; no arbitrary rank-two or Morita classification",
  "evidence": [
    "apoly/rank2_braiding.py",
    "experiments/exp71_rank2_ribbon.py",
    "work-56.md",
    "apoly/modular.py",
    "experiments/exp72_modular_tube.py",
    "work-57.md"
  ],
  "permitted_wording": "for the four fixed associators, all retained ribbon orbits have exact modular or premodular dispositions and exact center, FS, trefoil, and closed TV profiles in the declared conventions",
  "forbidden_wording": "all rank-two based rings, modular categories, tube algebras, Morita classes, local systems, or closed 3-manifold invariants are classified"
}
```

This is proposed wording only.  The independent review is now recorded here,
but mutation of the shared record remains a root integration task.

## 11. Exact nonclaims and review handoff

This stage does not:

- classify `X^2=1+nX` for `n>=2`;
- classify arbitrary modular or premodular categories;
- construct a general tube-algebra multiplication or classify Morita
  equivalence/boundary conditions;
- apply Verlinde or direct RT surgery to a singular Hopf-link matrix;
- identify RT and TV normalizations without the displayed factor;
- recognize arbitrary tetrahedral pseudomanifolds as closed 3-manifolds;
- prove every triangulation is reachable by the finite moves exercised here;
  or
- provide invariants for arbitrary closed manifolds by name without an
  explicit triangulation, surgery presentation, or center formula.

The review disposition and the exact repairs are recorded in §12.  The result
is complete only at the finite fixed-associator scope above.

## 12. Independent convention/certificate review disposition

Disposition (2026-08-14): **pass after fixes**.  The review independently
rederived the Hopf-link convention, pointed projective half-braidings and
pivotal twist, product-center comparison, both FS formulas, unshifted modular
anomaly, zero-framing correction, `+/-1` Kirby normalization, E8 orientation
match, and positive/negative gauged tetrahedron transport.  The 8 modular / 4
degenerate classification and every displayed exact invariant value survived
unchanged.

The review fixed seven trust-boundary findings.

1. `ModularDatum` and `CenterDatum` were frozen dataclasses containing mutable
   Sage matrices.  Because the objects are cached by orbit key, a caller could
   overwrite a matrix entry and poison later certificates.  All exposed
   `S`, `T`, and center matrices are now made immutable before caching, with
   deterministic overwrite rejections.
2. Exact gauge validation rejected Python floats but allowed Sage `RR` and
   `RDF` values, which the number field silently rationalized (`0.1` became
   `1/10`).  Any scalar from an inexact Sage parent is now rejected before
   coercion; exact integers, rationals, and declared-field elements remain
   accepted.
3. The pointed-center/product helper returned the first matching permutation
   while the experiment called it unique.  It now enumerates all 24
   permutations and accepts only exactly one; all four semion rows have one
   match.
4. Direct and center matrices had square/Gauss checks but no modular-group
   convention check.  The direct unshifted matrices now certify
   `(ST)^3=(p_+/sqrt(Dim))S^2`, and every center certifies trivial anomaly and
   `(S_ZT_Z)^3=S_Z^2` exactly.
5. The FS exponent used a successful but arbitrary scan through orders
   `1..40`.  It is now the exact least common multiple of the four center
   twist multiplicative orders, with a finite-order and power certificate;
   the values remain `2`, `4`, and `5`.
6. Generic-gauge orientation was checked only through closed aggregate sums.
   The new componentwise oriented `2<->3` and `1<->4` panels vanish for both
   nonpointed inputs; the all-positive negative control fails in the exact
   `13/11` counts stated in §2.  Positive and negative sample gauge factors
   are also checked to be reciprocal, not merely unequal.
7. Surgery and provenance checks now certify the integral E8 linking lattice,
   require exact reverse certificates before product/doubled constructions,
   enumerate the twelve expected orbit keys explicitly, preserve orbit keys
   across every output certificate, reject constructor-bypassed ribbon
   payloads and mutable triangulation payloads, and document that the carrier's
   manifold string is propagated provenance rather than a recognition result.

Post-fix verification is:

```text
sage -python experiments/exp72_modular_tube.py       110 PASS, 0 FAIL
sage -python experiments/exp71_rank2_ribbon.py       104 PASS, 0 FAIL
sage -python experiments/exp58_spherical_dw.py        48 PASS, 0 FAIL
sage -python -m py_compile apoly/modular.py \
  experiments/exp72_modular_tube.py                   pass
```

This review did not edit `theorem-ledger.json` or `audit-3-coverage.md`.
Ledger integration remains a root task, and none of the nonclaims in §11 is
relaxed.
