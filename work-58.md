# Work 58 — regular-boundary state spaces and the first Phi-pairing obstruction

Status: implementation and independent adversarial review complete
(2026-08-14).

This stage takes the negative exit permitted by `audit-3.md`.  It constructs
explicit boundary projectors, state vectors, triangulation intertwiners, a
natural observable, and a gluing-compatible monomial family for one fixed
boundary ansatz.  The construction yields an exact categorical-dimension
specialization of `Phi`, then proves that this ansatz cannot recover formal
`QQ[a,b]`-valued `Phi` because its kernel already contains `a-b`.

Artifacts:

- `apoly/boundary_state.py` — reusable exact regular-boundary routines;
- `experiments/exp73_boundary_pairing.py` — deterministic fail-fast suite;
- this work record.

No braiding, center, or Work-57 datum is used.  The input is exactly the
Work-43 spherical Fibonacci/pointed data, as required for a TV boundary.

## 1. Boundary object and the unmarked-sphere obstruction

For each selected spherical fusion category `C`, fix the regular boundary
algebra/module object

```text
A = 1,       M = C as its regular module category.
```

The two theories used are:

```text
Fibonacci:  X tensor X = 1 + X,  d_X=phi,
pointed Z/2: g tensor g = 1,      d_g=1,
```

with both pointed associator classes `omega(1,1,1)=+1,-1` retained.

For the unmarked sphere the physical state space is

```text
End_C(1) = k,
```

and its cylinder transfer matrix is the exact `1x1` identity.  Thus its image
has dimension one.  A linear state dictionary from even the two-dimensional
space `span{1,a}` cannot be injective into it.  This dimension obstruction is
computed before introducing a mark; no scalar polynomial family is forced
into an unmarked one-dimensional state space.

The chosen marked replacement is a four-punctured sphere with every puncture
labelled by the nontrivial simple.  Its two triangulations are the `s`- and
`t`-channel pants decompositions.

## 2. Admissible states and cylinder projectors

The ambient kinematic channel basis is `(0,1)`, where category index `0`
denotes the tensor unit and index `1` the nontrivial simple.  Direct fusion
enumeration gives

| theory | `s` channels | `t` channels | projector rank |
|---|---|---|---:|
| Fibonacci | `(0,1)` | `(0,1)` | 2 |
| pointed `Z/2` | `(0)` | `(0)` | 1 |

The cylinder projectors in the ambient basis are therefore

```text
C_Fib = [[1,0],[0,1]],
C_Z2  = [[1,0],[0,0]].
```

Both source and target cylinders are checked entrywise for

```text
C^2=C,
rank(C)=dim image(C),
```

and their exact image bases are recorded by the reusable certificate.

## 3. Two triangulations, orientation, and boundary vectors

For Fibonacci the change of pants decomposition is the fixed Work-43 block

```text
U_Fib = [[phi^-1,   phi^-1/2],
         [phi^-1/2, -phi^-1 ]].
```

The implementation reads these four entries from the Work-43 spherical
datum's `F^{XXX}_X` table rather than maintaining a second independent copy.

For the two pointed cocycles it is

```text
U_epsilon = [[(-1)^epsilon,0],[0,0]].
```

In each case the exact identities are

```text
C_t U = U C_s,
C_s U_rev = U_rev C_t,
U_rev U = C_s,
U U_rev = C_t.
```

Thus `U_rev` is the full orientation-reversed inverse on the physical image,
not a sign or transpose guessed from one coordinate.  For Fibonacci
`U_rev=U`; for pointed `Z/2`, the phase is self-inverse but is still computed
as the inverse image map.

The declared source tree vector is the physical unit-channel vector

```text
v_s=(1,0)^T.
```

The target vector is constructed, not independently chosen:

```text
v_t=U v_s.
```

Hence

```text
Fibonacci: v_t=(phi^-1,phi^-1/2)^T,
twisted Z/2: v_t=(-1,0)^T.
```

Both lie in the target cylinder image.

## 4. Basis and gauge covariance

For arbitrary exact invertible ambient basis changes `G_s,G_t`, the transported
data are

```text
C'_s = G_s C_s G_s^-1,
C'_t = G_t C_t G_t^-1,
U'   = G_t U G_s^-1,
U'_rev = G_s U_rev G_t^-1.
```

The experiment uses both triangular and fully non-diagonal changes.  It
rechecks idempotence, ranks, intertwiners, and both inverse-on-image identities
after transport.  This distinguishes a coordinate slice from the physical
image.

The boundary observable transforms contragrediently:

```text
v' = Gv,      O' = O G^-1,
O'v' = Ov.
```

Twelve exact Fibonacci/pointed examples verify this naturality.  These are
basis changes of the fixed boundary object; Work 58 does not classify boundary
module categories up to Morita equivalence.

## 5. Non-tautological scalar-to-boundary dictionary

The dictionary is fixed before seeing a desired `Phi` value:

```text
formal variable occurrence a or b  -> nontrivial simple X,
monomial multiplication             -> fusion in K_0(C),
constant 1                           -> tensor-unit vector (1,0)^T,
scalar coefficient 0                -> zero vector (0,0)^T.
```

The last two lines are load-bearing.  Scalar label zero is not confused with
the tensor-unit simple object whose category index happens also to be `0`.

Multiplication by `X` on the regular module has matrices

```text
N_X(Fibonacci) = [[0,1],[1,1]],
N_X(Z/2)       = [[0,1],[1,0]].
```

For every exponent pair `(i,j) in N^2`, define the monomial-pyramid state

```text
v_(i,j) = N_X^(i+j) (1,0)^T.
```

Thus Fibonacci states begin

```text
(1,0),(0,1),(1,1),(1,2),(2,3),(3,5),(5,8),...
```

and pointed states alternate between unit and nontrivial simple by degree
parity.  This is categorical fusion data, not the formal monomial inserted as
a coordinate by definition.

## 6. Observable, natural pairing, and full gluing family

The local observable is the categorical-dimension character, fixed from the
spherical theory:

```text
O_Fib=(1,phi),       O_Z2=(1,1).
```

Since `d_X^2=1+n d_X` for `X^2=1+nX`, it is a fusion-ring character.  Therefore
for all `i,j,k,l in N`,

```text
v_(i,j) star v_(k,l) = v_(i+k,j+l),
<O,v_(i,j)> = d_X^(i+j),
<O,u star v> = <O,u><O,v>.
```

The code proves these identities from exact matrix/fusion multiplication;
exp73 replays 768 monomial gluing instances.  Its review-strengthened symbolic
control uses arbitrary coordinates `u0,u1,v0,v1,w0,w1` to prove the unit,
commutativity, associativity, generator action, and dimension-character
identity.  Integer bilinearity then closes the quantifier over every finite
signed family rather than extrapolating it from the 768 examples.

The construction extends by integer linearity to every finite signed face
family

```text
f(a,b)=sum_r c_r a^i_r b^j_r in ZZ[a,b].
```

Define

```text
Z_A(f)=sum_r c_r v_(i_r,j_r).
```

Exact convolution of term families and bilinearity give the full declared
gluing law

```text
Z_A(fg)=Z_A(f) star Z_A(g),
<O,Z_A(fg)>=<O,Z_A(f)><O,Z_A(g)>.
```

The pairing itself is exactly

```text
<O,Z_A(f)> = f(d_X,d_X).
```

This is proved for arbitrary finite input sequences by linearity of the
implementation, not only one fixture.

For the selected monomial-pyramid face polynomial

```text
f=ab+a+b+1,
```

the explicit states and pairings are

```text
Fibonacci: Z_A(f)=(2,3)^T,  <O,Z_A(f)>=2+3phi,
pointed:   Z_A(f)=(2,2)^T,  <O,Z_A(f)>=4.
```

Both are the categorical-dimension specialization of the same formal
polynomial.  Orientation signs and cancellation terms are handled by the same
integer-linear map.

An arbitrary row such as `(1,2)` is not multiplicative: on Fibonacci,
`O(X^2)=3` while `O(X)^2=4`.  This negative control shows that the observable
was not tuned after seeing the scalar target; the categorical dimension is
essential for gluing.

## 7. Exact obstruction to formal Phi

The ansatz assigns both independent formal variables to the one fixed
nontrivial simple object.  Consequently

```text
Z_A(a)=Z_A(b)=(0,1)^T,
```

although `a-b` is a nonzero polynomial in `QQ[a,b]`.  Exact elimination also
separates the regular-state map from the subsequent scalar observable:

```text
Fibonacci regular-state kernel = <a-b, b^2-b-1>,
Fibonacci dimension-pairing kernel = <a-b, b^2-b-1>,

pointed regular-state kernel = <a-b, b^2-1>,
pointed dimension-pairing kernel = <a-1, b-1>.
```

The difference in the pointed case is concrete: the Grothendieck state of `a`
is the nontrivial-simple vector and differs from the unit state, so it retains
degree parity, while the categorical-dimension row evaluates both states to
one.  A direct lexicographic Groebner elimination of an auxiliary image
generator independently reproduces all four displayed ideals.

In particular, convenient specialization-kernel witnesses include

```text
Fibonacci: a-b, a^2-a-1, b^2-b-1,
pointed:   a-b, a-1, b-1.
```

All displayed relations vanish exactly under the appropriate dimension
specialization.  Therefore the natural regular-simple ansatz cannot satisfy

```text
<O,Z_A(f)> = f(a,b) in QQ[a,b]
```

for the formal family: it produces `f(phi,phi)` or `f(1,1)` instead.  This is
the documented Work-58 obstruction exit.  It does not prove that every module
category, boundary algebra, marking system, or observable family is
obstructed.

The witness `a-b` is forced once the declared rank-two dictionary sends both
variables to its only nontrivial simple; it is not promoted as a surprising
obstruction for richer boundary data.  What is non-tautological here is the
constructed fusion-ring state map, its full signed gluing law, the
categorically fixed multiplicative observable, and the exact classification
of the resulting state and pairing kernels.  The negative exit is scoped to
that complete first ansatz.

In particular, `boundary.phi-tv-pairing` remains open at its original broad
quantifiers.  A future positive construction needs enough independent
boundary data to retain the distinct variables rather than collapsing both to
one simple object.

## 8. Adversarial controls

Exp73 checks:

- the unmarked dimension obstruction before adding punctures;
- independent fusion enumeration in both triangulations;
- exact projector rank/image/idempotence;
- full orientation-reversed intertwiners;
- pointed cocycle phases `+1` and `-1`;
- non-diagonal basis changes and contragredient observables;
- scalar zero versus tensor-unit simple `0`;
- a nontrivial monomial and the full selected face polynomial;
- signed finite families and convolution gluing;
- a deliberately nonmultiplicative observable;
- Boolean cocycle/exponent aliases, negative exponents, float coefficients,
  inexact matrix/basis/state entries, singular bases, wrong state shapes,
  nonsymbol or identified formal variables, malformed terms even behind an
  empty convolution factor, and internally inconsistent forged theory inputs.

The raw four-punctured channel module and the regular Grothendieck module have
the same declared `(1,X)` basis for Fibonacci, but their roles are not
conflated: the former carries the cylinder/F move; the latter carries fusion
of arbitrary monomial insertions.

## 9. Reproduction

Environment A:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPYCACHEPREFIX=/tmp/apoly-work58-pycache
python -m py_compile apoly/boundary_state.py experiments/exp73_boundary_pairing.py
python experiments/exp73_boundary_pairing.py
python experiments/exp58_spherical_dw.py
git diff --check -- \
  apoly/boundary_state.py experiments/exp73_boundary_pairing.py work-58.md
```

Reviewed implementation result:

```text
46 Work-58 assertions pass.
unmarked S2 rank 1;
four-puncture ranks Fibonacci 2 / pointed 1;
768 exact monomial gluing certificates;
symbolic full-family fusion/gluing certificate;
exact regular-state and dimension-pairing kernels.
Work-43 exp58 remains 48/48.
```

The independent review is recorded in Section 12.  No shared ledger or
coverage file was edited by the reviewer.

## 10. Proposed ledger disposition

The broad record must remain open.  After independent review, replace its
planned wording with this exact negative-result record:

```json
{
  "id": "boundary.phi-tv-pairing",
  "status": "open",
  "object": "a boundary observable pairing the formal face polynomial Phi with a TV state-space vector without collapsing its independent scalar labels",
  "hypotheses": [
    "an explicit spherical boundary algebra/module object and marked boundary state space",
    "a label dictionary that distinguishes scalar zero, tensor-unit simple 0, and independent formal variables",
    "cylinder projectors, triangulation intertwiners, boundary vectors, a natural observable, and gluing over the quantified family"
  ],
  "quantifiers": "the regular A=1 simple-label ansatz is now computed for every finite signed monomial family in ZZ[a,b], but the desired formal pairing remains unconstructed beyond that obstructed ansatz",
  "scope": "for Fibonacci and pointed Z/2 regular boundaries, the declared fusion-ring state and dimension observable give exactly f(d_X,d_X), obey basis naturality and gluing, and cannot recover formal f(a,b) because a-b lies in the state-map kernel; the exact Fibonacci state/pairing kernel is <a-b,b^2-b-1>, while pointed state and pairing kernels are respectively <a-b,b^2-1> and <a-1,b-1>; other boundary algebras, module categories, markings, and observables remain open",
  "evidence": [
    "apoly/boundary_state.py",
    "experiments/exp73_boundary_pairing.py",
    "work-58.md"
  ],
  "permitted_wording": "the regular-simple boundary ansatz has exact projectors and a natural gluing pairing, but it only gives the categorical-dimension specialization and is obstructed from realizing formal Phi",
  "forbidden_wording": "Phi is a TV boundary state by definition, the regular-simple obstruction excludes all boundary conditions, or a one-dimensional unmarked sphere encodes an independent monomial family"
}
```

The artifact index should contain exactly the three evidence paths above.
Coverage should retain `open`, record the exact regular-ansatz obstruction, and
avoid marking the broad pairing `computed` or `proved`.

## 11. Exact nonclaims

Work 58 does not establish:

- a formal `QQ[a,b]`-valued TV boundary pairing;
- obstruction for any boundary algebra/module category other than the fixed
  regular `A=1` simple-label ansatz;
- classification of module-category boundary conditions up to Morita
  equivalence;
- a boundary construction from braiding, the Drinfeld center, or Work 57;
- equality between scalar label zero and simple object index zero;
- that a one-fixture numerical evaluation is a universal specialization
  theorem;
- that the Grothendieck fusion module alone is a full continuum TQFT state
  space;
- a full level-set, surgery, or manifold-boundary invariant outside the
  explicitly constructed marked sphere and finite signed monomial family.

## 12. Independent adversarial review

Completed by a reviewer who did not implement the original Work-58 module.
The review re-read the exact Work-58 cut of `audit-3.md`, reconstructed the
load-bearing calculations without importing `apoly.boundary_state`, and kept
the shared theorem ledger, Audit-3 coverage, package exports, and unrelated
files untouched.

1. **Marked channel spaces and recoupling — accepted.**  Starting only from
   `X^2=1+X` and `g^2=1`, independent fusion-tree enumeration gave channels
   `(0,1)` for both Fibonacci pants decompositions and channel `(0)` for both
   pointed decompositions.  Reading the four Work-43
   `F^{XXX}_X[e,f]` entries directly reproduced the displayed Fibonacci
   block and its exact involutivity.  The two pointed cocycles independently
   gave `omega(1,1,1)=+1,-1`; their embedded maps square to the rank-one
   admissibility projector.  Source/target image bases, ranks, both
   intertwiners, and both orientation-reversed inverse-on-image identities
   replay before and after unrelated exact basis changes.
2. **The two same-shaped modules remain distinct — accepted.**  The marked
   channel module is `Hom(1,X^4)` (equivalently, after the fixed duality
   convention, the `F^{XXX}_X` channel space) and carries the cylinder and
   recoupling maps.  The regular Grothendieck module has basis `[1],[X]` and
   carries fusion multiplication and the dimension character.  They happen
   to have the same two labels in Fibonacci, but no implementation step uses
   a channel vector as the definition of a monomial state or applies fusion
   as a cylinder map; the pointed case, where their physical ranks are one
   and two respectively, makes the distinction visible.
3. **Regular fusion states and full gluing — accepted.**  A separately written
   rank-two product reproduced the Fibonacci sequence and pointed parity
   states.  It verified all 768 recorded monomial cases and the signed fixture.
   A new symbolic six-coordinate calculation proves associativity, unit,
   commutativity, the `N_X` action, and multiplicativity of the dimension row
   for arbitrary states.  Together with literal integer convolution, this
   closes the full finite-signed-family quantifier rather than relying on a
   finite degree cutoff.
4. **Specialization and exact kernels — strengthened.**  Independent Groebner
   elimination from `a=x`, `b=x` and respectively
   `x^2-x-1`, `x^2-1`, or `x-1` gives exactly the four state/pairing kernels
   displayed in Section 7.  This catches a previously blurred pointed
   distinction: the regular state retains parity modulo `x^2=1`, whereas the
   categorical-dimension observable further sends `x` to one.  Fibonacci's
   dimension character is injective on its rank-two Grothendieck lattice, so
   its state and pairing kernels coincide.
5. **Exact input and malformed-family gates — fixed.**  The former “exact”
   matrix path accepted Python/SymPy/NumPy floating entries in bases, states,
   and equality certificates.  Exact matrix construction now rejects Boolean,
   floating, and floating-complex atoms while retaining rationals and exact
   radicals.  Formal variables must be distinct commutative symbols, both
   convolution factors are validated even when the other is empty, and a
   forged theory must replay its fusion rule, dimension character, channels,
   projectors, fusion matrix, and inverse intertwiners.
6. **Negative-exit scope — accepted with the explicit limitation.**  Sending
   both formal variables to the only nontrivial simple makes `a-b` an
   inevitable obstruction for this dictionary; that fact alone is not a
   universal no-go theorem.  The non-tautological content is the independently
   derived fusion state map, full gluing character, basis covariance, and
   exact kernel classification.  The proposed record correctly remains
   `open` and excludes other boundary algebras, module categories, markings,
   observables, and Morita classes.

The reviewed Exp73 gate passes `46/46`; the Work-43 predecessor Exp58 remains
`48/48`; compilation and focused diff checks pass.  Review disposition: the
regular `A=1` first-ansatz obstruction is computed at its exact stated scope,
but the broad `boundary.phi-tv-pairing` record must remain open with the
wording in Section 10.
