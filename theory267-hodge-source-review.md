# Theory267 — central boundary versus nearby detection: source/skeptical review

Advisory conditioned packet; no atlas or grammar change and
`automatic_promotions=0`. The fresh blind JSON was frozen at SHA-256
`90150070ecb1d9e0bfb238b753717c5e97636e9d665a389461c3eb4711759d70`
before this source intake. The mirror was read only. The main agent alone
adjudicates the new mathematical examples below.

## Verdict

A nonzero nearby coinvariant of the decomposable class `Xi=A·{R}`
does **not** force its homological Chow boundary on a **singular total-space
model** to be nonzero. There is an elementary projective quadric
counterexample, including a version with the exact fourfold higher-cycle
indices `(p,n,dim fibre)=(3,1,4)`. On a regular proper model, the sourced
residue-to-singularity implication gives a sufficient comparison; pushing
that detected central class back to a singular model can kill it.

Theory266's nearby octic conclusion and its explicit boundary formula remain
distinct statements. This packet neither proves nor refutes nonvanishing of
that particular original-octic boundary.

## Exact source scopes

The source files and archive digests are pinned in the companion JSON.

- **Kerr–Lewis–Müller-Stach, math/0409116v1**, `AJKLM.tex`,
  §§5.3–5.6. Lines 1059–1078 define the pull/push current and its boundary
  identity; 1094–1108 give the map of complexes; 1115–1138 establish product
  compatibility; 1173–1183 explain the rational fibrewise vanishing by weight;
  1225–1231 give the `n=1` current as the sum of
  `log(f_alpha) delta_(Z_alpha)`. Thus the specific decomposable current
  has branch increment `cl(A)`, with positive-loop and Tate normalization
  retained. These passages do not create Poincaré duality for a singular
  total space. [Source](https://arxiv.org/abs/math/0409116v1).

- **Sasaki, 1809.05633**, mirrored version unspecified,
  `Limits_and_Singularities_of_Normal_Functions.tex`.
  The theorem labelled `Zucker`, lines 384–391, supplies admissibility
  for a global fibrewise-primitive higher cycle on the smooth proper
  punctured family. The specialization/support discussion begins with a
  semistable family of fibre dimension `d`, lines 399–400.
  Proposition `cd for sing`, lines 466–478, expressly assumes
  `n>=p or p>=d`; its proof uses that assumption to remove the
  differential-form term at line 483. The octic indices `(3,1,4)`
  fail this guard. The decomposable relative differential vanishes for
  this specific class, but that observation does not supply the missing
  ambient regularity/support identification. [Source](https://arxiv.org/abs/1809.05633).

- **del Ángel et al., 1704.04779v2**, `Kelevator082418.tex`.
  Section 3.1, lines 878–894, assumes regular total space and defines
  `Sp_pi(y)=boundary({pi}·y)`. Proposition `Sp`, lines 902–940,
  treats restriction and proper/flat functoriality. The remark at
  951 relaxes smoothness of the *maps* to generic smoothness, not
  regularity of their total spaces. Section 5 sets a proper dominant
  morphism of **smooth varieties** at 1351–1353; here `d=dim total`,
  unlike Sasaki's fibre-dimension convention.
  Section 5.3, lines 1571–1575, drops SNC/unipotence, not total-space
  smoothness. Theorem `limThm`, lines 1632–1668, gives
  `Res(cl(Xi))=0 => sing(nu_Xi)=0`, and hence by contrapositive
  `sing!=0 => Res(cl(Xi))!=0`, under those hypotheses. It does
  not say nonzero residue always implies nonzero singularity, and
  does not apply directly to the singular original octic total space.
  [Source](https://arxiv.org/abs/1704.04779v2).

These are source-scoped foundations; none was reproved here. In particular,
the word “general” in the elevator subsection is not permission to remove
smooth-total-space hypotheses.

## Explicit counterexample and reconstruction

Over the complex line with coordinate `s`, put
`Q_s={x y-z^2+s^2 w^2=0} in P^3`.
For `s!=0`, the change of homogeneous coordinates
`a=z-sw, b=z+sw` identifies the entire punctured family with
`{xy=ab} x G_m`; its inverse divides only by the unit `2s`.
Consequently its rational local system has `T=1`.

Let `L_+={x=0,z=sw}` and `L_-={x=0,z=-sw}`. They are opposite
rulings on a smooth quadric: they intersect once, whereas either has
self-intersection zero. Thus
`A=[L_+]-[L_-]` is a nonzero primitive divisor class and
`A^2=-2`. It is an actual relative algebraic cycle over the puncture.
KLM's product current gives the Kummer branch
`[A] in H^2(Q_s,Q)/(T-1)`, nonzero.

Both closures are flat projective-line families. Their central fibres are
the **same** line `L_0={x=z=0}` in the quadric cone. Directly taking the
divisor of `s` on their closures gives
`boundary(A·{s})=[L_0]-[L_0]=0`, even at the cycle level.
The total space has its unique singular point at
`([0:0:0:1],s=0)`. This is exactly the missing source guard.

For the exact fourfold indices, take `Q_s x P^2` and
`A' = A x H`, where `H` is a hyperplane divisor. Then
`Xi'=A'·{s} in CH^3(Q_s x P^2,1)_Q` has a nonzero
`H^4` coinvariant by Künneth and zero boundary in central `CH_2`.
This is a fourfold counterexample to the proposed general implication,
not a counterexample on the named split octic.

### The missing class is exceptional support

The main agent proposed resolving the example by blowing up the global
Weil-divisor ideal `(x,z-sw)`; the following independent chart check
confirms that proposal. On `w=1`, write `a=z-s,b=z+s`,
so `xy=ab`. Blow up `(x,a)`. Its strict-transform charts are

```
x=a u, b=u y:   coordinates (a,u,y), s=(u y-a)/2;
a=x v, y=v b:   coordinates (x,v,b), s=(b-x v)/2.
```

Both total charts and their maps to `s` are smooth, since the displayed
base coordinate has a nonzero linear derivative. Outside the conifold point
the centre is Cartier, so the blowup is the identity. The global homogeneous
ideal defines a projective modification. Its central fibre is the minimal
resolution of the quadric cone, the Hirzebruch surface `F_2`.

In the first chart the strict transform of `L_+` is `a=0`;
the equation `s=u y/2` cuts its central fibre into
`L_0~ + E`. The strict transform of `L_-` is `u=0`;
its central fibre is only `L_0~`. Therefore
`beta_res=E!=0`, while `rho_(0*)E=0` because the exceptional curve
contracts to a point. Nonvanishing of `E` follows, for example, by its
positive intersection with an ample divisor on the projective surface.
For the fourfold product the class is `E x H`, contracted to a
smaller-dimensional image and likewise killed by proper pushforward.

This verifies both sides of the obstruction: smooth-model central detection
works, but exceptional contraction erases the original-model boundary.

## Sufficient comparison and exact remaining debt

Let `rho:X_tilde -> X` be a regular proper model, identical over the
punctured base, and let `beta_tilde=boundary(Xi)`. Proper localization
gives `rho_(0*) beta_tilde=beta_X`. On the regular model, compatibility of
the cycle class with localization identifies its support class with the
cohomological residue. The elevator implication then yields
`sing!=0 => cl(beta_tilde)!=0 => beta_tilde!=0`.
For the fourfold, total dimension is 5 and the relevant underlying
central homology is `H_4` (support cohomology degree 6); twists and
positive orientation must remain fixed throughout.

This does not imply `beta_X!=0`. A sufficient additional certificate is
a functional on `H_4(X_0,Q)` detecting
`rho_(0*)cl(beta_tilde)`, or injectivity of this pushforward on the
specific detected line. Equivalently, a detector upstairs must descend
through the kernel of `rho_(0*)`. An arbitrary nonzero detector on nearby
coinvariants need not do so. Effective semistable reduction by itself is not
the missing nonvanishing theorem.

## Actual split-octic support strata

The actual plane-cover convention is equation (10) of
`theory248-relative-family-agent.md`, lines 167–168:
`F_t=x0^8+x1^8+t x0^4x1^4-x2^8+x3^8+x4^8-t x3^4x4^4-x5^8`.
The all-plus convention in `theory248-relative.md` is related by a
constant eighth-root rescaling of `x2,x5`; no parameter change or
silent central-model identification is used below.

At `t=2`, put `U=x0^4+x1^4, V=x3^4-x4^4`. Then
`F_2=U^2+V^2-x2^8-x5^8`. The gradient vanishes exactly at
`x2=x5=U=V=0`. This is the union of 16 projective lines, the joins
of four points `[rho:1:0],rho^4=-1` and four points
`[sigma:1:0],sigma^4=1`. They meet only at their eight endpoints,
with incidence graph `K_(4,4)`. This graph is a singular-support
incidence graph, **not** an ambient semistable dual complex.

On each line interior both blocks are nonzero. After setting `x1=1`
and `q=x4`, the original total derivative is
`dF/dt=-1-q^8`. Its eight simple zeroes yield exactly
`16*8=128` original-total-space singular points. At either endpoint
the other nonzero block makes this derivative nonzero; the original
total space is smooth there. Around an interior singular point, with
`tau=t-2`, an étale/analytic quartic-root coordinate choice gives

```
F=U^2+V^2-z^8-w^8+tau(-1-q^8+U-V q^4).
```

The Hessian on `(U,V,tau,q)` at `U=V=tau=0` has determinant
`-256 q^14`, nonzero at `q^8=-1`. This is a verified local
rank statement, not a claimed semistable model.

On the actual selected cover `t^2+4R^8=4`, define
`A=x0^4+(t/2)x1^4, B=x3^4-(t/2)x4^4`. The exact identity is

```
F=A^2+B^2-x2^8-x5^8+R^8(x1^8+x4^8).
```

The ramified total space is singular along all 16 central lines because
`dt/dR=0` at the collision. On their interiors,
`a=A+iB,b=A-iB,z=x2,w=x5,q=x4/x1` gives
`ab=z^8+w^8-R^8(1+q^8)`. Thus generic line points, the 128
coefficient-zero positions and the eight endpoints require distinct
resolution/support checks. At `t=-2` the two blocks exchange roles.

No resolution of these ambient strata, exceptional-cycle census, central
pushforward detector, or nonvanishing of the actual `beta_X` is supplied
here. The exact singular strata are a controlled next input, not a completed
semistable geometry theorem.

## Validation and authority

The quadric and octic derivations are independent receiver-local
reconstructions offered for main adjudication. Standard-library rational
checks verified 250 quadric chart substitutions and 243 completed-square
instances; a symbolic monomial-permutation determinant calculation gives
exactly `-256 q^14`. The polynomial identities above also have their full
algebraic derivations, so finite checks are not their only evidence.
The first attempted symbolic-library invocation found `sympy` unavailable;
nothing was installed and no mirror file was changed.

No universal Hodge gate, integral statement, regulator indecomposability,
or named-octic central nonvanishing is promoted. The strongest successor is
a detected exceptional-support comparison for the actual octic, retaining
the possibility that its original-model pushforward is zero.

