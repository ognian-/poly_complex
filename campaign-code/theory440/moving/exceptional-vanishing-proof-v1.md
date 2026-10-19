# Marked exceptional coefficients vanish on the resolved degree-64 inverse

This is a receiver-local candidate proof for independent review and root
adjudication. The baseline is closed Theory439 at
`7fdd0a186207189e31b72009c031509e562cad83`. Work over the complex numbers with
`(s²-4)(t²-4) != 0`. The actual map, its three-stage resolution, the original
ABCD marking, the integral lattice `8Z⁴`, and the full rank-24 rational
projector `e` are inherited proved inputs. No old calculation is reopened.

Write

    Y=C_s × C_t × T,
    Psi=[A w x : A w y : C z w : B z u : B z v : D z w],
    q:Ytilde -> Y,       p:Ytilde -> X,       deg(p)=64,
    Gamma*=q_*p*,       Gamma_*=p_*q*.

The main new result is

    p*delta = q*Gamma*delta,
    Gamma_*Gamma*delta = 64 delta.                         (1)

It holds for every rational class simultaneously anti-invariant under the
two actual automorphisms below, and integrally for integral such classes.
In particular it holds on the entire inherited rank-24 `e` sector, not only
on the four ABCD classes or the rank-two moving Hodge plane. It computes the
complete exceptional class in every surface block as zero, rather than
assuming an unknown divisor basis or an unresolved graph norm identity.

## 1. Actual equivariance and the original marking

Put `i=zeta8²`. Define source automorphisms

    sigma_s: ([x:y:z],[u:v:w],T) -> ([ix:iy:z],[u:v:w],T),
    sigma_t: ([x:y:z],[u:v:w],T) -> ([x:y:z],[iu:iv:w],T).

They have order four on the whole source. They preserve both curve equations,
including their perturbations, and preserve `T`. The displayed map is
equivariant with the target actions

    sigma_s=(i,i,1,1,1,1),       sigma_t=(1,1,1,i,i,1).      (2)

The finite source adapters verify these polynomial equalities literally.
Both automorphisms preserve every center family in the inherited resolution,
so they lift through all three blowups and preserve `p` equivariance.

At the Fermat point every inherited `e` character has the form

    alpha=(a,b,2n,-n,-n,2n),    n odd,
    a+b=-2n mod 8.

The two eigenvalues in (2) are therefore both `i^(-2n)=-1`.
These are actual geometric automorphisms over the whole smooth parameter
base, so this identity continues on the `e` local system. The new checker
also reconstructs the original Theory293 residue matrix `M` and verifies
`M^-1 diag(i^(alpha0+alpha1)) M = -I4`, and the analogous second-pair
formula. This includes the residue volume convention and does not infer
the marking from a Gram matrix.

The eight actual sheet maps have original marking `J^delta`. Both `-I4`
actions commute with these maps. Consequently all eight retained marked
transports of `8v1` and `8v2` satisfy the same two minus signs. This does not
identify additional branches or erase the two mirrored base branches.

## 2. Equivariant integral blowup splitting and coefficient extraction

For a blowup `b:Bl_Z M -> M` of a smooth projective center of codimension `c`,
let `j:E -> Bl_Z M`, `pi:E=P(N_Z/M) -> Z`, and
`xi=c1(O_E(1))`, where `P(N)` parametrizes normal lines. The degree-four
integral decomposition is

    H4(Bl_Z M,Z) = b*H4(M,Z)
        + sum_(r=1)^(c-1) j_*(xi^(r-1) pi*H^(4-2r)(Z,Z)). (3)

It is a direct sum. Nie, formula (1.19), uses integral singular homology;
Poincare duality gives (3). Its maps are the actual Gysin maps, pullbacks
and powers of the canonical exceptional class. Hence it is equivariant
under an automorphism preserving `Z`; a nontrivial normal action does not
introduce a scalar character on the cohomology class `xi`.

For clarity the source-to-execution adapter implements the inverse formulas.
In codimension two the exceptional coefficient is

    gamma1 = -pi_* j*alpha.

For codimension three on the curve centers here it is

    gamma2 = -pi_* j*alpha,
    gamma1 = -pi_*(xi j*alpha) + c1(N) gamma2.             (4)

Indeed `j*j_*eta=-xi eta`, `pi_*xi²=1`, and
`pi_*xi³=-c1(N)`. Base pullback terms vanish in these pushforwards.
The exact symbolic reconstruction checks (4) and rejects the opposite
Chern sign. Stacks tag 0FVA supplies the actual regular-center blowup
restriction mechanism; these are not numerical coefficients invented from
the dimensions of the centers.

## 3. Every exceptional block has a trivial separating action

The inherited centers and the action that is trivial on their relevant
integral cohomology are:

| Stage | Centers | Exceptional degree-four block | Trivial action |
|---|---|---|---|
| 1 | 64 copies of `T` indexed by `D_s × D_t` | `H2(T)(-1)` | both |
| 2 | 8 copies of `C_t × T_A` | `H2(C_t × T_A)(-1)` | `sigma_s` |
| 2 | 8 copies of `C_s × T_B` | `H2(C_s × T_B)(-1)` | `sigma_t` |
| 3 | 512 copies of `P1` | `H2(P1)(-1) + H0(P1)(-2)` | both |

On `D_s={z=0}`, multiplication of both `x,y` by `i` fixes each projective
point; the symmetric statement holds on `D_t`. Thus the first and second
rows are pointwise-fixed center assertions, not an assumption about invariant
divisors on a varying surface. The strict second-stage centers are the actual
unchanged product surfaces from the reviewed principalization.

The third-stage claim requires a separate check. Normalize `x=u=1` near a
crossing. On the first blowup chart `z=w r`, then the second chart `A=r a`,
the residual ideal is `(a,B,w)` and its center has coordinate `r` on `P1`.
The lifted maps are

    sigma_s: (r,a,B,w) -> (-i r, i a, B, w),
    sigma_t: (r,a,B,w) -> ( i r,-i a, B,-i w).

Both preserve the actual residual ideal and `A=r a`. They fix every index
of the 512 curves and restrict to degree-one automorphisms of each `P1`.
They therefore act trivially on `H0` and `H2`, although their normal actions
are not trivial. The opposite blowup chart gives the same global `P1`
automorphisms by inversion of `r`. This is why neither an omitted residual
center nor an assumed pointwise-fixed exceptional divisor would be sound.

All listed center cohomology is torsion-free: smooth curves and their products
have torsion-free integral cohomology; `T` has `H1(T,Z)=0` by Lefschetz,
so universal coefficients gives torsion-free `H2(T,Z)`; `P1` is immediate.

Now decompose `p*delta` through (3), stage by stage. Equivariance gives the
same two minus signs on every coefficient. In each row at least one of these
actions is the identity. That coefficient equals its own negative and hence
is zero rationally, and also integrally by the torsion-free assertion.
The result is zero in each of **80 full surface cohomology blocks** and each
of **1024 Tate coefficients**. The former are not 80 scalar coefficients:
their potentially large non-Tate `H2` parts have been killed as whole classes.

This proves the first equality in (1), with `Gamma*delta=q_*p*delta`.
Applying `p_*` and the proper degree formula proves the second. In particular
the graph pullback is injective on this selected sector. The graph norm
identity is proved only after, and because, the exceptional coefficients
have been evaluated. It remains unasserted on arbitrary target classes.

## 4. Actual source divisors and a uniform integral multiple

The new source-line calculation uses all 64 actual divisors

    L_ab: A=zeta^a C, B=zeta^b D,
    D_j=(1/32) sum_ab cos(pi(a+b-j)/2) L_ab,  j=0,1.

Their Gram is `-I2/4`. The line intersection matrix has diagonal `-6`,
entry one when exactly one index agrees, and zero otherwise; its rank is 50.
The exact integer image/kernel calculation gives

    <L_ab>_Z intersect span_Q(D0,D1) = 16 Z D0 + 16 Z D1. (5)

It produces explicit integer combinations `F0,F1` of actual lines with
classes `16D0,16D1` and Gram `-64 I2`. Integer Smith preimages are recorded
in `source-line-lattice-output-v1.json`. Equality of Gram images here gives
equality of rational divisor classes: the line span contains an ample
hyperplane class (sum the eight lines with a fixed index), so Hodge index
makes its restriction nondegenerate modulo actual relations. All cohomology
groups involved are torsion-free. Formula (5) is the integral **line subgroup**,
not an assertion that this subgroup is saturated in the full Picard lattice.

There is a useful consequence beyond the named moving plane. Let `delta` be
any integral Hodge class in the full inherited `e` sector. Then `gamma=Gamma*
delta` is integral. The inherited actual tensor comparison gives

    gamma in H1(C_s,Q) tensor H1(C_t,Q) tensor M_Q,
    M_Q=span_Q(F0,F1).

Here is the full support argument needed for this new integral conclusion.
The deck transformations `z -> zeta z, A -> zeta A` and
`w -> zeta w, B -> zeta B` fix the target map projectively. The lifted
order-512 group of Theory295 and the minus action `C -> i C` also preserve
the graph and all smooth families. Thus `gamma` obeys their actual
simultaneous conditions. At the central fibre write the curve characters as
`(a,b,l)`, `(a',b',l')` and the surface character as `(A0,B0,C0,D0)`.
The target `e` condition gives

    (a',b',C0,D0)=(-n,-n,2n,2n),  n odd;
    l+A0=0,  l'+B0=0                              (deck invariance).

The surface has no `H1` or `H3`. Its `H0`, `H4` and ambient `H2` are
killed by the nontrivial `C -> i C` sign. Every primitive Fermat-surface
`H2` character has all four entries nonzero. If either curve contributed
`H0` or `H2`, its branch-coordinate action would be trivial, and the
corresponding deck equation would force `A0=0` or `B0=0`, impossible.
Thus only the displayed `H1 tensor H1 tensor H2` Kunneth degree survives.
The second curve sum gives `l'=2n`, hence `B0=-2n`; the surface sum gives
`A0=-2n` and then the first deck equation gives `l=2n`. The only possible
surface characters are `(2,2,6,6)` and `(6,6,2,2)`, precisely the two
characters of the actual line-divisor plane `M_Q`. No diagonal restriction
`a=b` is imposed. This proves the support for all 24 inherited characters.
All projectors, deck actions and Kunneth summands are actual smooth-family
maps, so the ranks and the containment continue over the connected smooth
base. This is the explicit argument of Theory295 sections 3 and 8,
included here because it is a necessary premise for (6), not a new replay
credited as research.

Let `pi_Y:Y -> C_s × C_t` and put

    n_j = -pi_Y*(gamma cup pr_T*F_j).

Each `n_j` is an integral `(1,1)` class on the smooth projective surface
`C_s × C_t`; by integral Lefschetz `(1,1)` it is the class of an integral
divisor `N_j`. Since the Gram of `F_j` is `-64 I2`,

    64 gamma = [N0 × F0 + N1 × F1].                    (6)

Pull back this integral cycle through the smooth-variety Chow pullback `q*`
and push it forward through `p`. Equations (1) and (6) show that

    4096 delta is represented by an integral algebraic cycle.             (7)

This is a uniform, pointwise integral-multiple result for the full selected
sector. It supplies no explicit equations for the divisors `N_j`, no
integral representative of `delta` itself, and no family or arithmetic
descent of `N_j`. For the named moving plane, the existing denominator 128
recipe and bound 16 for `8v_i` are stronger numerical constructions and
remain unchanged. In particular (7) is not a moving optimality improvement.

## 5. Guards and successor operands

The exact controls retain the ambient invariant class, show that either
minus sign alone is insufficient for the opposite second-stage center,
reject a wrong target character, and demonstrate why a torsion coefficient
module would invalidate integral sign cancellation. The program verifies
actual equations, original marking and the nontrivial normal action; it
does not formally prove the source blowup or Hodge theorems.

The remaining integral moving operand is now on `C_s × C_t × T`: determine
the actual integral tensor lattice of `gamma`, its divisor coefficients,
and their algebraic realizations or exact obstructions. The exceptional
coefficient uncertainty is removed on this sector. Vanishing of cohomological
exceptional classes does not prove equality of Chow classes, rational
equivalence, or descent of any individual divisor or seed. The retained
quadratic fields and sheet markings must still be carried by actual cycles.

The singular target lies outside the smooth-center assertion. The separate
local Milnor computation below evaluates a new singular receiver; it does
not extend (1) across the boundary by fiat. The original componentwise
deformation obstruction is retained, and replacement-support questions stay
open. `automatic_promotions = 0`.

Sources: [Nie, 2009, formula (1.19)](https://irma.math.unistra.fr/~lfu/Activities/supporting%20files/Nie_Blow%20up%20formulas%20and%20smooth%20birational%20invariants.pdf)
and [Stacks, tag 0FVA](https://stacks.math.columbia.edu/tag/0FVA). Exact source
pins, prospective search and proposal, the three implemented probes and
their output pins are collected in this lane's manifest.
