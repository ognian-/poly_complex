# Theory333 — classify the actual comparison kernel and prove surjectivity

Baseline `1c60af2fcaa8c462a83e342c850bb5debbe3ff3b`, the committed
Theory332 closure. Fresh blind packet `theory333-blind-sentinel.json`
SHA256 `d2778bcc9517a543dc2875f37f68034009115f10d7f5ded783f6011c1bbcef5b`
was frozen before this conditioned assignment. This is a **reused** native
specialist/source reader, not a fresh blind sample. Inherited
`theory332-uniform.md` SHA256
`f2903792474d4dfcd389356f2544e955f01f703509830a6d82c3b396b2a331d4`
and backend SHA256
`5142141ff2a19385e6347702ec9d90971f230b73056737001390293e4ae05356`
pin the required input: the actual tower/chain map and its ordinary Roos
quotient formulas. No old evidence is rewritten, and no old tower replay
is performed merely as a trust ritual. `automatic_promotions=0`.

## 1. Supplied interfaces and exact scope

Keep finite k=F_ell, A=k[[x]], K=k((x)),
`D=direct-sum_(inner j>=0) K/A`, and T=N union {infinity} with the
actual omega+1 topology. Let D^u be globally discrete, D^w carry the
subspace topology in the product of discrete inner K/A coordinates.
Put `W=direct-sum_(outer r>=0)D`; W^u is globally discrete, while W^w
has the product-subspace topology from `(D^w)^N`. Inner and outer indices
are different, declared axes; truncating one does not truncate the other.

Use the following **ordinary abstract A-modules** of continuous maps:

```text
Xu=C(T,D^u), Xw=C(T,D^w),
Wu=C(T,W^u)=direct-sum_r Xu, Ww=C(T,W^w),
Hu=Xu^N/(Wu+Delta(Xu)), Hw=Xw^N/(Ww+Delta(Xw)).
```

The inclusion Xu->Xw and the actual uniform-to-weak tower map from
Theory332 give the induced A-linear map F:Hu->Hw. These are the same
ordinary A-section, stationary Rlim H1 groups on the unchanged same-point
site B=C/(Z+iZ), not topological derived quotients or solid cohomology.
We classify ker F completely and prove F onto for **this T**. No linear
or natural splitting of the whole surjection F is asserted.

The exact support description is useful: a sequence w=(w_r) of Xw
sections belongs to Ww precisely when each t has finitely many nonzero
outer values w_r(t). Indeed the map into `(D^w)^N` is continuous exactly
when every component is; the image belongs to its subspace W precisely
when each value has finite outer support. Wu is the stronger uniform
finite-outer-support condition with components in Xu. Define

`Y=Ww intersect Xu^N`.

Thus Y consists of discrete-continuous rows with pointwise finite outer
support; Y need not have a uniform global outer bound.

## 2. Finite inner projections give real discrete-continuous producers

Define the actual A-linear inner projection

`P_r:D->D, (d_j)_j |-> (d_j if j<=r;0 otherwise)`.

For c in Xw, every coordinate c_j:T->K/A is continuous into a discrete
space. Its image is finite by compactness. The finite tuple
`(c_0,...,c_r)` is a continuous map into a finite product of discrete
spaces, which is itself discrete. Consequently P_r c is continuous
into **globally discrete** D and lies in Xu. This proves native realization,
not just agreement at finitely many points. P_r is A-linear because A
acts independently on the inner copies, including when x kills negative
Laurent terms in K/A.

If c belongs to Xu, compactness gives finite image in D. The union of
the inner supports of those finitely many values is finite. Hence there
is J such that `P_r c=c` as sections for every r>=J. This global support
fact will make the splitting descend; pointwise eventual equality alone
would not suffice on a noncompact parameter.

## 3. The eventual value is unique and yields the quotient map

An element [p] of ker F can be represented by p in Xu^N with

`p=w+Delta(c), w in Ww, c in Xw`.                         (1)

For each t, pointwise finite outer support of w forces p_r(t)=c(t)
for all sufficiently large r. Thus c is the **unique** pointwise eventual
value of p. If there were two decompositions, their two diagonals differ
by an element of Ww; a nonzero diagonal cannot have finite outer support
at that t. This proves uniqueness at every t, without a choice of limit
topology or an assumed continuity theorem for pointwise limits.

Changing the Hu representative by v+Delta(a), v in Wu, a in Xu,
changes the eventual value to c+a. Therefore

`phi:ker F->Xw/Xu, [p] |-> [c]`                         (2)

is well defined. It is A-linear: adding representatives and multiplying
by any a in A adds or multiplies their eventual values, with the same
pointwise finite-support conditions. This uses no chosen selection map.

The inclusion Y->Xu^N gives an A-linear injection

`j:Y/Wu->ker F`.                                       (3)

Indeed Y maps to0 in Hw. If y=v+Delta(a) in the Hu denominator, with
v in Wu and a in Xu, then at each t both y and v are eventually0 in
the outer index, so a(t)=0. Thus a=0 and y=v in Wu. The kernel of phi
equals this image: if c in (1) lies in Xu, then p-Delta(c) belongs to
both Xu^N and Ww, hence Y. Conversely every y in Y has eventual value0.

## 4. An explicit A-linear splitting, with its filtration guard

For c in Xw set `S(c)=(P_r c)_r`. By section2 it lies in Xu^N. At
each t the inner support of c(t) is finite, so P_r c(t)=c(t) for all
sufficiently large r. Every component P_r c-c is in Xw, and their
sequence has pointwise finite outer support. Therefore

`S(c)-Delta(c) in Ww`, and `[S(c)] in ker F`.             (4)

For c in Xu, the global inner bound J from section2 gives
`S(c)-Delta(c) in Wu`. Hence [S(c)] is0 in Hu, and S descends to

`s:Xw/Xu->ker F, [c] |-> [(P_r c)_r]`.                  (5)

Every P_r is A-linear, so s is A-linear. Its pointwise eventual value is
c, proving `phi s=id`. We have therefore proved the **split exact**
sequence of ordinary A-modules

`0->Y/Wu --j--> ker F --phi--> Xw/Xu->0`,

and the explicit identification

`ker F = (Y/Wu) direct-sum (Xw/Xu)`.                    (6)

The inverse sends [p] to `([p-S(c)],[c])`, where c is the unique eventual
value; p-S(c) belongs to Y by (1) and (4). If p is changed by
v+Delta(a), the first term changes by
`v+Delta(a)-S(a) in Wu`, proving this inverse well defined too.
The splitting depends on the declared increasing inner-coordinate
filtration; no basis-free or arbitrary-reindexing naturality is asserted.

The argument through (6) uses only compactness of the parameter, not its
particular omega+1 enumeration. Thus the same kernel argument works for
any supplied compact parameter with these same coordinate topologies and
section/quotient definitions. The executable service still accepts only
omega+1, and this observation does **not** extend the surjectivity result
below to arbitrary compact spaces, condensed categories or solid limits.

## 5. Actual surjectivity on omega+1 by triangular support coverage

Take **any** q=(q_r) in Xw^N. For each r choose a finite inner cutoff
b(r) which covers the supports of all the actual values

`q_r(0),q_r(1),...,q_r(r),q_r(infinity)`.                 (7)

Only finitely many finite-support elements of D occur in (7), so b(r)
exists. Define `u_r=P_(b(r)) q_r`. Section2 gives u_r in Xu; no
continuous selection from an arbitrary surjection is assumed. The
remainder `z_r=q_r-u_r` belongs to Xw and satisfies

`z_r(n)=0 for every finite n<=r; z_r(infinity)=0`.        (8)

At each finite n only outer r<n can have nonzero remainder, and at
infinity every remainder is0. Thus z=(z_r) has pointwise finite outer
support. Its map into the product `(D^w)^N` is continuous because each
z_r is continuous; its image lies in W, so it is a **genuine** Ww-section.
In particular continuity at infinity is not inferred only from the
pointwise support bound: it follows from every q_r and every finite
projection being continuous in the declared product receiver.

Now `q=u+z` with u in Xu^N and z in Ww, so F([u])=[q]. This proves

`F:Hu->Hw is surjective`.                               (9)

Together (6) and (9) give the actual exact comparison

`0->(Y/Wu) direct-sum (Xw/Xu)->Hu --F--> Hw->0`.

The particular support choices b(r) need not be additive, A-linear or
canonical as choices of representatives. A-linear **surjectivity of F**
does not imply an A-linear splitting of F. The construction is specific
to the finite initial-point exhaustion of omega+1 and the one remaining
point at infinity. No comparable exhaustion of an arbitrary compact
parameter is supplied here.

## 6. Native witnesses separate support, selection and non-kernel invisibility

For a nonzero negative Laurent scalar d in one fixed inner copy, let
`y_r(t)=d` when t=r and0 otherwise. Each row lies in Xu, and the family
is in Y by pointwise singleton outer support. It does not belong to Wu:
for every outer bound R choose r>R and t=r. Thus [y] is a nonzero
support summand in (6), with phi[y]=0. This is Theory332's kernel witness
placed in the complete classification, not counted as a new independent
family.

For the selection summand let `c(n)=d in inner copy n`, c(infinity)=0.
Every fixed inner coordinate has a singleton clopen support, so c is in
Xw. It is not in Xu because it never becomes equal to0 on any tail
neighborhood of infinity. Its splitting has the literal formula
`S(c)_r(n)=d in copy n if n<=r, else0; S(c)_r(infinity)=0`.
Each row lies in Xu, and its class belongs to ker F, but phi[S(c)]=[c]
is nonzero. This is **weak-continuous** eventual selection, not the
fixed-inner discontinuous threshold of Theory332. Offsets or nonzero
scales retain the mechanism; they are companion variants, not separate
discoveries. The sum S(c)+y realizes both summands simultaneously.

As a hostile control put fixed-inner `h_r(n)=d if n<=r`, h_r(infinity)=0.
Every row lies in Xu and every old pointwise H1 evaluation is0. However
its unique eventual value is d at every finite n and0 at infinity,
which is not even in Xw: the fixed inner coordinate is discontinuous.
Hence h is nonzero in Hw and is **not** in ker F. Pointwise invisibility
alone does not identify either kernel summand. Every finite outer
truncation of these families belongs to Wu, so finite-row checks cannot
prove the infinite classification or nonzero claims.

## 7. Exact runtime, checks and non-claims

`apoly/theory333_uniform.py` supplies strict `fixture(mode)`,
`analyze(packet)`, runtime `receive_packet(packet)`, `certificate()` and
explicit `--output`. Modes are `kernel-split`, `surjective-lift`,
`hostile-threshold`. Fixed schema/baseline/site/receiver/category/cochain
degree, the two topologies and inner projection guards are checked.
Unknown keys, bool-as-int, duplicate rows/exponents/probes, nonnegative
quotient exponents and malformed/empty required D-vectors raise
ValueError. The service has no promotion fallback and copies inputs.

The symbolic kernel family combines an inner-shifting c with an outer
singleton y, retaining the two independent scales. The lift family is
`q_r(t)=l_r*d_limit+m_r*inner-shift_(t+offset)(d_moving)` at finite t,
with q_r(infinity)=l_r*d_limit; m,l are entered finite coefficient
periods. b(r) covers the full symbolic initial-point set, not only the
entered probes. Each row's exact discrete-continuity cutoff and the
triangular remainder formula remain visible. Its periodic nonzero
verdict is exact: a varying coefficient period yields forever distinct
values at a finite point where moving and limit inner supports are
disjoint; constant periods give a weak diagonal. This does not infer
eventual behavior of arbitrary rows from a prefix.

Bounds: primes2,3,5; at most32 sparse D-rows with inner indices0..31
and at most16 negative Laurent terms per row, exponents-32..-1;
outer probes at most16 in0..32, parameter probes at most8 in0..32 or
infinity; offsets0..8; coefficient periods length1..8; entered hostile
bounds0..32. Symbolic tails may reach indices beyond these probe bounds;
the formulas are retained rather than silently truncated. Written
sections2–5 prove the unrestricted countable statement separately.

Executed `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python
tests/test_theory333_uniform.py -v`:12 tests pass. They check exact
decomposition at three primes, independent support/selection scales,
actual quotient x-action versus projections, all triangular remainder
and stabilization formulas, whole-period verdicts, threshold exclusion,
entered hostile bounds, schema rejection, copying and JSON serialization.
No formal verification of the countable/topological theorem is claimed.

The pinned read-only source contrast is `theory333-corpus-uniform.md/json`.
It retains actual category and product/exchange hypotheses; it does not
turn F's surjectivity or the kernel splitting into a solid theorem.
Root coordinates recurrent halo/trajectory integration. This reused role
is disclosed and these correlated receipts count as one mathematical
family. All fifteen broad hard gates remain open.

Successor, not executed: test surjectivity on a compact product parameter
`(omega+1)^omega`, where independent moving inner support at each outer
coordinate defeats the initial-point exhaustion (7). Freeze that as a new
question before any proof or executable constructor; retain the compact
kernel splitting and distinguish a failed F-surjectivity claim from the
already proved omega+1 statement. Also supply an actual analytic/solid
coefficient/section/product/Rlim adapter before invoking source comparisons.

## 8. Independent pole333 peer challenge before final freeze

Read-only review of `theory333-pole.md` SHA256
`2e353140bd2c893133ce399bd4a82bce9bd04d7a3d0c9174bb8a2f898ccba1e6`,
backend SHA256
`f3e7f37ac3b073106ca8797195082befe4262a44eb18b239baf1d78c423c8971`,
and tests SHA256
`ade866385343a0c94dc08411b829db519bb8e007dacd509005f1b8871928b9ac`.
No colleague files were edited. This review concerns the supplied local
current cone and ordinary order-zero source separator, not global cycles.

I independently reconstructed the signed differential: with
`dq=P+R`, `dP=-H`, `dR=H`, `dE=K`, `dS=Omega`, the third slot of D²
is `-dB+dA+dB-dA=0`. All five packets close, and the four homotopies
give their stated oriented differences. In particular
`D(0,-P,-q)=(0,-H,-R)` and `D(0,-P-E,0)=(0,K-H,P+E)`.
The scalar q remains in the unfiltered leg; the B-leg uses only genuine
F1 currents. Casting the type(0,1) residual R into F1 is not needed.

Differentiating the actual supported residual gives the declared plus
normal coefficient after reordering `dnu wedge dbar sigma`; its nu
derivative cancels the sigma derivative of the other H term. The actual
normal-germ/root derivative is retained, so this verifies dH=0 without
relying only on a formal d² symbol.

The cubic test has zero divisor trace. Its lower delta' and mixed-normal
terms vanish, while `partial_sigma³delta(sigma³ chi)=-6`; the declared
complex wedge contributes -4 real volume. Thus the action is precisely
`-4pi A[-4](nu0)`, nonzero by the supplied branch coefficient. A radial
normalized nu bump averages that analytic germ exactly to its center
value. For the shrinking test `sigma³ chi(sigma/epsilon) rho`, every
seminorm through order2 is O(epsilon) on a fixed compact set, while the
current action is unchanged. Together with the displayed order3 upper
bound this proves exact transverse order3 and excludes any locally
finite-mass/order-zero divisor integration source. The local exactness
`H=dR` is simultaneously retained: this is a native-representation
separator, **not** a nonzero cohomological or Hodge obstruction.

Executed the15 pole tests: all pass. Finite shadow/jet checks support,
not replace, the all-test-form argument. Constant complex chart scaling
transports the same Q/current and the stated powers; arbitrary nonlinear
reapplication of PV is correctly left open. Remaining debt includes
ordinary geometric source production, filter-p/Tate identification,
proper real-cut/face admissibility, global gluing and regulator gauge.
This bounded independent challenge found no local mathematical issue;
root remains solely responsible for authoritative adjudication.
