# Theory299 Hodge — four elliptic factors and nontrivial integral gluing

Advisory receiver-local proof, pending main-agent adjudication.
Baseline `f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd`;
`automatic_promotions=0`. This advances successor lanes1 and2 with two
separate results. The first is rational, all-smooth-fibre and non-Tate;
the second is integral and confined to the named Fermat Hodge receiver.
No external source or read-only corpus file was consumed by this lane.

1. The two proposed new maps are actual orthogonal elliptic quotients,
   orthogonal also to the two inherited quotients. They enlarge the native
   non-Tate algebraic receiver from rank8 to **rank32**, by actual cycles.
   The total algebraicity-projector rank becomes **10203**, leaving a
   **rank4504 projector**, not4504 rational Hodge classes.
2. The sum of the saturated both-zero plane lattice and the saturated
   marked ABCD lattice is **not saturated**. Its saturation has quotient
   **(Z/2)^2**, with explicit glued integral Hodge classes. The rank347
   union has discriminant **2^1663**, not the orthogonal-product value
   2^1667. Integral cycle representatives of the two glued classes remain
   a precisely bounded new debt; saturation alone does not supply them.

The chosen isogeny-graph coefficients a_m,b_m remain uncomputed. Lane2
is advanced through exact cross-sector gluing, not by guessing those
absolute columns from the new map degrees.

## 1. Four literal elliptic maps, not four guessed character lines

On `C_s: x^8+y^8+s*x^4*y^4=z^8`, take fourth roots

```
a_0^4=1-s^2/4,  a_+^4=s+2,  a_-^4=s-2.
```

They are nonzero on s²≠4, and are defined on a finite etale cover of the
smooth parameter base. The inherited maps are

```
f_1: U=a_0*y^2/z^2, V=(x^4+s*y^4/2)/z^4,
f_2: U=a_0*x^2/z^2, V=(y^4+s*x^4/2)/z^4.
```

The two new maps are

```
f_+: U=a_+*xy/z^2, V=(x^4-y^4)/z^4,
f_-: U=a_-*xy/z^2, V=(x^4+y^4)/z^4.                 (1)
```

Each satisfies `E:V²=1-U⁴`. In fact

```
(x^4∓y^4)^2 +(s±2)*x^4*y^4 = z^8.
```

The rational maps extend uniquely between the smooth projective curves.
Their degree is8, not16: on z=1, fixing U fixes xy, while fixing V gives
a quadratic equation for x⁴ with two generic roots; each permits four
choices of x, with y then determined. Equivalently at a generic target
point neither xy nor the quadratic discriminant vanishes and all eight
preimages are distinct. This also proves nonconstancy. The inherited
degrees are8 as well.

The differential calculation is especially important because the new
maps are **not individually Fermat character eigenlines**. On y=1,
`z^8=x^8+s*x^4+1`, and

```
z'/z=(x^7+(s/2)*x^3)/z^8,
f_+^*(dU/V)=-a_+*(1+x^4)*dx/z^6,
f_-^*(dU/V)= a_-*(1-x^4)*dx/z^6.                    (2)
```

Removing the nonzero root scalars gives coefficient matrix
`[[-1,-1],[1,-1]]`, determinant2, in the basis
`dx/z^6,x^4 dx/z^6`. At0 these basis lines have characters
`(1,5,2),(5,1,2)`. Thus the *joint* image is their direct sum, whereas
neither individual map may be replaced by one of them in a cycle formula.
Together with the inherited maps the four H10 lines span

```
(4,2,2), (2,4,2), (1,5,2), (5,1,2).                (3)
```

## 2. Pairwise orthogonality on every smooth fibre

Use two actual automorphisms, available for all s:

```
tau:[x:y:z] -> [i*x:y:z],   sigma:[x:y:z] -> [y:x:z].
```

For tau the first inherited map is invariant; the second is postcomposed
with `(U,V)->(-U,V)`; both new maps are postcomposed with `[i]:(U,V)->(iU,V)`.
Thus on the four holomorphic images tau has eigenvalues `1,-1,i,i`.
On antiholomorphic images they are `1,-1,-i,-i`. As tau preserves the
polarization, a pairing between eigenspaces can be nonzero only when
their eigenvalues multiply to1. Consequently the inherited factors are
mutually orthogonal, and both are orthogonal to the two new factors.

For sigma, f_+ is postcomposed with `(U,V)->(U,-V)`, acting as -1 on H1,
while f_- is invariant, acting as +1. This proves orthogonality of the
two new H1 images. The first of these target automorphisms need not fix
the selected origin (0,1); its differential and H1 actions, which are
what this argument uses, are still -1. No assertion about an unmarked
group homomorphism is needed.

Pushforward is adjoint to pullback for these polarizations. Therefore

```
f_i* f_j^* = 0 for i != j,   f_i* f_i^* = [8] on H1(E).
pi_s = (1/8) sum_(i in {1,2,+,-}) f_i^* f_i*            (4)
```

is an actual rank8 projector on H1(C_s), represented by algebraic
correspondences. This is stronger than the at0 determinant check.
It is not asserted to be a Chow-idempotent or a projector in every
cohomological degree. Its irrelevant H0/H2 contributions disappear in
the surface-character/K-average construction below.

All four maps intertwine the deck z->zeta8*z with
`(U,V)->(-iU,-V)`. This acts by i on H10 and -i on H01.
Hence (4) commutes with the deck action. Changing any fourth-root choice
postcomposes the corresponding f_i with a power of [i], leaving its
f_i^*f_i* unchanged. The projector's cohomological action thus descends
by normalized trace; this does not descend its individual cycle generators.

## 3. Actual rank32 native non-Tate receiver

Retain exactly the inherited surface orbit
`N_T={(2,2,2,2),(6,6,6,6)}` and its actual correspondence Theta from E².
Theory298 constructs Theta by the coordinate-square map to the Fermat
quartic, the resolved quartic-product map, and the degree2 quartic-curve
elliptic quotients. Both conjugate terms of Theta are nonzero, and Theta
and its [i] transform on the first elliptic factor are independent.
No new surface orbit or hypothetical correspondence is substituted.

Pull both of those cycles back by each of the sixteen maps f_s,i×f_t,j,
then apply the actual K average. Over beta=(2,2,2,2), deck invariance
retains the four-dimensional H01 image in each curve; over beta=(6,6,6,6),
it retains the four-dimensional H10 images. The resulting source projector

```
R_32=K_average*(pi_s tensor pi_t tensor p_NT)           (5)
```

has rank `4*4+4*4=32` and is wholly of type(2,2) on every smooth fibre.
The sixteen blocks are independent by the pairwise orthogonal curve
projectors, and the two Theta variants span each rank2 block. This gives
**32 specified actual signed rational cycles**, not a dimension-only
algebraicity argument. All old eight cycles are included.

The inherited resolved degree64 identity identifies the full nonzero-pair
native receiver with its K-invariant source receiver. Therefore

```
P_32=(1/64)*Gamma_* R_32 Gamma^*                      (6)
```

is a native rank32 degree-four cohomological projector, represented by
algebraic correspondences, and its classes are represented by pushing
the32 cycles through that resolved map. Its surface orbit is non-Tate,
so it is disjoint from the inherited Tate receiver; both first surface
characters are nonzero, so it is disjoint from the zero-pair receiver.
It replaces, rather than adds to, the rank8 projector of Theory298:

```
10179-8+32=10203,   4536-32=4504.                    (7)
```

The exact companion prints all32 native characters and verifies K
invariance, sum24, distinctness, and closure under all four units mod8.
There are four rational orbits of size2 and six of size4. Exactly eight
characters are entirely even, recovering the previous receiver. The
additional24 characters must not be counted as twelve assumed rank2
rational character orbits: their actual six Galois orbits have rank4.
The pair-of-cycles block argument is compatible with this because the
new elliptic images themselves mix character lines.

This does not prove that4504 remaining projector dimensions are Hodge,
algebraic or nonalgebraic. It gives no integral cycle-image statement for
rank32, no minimal denominators, and no Chow-idempotence. The singular
boundary s²=4 or t²=4 is excluded throughout.

## 4. A shared absolute marking for two integral sectors

Now work at the Fermat fibre. Let V_0 be the both-zero rank343 rational
space, and let V_4=span_Q(A,B,C,D) in the exact Theory293/296 Betti marking.
Necessary inherited inputs are

```
K=H^4(X0,Z) intersect V_0,
Lambda4=H^4(X0,Z) intersect V_4=8Z{A,B,C,D},
det K=2^1623,  Gram(Lambda4)=2048*I4.
```

Theory298 gives actual integral plane cycles for all of K; Theory297 gives
actual integral eight-scheme cycles for all of Lambda4. Their character
supports are disjoint, hence V_0 and V_4 are orthogonal. The question is
the *union saturation*, not either isolated lattice again.

Let b=(b0,...,b4) be a deck exponent of the integral Pham generator.
Every pairing from V_0 depends only on

```
p=b0-b1,  q=b3-b4,  c=b2  (mod8).                    (8)
```

The marked four-space pairing depends only on

```
r=b0+b1+6b2+5b3+5b4
 =p+5q+6c+2b1+10b4 (mod8).                         (9)
```

For fixed p,q,c, r runs through *all four residues of parity p+q*.
The inherited absolute period rows, divided by8, are

```
r=0:  b/8,  r=1: -c/8,  r=2: -a/8, r=3: -d/8,
r=4: -b/8,  r=5:  c/8,  r=6:  a/8, r=7:  d/8       (10)
```

for h=aA+bB+cC+dD (the coordinate c here is unrelated to the deck c in8).
If v_0+h is integral, subtract pairings with equal p,q,c and varying r.
Writing x=a/8,y=b/8,z=c/8,w=d/8 gives

```
2x,2y,x-y in Z;    2z,2w,z-w in Z.                 (11)
```

Therefore h modulo Lambda4 belongs to the four-element subgroup generated
by `4(A+B)` and `4(C+D)`. No isolated half-vector such as4A can be repaired
by any plane component. These are genuine necessary integrality conditions
from the *same* absolute Pham marking, not a discriminant-form guess.

For reference: b=(0,0,0,0,0) and b=(1,1,0,0,0) have identical pairings
with every plane class, but 4A has pairings0 and-1/2. This is a hostile
counterexample to arbitrary half-coordinate gluing.

## 5. Explicit two-torsion gluing classes

Let `v_abc=[Pi_abc]-h²/8` be the inherited rational primitive plane classes.
Use the eight-component vectors

```
R=(0,1,0,1,0,1,0,1),  T=(0,1,1,0,0,1,1,0).
```

They are literal coefficient vectors of root-labelled planes, not new
geometric correspondences. In the module (Z⁸/Z*1)^tensor3 define

```
W_e=(R tensor R + T tensor R + R tensor T) tensor R,
W_o=(T tensor R + R tensor T) tensor R.              (12)
```

Replace each basis tensor by v_abc. Their total coefficients are192,128,
both divisible by8, so W_e,W_o are in K. Explicit integral plane-cycle
expressions replace v_abc by Pi_abc and subtract respectively24h²,16h².

For a coefficient vector F, its first two plane-period factors are
`dF(j)=F_j-F_(j-1)`; the third is `F_c-F_(c+1)`. Mod2, dR=1 and dT(j)=j.
The third R factor is also1 mod2. Hence the absolute inherited pairing gives

```
<W_e,u^b delta> = 1+p+q (mod2),
<W_o,u^b delta> = p+q   (mod2).                     (13)
```

These exactly cancel the half-integral parity patterns of (10). Thus

```
g_e=W_e/2+4(A+B),   g_o=W_o/2+4(C+D)                (14)
```

pair integrally with *every* translated Pham generator. The finite checker
tests all32768 decks for both, while a separate test reconstructs their
literal plane sums at all512 possible plane shifts.

This is not yet sufficient for full integrality: primitive homology is
not unimodular. Take the literal degree-one plane Pi_000. It pairs zero
with V_4 by disjoint character support. Every label occurring in (12) is
nonzero in all three positions, so each v_abc has pairing -1/8 with Pi_000.
Consequently

```
<g_e,Pi_000>=-192/16=-12,
<g_o,Pi_000>=-128/16=-8.                            (15)
```

The inherited integral Pham generation and
`H4(X0,Z)=L+Z Pi_000`, followed by unimodularity of the **full** middle
lattice, now prove that both g_e and g_o are actual integral cohomology
classes. They are Hodge at0 because both summands are. Neither their plane
half nor their marked half is individually integral. For example their
even-deck central pairings are -1/2 and+1/2, adding to0.

Equations(11) bound the gluing group by four elements; (14) supplies all
four because their marked projections give the independent nonzero
classes4(A+B),4(C+D) modulo Lambda4. Thus, exactly,

```
J=H^4(X0,Z) intersect (V_0 directsum V_4)
 =K+Lambda4+Z*g_e+Z*g_o,
J/(K directsum Lambda4)=(Z/2)^2,
rank J=347, det J=2^(1623+44-2*2)=2^1663.           (16)
```

For another exact check, in Z⁸/Z*1 the metric is I-J/8, so
`R²=T²=2,R.T=0`. The plane metric is64 times its tensor cube. Therefore
`W_e²=1536,W_o²=1024,W_e.W_o=1024`, and

```
Gram(g_e,g_o)=[[1408,256],[256,1280]].               (17)
```

Adding h² also has a sharp answer. The inherited full plane lattice P
has rank344 and determinant2^1620. Any integral vector in
`Qh²+V_0+V_4` has integral degree; subtract that degree times Pi_000 to
land in J. Hence the full union saturation is `Z Pi_000+J`, has rank348,
index4 over `P+Lambda4`, and determinant **2^1660**.

## 6. Integral algebraicity boundary and reopening

Since K and Lambda4 already have integral cycle representatives, their
orthogonal sum does. Both2g_e and2g_o are consequently represented by
actual signed integral cycles. The integral cycle-class image quotient
on J is therefore a quotient of **(Z/2)^2**. Its actual order may be1,2,4;
this packet does **not** prove a nonzero obstruction, or representatives
for the two halves in (14). This separates an exact *lattice gluing*
theorem from the still-open *cycle gluing* problem.

The equality concerns the Fermat receiver. Parallel transport preserves
its integral lattice on a marked local base, but the transported V_4 is
not wholly Hodge on every smooth fibre. In particular the all-fibre scope
of rank32 in sections1–3 must not migrate to sections4–6.

Reopen the integral cycle image by finding actual geometric representatives
for g_e,g_o, or an exact cycle-class obstruction; reopen graph calibration
by the independent absolute D0/resolved-pullback/elliptic differential
comparison. Additional surface orbits or curve quotients require their
own actual correspondences and orthogonality proofs. None follows from
the remaining projector rank or the fact that rank32 was attained.

## 7. Validation and pinned dependencies

Eight tests pass in0.699s, including all65536 combined deck-pairing tests,
the independent literal-plane reconstruction, full-lattice supplement,
single-half-coordinate hostile, rational-orbit closure, literal elliptic
identities, JSON serialization, and strict rational-input rejection. An
initial JSON generation exposed SymPy integer serialization; converting
the differential matrix entries to built-in integers repaired only the
receipt representation, and the new serialization test guards it.
Computational assertions
corroborate finite algebra; they do not prove the inherited topological
generation or projective correspondence formalism.

```
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/tests/test_theory299_hodge.py
```

Necessary inherited SHA256 pins:

```
theory298-geometry.md        44adf656e3e6dc0262ba3e297e18c8a704e8076a9cd02e9495aa5c1968577524
theory298-review-geometry.md 98b32565e140066bd5b5e0f0f7f4c4cbd8579468f1217e031b2cddb160616536
theory296-integral.md        a4c936439f95f58402e3fed5fafcf936dbca97fd5a135ad6706da71bb5208012
theory297-geometry.md        11004e88f913fb2f3a21c1193e801188083b2f02b4070ed51ff4f9f5e5d72070
theory298-successor-seed.md  060d9aa675583815efdba55f2c1e2e42db835fbff37030004aae665645ebcba6
```

The parent campaign owns fresh blind/conditioned halo, corpus observatory,
trajectory readiness, independent review, atlas/grammar publication, and
commits. This packet changes none of those authoritative records itself.
