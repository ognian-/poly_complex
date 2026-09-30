# Theory334 — a compact-product non-image class, with the compact kernel intact

Baseline `adfc6bc87ff4f5f90f725eb1194c39f11eb67e85`, the final Theory333
closure. The new bounded blind packet was frozen before this reused conditioned
specialist/source role; `theory334-blind-sentinel.json` SHA256
`08a31da901e7d786aa5340d558ba49753b29fe121a311fb1e91f5f11aedb7cc3`.
The blind pass reused its thread; this role is also **not a fresh blind
sample**. Required inherited proof
`theory333-uniform.md` SHA256
`7cfdfa73140288af537edbf26e6c453a37bff4a51aa6ddd5e3270ac60c9e2461`
and backend SHA256
`2903979a81a06e72ef25ccd2d5bacc8e585e7aacc026ffd17aa629489173c15d`
retain their exact scope. No Theory333 artifact, atlas, grammar, wrapper,
mirror or commit is changed by this lane. `automatic_promotions=0`.

## 1. Supply the actual compact profinite product parameter

Let T0=N union {infinity} with isolated finite points and cofinite tail
neighborhoods of infinity. Use the actual parameter

`T=product_(r>=0) T0`.

This is not an inferred analytic/solid space. To verify its declared
topology, identify T0 with `{1/(n+1):n>=0} union {0}` by sending infinity
to0. Each factor is compact metrizable. The bounded metric
`sum_r 2^(-r-1)|g(t_r)-g(u_r)|` induces the product topology: finitely
many coordinate neighborhoods control a metric ball up to its small tail,
and sufficiently small balls control any fixed finite coordinate set.
Given a sequence of points, extract convergent subsequences successively
in coordinates0,1,... and use the diagonal subsequence. It converges in
every coordinate and hence in the displayed metric. Sequential compactness
of this metric space proves compactness.

The finite clopen partitions of T0 into0,...,N-1 and a remaining tail
give finite clopen cylinder partitions of T after restricting finitely
many outer coordinates. Their refinements separate points and generate
the product topology. The compatible labels in all such partitions
recover each coordinate point, so T is their inverse limit: it is
compact profinite and metrizable. A point of T has countably many
independent coordinates; it need not be eventually constant, and it
must not be replaced by one omega+1 sequence.

## 2. Keep the ordinary coefficient and quotient interfaces

Keep finite k=F_ell, A=k[[x]], K=k((x)), and
`D=direct-sum_(inner j>=0) K/A`. D^u is globally discrete; D^w carries
the subspace topology in the product of discrete inner K/A coordinates.
Let `W=direct-sum_(outer r>=0)D`, with W^u globally discrete and W^w
the subspace topology in `(D^w)^N`. Put

```text
Xu=C(T,D^u), Xw=C(T,D^w),
Wu=C(T,W^u)=direct-sum_r Xu, Ww=C(T,W^w),
Hu=Xu^N/(Wu+Delta(Xu)), Hw=Xw^N/(Ww+Delta(Xw)).
```

All these are **ordinary abstract A-section modules**, without a topology
on the section module or a topological/solid derived quotient. Fixed
coefficient multiplication is continuous on the target coordinate
topologies, so the section modules and quotient maps are A-linear.
Compactness makes every W^u section have finite image, hence a uniform
finite outer-support bound, proving the stated Wu equality.

The actual identity maps D^u->D^w and W^u->W^w are continuous. Together
with E^u->E^w from Theory332 they commute with the actual pi and stationary
sigma formulas. Composing sections gives the actual tower inclusion and
its degreewise countable Roos chain map. The principal-part section of pi
and the finite-coordinate telescoping/deletion proof from Theory332–333
work for any parameter: their continuity checks are target-local and
their sums are finite at each output coordinate. The only compactness
specialization is Wu=direct-sum Xu. Thus the displayed Hu,Hw remain
the ordinary stationary Rlim H1 groups for this declared parameter, on
the same point-supported site B=C/(Z+iZ), and their comparison

`F:Hu->Hw`

is induced by componentwise Xu->Xw. The external coefficient parameter
changes; the geometric base/site does not. No old omega+1 surjectivity
claim is transported to this new product.

## 3. Construct fixed weak-continuous rows before choosing a hypothetical lift

Fix **one nonzero** finite negative Laurent principal part d in K/A.
For every outer r define the actual D-valued row

`q_r(t)=d in inner copy t_r if t_r is finite;0 if t_r=infinity`. (1)

Its values have at most one inner copy and belong to D. Its j-th inner
coordinate is the actual continuous cylinder map

`q_(r,j)(t)=d*1_(t_r=j)`.                               (2)

The singleton {j} is clopen in T0, so every coordinate is continuous.
The resulting product map is continuous, and its image lies in the
subspace D^w; hence **every q_r lies in Xw**. This proves native
realization in all inner coordinates, not just at entered probes.

Each row fails global-discrete continuity: fix all other product
coordinates at infinity and let t_r=n approach infinity. The value is
nonzero d in copy n for every finite n, but zero at infinity. This is
not yet the non-image proof: q could conceivably differ from uniform
rows by Ww plus a weak diagonal. We now exclude both corrections.

## 4. One infinite point defeats every uniform lift modulo the full denominator

Suppose [q] were in the image of F. There would be u=(u_r) in Xu^N,
w in Ww and c in Xw such that, as actual rows of sections,

`q_r-u_r=w_r+c` for every r.                            (3)

For each r, u_r:T->D^u is continuous with compact domain. Its image is
finite. The union of the inner supports of its finitely many values is
finite; choose a nonnegative integer b_r containing that union. Thus

`(u_r(t))_j=0 for every t and every j>b_r`.               (4)

Define **one actual point** t* in the entire product by

`t*_r=1+max(b_r,r)` for every r>=0.                     (5)

Every coordinate is a finite natural number, so this is a legitimate
point of T. The point depends only on the hypothetical uniform rows u,
not on w, c, or a new choice for each tested outer index.

At this fixed t*, Ww's pointwise finite outer support supplies B such
that w_r(t*)=0 for every r>B. The single value c(t*) lies in D and has
finite inner support; choose J containing that support (J=-1 is allowed
for the zero value). Pick any outer r>max(B,J). Then

`t*_r>b_r`, `t*_r>r>J`.

At the **inner copy t*_r**, equations (1), (4) and these inequalities
give respectively q_r(t*)=d, u_r(t*)=0, c(t*)=0, while w_r(t*)=0.
Equation(3) would force d=0, contradicting its declared nonvanishing.

This proves the full infinite statement

`[q] not in image(F)`, hence `coker(F)!=0` and F is not surjective. (6)

In particular [q] is nonzero in Hw, because0 lies in image(F). The
quantifier order is `fixed q; any u; one t*(u); any w,c; some r`.
This is an obstruction to **all** uniform row lifts modulo the actual
weak support and diagonal denominator, not a claim that the entered
finite checker enumerates them. The diagonal need not be uniform or
have a global inner bound: only its single actual value c(t*) is used.

No finite outer prefix can establish (6). A finite truncation of q
belongs to Ww (finitely many continuous outer rows) and has zero weak
class. Restricting the parameter to finitely many points also removes
the compact-product escape: every restricted row into D is continuous
for the discrete topology. Both are explicit reasons why the written
countable argument is necessary.

## 5. Preserve the compact kernel theorem and separate hostile diagonals

Let `Y=Ww intersect Xu^N`. Theory333's compact-parameter proof still
applies unchanged: finite inner projections P_r send Xw to Xu,
compact discrete sections have uniformly finite inner support, and the
unique pointwise eventual value gives the A-linear split exact sequence

`0->Y/Wu->ker F->Xw/Xu->0`,
`ker F=(Y/Wu) direct-sum (Xw/Xu)`.

The new result is a **cokernel** obstruction for a changed parameter,
not a revision of that kernel theorem. Theory333's surjectivity on the
original omega+1 parameter also remains true. Its initial-point
exhaustion cannot cover this parameter's independently varying t_r.

There is a stronger **sufficient** positive criterion, proposed by the
root during this lane and independently reconstructed here: F is onto
for **every countable compact parameter T** with these same coefficient
topologies and section/quotient definitions. Enumerate all its points
`t_0,t_1,...` (if finite, repeat after all points have occurred). For any
q=(q_r) in Xw^N, choose b_r covering the finite union of supports of
`q_r(t_0),...,q_r(t_r)`. Define `u_r=P_(b_r)q_r`, using the actual
finite inner projection. Its finite coordinate tuple is continuous into
a discrete finite product; equivalently each projected inner coordinate
is discrete-continuous. The resulting map into globally discrete D is
continuous, so u_r lies in Xu. Compactness also gives finite image,
consistent with the uniform receiver.

For every i and every r>=i, the actual value q_r(t_i) was covered in
the bound, hence `z_r(t_i)=q_r(t_i)-u_r(t_i)=0`. All z_r are in Xw
by continuity of finite inner projections. Since the enumeration covers
**all** points, z has finite outer support at every t; its coordinatewise
continuous map lands in the subspace W, proving z in Ww. Thus
`q=u+z`, so F([u])=[q]. The quantifiers are
`for every countable compact T; for every q; choose all b_r; for every
t_i; all r>=i have z_r(t_i)=0`. No finite set of tested points or
parameter samples stands in for the enumeration.

This proves countability plus compactness is sufficient for surjectivity;
it is **not an if-and-only-if classification** of compact parameters.
Choices of b_r need not be additive, A-linear or canonical, so no linear
section of F or functorial enumeration is inferred. The theorem's
authority is this full written proof with disclosed root-proposal origin,
not an executable generic countable-space backend. The service below
still accepts only its declared compact-product parameter and literal
controls. The product obstruction and the countable positive theorem
are compatible: the product has infinitely many independent coordinates
and is uncountable (already its binary-coordinate subproduct is Cantor).

A decisive hostile control uses the same weak but nonuniform coefficient
map with **one shared** product coordinate: let c(t)=d in inner copy
t_s when finite and0 otherwise, and put h_r=c for every outer r.
All h_r are weak-continuous and not globally discrete-continuous, yet
`h=Delta(c)`, so its class is0 in Hw and has the uniform zero lift.
Thus nonuniform rows alone do not imply non-image. A fixed-inner constant
diagonal is likewise0, now with c in Xu. The independence of the product
coordinates in(1) is essential to the escape mechanism.

The new example is not claimed pointwise invisible: on, for example,
t_r=r the old pointwise quotient can see a non-eventually-constant
inner sequence. Do not conflate this cokernel obstruction with the
previous pointwise-invisible kernel examples or with a source cohomology
class in a solid category.

## 6. Strict bounded execution and authority

`apoly/theory334_uniform.py` exposes `fixture(mode)`, `analyze(packet)`,
strict runtime `receive_packet(packet)`, `certificate()` and explicit
`--output`. Modes are `support-escape`, `weak-row`, `hostile-diagonal`.
The schema pins the actual product, ordinary A-category, two topologies,
inner/outer/parameter axes, cochain degree and output non-claims. Unknown
keys, bool-as-int, wrong topology or parameter, malformed tails, duplicate
rows/exponents/probes, nonnegative quotient exponents and zero d raise.
Entered uniform values exceeding their entered b_r are rejected.

The escape mode retains the **entire** symbolic bound sequence (finite
prefix plus nonnegative affine tail) and the single point(5). It chooses
an outer r beyond entered support cutoffs and checks the actual sparse
Laurent residual at the offending inner coordinate. This is a separately
checkable bounded witness conditional on those entered bounds, not a
general continuous-function solver or finite verification of(4). The
written compactness proof establishes(4) for arbitrary uniform rows.

The weak-row mode evaluates actual product points with finite prefixes
and infinity/affine tails, retaining all-coordinate cylinder continuity.
The hostile mode distinguishes shared/fixed diagonals. Input and nested
output are copied; no promotion fallback exists. Bounds: primes2,3,5;
principal parts at most16 negative Laurent terms, exponents-32..-1;
entered sparse D-vectors at most32 inner copies0..31; bound/point prefixes
at most8; bound slopes0..4 and shifts0..64; product-point affine slopes
0..4, shifts0..64; probe lists at most16 in0..128; entered weak bounds
0..64 and minimum outer witnesses0..128. Generated witness indices may
exceed probe bounds by the retained exact symbolic formulas.

Executed `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python
tests/test_theory334_uniform.py -v`:12 tests pass, checking actual
residuals at three primes, the one infinite symbolic point, entered
support cutoffs, weak cylinders, infinity/affine points, real diagonal
zero lifts, literal/topology hostility and no-alias/runtime/JSON controls.
The infinite proof is separate from these finite arithmetic checks.
No Lean or solid/perfectoid verification of(6) is claimed.

Read-only source/category challenge is pinned in
`theory334-corpus-uniform.md/json`. The source guards are not imported
as a theorem about this ordinary section functor. Reused role is disclosed;
root coordinates the new bounded halo, trajectory lane and authoritative
integration. Companion variants are one mathematical family. All fifteen
broad hard gates remain open. Successor: sharpen the countability
sufficient condition into a receiver-local criterion on compact parameters
or coefficient support that restores surjectivity without asserting an iff,
and separately construct an analytic/solid section/product/
Rlim comparison rather than erasing this cokernel with a category name.

## 7. Bounded read-only peer challenge of the polar admission lane

The reused uniform specialist read the complete `theory334-pole.md`,
`apoly/theory334_pole.py` and `tests/test_theory334_pole.py`; no colleague
file was edited. This is an advisory independent reconstruction of the
displayed receiver-local mathematics, not a fresh blind sample, an
analytic formalization, or main-agent promotion. The16 polar stdlib tests
pass, alongside a rerun of all12 uniform tests. After its provenance-only
wording correction, the final full polar proof and backend were read again
and their exact reviewed versions were pinned: proof SHA256
`18f976fc3bd98551a691b4cff808f0c3064eb644e338eaee113fe7c0a8363913`,
backend SHA256
`7d273b385de22e0a21a3c50affb8705e2d274fe1575c6ba71043fc11cd372a16`,
test SHA256
`3232f0092b7f5d1ae39d71750072825ada9dd757939b63a9fd0954e825108b33`.
Main-agent integration remains the promotion boundary; this note does not
silently replace that lane's source packet.

The real normal codimension2 and complex derivative symbol
`(i xi_1+xi_2)/2` were checked independently. Integrating the squared
symbol over normal polar coordinates gives the exact coefficient
`Gamma(j+1)Gamma(s-j-1)/[4^(j+1)pi Gamma(s)]` multiplying the
tangential `H^(j+1-s)` norm. Its strict domain is `s>j+1`; on a bounded
tangential Fourier ball with nonzero leading coefficient, the normal
tail is bounded below by `integral r^(2j+1-2s)dr`. This proves the actual
thresholds0->s>1, R_Q order2->s>3, H order3->s>4 and logarithmic
endpoints, rather than extrapolating from the entered Fourier probes.
Distinct holomorphic normal jet orders have distinct angular characters,
so their weighted angular cross terms vanish; the inherited nonzero
A[-4] coefficient and retained wedge components prevent a spurious
leading cancellation.

The positive heat/Mellin identity was also reconstructed. The pure-jet
normal Gaussian factor is `j!/[4^(j+1)pi] t^(-j-1)` and the nonzero
tangential heat norm tends to its actual L2 norm. Thus the positive
Mellin integrand has small-time exponent `s-j-2`; continued Gamma values
outside the convergence domain cannot be Sobolev norms. For the admitted
actual compactly localized forcing, the new massive flat-R4 multiplier
`(1+|k|^2)^(-s)` maps H^-s isometrically into H^s. The genuine Bochner
heat construction follows by bounding
`(1+r^2+|eta|^2)^s <=C[(1+|eta|^2)^s+r^(2s)]` in the strict domain:
normal Gaussian moments give H^s heat norm
`O(t^(-(s+j+1)/2))`, hence integrable Bochner power
`(s-j-1)/2-1`. This checks the actual constructor, not only a scalar
formal heat multiplier identity.

No fatal issue was found within that supplied metric receiver. Crucial
guards remain: the cutoff transition
`d(rho R_Q)=rho H+d rho wedge R_Q` is retained; a vanishing-trace normal
cutoff changes the forcing rather than improving the same input;
coordinate covariance is local membership for the same current, not
equality of re-chosen PV extensions or flat operators. The old H^-1
Poisson gate still rejects even an order-zero codimension2 divisor.
The new whole-space massive Bessel/Riesz solution is not its old
Dirichlet solver, a supplied Kummer/global metric inverse, an ordinary
geometric-chain realization or a regulator normalization. This peer
check discharges none of those adapter debts or the standing broad gates.
