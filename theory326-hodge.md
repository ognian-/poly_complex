# Theory326 — the fixed normal function's forced polar equation and primitive bulk data

Baseline `784353b46c6bdc5e56673657d648206b800d9fcd`. The blind packet
`theory326-blind-hodge-kahler.md` was frozen before the successor plan and
wave41 sources were read. This is receiver-local mathematics with exact
companions; the admissible-extension existence theorem remains source-scoped.
Only the main agent adjudicates authority. `automatic_promotions=0`.

## 1. Result and its actual-cycle normalization

We determine a nonzero principal part of the inhomogeneous equation of the
**fixed** Kummer higher cycle, not of an arbitrarily chosen normal function
with a similar residue. We do not determine its entire forcing, regular
initial data, or an effective regulator radius.

Retain Theory323's literal function cycle, with both functions and attachments
fixed,

    xi_(a,m)=m(D_a,(u-i)/(u+i))+m(E_a,(v-1)/(v+1)),
    partial xi_(a,m)=m beta, beta=C_plus-C_minus, epsilon=a+1.

The underlying resolved K3 family is smooth across epsilon=0. The normal
function extension is not monodromy-trivial there. In the **Asakura km12
extension-class normalization already used in Theory324**, its representative
is

    nu_m = m beta log(epsilon)/(2*pi*i) + h_vector(epsilon)
                         modulo F2 and the period lattice.              (1)

The source gives a holomorphic-at-zero representative for h_vector after an
allowed F2 adjustment, on a sufficiently small neighborhood. No numerical
neighborhood or norm bound is imported. The section beta is flat; its residue
was computed from the actual functions, rather than supplied as a free input.
Pair (1), using the complex-bilinear cup pairing, with the actual normalized
holomorphic form `Omega=dx wedge dt/y`. The F2 ambiguity pairs to zero because
`(Omega,Omega)=0`. This defines the branch-local holomorphic scalar

    F_m(epsilon)=m Z(epsilon) log(epsilon)/(2*pi*i)+h_m(epsilon),
    Z=(beta,Omega), h_m holomorphic at zero.                             (2)

This is one test of the fixed extension in the explicitly declared
normalization. It is not silently identified with the real Hodge projection
`b_m`, nor with an unnormalized raw membrane integral. The KLM functional
still requires the matching curve-log/membrane convention to identify its
representative. Multiplicity is literal: `F_m=m F_1` modulo the same quotient.

## 2. A second actual period jet, not fitted data

Use Theory325's convergent integral formulas, with
`mu=du/sqrt(u(1-u))`, the square roots positive at epsilon=0,

    A=2 integral_0^1 mu/(1+u-epsilon*u)^(1/2),
    C=2 integral_0^1 mu/(1+u-epsilon)^(1/2), Z=C^2-A^2,
    J0=integral_0^1 mu/(1+u)^(1/2),
    d1=integral_0^1 mu*(1-u)/(1+u)^(3/2).

All differentiations below are justified by the same uniformly convergent
binomial series on `|epsilon|<=1/8`. The first two coefficients of C-A are

    C-A=d1*epsilon+d2*epsilon^2+O(epsilon^3),
    d2=(3/4) integral mu*(1-u^2)/(1+u)^(5/2)=(3/4)d1.

Also `A+C=4J0+J0*epsilon+O(epsilon^2)`. Multiplication gives the new exact
initial-jet relation

    kappa=Z'(0)=4J0*d1>0,
    Z(0)=0, Z''(0)=2kappa,
    Z=kappa*(epsilon+epsilon^2)+O(epsilon^3).                          (3)

The elementary bounds `2*pi/3<=J0<=pi` and `pi/6<=d1<=pi/2` give

    (4/9)pi^2 <= kappa <= 2pi^2.                                      (4)

These are actual integral bounds. The service represents kappa symbolically
and never treats a rational companion as a numerical elliptic-integral value.

Write the literal Theory325 symmetric-square period operator in epsilon:

    L=p3 D^3+p2 D^2+p1 D+p0,
    p3=4-12epsilon+13epsilon^2-6epsilon^3+epsilon^4,
    p2=-18+39epsilon-27epsilon^2+6epsilon^3,
    p1=15-21epsilon+7epsilon^2, p0=-3/2+epsilon.                        (5)

Since p3(0)=4, the normalized solution `zeta=Z/kappa` is determined by
`zeta(0)=0,zeta'(0)=1,zeta''(0)=2`. Its Taylor coefficients are rational:
in the coefficient of epsilon^n of `L zeta=0`, the coefficient of
`zeta_(n+3)` is `4(n+1)(n+2)(n+3)`, and every other coefficient was already
determined. At n=0 this yields

    zeta=epsilon+epsilon^2+(7/8)epsilon^3+... .                         (6)

This is a recursively produced normalized period germ, not new normal-function
initial data. The code constructs orders 3 through 32 and checks all equations
that those truncations determine; the analytic statement is the ODE argument.

## 3. The exact principal part of the actual inhomogeneous forcing

Because LZ=0, a direct product-rule calculation gives

    L(Z log epsilon)
      =p3*(3Z''/epsilon-3Z'/epsilon^2+2Z/epsilon^3)
       +p2*(2Z'/epsilon-Z/epsilon^2)+p1*Z/epsilon.                     (7)

There is no remaining log term. Substitution of (3) into (7) gives

    L(Z log epsilon)=kappa*(-4/epsilon^2+2/epsilon)+holomorphic.       (8)

For clarity, the p3 term contributes `-4kappa/epsilon^2+20kappa/epsilon`,
the p2 term contributes `-18kappa/epsilon`, and p1 contributes no pole.
Since h_m and every coefficient of L are holomorphic, the fixed cycle's
forcing `g_m=L F_m` therefore has the determined principal part

    g_m = m*kappa/(2*pi*i)*(-4/epsilon^2+2/epsilon)
                                      + holomorphic.                (9)

For m nonzero it has a genuine double pole. Thus an equation for this
normalized scalar with holomorphic right side, or zero right side, is
incompatible with the actual residue and period jets. Smoothness of the
underlying K3 family does not remove this extension pole.

The assertion has useful quotient guards:

- Changing the logarithm branch adds an integral multiple of mZ to F_m,
  which L kills.
- A membrane change adds a closed K3 period. By the Kummer product model,
  every holomorphic two-form period is a constant linear combination of
  `A^2,AB,B^2`; the exceptional and factor-divisor periods vanish. The same
  symmetric-square operator kills every such closed period. Thus the forcing
  is independent of this period ambiguity, not just its polar part.
- Nearby divisor corrections pair to zero. Passing instead to the full
  central NS quotient remains a different operation.
- A change by a holomorphic extension term changes only the regular part of
  g_m. Such a change is not permission to replace the fixed cycle; it is the
  exact limitation of what its current residue/period information determines.

On a sector with bounded argument, `Z log epsilon` tends to zero. Therefore
F_m has a finite sector limit h_m(0), while for m nonzero its derivative has
the leading unbounded term `m*kappa log(epsilon)/(2*pi*i)`. This gives a
concrete explanation for why a bounded holomorphic test can coexist with the
logarithmic divergence of the real (1,1)-projected regulator. They are distinct
observers. No value for h_m(0) is supplied.

The residual is now **the actual holomorphic forcing remainder and compatible
regular jets**, with effective continuation/bounds, rather than a completely
unconstrained inhomogeneous equation. To finish an effective computation one
may produce h_m directly from the actual quotient-compatible regulated
integrals, or produce the entire g_m and normalized initial data. At an
ordinary noncentral point the scalar third-order equation needs three initial
values. Its complex homogeneous ambiguity is larger than the discrete period
lattice, so solving the ODE without the normalization is not enough. The
real projected remainder needs the full extension, not just this holomorphic
test. No entered M, numerical regulator radius, or assertion at a=3 appears.

## 4. Integral bulk extension and a positive period-character construction

Keep Theory325's actual domain `W_a=f_a^-1(|t-1|<=1/2)`, marking and
unimodular basis `(e,d,n,gamma)` of `H2(W,Z)`. The four nearby component
values satisfy `e+d=n+h`; their saturated span is V. Directly,

    gamma=C_plus, beta=2gamma-d+n,
    w=x0*e+xminus*d+(xn-xminus)*n+(xplus-xminus)*gamma.                (10)

Let G be any abelian multiplicative coefficient group. Prescribing a
character on V and a value q_beta extends to H2 exactly when

    q_gamma^2=q_beta*q_d/q_n.                                       (11)

When it exists, the set of choices is a torsor under `G[2]`. Proof: the
free basis (10) defines a unique character once q_gamma is chosen; (11) is
exactly the beta constraint; two roots differ by two-torsion. Prescribing
only the V-character has no such existence obstruction, since gamma can be
chosen arbitrarily. The missing coordinate is not recovered from ranks.

The exact services expose genuine coefficient differences:

- Over Q-units, the positive rational in (11) must have square numerator
  and denominator in lowest terms. Value 2 is a rejection witness, whereas
  value 9/25 has two choices +/-3/5. A negative rational has no root in Q.
- In a cyclic multiplicative group of order N, write values as exponents.
  The equation is `2g=b+d-n mod N`; it has no solution unless
  `gcd(2,N)` divides the right side, and otherwise has `gcd(2,N)` solutions.
  Thus odd-order groups have a unique root, not two.
- For monomial units `T^r` with exponent lattice Gamma, the exponent must
  lie in `2 Gamma`; passing to real exponents or adjoining a square root is
  a declared coefficient change, not an automatic comparison.

There is also a **produced** complex bulk character on the entire parameter
disk. For a fixed c in C, use the actual holomorphic periods:

    chi_(a,c)(w)=exp(c*integral_w Omega_a)
               =exp(c*(xplus-xminus)*Z(a)/2).                        (12)

All component values are 1, q_beta=exp(cZ), and the chosen primitive value is
q_gamma=exp(cZ/2). This solves (11) analytically across the center, with value
1 there. It is a character of the actual integral homology, not an invented
square-root certificate. The opposite gamma root also extends as a character
but has central value -1. Fixing the trivial central character selects (12).
No functor or brane/stop geometry follows from this lattice construction.

For a general nonzero continuous complex RHS on a punctured disk, a continuous
square root exists exactly when its winding is even. This follows by lifting
the RHS to a logarithm on the universal cover: half the logarithm descends
exactly when its deck increment is a multiple of 2*pi*i. In contrast (12) has
zero winding because cZ is a single-valued logarithm. The fixed-form
exactifying unit phase `i*conjugate(Z)/|Z|` has winding -1 and cannot extend
as a nonzero phase across the center. **Bulk root monodromy and form-exactifying
phase winding are different obstructions.**

Any actual form-preserving two-fibre comparison must preserve these periods
on the full integral H2. A map whose homology image factors through V cannot
be an identity comparison on H2, and for the given real form at real nonzero
epsilon it misses its nonzero matching period. Changes of form, phases on
rays, boundary stops, or coefficient extensions remain permitted research
questions, but each must construct its own native map. None is supplied here.

## 5. Fresh wave41 exact-source challenge

Sources were read in place under `../poly-assist/sources/arxiv`; no mirror
download, extraction, write, or management occurred. Metadata identifies v1
of both papers, submitted 28 September 2026. No new official-page version
check is claimed. These are source-scoped receipts, not independent proofs
of the sources' deep theorems.

### Oczko, 2609.35157v1

Title: *Degeneration of Calabi-Yau threefolds with Galois action induced by
modular form of weight 3*. Source `source/main.tex`, raw SHA256
`eea6e85a889055e5572097bbe3c22c9eba58d39aba3aa1256dfd8ea9ac195200`;
archive SHA256
`0706c71d9bf7b701f234445832dcc1b28869f238ec0d986362bba58854205e18`.
Read lines 88–148, 401–455, 531–606, with metadata.

The introduction's theorem and `main thm` concern the type-K fibres of
Calabi-Yau **threefold family No.70**. The second-page computation identifies
two two-dimensional weight-graded pieces in limiting H3, from the
transcendental H2 of a singular K3 and its Tate twist. The final Galois
identification is explicitly **up to semisimplification**. The mechanism
uses a specific semistable model, intersection/Gysin maps, and the monodromy
weight spectral sequence. Those are essential typed inputs.

Receiver comparison: our Kummer H2 local system extends over a smooth central
fibre and has trivial local monodromy; it is the higher-cycle extension that
has a nonzero residue. A semisimplified graded description of a different
family's limiting H3 supplies neither that extension's regular h_vector nor
a correspondence to our K3. Weight-three modular-form proximity does not
fill the gap. The cheapest falsifier is forgetting the extension while
retaining graded pieces: extension data are exactly what (9) still needs
beyond its principal part. No source theorem is substituted for that data.

### Lüders, 2609.34437v1

Title: *Higher dimensional local class field theory*. Source
`source/Higher_CFT.tex`, raw SHA256
`3afe906daa1a90c5df939418f07b098d8243eaed41ed44a28339769a842409b9`;
archive SHA256
`a97adfa38d25c3691a94d69792af69f88511f29ed3e4a2f6ed8b8b9b4775776d`.
Read lines 218–257, 317–420, 436–548, with metadata.

`theorem_main_intro` and `theorem_ell_adic_case` require a smooth projective
scheme over a local field with good reduction; the mod-ell reciprocity map
from `CH^(d+1)(X_K,1)` is an isomorphism for ell prime to residue
characteristic. The dimension-two p-part is a cited theorem, not a new
unrestricted-dimensional result. The all-dimensional thickened-special-fibre
restriction statement is labelled `conjecture2`; it must remain conjectural.
The source expressly uses proper base change, localization/Gysin comparison,
and stated black boxes in its proof of the prime-to-p part.

For a surface d=2, this source is about **CH^3(X_K,1)** and the abelian etale
fundamental group, not our complex K3 **CH^2(S,1)** and Deligne H3 extension.
This codimension mismatch persists even before coefficient, topology and
good-reduction guards. Its localization strategy is an advisory historical
connection, not a cycle-class certificate for our receiver. No arithmetic
completion or base-change adapter is constructed here.

### Inherited admissible-extension anchor

The necessary actual-cycle input was re-read at
`1402.0074v2/source/main.tex` lines 595–675, especially `km12`–`km14`.
Raw SHA256 remains
`eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a`.
This re-read was needed for the new forcing proof, not a trust-only replay.
The source establishes the holomorphic regular representative; equations
(3)–(12) here are new local derivations or explicit constructions with the
displayed inherited geometric inputs. The new sources do not enlarge their
authority.

## 6. Executable boundary

`apoly/theory326_hodge.py` exposes strict literal `fixture(mode)`,
`analysis(spec)`, `receive_packet(spec)`, and `evidence()` services. The
forcing receiver accepts orders 3..32 and multiplicities -64..64; rational
bulk values have bounded canonical numerator/denominator, cyclic groups have
orders 2..64, and winding checks use bounded literal integers. The formulas
and written proofs are not inferred from those finite bounds. Unknown fields,
asserted remainder constants, changed family/normalization, zero units,
unannounced coefficient changes, and booleans as integers reject.

Run `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory326_hodge.py -v`.
The paired relative results and their limits are in `theory326-relative.md`.
No standing Hodge or Kähler hard gate is discharged. No native old-octic
correspondence, universal cycle producer, numeric regulator radius, full
two-fibre categorical comparison, or formal analytic proof is claimed.
