# Theory297 — integral eight-cycles and an explicit exceptional receiver

Advisory receiver-local packet, baseline
`2f35de45688e7b3626891f539dc7034583c61316`; `automatic_promotions=0`.
The native smooth base is still
`B={(s,t):(s²−4)(t²−4) != 0}`. All cohomology is rational Betti
cohomology unless integral coefficients are explicitly written. The curves,
surface T, degree64 map Psi, actual finite group actions, and marked
classes A,B,C,D are exactly those of Theory293–296.

Two inherited obligations close, rather than merely acquire new names:

1. The full saturated lattice `Lambda=8(ZA+ZB+ZC+ZD)` has integral signed
   algebraic-cycle representatives. An explicit eight-scheme sum represents
   each basis vector. The potential exponent-two quotient is zero.
2. The rank3871 zero-pair projector has algebraic rational middle Hodge
   classes on every smooth fibre. The proved receiver therefore increases
   from rank6300 to rank10171.

An explicit three-stage resolution also proves the degree64 graph identity
on the complementary rank10836 nonzero-pair receiver. This pays its
exceptional-correction obligation. It does NOT by itself calibrate a chosen
elliptic graph against the marked ABCD columns. A distinct cyclic-degree3
branch and both literal curve quotient maps are retained below as partial
construction, with that missing comparison stated precisely.

## 1. Eight actual schemes, not half of the old Chow average

Use the same choices `zeta=zeta8`, `i=zeta²`, `a²=zeta+zeta³` as Theory296.
The actual degree16 complete-intersection schemes are

```
Z_r = V(x2²-a*zeta^r*x0*x3,
        x5²-a*zeta^(-r)*x1*x4,
        x0⁴+(-1)^r*x3⁴+i*((-1)^r*x4⁴+x1⁴)),  r=0,...,7.
```

Let `tau` scale x2 by i and put `tildeZ_r=tau^*Z_r`. These are literal
inverse-image schemes, not image conventions. They are saturated complete
intersections of degree16 by the inherited regular-sequence proof and
automorphic transport. Define the integral signed cycle

```
K_A = Z_0+Z_1+Z_4+Z_5 - tildeZ_2-tildeZ_3-tildeZ_6-tildeZ_7.       (1)
```

Then its complete Betti cycle class is

```
cl(K_A)=8A.                                                       (2)
```

Here is a proof that checks ALL character components. The raw complete-
intersection determinant for Z_A, reduced modulo the Fermat Jacobian ideal
`(x0^7,...,x5^7)` and `a^4+2`, has exactly36 nonzero monomials. The companion
retains their full six-entry characters and nonzero coefficients; it does
not start from the already e-projected determinant. For character alpha put
`n=alpha3-alpha4 mod8`, `epsilon=i^alpha2`. Pullback by Z_r contributes
`zeta^(rn)` INCLUDING the residue-volume determinant. Pullback by tau adds
epsilon. Define

```
U(n)=sum_(r=0,1,4,5) zeta^(rn),
N(n)=sum_(r=2,3,6,7) zeta^(rn).
```

The cycle (1) multiplies that raw coefficient by `U(n)-epsilon*N(n)`.
For epsilon=-1, U+N is8 at n=0 and zero at every other n. For epsilon=+1,
U−N has Fourier support only n=2,6. Crucially, NEITHER of those two
`(n,epsilon)` pairs occurs in the raw determinant. Its complete support is

```
epsilon=-1: n=0,1,2,3,4,5,6,7;
epsilon=+1: n=0,1,3,4,5,7.                              (3)
```

Among the36 characters, `(n,epsilon)=(0,-1)` selects exactly the four
inherited characters of A, not a larger sector. Thus the whole primitive
class of (1) is8 times the primitive class A. Its degree is
`4*16−4*16=0`, so no ambient `h²` term is missing. The actual Betti/de Rham
CI comparison is injective; its common `1/4`, inherited-volume sign, and
`(2pi*i)^−2` factor are the SAME on both sides. They cancel in this equality,
but have not been discarded from the inherited integral normalization.

Set `K_B=rho_q^*K_A`, `K_C=rho_0^*K_A`, and
`K_D=rho_0^*rho_q^*K_A`. The rho automorphisms are used only on the Fermat
fibre, where they preserve it. These four integral signed cycles represent
`8A,8B,8C,8D`. Theory296 independently proved that these vectors form the
entire integral intersection lattice in the marked rational four-space V.
Consequently

```
cl(CH²(X_0;Z)) intersect V = H⁴(X_0;Z) intersect V = Lambda.        (4)
```

Equality concerns the image of integral cycles in cohomology (modulo the
already absent cohomological torsion), not injectivity of the cycle map.
It proves the integral Hodge statement ONLY on this named four-space.
It does not infer a rational-Chow equality `K_A=8e[Z_A]` from a cohomology
calculation. The inherited `16A` Chow expression remains correct; the new
eight-term expression improves its cohomological integral-cycle image.

This is not a universal integral group-ring projector. For example the
absent raw-CI character `(1,1,4,1,7,2)` has `(n,epsilon)=(2,+1)` and is NOT
killed by the eight-term operator. Its absence is essential and tested.
The result applies to the entire named16-scheme producer and its three
automorphic transports, not to arbitrary surfaces or an unbounded library.

## 2. An actual resolution of the degree64 rational map

Write the inherited map as

```
Psi = [A*w*x:A*w*y:C*z*w:B*z*u:B*z*v:D*z*w]
```

on `Y=C_s×C_t×T`. Near its base locus x,y are not both zero, and u,v are
not both zero. After trivializing the involved line bundles, its base ideal
is

```
I=(A*w, B*z, z*w).                                                (5)
```

If C or D is a unit this follows directly. If neither is a unit, at least
one of A,B is a unit, and the additional generator zw is already redundant.
This proves equality of ideal sheaves locally, not merely equality of
reduced zero loci.

First blow up `W={z=w=0}×T`, a disjoint union of64 copies of T on each
fibre. The z-chart is `w=z*h`. Dividing out the exceptional factor z gives

```
(A*h, B, z*h).                                                   (6)
```

The strict transforms of `S_s={z=A=0}` and `S_t={w=B=0}` are disjoint:
they meet the first exceptional P1 in its two different endpoints. Blow
up both. In (6), S_t has ideal `(B,h)`. Its two charts give

```
B=h*b:  (A,b,z),            h=B*k: (A*k,1,z*k).                    (7)
```

The second chart is resolved. In the first chart blow up the remaining
smooth centre `(A,b,z)`. Its three standard charts contain respectively
the unit generator1. The other initial chart is obtained by interchanging
`(A,z)` and `(B,w)`, so this is a complete chart cover, not just one open
piece of the unresolved base ideal.

Globally, the remaining centre is512 disjoint P1 curves: over each of the
8 choices in `{z=0}`,8 choices in `{w=0}`, and8 points of `{A=B=0}⊂T`,
the coordinates h and `1/h` glue the two affine charts. At either endpoint
the second blowup has supplied the displayed regular coordinate b (or its
symmetric counterpart). There are no omitted intersections of residual
centres. The smoothness assertions use the smooth curves on B and the
smooth coordinate sections `T_A={A=0}`, `T_B={B=0}` of T; their mutual
intersection consists of8 reduced points.

The successive centres and exceptional degree-four summands are therefore

| Centre on one fibre | Codimension | Contribution to H⁴ |
|---|---:|---|
| 64 copies of T | 2 | 64 copies of H²(T)(−1) |
| 8 copies of C_t×T_A | 2 | 8 copies of H²(C_t×T_A)(−1) |
| 8 copies of C_s×T_B | 2 | 8 copies of H²(C_s×T_B)(−1) |
| 512 copies of P1 | 3 | 512 copies of H²(P1)(−1) and H⁰(P1)(−2) |

The strict S_s and S_t are isomorphic to the indicated original surfaces:
the first centre restricts to a Cartier divisor on each, whose blowup is
the identity. Over B, root labels need only a finite etale cover; the
unlabelled centres themselves are smooth and the construction descends.
Thus this is also a simultaneous relative resolution over the full smooth
base, not an assertion derived from generic smoothness alone.

## 3. Exactly when exceptional corrections vanish

Let H be the actual order512 group from Theory296, acting on T only, with
character

```
beta=(alpha0+alpha1, alpha3+alpha4, alpha2, alpha5) mod8.
```

Let K be the order64 deck group generated by

```
delta_s: z -> zeta*z, A -> zeta*A;
delta_t: w -> zeta*w, B -> zeta*B.
```

K fixes Psi projectively. H and K commute and preserve every centre above;
their lifts act equivariantly on the resolution `q:Ytilde→Y`,
`p:Ytilde→X`. In particular `p^*v` is K-invariant. The blowup decomposition
is equivariant: it is induced by pullbacks, exceptional Gysin maps, and
powers of the invariant Chern class of O(1); there is no extra character
twist from a choice of line-bundle linearization.

Suppose beta0 and beta1 are both nonzero. In the first exceptional summand,
the z- and w-deck actions fix the64 root labels (z and w vanish there),
and act on T by scaling A and B. A primitive H²(T) beta-eigenvector
therefore has K-eigenvalues `zeta^beta0,zeta^beta1`; it is not K-invariant.
The ambient H²(T) has trivial H character and is excluded as well.

In the S_s summands, scaling A acts IDENTICALLY on the centre A=0, so
beta0 must be zero. In the S_t summands beta1 must be zero. In each last
P1 centre, h=w/z is a source-curve coordinate and H acts only on T. Scaling
A or B fixes its labels A=B=0 and fixes h; hence both characters are zero.
Permutation by the C,D coordinates does not alter these exclusions.

It follows that the simultaneous `H_(beta0,beta1 nonzero)` and K-invariant
exceptional degree-four subspace is ZERO. The exceptional correction
`p^*v−q^*q_*p^*v` consequently vanishes for every v in the native nonzero-
pair projector. Write `Gamma^*=q_*p^*`, `Gamma_*=p_*q^*`. Then

```
p^*v=q^*Gamma^*v,
Gamma_*Gamma^*v=p_*p^*v=64v.                                     (8)
```

This identity has now been proved on the actual rank10836 receiver. It was
NOT assumed for an arbitrary rational map. Both the explicit resolution
and the combined H,K character test are needed. The exact normalization
is64, independently of the16-to-one curve quotient maps used below.
In particular a source cycle whose class equals `Gamma^*v` pushes to
`64v` without an exceptional correction in this receiver. A chosen graph
cycle has not thereby been proved to have that source class.

## 4. The rank3871 kernel is a new algebraicity receiver

Define `P_zero` by summing the rational H-character projectors with
beta2,beta3 nonzero and at least one of beta0,beta1 zero. This set is stable
under all units mod8, so its group-algebra coefficients are rational, and
it is an actual family correspondence. It is orthogonal to P_Tate.

H acts only on T in Y. The full H-character support of H*(T) consists of
the trivial character and the primitive H² characters with all FOUR
entries nonzero. Thus the H characters defining P_zero occur in NO degree
of H*(Y). Equivariance gives, on every smooth fibre,

```
Gamma^* P_zero = 0.                                              (9)
```

If `v∈im(P_zero)∩H^(2,2)(X,Q)`, then `q_*p^*v=0`. The explicit blowup
decomposition in section2 puts p^*v entirely in exceptional H²(centre)(−1)
and H⁰(centre)(−2) summands. Since p^*v is rational of type(2,2), its H²
components are rational (1,1) classes and hence divisors; its H⁰ components
are component classes. Therefore p^*v is represented by an actual signed
rational cycle and `(1/64)p_*` represents v. This is the same proved
divisor theorem as before, now applied to the explicitly classified
centres. It is not a new conjecture for products of curves.

Exhaustive native-character counts give:

| Projector | Rank | Fermat (h40,h31,h22,h13,h04) |
|---|---:|---|
| First pair zero, second nonzero | 1764 | (0,245,1274,245,0) |
| Second pair zero, first nonzero | 1764 | (0,245,1274,245,0) |
| Both pairs zero | 343 | (0,0,343,0,0) |
| Existing Tate-surface receiver | 6300 | (0,1351,3598,1351,0) |
| Remaining non-Tate surface receiver | 4536 | (21,826,2842,826,21) |

These ranks are those of actual family projectors and remain constant on
B. The smooth proper Hodge decomposition of a projector also has locally
constant Hodge numbers; the table is not a claim that every flat vector in
a projector is Hodge. For the both-zero rank343 projector alone, all its
classes ARE type(2,2) on all B, and all its rational classes are algebraic.

The disjoint projector `P_Tate+P_zero` has rank10171 and every rational
(2,2) class in it is algebraic on every smooth fibre. No assertion about
the algebraicity of the remaining rank4536 projector follows. Its126
surface characters comprise32 rational orbits, all listed in the JSON.
Every such orbit includes a surface (2,0) or (0,2) component, so it cannot
be replaced by a rational divisor receiver merely by selecting an
individual (1,1) character. Its actual remaining source receiver is
`H¹(C_s)⊗H¹(C_t)⊗H²(T)_nonTate` with the stated deck invariance; the
exceptional degree identity (8) simplifies its transport but does not
prove algebraicity in that tensor product.

## 5. Both curve maps and a bounded second isogeny

These formulas retain the inherited branch guards `c_s^4=s²−4`,
`c_t^4=t²−4`, nonzero c, with choices on a finite etale cover. On C_s,
write its affine chart y=1 and put

```
v_s=z²/x,  W_s=x⁴−x^−4,
q_s^+=v_s+c_s/v_s,       q_s^−=i*(v_s−c_s/v_s),
Z_s=W_s/v_s².
```

Both `(q_s^+,Z_s)` and `(q_s^−,Z_s)` lie on
`E_s: Z²=q⁴−4c_s*q²+2c_s²−2s`; the second uses the i-isomorphism from
the complementary quotient. Compose EACH with

```
X_s=2*(Z_s+(q_s^±)²)−4c_s,    Y_s=2*q_s^±*X_s.                   (10)
```

This gives two actual morphisms `f_s^±:C_s→J_s` of degree16 after extending
the rational formulas between smooth projective curves. The same formulas
with u,v,w,t give `f_t^±`. Their literal differential pullbacks are

```
(f_s^+)^*(dX/Y)=(v_s²−c_s)dv_s/W_s,
(f_s^−)^*(dX/Y)=i*(v_s²+c_s)dv_s/W_s.                             (11)
```

For an actual degree-d isogeny `psi:J_s→J_t`, a fully specified integral
divisor on `J_s×J_t` with only its H¹⊗H¹ class retained is

```
G_psi = Graph(psi) − J_s×{O_t} − d*{O_s}×J_t.                    (12)
```

Pull back (12) under any of the four `(f_s^epsilon,f_t^eta)` maps. Both
maps, the degree d on the correct vertical factor, and the chosen origins
are necessary. The pullback has square `16²*(-2d)=-512d` before further
character projections. Multiplying by the inherited actual divisors D_j
on T and applying the actual H,K,e projectors produces explicit signed
rational codimension-two cycles on Y. Their Chow pullbacks through the
displayed blowups and proper pushforwards through p are defined algebraic
cycles. Equation (8) now supplies the native degree normalization WHEN
their source cohomology class is matched to the required `Gamma^*v`.

At the origin the inherited degree-two endomorphism phi satisfies
`phi²=[−2]`, dual(phi)=−phi, and acts by omega on H10, omega²=−2.
For positive integer m, `alpha_m=phi−[m]` has degree `m²+2`. Its ratio
on the two marked eigenlines is

```
(omega−m)/(−omega−m)=(m²−2−2m*omega)/(m²+2)
                       = −(1+omega*k)/(1−omega*k),  k=m/2.       (13)
```

The inherited nonzero j-derivative and Schwarzian comparison therefore
identify its marked deformation with the EXACT native germ
`r(t)=kappa_(m/2)*r(s)`, not only its tangent. For m=2 this is the inherited
cyclic degree6 branch k=1. For m=1 it is a DISTINCT cyclic degree3 branch
k=1/2, with ratio `(-1−2omega)/3`. Their kernels are cyclic because orders
6 and3 are squarefree. Deform the specified kernel in J[6] or J[3], take
the algebraic quotient, and retain the isomorphism whose special-fibre
homology map is the actual alpha_m. This is precisely the finite-etale
marked construction proved in Theory296; no arbitrary j-equal isogeny is
substituted. Formula (13) is checked exactly for general m. No cyclicity
claim for nonsquarefree m²+2 is inferred from it.

### The exact residual after these calculations

The graph construction (10)–(12) and the resolution (5)–(8) do NOT yet give
the four source period coefficients of each projected graph against the
actual inherited Betti marking. In particular neither the shared Hodge
germ nor degree64 proves that a chosen pushed graph is precisely
`A+C−D` or `B+C+D`. The missing input is now ONLY this explicit source
graph-to-marked-class comparison (and a nonzero/spanning certificate for
the chosen projected graphs), not an unspecified exceptional correction.
No guessed ABCD coefficients are printed. The degree3 construction has
the same unpaid native-column comparison. These are partial constructors,
not completion of the successor seed's full effective-graph demand.

## 6. Evidence, source boundaries, and hostile validation

No corpus file or external source was read in this lane. The proofs use
the already source-verified predecessor CI cycle theorem, smooth blowup
cohomology decomposition, Lefschetz (1,1), and actual elliptic quotient
theorem as explicit inherited premises. Necessary predecessor files were
read as inputs to NEW proofs, not rerun as trust rituals. Their SHA256s are:

```
theory296-relative.md  d8a1868855ac695f341914f0b8efea5c1c80221a689c0d863c541dc1d7382bea
theory296-integral.md  a4c936439f95f58402e3fed5fafcf936dbca97fd5a135ad6706da71bb5208012
theory295-correspondence.md  2a50bb5b67e09a63a503b1f8666c1b3e7117c1e2b95a55107a7a30d7dd4e1a82
theory293-hodge.md  dea4a1a03432a68b884b980994e2ea0a2d3eeb19b627d2d14e1a16a6e19d3d8b
apoly/theory291_hodge_cycles.py  6e414d8e4a805043414ab313ea2ce45a4131243a95c8d7a59d156b3362e7c74d
```

`apoly/theory297_geometry.py` records all36 determinant-character checks,
all14707 native-character classifications, the32 residual surface orbits,
the complete monomial blowup charts, and the exact isogeny multiplier.
Seven tests pass in2.169s under the pinned audit Python. The first direct
`unittest discover` invocation failed solely because the chroot omitted
the repository from sys.path; the following corrected command passed:

```
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -B -c "import sys,unittest;sys.path.insert(0,'/home/ogi-agent/github/poly_complex');suite=unittest.defaultTestLoader.discover('/home/ogi-agent/github/poly_complex/tests',pattern='test_theory297_geometry.py');result=unittest.TextTestRunner(verbosity=2).run(suite);sys.exit(not result.wasSuccessful())"
```

The tests reject inexact/Boolean character inputs, reject a universal-
projector reading using the absent-character hostile, retain the ambient
degree condition, and refuse automatic Chow, whole-Hodge, native-column,
or universal algebraicity claims. Polynomial chart checks corroborate
principalization; the smoothness, global gluing, group action, Hodge, and
integral cycle conclusions rely on the written mathematical arguments,
not on those bounded checks alone. Independent review is requested for
the full raw determinant support, simultaneous-resolution gluing, and
combined H,K exceptional-character rejection before any promotion.

The parent campaign owns the blind halo, post-blind corpus observatory,
trajectory lane, authoritative integration, work numbers, and commits.
This lane edits no atlas, grammar, current search configuration, or corpus.
