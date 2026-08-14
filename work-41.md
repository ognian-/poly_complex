# Work 41 — all-degree stellar classification and the first Frobenius boundary system

Status: complete and independently adversarially reviewed.

This work closes audit-2 §6.3.  It replaces work 35's degree-bounded stellar
solve by an exact theorem in every polynomial degree, proves the closed-boundary
no-go, states the characteristic-two convention correctly, and solves the first
rank-two special Frobenius boundary algebra.

> **Theorem.**  Let `k` be a field and let an oriented polynomial face weight
> mean a *strictly alternating* `m ∈ k[a,b,c]`.  If
>
> `m(a,b,c) = m(v,a,b) + m(v,b,c) + m(v,c,a)`
>
> holds identically, then `m=δg` for a strictly alternating edge polynomial
> `g`.  In total degree at most `D`, the determinant polynomials
>
> `m_{p,q}=det[[1,1,1],[a^p,b^p,c^p],[a^q,b^q,c^q]]`,
>
> with `p>q≥1` and `p+q≤D`, form a basis.  For every `D≥0`,
>
> `dim S_{≤D} = floor((D-1)^2/4)`.
>
> The theorem holds in every characteristic when strict alternation is used.
> In characteristic two, skew-symmetry alone is insufficient and orientation
> reversal is invisible.  Every such face weight sums to zero on every closed
> oriented simplicial boundary.

> **Frobenius escape.**  For
> `A=k[x]/(x²-αx-β)`, the unique nondegenerate normalized-special Frobenius
> counit is the trace counit
>
> `ε(1)=2`, `ε(x)=α`, with `α²+4β ≠ 0`.
>
> This includes characteristic two, where `ε(1)=0` and the condition becomes
> `α≠0`.  The multiplication, unit, pairing, adjoint coproduct, counit,
> coassociativity, both Frobenius identities, and specialness are checked
> exactly.

The implementation is [apoly/stellar.py](apoly/stellar.py), and the
deterministic regression is
[experiments/exp56_stellar_all_degrees.py](experiments/exp56_stellar_all_degrees.py).
No existing module or experiment is changed.

---

## 1. Precise setting and the characteristic convention

All polynomial equalities below are identities in a formal polynomial ring,
not merely equalities of polynomial functions on a finite field.

For two variables, define strict alternation by

`g(y,x)=-g(x,y)` and `g(x,x)=0`.

For three variables, `m` changes by the sign of a permutation and vanishes
when two arguments coincide.

- If `char(k)≠2`, diagonal vanishing follows from skew-symmetry, and this is
  the usual alternating representation.
- If `char(k)=2`, `-1=1`.  The sign condition becomes ordinary symmetry and
  does not force diagonal vanishing.  The latter must be included explicitly.
  For example, `g(x,y)=xy` satisfies the sign condition in characteristic two
  but has `g(x,x)=x²≠0`; it is not strictly alternating.

This is the correction to the old characteristic wording.  The exceptional
characteristic for the orientation/symmetry intersection is **two**, not
three.  In characteristic different from two, a polynomial that is both
symmetric and alternating satisfies `m=-m=m`, hence `2m=0` and `m=0`.  In
characteristic two, determinant weights are permutation-symmetric because the
sign is invisible, while strict diagonal vanishing remains meaningful.

---

## 2. Every oriented stellar weight is a coboundary

Let

`(S)  m(a,b,c)=m(v,a,b)+m(v,b,c)+m(v,c,a)`

hold for all formal variables.  Fix the basepoint `0` and define

`g(x,y)=m(0,x,y)`.

Set `v=0` in `(S)`.  This immediately gives

`m(a,b,c)=g(a,b)+g(b,c)+g(c,a)=δg(a,b,c)`.

Because `m` is strictly alternating, so is `g`.  This proves surjectivity from
edge coboundaries without dividing by any scalar, so it is valid in every
characteristic.

Conversely, take any strictly alternating `g`.  Expanding the stellar RHS for
`m=δg` gives

```text
δg(v,a,b)+δg(v,b,c)+δg(v,c,a)
= g(v,a)+g(a,b)+g(b,v)
  +g(v,b)+g(b,c)+g(c,v)
  +g(v,c)+g(c,a)+g(a,v).
```

The six `v`-terms cancel in opposite pairs, leaving
`g(a,b)+g(b,c)+g(c,a)=m(a,b,c)`.  Thus coboundaries and oriented stellar
weights coincide exactly.

The kernel is equally explicit.  If `δg=0`, evaluate at `(0,x,y)`:

`g(0,x)+g(x,y)+g(y,0)=0`.

Using alternation,

`g(x,y)=g(0,y)-g(0,x)=h(x)-h(y)`

for `h(t)=-g(0,t)`.  Hence

`S_{≤D} = Alt_{2,≤D} / {h(x)-h(y)}`.

There is no residual cohomology hidden by the basepoint choice: changing the
potential by a polynomial gradient is exactly the full kernel.

---

## 3. Determinant basis: spanning and independence in all degrees

Compare coefficients in a strictly alternating two-variable polynomial.  In
characteristic different from two, its monomial basis is

`g_{p,q}(x,y)=x^p y^q-x^q y^p`, `p>q≥0`.

The same basis works in characteristic two.  There the swap condition pairs
the off-diagonal coefficients, while explicit diagonal vanishing removes all
`x^q y^q` terms.  No division is used.

The `q=0` vectors are precisely gradients:

`g_{p,0}=x^p-y^p`.

They vanish under `δ`.  The quotient is therefore spanned by `q≥1`.  Direct
expansion gives

```text
δg_{p,q}(x,y,z)
= x^p y^q-x^q y^p
 +y^p z^q-y^q z^p
 +z^p x^q-z^q x^p
= det [[1,1,1],
       [x^p,y^p,z^p],
       [x^q,y^q,z^q]]
= m_{p,q}(x,y,z).
```

This proves spanning for arbitrary `D`.

For independence, order each index with `p>q≥1`.  The monomial
`x^p y^q z^0` occurs in `m_{p,q}` with coefficient `1`.  No `m_{r,s}` with
`(r,s)≠(p,q)` contains that monomial.  Therefore every coefficient in a
linear relation is zero.  Since the witness coefficient is `1`, the argument
is valid in every characteristic.

The Vandermonde from work 35 is exactly `m_{2,1}`.  It is the first basis
element, not the whole all-degree answer.

---

## 4. Dimension formula for every `D`

For `D=0` the index set is empty and the formula gives zero.  For `D≥1`, put

`r=floor((D-1)/2)`.

For each `q=1,…,r`, the exponent `p` ranges from `q+1` through `D-q`, giving
`D-2q` choices.  Therefore

```text
N(D) = sum_{q=1}^r (D-2q)
     = rD-r(r+1)
     = r(D-r-1).
```

There are two exhaustive cases.

- `D=2s`: `r=s-1`, so `N=s(s-1)=floor((D-1)²/4)`.
- `D=2s+1`: `r=s`, so `N=s²=floor((D-1)²/4)`.

Thus

`dim S_{≤D}=floor((D-1)²/4)`

for every nonnegative degree.  The exp56 checks through `D=64` are regression
tests of this proved formula, not the source of the theorem.  The initial
sequence `0,0,0,1,2,4,6,9` for `D=0,…,7` reproduces the audit computation.

---

## 5. Closed oriented boundaries: exact Stokes no-go

Let `C` be an oriented triangular 2-chain.  Since `m=δg`,

`Σ_{F in C} m(F) = <δg,C> = <g,∂C>`.

On a closed oriented simplicial boundary, every edge occurs in two faces with
opposite induced directions.  The two edge contributions are `g(i,j)` and
`g(j,i)=-g(i,j)`, so they cancel.  Hence

`Σ_F m(F)=0`

for every closed oriented boundary and every polynomial degree.

In characteristic two, opposite signs coincide, but the two identical terms
still add to `2g=0`.  The sum remains zero modulo two; what is lost is the
ability to detect a reversed orientation.

The implementation contains two independent closed meshes:

- the four-face oriented boundary of a tetrahedron;
- the eight-face oriented boundary of an octahedron.

Their integral edge boundaries are computed and found empty.  A fixed
nontrivial linear combination of all determinant basis elements through degree seven
sums symbolically to zero on both meshes.

For the negative control, exp56 reverses one tetrahedral face.  The integral
edge boundary becomes nonzero, and with vertex values `(1,2,4,8)` the
`m_{2,1}` sum is exactly `96`, rather than zero.  Evaluating the edge potential
on the resulting boundary also gives `96`, directly checking Stokes on a
noncycle.  Modulo two this corruption becomes invisible, exactly as the
characteristic analysis predicts.

Consequently the entire face-only oriented scalar family is cohomologically
exact and produces no nonzero closed-surface sum.

---

## 6. First rank-two Frobenius boundary system

The no-go concerns scalar functions attached independently to faces.  The
first tensorial escape is a rank-two commutative Frobenius algebra.  Choose a
basis `(1,x)` and write every rank-two commutative unital algebra as

`A=k[x]/(x²-αx-β)`.

Associativity and the unit follow from the quotient presentation.  Let

`ε(1)=u`, `ε(x)=w`.

The Frobenius pairing `B(a,b)=ε(ab)` is

```text
B = [[u, w],
     [w, αw+βu]],
d = det(B) = u(αw+βu)-w².
```

The system is Frobenius exactly when `d≠0`.  Its inverse pairing gives the
dual-basis Casimir tensor `Δ(1)`, and

`Δ(a)=(a⊗1)Δ(1)`.

This construction gives both counit equations, coassociativity, and the two
Frobenius identities.  `RankTwoFrobenius` checks every coefficient on the
basis `(1,x)` symbolically in the localization `k[α,β,u,w,d⁻¹]`.

### 6.1 Solving normalized specialness

The Euler element is

```text
e=μΔ(1)
 = [(αw+2βu) + (uα-2w)x] / d.
```

The condition `μΔ=id` is equivalent to `e=1`, hence to

```text
uα-2w = 0,
αw+2βu-d = 0,
d ≠ 0.
```

For every rank-two Frobenius algebra, `ε(e)=2`.  If `e=1`, this forces `u=2`.

- If `char(k)≠2`, the first equation gives `w=α`.
- If `char(k)=2`, the constant equation gives `αw=d≠0`; hence `α,w≠0`.
  The first equation becomes `uα=0`, so `u=0=2`.  Now `d=w²` and
  `αw=w²`, hence again `w=α`.

Thus the unique nondegenerate normalized-special solution is

`u=2`, `w=α`, `d=α²+4β≠0`.

This is precisely the regular trace counit.  The discriminant condition is
the separability condition.  In characteristic two it reduces to `α²≠0`, or
`α≠0`; the inseparable `α=0` branch has degenerate trace pairing and is
rejected.

exp56 verifies the general unit, associativity, counit, Frobenius, and
coassociativity identities symbolically; verifies specialness after the trace
substitution; checks the elimination resultant

`-u(α²+4β)(u-2)`

in characteristic different from two; and performs exact finite-field checks
in characteristics `2`, `3`, and `5`.

The non-special algebra `x²=1`, `ε(1)=1`, `ε(x)=0` is the deliberate algebraic
negative control: its pairing is nondegenerate and all Frobenius laws hold,
but `μΔ=2 id`, not `id` over `QQ`.

---

## 7. Deterministic verification

Run:

```bash
conda run -n apoly python experiments/exp56_stellar_all_degrees.py
```

The experiment reports **43/43 exact checks passed** in four sections:

1. determinant/coboundary identities, generic spanning, gradient kernel,
   independence witnesses, and the closed dimension formula;
2. characteristic-zero and characteristic-two orientation behavior;
3. tetrahedral/octahedral Stokes cancellation plus the corrupted-orientation
   negative control;
4. the generic rank-two Frobenius laws, the unique trace-special solution,
   finite-field checks, and scope assertions.

The all-degree theorem rests on the proofs in §§2–4.  Finite ranges in exp56
are deterministic implementation regressions only.

---

## 8. Scope boundary and deliberate negative result

What is complete:

- the oriented face-polynomial stellar equation in **all** total degrees;
- its determinant basis, independence, spanning, and dimension;
- characteristic-two orientation/symmetry behavior;
- the vanishing theorem on every closed oriented simplicial boundary;
- the first commutative rank-two normalized-special Frobenius boundary
  algebra, including all structural checks.

What is deliberately **not** claimed:

- no map from the arithmetic circuit observable `Phi` to the Frobenius state
  space has been constructed;
- no Turaev–Viro algebra-object or module-category boundary condition has been
  constructed;
- no equality between this rank-two system and a bulk state sum follows.

The rank-two Frobenius algebra is therefore a rigorous escape from face-only
scalars, not an unsupported `Phi`/TV bridge.  Constructing such a bridge
requires an explicit boundary observable and compatibility maps in later work.

---

## 9. Independent adversarial review

A separate read-only review independently solved the coefficient systems over
`F_2`, `F_3`, and `F_5` through degree six, reproducing dimensions
`0,0,0,1,2,4,6`.  It also exhaustively enumerated normalized-special
rank-two systems over `F_p` for `p=2,3,5,7,11`; every nondegenerate solution
was exactly the trace solution above, with none missing.

Three implementation/precision findings were corrected:

- the oriented-edge canonical direction now uses injective first-encounter
  vertex indices, rather than possibly colliding `(type, repr)` display keys;
  exp56 includes distinct hashable vertices with identical displays;
- the characteristic-two corrupted-orientation control now reduces the full
  symbolic polynomial modulo two, rather than checking one even numerical
  specialization; and
- the closed-mesh test uses a fixed nontrivial determinant combination, so it
  is no longer described as “generic.”

The reviewer additionally derived the corrupted tetrahedron polynomial as
`-2(t1-t2)(t1-t3)(t2-t3)`, confirming both its nonzero characteristic-zero
content and its identically zero characteristic-two reduction.  No
mathematical blocker remains within the stated all-degree/Frobenius scope.
