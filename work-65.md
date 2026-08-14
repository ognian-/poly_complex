# Work 65 — saturated realization quotient and braid monodromy

Status: complete and independently adversarially reviewed on 2026-08-14;
all exact regressions pass after the review repairs recorded in Section 9.

Work 65 implements the represented `U_(2,4)` cut from Audit 3.  It constructs
the homogeneous all-minors-nonzero realization family, takes the ordered
`PGL_2` quotient, separates that quotient from both effective and
noneffective unlabelled quotients, and computes one nontrivial geometric
monodromy local system at fixed color labels and fixed scalar `Phi`.

The isolated artifacts are:

- `apoly/realization_scheme.py` — homogeneous brackets/incidence equations,
  exact saturation, the cross-ratio quotient, the `S4` action, coarse
  invariant, punctures, and fundamental-group presentations;
- `apoly/realization_monodromy.py` — ordered puncture loops, spherical braid
  and mapping-class presentations, the framed Work-45 lift, full-twist
  kernel, and the projective-homology local system;
- `experiments/exp80_realization_monodromy.py` — 82 deterministic fail-fast
  exact checks;
- this work record.

No shared package export, predecessor, aggregate experiment, theorem ledger,
or Audit-3 coverage file is modified by this work.

## 1. The represented homogeneous `U_(2,4)` family

Let a labelled point of `P^1` be represented by a nonzero column

```text
v_i=(x_i,y_i)^T,  i=1,2,3,4,
```

and put `p_ij=det(v_i,v_j)`.  The bracket ring is

```text
S = QQ[p12,p13,p14,p23,p24,p34]
```

with homogeneous Pluecker equation

```text
R = p12*p34 - p13*p24 + p14*p23.                    (65.1)
```

The implementation also constructs all six incidence equations

```text
p_ij - (x_i*y_j-x_j*y_i) = 0.                       (65.2)
```

They are multihomogeneous for the column-scaling grading

```text
deg(x_i)=deg(y_i)=e_i,  deg(p_ij)=e_i+e_j.
```

Every term of (65.1) has degree `(1,1,1,1)`.  Substitution of all six
determinants in (65.1) gives literal zero, so the incidence and bracket
presentations use one checked sign convention.

The represented uniform-matroid condition is

```text
B = p12*p13*p14*p23*p24*p34 != 0.                   (65.3)
```

Thus the realization scheme before the column-scaling quotient is the
principal open part of `Gr(2,4)` defined by

```text
(<R> : B^infinity).
```

`principal_saturation_basis()` computes this ideal by the exact elimination
identity

```text
I:f^infinity = (I + <1-t*f>) intersect QQ[p12,...,p34],
```

using a reduced lexicographic Groebner basis over `QQ`.  It does not inspect a
finite sample of points.  The result is exactly

```text
<R> : B^infinity = <R>.                              (65.4)
```

The same elimination is also run in the full coordinate/bracket ring on all
six equations (65.2) together with (65.1).  Its 17-element reduced basis is
unchanged after saturation by `B`, so the represented incidence presentation
and its Pluecker elimination describe the same forbidden-minor open locus.

This equality does not mean saturation was omitted.  The regression plants
the extra forbidden component

```text
<p12*R>.
```

Full saturation by (65.3) returns `<R>`, whereas saturating by the product
that omits `p12` leaves `<p12*R>` unchanged.  This is the direct negative
control that all six forbidden minors are actually inverted.

The projective irrelevant locus is checked separately.  Saturation of `<R>`
by each of the six homogeneous coordinates again returns `<R>`.  Since the
irrelevant saturation is the intersection of these six coordinate-open
closures, there is no extra origin-supported projective component.  A replay
certificate stores all six bases, the exact full product, six independently
planted coordinate components, the result after full saturation, and the six
negative results obtained by omitting the matching factor.  It also extracts
the elimination ideal in the bracket variables from both the raw and
saturated 17-element incidence bases; both elimination bases are exactly
`<R>`.  Thus the incidence-to-Pluecker elimination claim is replayed rather
than inferred only from the determinant residual.  Altering the divisor,
either elimination basis, or any other stored field makes verification fail.

These are homogeneous-coordinate calculations.  `Gr(2,4)` and its dimension
four below refer to `Proj(S/<R>)`; the affine Pluecker cone has dimension five
and is not silently identified with the projective quotient.  Likewise,
saturation records the closure after removing forbidden components, while the
separate condition `B != 0` records the principal open locus itself.

## 2. The ordered `PGL_2` quotient and exact punctures

Row operations have already been quotiented in `Gr(2,4)`.  Column rescaling
acts by

```text
p_ij |-> t_i*t_j*p_ij.
```

The effective column torus has dimension three.  The open Grassmannian has
dimension four, so its quotient has dimension one.  More concretely, a
unique projective transformation sends the first three ordered points to
`infinity,0,1`.  The homogeneous frame is

```text
v1=(1,0),  v2=(0,1),  v3=(1,1),  v4=(L,M),
```

with exact minors

```text
(p12,p13,p14,p23,p24,p34)
  = (1,1,M,-1,-L,M-L).                               (65.5)
```

Their product is `L*M*(M-L)`.  Consequently the quotient is precisely

```text
M_(0,4) = P1_[L:M] - {[0:1],[1:1],[1:0]}
          = P1 - {0,1,infinity}.                     (65.6)
```

There are no hidden affine assumptions in this puncture calculation: the
third puncture is the homogeneous factor `M=0`.  In the affine chart `M=1`,
the bracket formula gives

```text
lambda = (p13*p24)/(p14*p23) = L/M.                  (65.7)
```

The ordinary fundamental group is recorded with positively oriented
puncture loops as follows.  All fundamental groups in this record mean the
complex analytic/orbifold groups after the exact algebraic family is base
changed along `QQ -> C`:

```text
pi1(M_(0,4))
 = <gamma_0,gamma_1,gamma_infinity |
      gamma_0*gamma_1*gamma_infinity=1>
 = F(gamma_0,gamma_1).                               (65.8)
```

This ordered space is the primary realization quotient used by the
monodromy computation below.

## 3. Label changes, six transforms, and three different quotients

For an ordered label tuple `(a,b,c,d)`, the implementation recomputes

```text
(p_ac*p_bd)/(p_ad*p_bc)
```

from signed brackets.  Enumerating all 24 permutations of `(1,2,3,4)` gives
the following six and only six rational functions:

| representative label order | cross ratio |
|---|---:|
| `(1,2,3,4)` | `lambda` |
| `(1,3,2,4)` | `1-lambda` |
| `(1,2,4,3)` | `1/lambda` |
| `(1,3,4,2)` | `1/(1-lambda)` |
| `(1,4,3,2)` | `lambda/(lambda-1)` |
| `(1,4,2,3)` | `(lambda-1)/lambda` |

Each function has exactly four preimages in `S4`.  The kernel is

```text
V4 = {(), (12)(34), (13)(24), (14)(23)}.             (65.9)
```

Thus the cross-ratio action of `S4` factors through the anharmonic group
`S4/V4 = S3`.  Experiment 80 derives this partition from determinants; the
six-item table is not used as an expected-value substitution.  At the exact
generic value `lambda=3`, the orbit has six distinct rational values.

The invariant coarse coordinate is

```text
j(lambda) = 256*(1-lambda+lambda^2)^3
             /(lambda^2*(1-lambda)^2).               (65.10)
```

All six transforms preserve (65.10) exactly.  The special effective orbits
are:

```text
order 2: lambda in {-1,1/2,2}       -> j=1728,
order 3: lambda^2-lambda+1=0        -> j=0,
cusp:    lambda in {0,1,infinity}   -> j=infinity.
```

The following objects are therefore kept separate:

1. ordered `M_(0,4)`, with ordinary fundamental group `F2`;
2. the effective orbifold quotient by `S3`, of signature `(2,3,infinity)`;
3. the coarse quotient `A1_j`, whose ordinary complex fundamental group is
   trivial;
4. the noneffective stack `[M_(0,4)/S4]`, with generic stabilizer `V4`.

For the effective orbifold the exact presentation is

```text
pi1_orb(M_(0,4)/S3)
  = <s,r | s^2=1, r^3=1>
  = C2*C3 = PSL(2,Z).                                 (65.11)
```

The noneffective stack is not silently replaced by (65.11).  Its orbifold
fundamental group is the full four-punctured-sphere mapping-class group and
fits into

```text
1 -> V4 -> pi1_orb([M_(0,4)/S4]) -> PSL(2,Z) -> 1.
```

Equivalently, it has the spherical-braid presentation described in the next
section.  The implementation stores the `V4` extension separately from the
effective presentation and from the trivial coarse-space presentation.

There is also a finite exact compatibility check rather than only a textual
identification.  On the homology of the branched double cover the three
adjacent spherical half twists map projectively to `A,B,A`.  Reducing these
matrices modulo two gives the label action

```text
S4 -> PSL(2,F2) = S3.
```

Exhaustive evaluation of all 24 permutations gives image order six and kernel
exactly the same four permutations in (65.9).

## 4. Spherical braid groups and the framed Work-45 comparison

Work 45 uses ordinary disk braid groups with a fixed affine framing.  A loop
in a projective realization quotient does not produce such a braid until a
frame is chosen.  Work 65 chooses

```text
infinity label a fixed at infinity,
finite labels (b,c,d) based at (0,1,2),
lambda=2 at the base point.
```

With Work 45's zero-based Artin indices, the standard point-pushing lifts are

```text
gamma_0 |-> A13 = sigma1*sigma0^2*sigma1^-1,
gamma_1 |-> A23 = sigma1^2,
gamma_infinity |-> (A13*A23)^-1.                     (65.12)
```

All three words have identity permutation and therefore preserve the ordered
finite color word `(b,c,d)`.  They lie in the Fadell--Neuwirth free subgroup
that moves the third point around the first two.  Their product relation in
(65.8) holds already in that chosen framed lift.

Capping the disk boundary to the fourth, framed puncture gives the exact
sequence

```text
1 -> <Delta3^2> -> B3(D2) -> Mod(S2,4)_infinity -> 1,

Delta3^2 = (sigma0*sigma1)^3.                        (65.13)
```

Hence

```text
Mod(S2,4)_infinity
 = <sigma0,sigma1 |
      sigma0*sigma1*sigma0=sigma1*sigma0*sigma1,
      (sigma0*sigma1)^3=1>
 = PSL(2,Z).                                          (65.14)
```

This records the kernel rather than identifying the disk and spherical
groups.  Sage's Garside normal form verifies that `Delta3^2` is nonidentity
and central in Work 45's `B3`.  It becomes identity only after capping.

For completeness, the full spherical braid group is recorded as

```text
B4(S2) = <sigma0,sigma1,sigma2 |
  Artin Yang--Baxter and far-commutation relations,
  sigma0*sigma1*sigma2^2*sigma1*sigma0=1>.           (65.15)
```

Its central `Delta4^2=(sigma0*sigma1*sigma2)^4` has order two.  The full
mapping-class group is

```text
Mod(S2,4) = B4(S2)/<Delta4^2>.                        (65.16)
```

Experiment 80 checks that both the sphere relator and `Delta4^2` are
nontrivial in Work 45's ordinary disk `B4`.  Thus neither relation is
accidentally imposed before passing to its declared spherical quotient.
It also maps every defining spherical/mapping-class relator through the
four-branch-point action `sigma0,sigma1,sigma2 -> A,B,A`; the sphere relator
is `-I` before deck-sign quotient and both displayed spherical relators are
the identity in `PSL(2,Z)`.

## 5. A nontrivial selected local system at fixed `Phi`

The double cover of `P1` branched at the four points is the Legendre elliptic
curve

```text
E_lambda: y^2=x*(x-1)*(x-lambda).
```

Its oriented integral first homology has rank two.  A spherical mapping class
acts only up to the deck sign on a chosen lift, so the declared refined state
is

```text
Z = {four fixed ordered colors}
    x {primitive row vectors in H1(E_lambda,Z) modulo v~-v}.  (65.17)
```

The scalar-forgetting map drops the second factor and returns

```text
Phi = a*b*c*d.                                        (65.18)
```

In one integral basis, the affine Artin generators act by

```text
rho(sigma0) = [[ 1, 1], [ 0, 1]],
rho(sigma1) = [[ 1, 0], [-1, 1]].                    (65.19)
```

They satisfy Yang--Baxter exactly and send the disk full twist to `-I`.
Therefore (65.19) descends to primitive slopes modulo sign.  The fixed basis
change

```text
P = [[0,1],[1,1]]
```

conjugates (65.19) to Sage's reduced Burau matrices at `t=-1`; Experiment 80
checks this independently on identities, both positive and inverse generators,
both puncture lifts, the full twist, and Yang--Baxter.

The ordered puncture matrices are

```text
rho(gamma_0)        = [[ 3, 2], [-2,-1]],
rho(gamma_1)        = [[ 1, 0], [-2, 1]],
rho(gamma_infinity) = [[-1,-2], [ 0,-1]],             (65.20)
```

with the last matrix projectively equal to `[[1,2],[0,1]]`.  Their product is
the identity in the order of (65.8).

For the explicit initial state

```text
colors = (a,b,c,d),  slope = [(0,1)],  Phi=a*b*c*d,
```

the loop `gamma_0` gives

```text
colors = (a,b,c,d),  slope = [(2,1)], Phi=a*b*c*d.    (65.21)
```

This is the required nontrivial equal-`Phi` separator.  `gamma_1` sends the
same initial slope to `[(2,-1)]`, so nontriviality is not confined to one
stored expected value.  Every generator `gamma_0,gamma_1,gamma_infinity` and
every inverse is checked to preserve all four colors entry by entry and to
preserve (65.18) exactly.

The full-twist treatment is visible on this state: Work 45 retains the
nontrivial disk braid, oriented homology sees `-I`, and the projective slope
in (65.17) sees the identity.  No kernel is silently discarded at an earlier
layer.

## 6. Adversarial controls and validation

Experiment 80 includes the required controls:

- **forbidden-minor saturation:** a planted component is tested separately in
  each of the six bracket coordinates; full saturation removes every one,
  while omitting the matching factor preserves it;
- **incidence elimination:** the raw and saturated full-coordinate bases both
  eliminate to exactly the one Pluecker relation;
- **irrelevant saturation:** all six coordinate saturations replay exactly;
- **alternate projective frame:** the label order `(1,3,2,4)` gives
  `1-lambda`, not `lambda`; a separately supplied base-configuration path
  conjugates the disk-braid lift, and the algebraic relabelling itself is not
  treated as a canonical choice of that path;
- **all six transforms:** all 24 permutations split into six fibers of four,
  all six preserve `j`, and all six permute the three punctures;
- **inverse loops:** inverse words cancel both in Work 45's Garside quotient
  and in the projective homology action, and restore the full refined state;
- **pure versus full braid:** every ordered puncture lift is pure; a half
  twist changes the ordered color endpoint and is rejected as ordered
  monodromy, while its square is pure;
- **full twist:** it is nontrivial in disk `B3`, maps to `-I`, and is trivial
  only on the declared projective slope quotient;
- **scalar forgetting:** allowing a full half twist permutes `(b,c,d)` but
  still leaves the commutative product `a*b*c*d` unchanged.  This negative
  control proves that equal `Phi` alone does not certify fixed labels;
- **spherical versus disk:** the sphere and `Delta4^2` relators remain false
  in ordinary disk `B4`, become projectively trivial under the declared
  spherical homology action, and its mod-two label kernel is exactly `V4`;
- **malformed/forged input:** floats, booleans, bad Artin indices, incomplete
  minor payloads, repeated labels, nonprimitive slopes, unreduced raw loop
  words, bad presentation exponents, and zero saturation factors fail
  closed.  Exact but altered scheme, quotient, kernel, and action
  certificates do not replay.

No floating-point value enters a positive computation.  The only floats in
the experiment are adversarial inputs that are rejected before algebraic or
braid processing.

## 7. Reproduction and regression record

Run in the pinned `apoly` environment:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work65-build-cache \
  python -m py_compile \
    apoly/realization_scheme.py \
    apoly/realization_monodromy.py \
    experiments/exp80_realization_monodromy.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work65-build-cache \
  python -u experiments/exp80_realization_monodromy.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work65-build-cache \
  python -u experiments/exp60_colored_prop.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work65-build-cache \
  python -u experiments/exp24_incidence.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work65-build-cache \
  python -u experiments/exp41_genuine_braid.py

PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/work65-build-cache \
  python -u experiments/exp55_defect_toric.py
```

Observed results:

```text
Experiment 80: 82 PASS, 0 FAIL (fail-fast).
Experiment 60: 73/73 checks PASS.
Experiment 24: exit 0; all exact incidence/Pluecker panels pass.
Experiment 41: 32/32 checks pass.
Experiment 55: 39 assertions pass.
py_compile: exit 0, with bytecode cache outside the repository.
git diff --check plus an explicit trailing-whitespace scan on the four
Work-65 artifacts: clean.
```

The proportional regressions protect, respectively, Work 45's typed colored
disk-braid conventions, the predecessor incidence/bracket layer, genuine
fixed-arity braid equality, and the represented `U_(2,4)` matroid fixture.

## 8. Exact theorem boundary and proposed ledger disposition

Established here:

1. the exact multihomogeneous Pluecker/incidence presentation of the
   represented all-minors-nonzero `U_(2,4)` family;
2. full forbidden-minor saturation and projective irrelevant saturation for
   that presentation;
3. its ordered quotient `M_(0,4)`, the homogeneous punctures, and the ordinary
   `F2` presentation;
4. all six anharmonic transforms, their exact `V4` kernel, the coarse
   `j`-map, and the distinct effective `(2,3,infinity)` orbifold;
5. the spherical braid/mapping-class presentations and the exact framed
   affine comparison to Work 45, including its central kernel;
6. the selected primitive-slope local system and its nontrivial action at
   fixed ordered colors and fixed scalar `Phi`.

The integration owner may replace `realization.u24-pgl-monodromy` by a record
of the following scope after independent review:

```json
{
  "id": "realization.u24-pgl-monodromy",
  "status": "computed",
  "object": "saturated represented U_(2,4)/PGL2 realization quotient and the primitive double-cover homology monodromy",
  "hypotheses": [
    "the algebraic family over QQ and complex-analytic monodromy after base change QQ -> C",
    "all six 2x2 minors inverted before taking the ordered quotient",
    "ordered M_(0,4), effective S3 orbifold, coarse j-line, and noneffective S4 stack kept separate",
    "the explicit affine frame (infinity,0,1,lambda) and Work-45 zero-based B3 convention",
    "primitive H1 slopes of the branched double cover modulo simultaneous sign"
  ],
  "quantifiers": "the full represented U_(2,4) family and all 24 label permutations; all words in the ordered free group under the displayed monodromy homomorphism; the finite adversarial panels in Experiment 80",
  "scope": "exact saturated quotient, punctures, ordinary/effective-orbifold presentations, framed disk-to-sphere kernel, and one nontrivial equal-Phi local system",
  "evidence": [
    "apoly/realization_scheme.py",
    "apoly/realization_monodromy.py",
    "experiments/exp80_realization_monodromy.py",
    "work-65.md"
  ],
  "permitted_wording": "for the represented all-minors-nonzero U_(2,4) family, the ordered cross-ratio quotient and selected projective-homology monodromy are computed exactly with an explicit framed Work-45 comparison",
  "forbidden_wording": "a general component or fundamental-group algorithm for arbitrary realization spaces, a projective loop canonically defines an ordinary disk braid without a frame, or the selected monodromy is faithful on the full noneffective S4 stack"
}
```

This is proposed wording only; this work does not edit the shared ledger.

## 9. Independent adversarial review — 2026-08-14

An independent reviewer rederived all six saturations and the incidence
elimination through Sage/Singular independently of the SymPy implementation,
rechecked the homogeneous frame signs and punctures, enumerated all 24 label
permutations before relying on the stored partition, checked the
ordered/effective/coarse/noneffective quotient distinctions, replayed the
point-pushing words in Work 45's Garside model, and compared 341 braid words
through length four directly with Sage's reduced Burau specialization.

The review found four repairable evidence/wording gaps, not a counterexample
to the scoped result:

1. only the `p12` planted component had a negative saturation control, and the
   claimed incidence elimination ideal was not retained in the certificate;
   the final certificate now runs all six omitted-factor controls and stores
   both raw and saturated elimination bases;
2. the `V4` noneffective kernel was stored only as presentation text; the
   final spherical certificate independently recomputes it as the kernel of
   `S4 -> PSL(2,F2)` and checks every spherical relator projectively;
3. the alternate-frame prose conflated the exact relabelling
   `lambda -> 1-lambda` with a choice of path between affine braid base
   configurations; the final statement separates these, and requires the
   transport braid as explicit input;
4. the Burau prose said both signs of both generators were checked while the
   original oracle panel only contained one sign of each as standalone words;
   the final panel includes all four generator/sign cases;
5. Python boolean/integer equality allowed a boolean-spoofed permutation to
   compare equal inside a `V4` payload; both quotient and spherical
   certificate constructors now require exact `int` labels, with direct
   fail-closed regressions.

After repair, Experiment 80 passes 82/82 exact checks.  The proportional
Work-45/incidence/braid/toric regressions, external-cache compilation, and
whitespace validation all pass as recorded above.  The review disposition is
therefore **accepted within the exact theorem boundary of Section 8**, with no
remaining Work-65 blocker.

## 10. Nonclaims

This work does not:

- compute components or fundamental groups of arbitrary matroid or incidence
  realization spaces;
- classify oriented/real chambers of `U_(2,4)` or of any larger matroid;
- claim that the six cross-ratio functions are 24 distinct functions;
- identify the ordered, effective-orbifold, coarse, and noneffective-stack
  quotients;
- identify Work 45's disk braid with a projective loop before choosing the
  displayed affine frame;
- claim faithfulness of the primitive-slope action on the full `S4` stack
  (the action deliberately factors through the effective `PSL(2,Z)` quotient);
- classify spherical braid representations or all local systems on
  `M_(0,4)`; or
- infer fixed labels from scalar equality alone; or
- infer a canonical disk-braid conjugator from an algebraic label permutation
  without separately choosing a framed base-configuration path.
