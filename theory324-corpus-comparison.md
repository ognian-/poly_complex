# Theory324 — native relative source challenge and the two-fibre isolation obstruction

Fresh post-blind role `/root/t324_relative_corpus`: exact-source reader,
atlas-adapter reader and orthogonal/historical reader combined in one bounded
slot. These are not three independent reviewers. The paired blind packet
was already frozen at `45a6361cd862e7c69bd5304fdf7c5a7789d7962d4c2ca5cf564c244ba03acf56`.
Baseline `2788d9a7daa350fe35cee007c260806c3a6a4238`. Mirrored primary TeX
was read in place under `../poly-assist`: no downloads or mirror writes.
Exact pins and line anchors are in the companion JSON. No atlas/grammar
write or commit is performed by this role. `automatic_promotions=0`.

## 1. Relative MHC source challenge: preserve the different shifts

Lefevre, *Mixed Hodge structures and representations of fundamental groups
of algebraic varieties*, `1806.02688v1`, Article.tex lines1076–1230, defines
filtered and bifiltered quasi-isomorphisms and the mixed Hodge complex
axioms. In particular `H^n(GrW_k)` has weight `n+k`. The shift/cone passage
at lines1190–1227 gives, for the desuspended cone of an existing MHC map,

    W_k C^n=W_k K^n + W_(k+1)L^(n-1),
    F^p C^n=F^p K^n + F^p L^(n-1).

The boundary's complex W is shifted; its Hodge F is not. This confirms the
native pair construction in `theory324-fold.md` and challenges rather than
repairs the old Ftilde. The source's non-desuspended F line has a degree
index inconsistency; the displayed desuspended formula and the native
calculation are what we use. No inconsistent index is imported.

The current pilot starts from the algebraic restriction `(P1_Q,{0,infinity})`.
Its explicit cone retraction retains the acyclic diagonal pair. Removing
that pair changes `H0 GrW_0`, so an unfiltered cohomological splitting is
not a bifiltered quasi-isomorphism. This obstruction and the gauge formula
`P_q-P_p=dT+Td` are manual receiver-local derivations, not claimed as new
theorems extracted from Lefevre. The source authorizes its abstract cone
construction only when the input MHC/morphism data already exists; it
does not supply a rational MHC on a real costar.

## 2. Log de Rham is a near match, not a compact-support replacement

Chiarellotto–Fornasiero, *Logarithmic De Rham, Infinitesimal and Betti
Cohomologies*, `math/0407402v1`, main.tex lines109–185 and1360–1430,
compares log Betti cohomology of the Kato–Nakayama space with formal log
de Rham cohomology. Theorem `f00` assumes an fs log scheme, an exact closed
immersion into an fs log-smooth scheme, and complex coefficients; `f0/f3`
perform analytic/algebraic comparison. These are distinct hypotheses and
a distinct topological receiver from a rational relative pair.

The explicit hostile receiver is now Gm, not A1. The relative compact-support
complex is `Omega(log{0,infinity})(-{0,infinity})`, whose H1 has weight0.
Dropping the twist gives ordinary Gm cohomology with H1=Q(-1), weight2.
Both have a one-dimensional H1, so comparing ranks would miss the error.
The current proof computes the actual restriction cone and both periods;
it does not infer a compact-support or rational filtered comparison from
this log theorem. The complex W on the compact-support kernel is also not
the naive induced filtration from its injection into the mixed cone.

## 3. Orthogonal reopening: the actual moving singular fibres

Retain the genuine Kummer K3 elliptic model from Theory322/323,

    S_a: y^2=t(x-1)(x-t)(x-a)(a*x-t),
    a outside {0,1}, with a near -1.                    (1)

For t nonzero the quartic has leading coefficient a*t and roots

    1, t, a, t/a.

Its discriminant is the literal leading-coefficient/root-difference product

    Disc_x=t^8(a-1)^4(t-1)^2(t-a)^4(t-a^2)^2.          (2)

Indeed the six differences are `1-t,1-a,(a-t)/a,t-a,t(a-1)/a,(a^2-t)/a`;
squaring and multiplying with `(a*t)^6` gives (2). No numerical discriminant
fit is used. When a is outside {0,1,-1}, the only finite nonzero singular
base values are `1,a,a^2`; t=0 and infinity lie outside the local disk below.
No Kodaira label for those two distant fibres is needed or claimed here.

At t=1 the roots 1,t collide simply. The local surface at `(x,t)=(1,1)`
has a nondegenerate quadratic tangent cone proportional to
`y^2+(a-1)^2 u(u-v)`, with u=x-1,v=t-1. Resolving its A1 point adds one
exceptional rational curve. The strict nodal fibre is irreducible rational
with two preimages of its node (the other two roots remain distinct), so
the resolved fibre is I2. At t=a^2 the collision is x=a=t/a, again linear
and with nonzero remaining factors, giving another I2.

At t=a, however, there are **two** double roots, not a third I2:

    y^2=a^2(x-1)^2(x-a)^2.

The two rational components `y=+/-a(x-1)(x-a)` meet at x=1 and x=a.
The total surface has an A1 point at each. Around the first the quadratic
right side is `a(1-a)^2 u(a u-v)`; around the second it is
`a^2(a-1)^2 u(u-v)`, so both are nondegenerate for a outside {0,1}.
After the two resolutions, the two strict curves and two exceptional curves
form a four-cycle, an I4. It remains near t=-1 as a approaches -1.

At a=-1,t=1, the two formerly separate I2 base values 1 and a^2 coincide.
The fibre equation is `y^2=-(x^2-1)^2`; the two rational components and the
two A1 resolutions give the I4 already computed with actual component
labels in Theory323. Thus the local degeneration is **two I2 fibres to
one I4**, not three I2 fibres to one I4. The generic t=a I4 is a separate
moving fibre, not part of the collision near +1.

These classifications use the actual roots, tangent cones and resolutions;
the discriminant multiplicities alone would not prove Kodaira type.
The rational companion in `apoly/theory324_fold.py:local_fibre_checks`
checks the product formula at four nondegenerate rational samples and
the exact disk constants. The symbolic product and geometric proof above
provide the general statement; sampled checks are not promoted to it.

## 4. An exact uniform-isolation obstruction

Write `epsilon=a+1`. If `0<|epsilon|<1/8`, then

    |a^2-1|=|epsilon|*|-2+epsilon|<17/64<1/2,
    |a-1|=|-2+epsilon|>15/8>1/2.                       (3)

Hence the fixed disk `D={|t-1|<1/2}` excludes t=0 and t=a, but contains
both t=1 and t=a^2 for every nearby generic parameter. Its central member
contains the single I4. A disk centered at t=1 isolating only the generic
I2 must have radius at most `|a^2-1|`, which tends to zero. Conversely the
choice `r(a)=|a^2-1|/3` isolates that I2 for all these parameters; a disk
of the same radius centered at a^2 isolates the other I2, and they are
disjoint. Neither shrinking disk has a positive central limiting radius.

More generally any fixed open neighborhood of t=1 contains a small round
disk and therefore eventually the second critical value. This is not
only failure of the particular radius1/2. There is **no uniform isolated
single-fibre disk through this degeneration**. It is not an impossibility
theorem for a degeneration-compatible category or functor.

## 5. The actual wrapped source: applicable fibres and missing family arrow

Lekili, *Kodaira fibres and wrapped Floer cohomology*, `2609.23884v2`,
kodaira.tex lines150–284, assumes a relatively minimal complex elliptic
fibration, smooth total space proper over a disk, exactly one singular
fibre, and a nonvanishing holomorphic two-form. With the chosen holomorphic
gradings and bulk character, Theorem `thm:main` identifies the local
wrapped category with `Perf A_F(q)`; for I_n the algebra is the affine-A
multiplicative preprojective algebra. This theorem remains source-scoped:
the full Floer, Weinstein and generation arguments are not independently
reproved here.

The current actual fibres meet these geometric hypotheses **separately**.
Take the resolved projective Kummer S_a, not its singular quartic model.
Its elliptic restriction to a sufficiently small isolated-fibre disk is
proper with smooth total space. A K3 has no exceptional (-1)-curve, hence
the elliptic fibration is relatively minimal. Its nonvanishing form is the
actual `Omega=dx wedge dt/y`, identified and extended in Theory323.
Local transverse holomorphic disks can be chosen at smooth points of
each component. The source supplies the compatible exact Weinstein
structures/cocores for sufficiently small neighborhoods (lines684–711,
791–822), not a user-selected large radius merely because it isolates.
Choose a field k, retain all component bulk parameters `q_i in k^*`, and
give cocores their prescribed holomorphic gradings and bulk trivializations.
This gives source-scoped receivers

    generic first isolated I2:  W_b(M_2) equivalent to Perf Lambda^q(Atilde_1),
    generic second isolated I2: same type, separately chosen data,
    central isolated I4:        W_b(M_4) equivalent to Perf Lambda^q(Atilde_3).

The source's relative-period positivity constants (lines2464–2501) are
uniform over branches and winding classes for a **fixed** local fibration.
They are not asserted uniform in an extra parameter a where singular
fibres collide. Reading that quantifier as a uniform family radius would
contradict (3). Lines2828–2877 also retain independent bulk coordinates
and exact graded brane data; no canonical map from two bulk coordinates
to four is stated or constructed.

The fixed disk around +1 has two singular fibres generically, so
`thm:main` cannot identify its generic category by a single I2 algebra.
Nor is that two-fibre category automatically the product of the two
separate local categories: the source supplies no such excision theorem.
Separate equivalences to named algebras supply no natural degeneration
functor/bimodule between them. In particular they supply no transport of
the actual K3 higher-Chow cycle, its boundary beta or regulator membrane,
and no equivalence with a global compact K3 category.

The narrower successor is now well posed: construct the two-critical-value
Weinstein/Liouville domain over a fixed disk, prove an appropriate
deformation or gluing statement with boundary/contact and primitive data,
track the cocores, bulk characters, gradings and a specified class, and
only then compare to the central I4 receiver. Alternatively construct an
explicit correspondence between shrinking neighborhoods with controlled
wrapping ends. The isolation obstruction rules out the naive single-fibre
application, not these guarded future constructions.

## 6. Advisory conclusions and benchmark scope

The native algebraic cone and its gauge homotopies have written local
proofs plus exact companions. The cone convention/log comparison and the
individual wrapped-category equivalences retain source-scoped authority.
The two-I2 collision and no-uniform-single-fibre-neighborhood statements
have explicit receiver-local proofs. A family functor remains candidate
debt; zero categorical or Hodge benchmark obligations are discharged.
Discrete-Lie and condensed-perfectoid clients have no change from this lane.
Companion code/prose/JSON/guard receipts are one native-relative family;
the orthogonal geometry/source-obstruction packet is a separate family,
not independent copies of a positive categorical trajectory.
