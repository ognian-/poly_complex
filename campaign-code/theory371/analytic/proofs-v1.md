# Theory371 analytic constructions and receiver boundaries

This is an advisory packet. Root alone adjudicates. The clean predecessor is
`1330bae11`; the blind packet was frozen first. The 180-query reviewed125 and
combined-corpus freeze and the separate 16-query September/October freeze
precede the constructions below. Search suggests candidates and proves nothing.
No original parent closes, no native port is installed, and no Lean claim is made.

## A. The actual seven-mode clock contracts complete diagonal entropy

Use the already constructed normal finite-tracial receiver
`A=L(F570) spatial-tensor L∞(T³)`, its trace `τ`, and
`E_G=Id tensor Haar`. Retain the seven free/central unitaries
`u_i=λ_(a_i,i e1)`, `i=0,…,6`, and the actual trace-adjoint pair

    R(a)_ij=τ(u_i* a u_j),
    S(X)=(1/7) Σ_ij X_ij u_i u_j*.

These are the Theory370 maps, not a new multiplicative embedding. Their
normality, unitality, complete positivity, normalized trace identities and
trace-adjoint identity are necessary inputs to this new proof. Let `D` denote
diagonal pinching on **all** `M7`. The precise squares are

    R E_G = D R,                  E_G S = S D.

Indeed every diagonal entry of `R(a)` is `τ(a)` and every diagonal matrix is
sent by `S` to its normalized trace times `1`. Thus `D R=E7 R`, but `D` and
the scalar expectation `E7` are different maps on `M7`. In particular the
full fixed algebra of the new matrix clock is the diagonal algebra, whereas
the signed uniform48-mode reset has scalar fixed algebra. Retain this loss.

The literal original positive clock is

    Ψ(λ)=(1/2) ∫_0^∞ e^(-t) log(1+3λ/(4t²)) dt.

For the actual central heat energies put

    q_d(u)=exp[-u Ψ(4π²d²)],  d=0,…,6,
    Q_u(E_ij)=q_|i-j|(u) E_ij.

`q_0=1`; for `u>0`, `1>q_1>…>q_6>0`. Positive subordination of diagonal
torus conjugations proves that `Q_u` is a normal UCP trace-preserving Schur
channel, self-adjoint for `tr7`, and that `R G_u=Q_u R`, `G_u S=S Q_u`.
Here `G_u` is the actual central heat subordinated by the actual clock.

Define the sharper reset coefficient

    p(u)=min(1, max_i Σ_(j≠i) q_|i-j|(u))
        =min(1, 2(q_1(u)+q_2(u)+q_3(u))).

The equality follows because consecutive row sums differ by
`q_(i+1)-q_(6-i)`; they increase through the center and then decrease.
This is at most the previously proposed `min(1,6q_1)`. It tends to zero,
and `p≤min(1,6 exp[-u Ψ(4π²)])`. Thus a strict certificate holds whenever
`u>log(6)/Ψ(4π²)`, without claiming that this sufficient threshold is sharp.
There is also a concrete rational actual-clock checkpoint: the lower bound
in C and `e<3, π>3` give
`q_d(4)≤e^4/(9π^4d^4)≤1/(9d^4)`. Consequently
`p(4)≤(2/9)(1+1/16+1/81)=1393/5832<1`. This certificate concerns the
literal infinite-mean clock, independently of the separate rational Schur
control family used by the small checker.

For `0<p<1`, form the Hermitian matrix `C` with diagonal1 and
`C_ij=q_|i-j|/p` off the diagonal. Every off-diagonal row sum is at most1.
For any `z∈C^7`, using `2|z_i z_j|≤|z_i|²+|z_j|²` gives

    z* C z ≥ Σ_i [1-Σ_(j≠i)|C_ij|] |z_i|² ≥0.

This proves positivity without mistaking positive entries for PSD. Its Schur
multiplier `T` is UCP, trace-preserving, trace-self-adjoint, fixes every
diagonal entry and commutes with `D`. Hence

    Q_u=(1-p)D+pT.

For `p=1` take `T=Q_u` and use actual positive subordination, not a diagonal
dominance argument which may fail at early times. At `u=0`, this gives
`p=1`, `Q_0=Id`. The limiting `p=0` case is `Q=D`; for finite positive `u`
the coefficient is positive.

Let `N` be any finite von Neumann algebra with a faithful normalized normal
trace. On `M7 tensor N`, for an arbitrary normal state `ω`, let
`E=D tensor Id_N` and `D_E(ω)=D(ω || ω∘E)`, with extended Araki entropy.
This definition remains meaningful for zero eigenvalues and unbounded
densities; it is not an `∞−∞` difference of tracial entropy integrals.
Channels are Heisenberg maps and state pushforward uses their trace adjoints.
The self-adjoint maps here remove that variance ambiguity. Since `T` fixes
the reference pointwise and commutes with `E`, joint convexity followed by
normal UCP data processing gives

    D_E(Q_u*ω)
      ≤(1-p)D(E*ω || E*ω)+pD(T*ω || E*ω)
      ≤p D_E(ω).

At finite `u`, `p>0`, so an infinite right side means only a valid extended
inequality. At the reset limit the left side is exactly0. No subtraction or
unjustified `0·∞` is used. The finite-tracial matrix factor does not restrict
the ancillary algebra to matrices. This is a complete conditional-entropy
contraction on the declared Schur receiver, not the uniform signed clock.

Imported foundations: Araki1977 Theorem3.8(1), printed181, joint convexity
for normal positive functionals, and Theorem3.7(1), printed180, extended
predual-norm lower semicontinuity. The primary PDF was newly browsed as a
necessary input to this new construction. Theorem3.8(2) alone is not a
general normal-CP DPI. The latter is the explicit logarithmic regularization
of Petz1985 Theorem4 frozen and source-checked in Theory370: use
`log(1+t/ε)`, equal masses, negate after constant cancellation, and `ε↓0`.
The domination of the negative part by the first modular spectral moment
and monotone positive part are retained. `-t log t` is not substituted into
the operator-monotone theorem. These are imported analytic foundations,
not consequences of the finite computational controls.

## B. A finite unitary moment lift proves contraction on the actual S-range

The matrix `C` above is Toeplitz. Choose Gram vectors `v_0,…,v_6` in their
finite-dimensional span `H`, with `〈v_i,v_j〉=C_ij`; each has norm1.
On `H_-=span(v_0,…,v_5)` define `V v_i=v_(i+1)`. The shifted Gram identity
shows that this prescription preserves the norm of every linear combination.
Thus it is well-defined even if `C` is singular, and its range is
`H_+=span(v_1,…,v_6)` with equal dimension. Choose any unitary extension
`U:H→H` by identifying the equal-dimensional orthogonal complements.
Then `U^d v_0=v_d` for `0≤d≤6`.

The finite-dimensional spectral theorem supplies a probability measure `μ`
on the unit circle, with at most `dim H≤7` atoms, whose first six moments
are `〈v_0,U^d v_0〉=q_d/p` (replace angles by their negatives if the chosen
inner-product convention reverses moments; these moments are real). This
is an explicit finite Gram/unitary construction of a moment extension.
No infinite moment theorem or assumption that every PSD Schur channel is
random unitary is used. The unitary extension is a retained choice.

On the **actual** full `A`, let

    β_θ(λ_(g,n))=exp(2πi n_1 θ) λ_(g,n),
    L_μ=∫β_θ dμ(θ).

The torus action extends normally to `A`. Its finite convex mixture is a
normal UCP trace-preserving channel, whose state adjoint is the inverse-angle
mixture. It commutes with `E_G` and fixes its range. The six moments are real
and symmetric, so both angle mixtures have the same action on the actual
`S`-range. There, the only central degrees are `-6,…,6`. Therefore, for every
normal density on `M7 tensor N`, with `σ=(S tensor Id_N)ρ`,

    (G_u tensor Id_N)σ=(1-p)(E_G tensor Id_N)σ
                        +p(L_μ tensor Id_N)σ.

The identity extends to unbounded L1 densities by normal predual continuity:
the matrix factor is finite, `S` extends positively and continuously to L1,
and the bounded-density identity is dense in L1. For `p=1` use `L_μ=G_u`,
which need not be a finite-atom channel; the finite-atom construction is
claimed only for the strict reset case. Since every `β_θ` preserves the
actual reference, the same joint-convexity/DPI argument proves

    D_(E_G tensor Id_N)((G_u tensor Id_N)σ)
         ≤p D_(E_G tensor Id_N)(σ).

This is stronger than merely
`D_EG(G_u Sρ)≤p D_D(ρ)`, which also follows from the matrix bound and DPI.
It is a genuine receiver-local contraction on a noncommuting, normal,
actual-group input family. Its proof does not use recovery of `ρ` from `Sρ`.
Diagonal distinctions are lost: `E_G Sρ=1_A tensor (tr7 tensor Id_N)ρ`.

The reset identity is restricted to the Fourier band of `S`. Its finite
moment extension supplies no equality for higher central degrees and none
for the other two central coordinates. In particular take a nonconstant
positive density depending only on the second torus coordinate. The lift
`L_μ` fixes it, whereas `G_u` generally does not, and its `E_G` image is
constant. Applying the finite-band identity to it is false when `p<1`.
An actual free fixed-fibre density is another unchanged hostile: `G_u`
fixes it, so no entropy-to-scalar contraction can hold on all `A`.
The bound uses the **conditional** expectation `E_G`, not scalar trace,
and does not solve the original81 seam/Sobolev-core problem.

## C. An exact rational schedule fills every inverse-Mellin guard

For positive rational `u0≤U`, rational `0<r<u0/2`, and desired rational
error `δ>0`, choose rational `r<p0<u0/2`. We give a fully rational parameter
selector for the actual positive left-rule atom producer. The finite word
is described by its parameters; astronomical word sizes are reported, not
silently materialized or called efficient.

The actual Laplace transform is `L_u(λ)=exp[-uΨ(λ)]`. For `λ≥1`,

    Ψ(λ) ≥(1/2)log(3λ/4) -∫_0^∞e^(-t)log(t)dt
          ≥(1/2)log(3λ/4)-1.

The second inequality uses `log(t)≤t` and the normalized exponential first
moment. Consequently uniformly in `u∈[u0,U]`,

    L_u(λ)≤C_a λ^(-u0/2),      C_a=e^U(4/3)^(U/2)
                                            ≤6^ceil(U).

This deliberately coarse bound avoids an Euler-constant oracle. For atoms
`t_j=ε+jh`, `h=(T-ε)/n≤1`,

    w_j=h e^(-t_j)/2>0,       c_j=3/(4t_j²)>0,
    Ψ_n(λ)=Σ_j w_j log(1+c_jλ),
    L_(u,n)(λ)=∏_j(1+c_jλ)^(-u w_j).

It is the Laplace transform of a **sum** of independent
`Gamma(u w_j,c_j)` variables, not a Gamma product. Decreasing exponential
gives `W=Σw_j≥(e^(-ε)-e^(-T))/2` and `W≤(1+h)/2≤1`.
Since `log^+ t≤t` and `t e^(-t)≤2e^(-t/2)`,

    Σ w_j log^+ t_j ≤h Σ e^(-t_j/2)≤h+2≤3,
    C_atom=∏c_j^(-u w_j)≤exp[U(log(4/3)+6)]≤3^ceil(7U).

When `u0 W≥p0`, the atomic tail is bounded by
`C_s λ^(-p0)`, with the common rational `C_s=3^ceil(7U)`.
These are two separate tail envelopes; compact Laplace accuracy alone
would not imply either one.

The Gamma normalizer also has an elementary positive lower bound. On `[1,2]`,
`t^(r-1)≥1/2` for every `r>0`, and `e^(-t)≥e^(-2)>1/9`.
Thus `Gamma(r)>1/18`; no Gamma evaluator is needed for this error upper bound.
For the physical inverse moment, Tonelli's positive identity gives

    E[X_u^(-r)]=(1/Gamma(r))∫_0^∞λ^(r-1)L_u(λ)dλ.

If `|Ψ_n-Ψ|≤η` on `[0,L]`, positivity and the exponential derivative bound
give `|L_(u,n)-L_u|≤Uη` there. Split at `L≥1` to obtain

    |E[X_(u,n)^(-r)]-E[X_u^(-r)]|
       ≤18[ Uη L^r/r
              + C_a L^(r-u0/2)/(u0/2-r)
              + C_s L^(r-p0)/(p0-r) ].

Choose an integer `D` divisible by the denominators of `r`, `u0/2` and `p0`.
Double `k` or increment it until, for `L=2^(Dk)`, each of the two tail terms
is at most `δ/54`. Every power in these tests is an exact rational number.
Set `η=δr/(54 U L^r)`. This makes the compact term also at most `δ/54`.

To obtain that compact exponent error, choose `ε=2^(-m)` and an integer
`T≥1`. The exact rational upper bounds are

    lower clock tail ≤ε/2 [1+3L/4+2m+2],
    upper clock tail ≤3L 2^(-T)/(8T²),
    compact derivative ≤B=3L/(8ε²)+1/ε.

They follow from `log(1+x)≤x`, `log2≤1`, `e^(-T)≤2^(-T)` and the actual
clock derivative estimate. Choose `m,T` until each clock tail is at most
`η/3` and

    (u0/2)(1-ε-2^(-T))≥p0.

This last test implies the **actual** shape floor because
`e^(-ε)≥1-ε`. Finally choose

    n≥ceil[3B(T-ε)²/(2η)],     n≥ceil(T-ε),     n≥1.

The rectangle error is at most `η/3`; `h≤1`; all scales and shapes are
positive; both inverse moments exist; and the displayed whole-observer
error is at most `δ`. The rational selector terminates: exponential tails
beat polynomial terms, `p0<u0/2` gives a positive mass margin, and `n`
is chosen last. Every resulting finite expression remains differentially
algebraic. There is no exact finite Gamma-function or clock-generation claim.

The checker constructs the full exact rational schedules for three changed
parameter boxes and verifies every inequality. It **does not** allocate the
potentially enormous `n`-node sums, evaluate Gamma, infer total variation,
or claim a registered native entropy/state diagram. A separate64-atom
left-rule producer is actually instantiated at `ε=1/16,T=4`; its positive
shape floor for `u0=4,r=1/2,p0=1` is checked by rational inequalities.
This modest producer has a complete stated error bound, which can be loose;
the requested small-error schedules are explicitly expensive. Practical
outward arithmetic, adaptive shared-DAG evaluation and sharp cost control
remain pending questions rather than invented accomplishments.

## D. Cross-line surprise: finite moment completion is a retained choice

The six visible Schur moments determine the channel on the actual `S`-range,
but generally do not determine its extension to the group algebra. A simple
exact hostile is uniform measure on seventh roots versus Haar: both have
moments0 in degrees1 through6, while their seventh moments are1 and0.
Both implement the same diagonal reset on the seven-mode range and different
channels on central degree7. Thus the Gram-unitary completion connects the
retained splitting/choice line to normal RDIC and bounded Fourier receivers.
Forgetting the chosen completion would erase a real high-degree distinction.
The coefficient guard survives every ancillary amplification. A successor
should compare two actual unitary extensions on a degree7 group density,
then ask which additional source constraint selects one; the existing
normalization/projector and history/fold lines must retain that producer.

The complete coverage packet gives each carried facet and parent a new
receiver-specific source/guard investigation or a prospective exact probe.
Shared A–D proof components are shared evidence, not158 independent proofs
or502 executed original-target constructions. Old graph-volume normalization,
original81 seam/core losses, contact moving-address laws, weighted PDE/Stein
two-leg guards and Fox-H contour obligations remain in force.

## E. A growing free-fibre window preserves bounded polynomial histories

The fresh October pool exposed the bounded-orbit-path compression mechanism
in `2609.30014v1`, native867–937. That source uses an SL2 matrix-entry norm,
a specific Gram-operator tail and a growing exponential radius. Those
analytic/tail hypotheses are not transported here. We reconstruct only the
finite-path argument on an actual in-house receiver with a different radius.

Inside the actual `F570`, select two of its declared original free generators
`a,b`. Their subgroup is the free group `F(a,b)`. Let `ℓ` be reduced length,
`F_N={g:ℓ(g)≤N}`, `d_N=|F_N|=1+4Σ_(j=0)^(N-1)3^j`, and let `P_N` project
`L²(A,τ)` onto the actual vectors `λ_g`, `g∈F_N`, with constant central
coordinate. On the actual left representation define

    W=(λ_a+λ_a*+λ_b+λ_b*)/4,
    B_N=P_N W P_N.

`W` is a self-adjoint contraction in the full free fixed algebra. Every
path contributing to `W^k1` has reduced length at most its number of steps.
Thus when `0≤k≤N`, no intermediate path leaves `F_N`, and zero extension
gives the exact vector identity

    B_N^k 1=W^k 1.

It follows for every scalar polynomial `f` of degree at mostN that
`f(B_N)1=f(W)1`, with coefficients, ordering and cyclic input retained.
No assertion about `f(B_N)` on every vector or about an arbitrary function
of `W` is made. The source's matrix-entry bound is replaced by the actual
word-length triangle inequality; its tail theorem is not used.

There is also a normal UCP pair on the full algebra:

    R_N(x)_gh=τ(λ_g* x λ_h),
    S_N(X)=(1/d_N)Σ_(g,h∈F_N)X_gh λ_g λ_h*.

Compression and the finite row operator prove normal UCP exactly as in A.
Each diagonal of `R_N(x)` is `τ(x)`, and distinct group elements give
`τ S_N(X)=tr_(d_N) X`; normalized traces and trace adjoints are preserved.
All marks have central degree0, so the **correct** expectation identities
are `R_N E_G=R_N`, `E_G S_N=S_N`: this observes the retained free fixed
fibre rather than replacing it by a scalar reset reference. The actual
Gamma clock is the identity on this free-fibre input, so no strict entropy
decay is asserted. In the matrix window it is `Id`, not the seven-mode Schur
clock. For `x∈B=L(F570)`, the entries at `(g,e)` return its actual free Fourier
coefficients for `g∈F_N`. This is a growing bounded observer with an explicit
loss signature, not an injective finite-dimensional representation of B.

The checker enumerates the literal free words in ballsN=1,2,3 (sizes5,17,53),
computes both vector expansions for all six positive `(N,k≤N)` tests and
checks exact rational equality. At `k=N+1`, the full vector has a nonzero
coefficient `4^(-(N+1))` at `a^(N+1)`, whereas the compressed vector has no
such coordinate. This is the precise bounded-depth hostile. A compression
is normal UCP but not multiplicative; a lost intermediate path prevents
unbounded functional-calculus or whole-history promotion.
The outside-ball vector loss is distinct from a discrepancy on visible
coordinates or in the cyclic return moment. A path must take at least
`N+1` steps to leave and another `N+1` to return to `e`. Thus
`〈1,B_N^k1〉=〈1,W^k1〉` through `k≤2N+1`. At `2N+2`, the outward-and-back
path `a^(N+1)a^(-(N+1))` is missing and has positive weight
`4^(-(2N+2))`; all other weights are nonnegative, so the full return moment
is strictly larger. The checker also verifies these15 equal return moments
and three first lost returns. It does not incorrectly claim that
`P_N W^(N+1)1` must already differ from `B_N^(N+1)1`.

The cyclic finite state `〈1,·1〉` is not the normalized uniform matrix trace
on all `M_(d_N)`: it is a nonfaithful, nontracial vector state. Both agree on
the compressed **image** `R_N(A)` because its diagonal entries are all `τ(x)`;
their agreement does not survive arbitrary products in that image. In fact
the Cayley ball is a finite tree with `d_N-1` edges, so

    tr_(d_N)(B_N²)=(d_N-1)/(8d_N),
    τ(W²)=〈1,B_N²1〉=1/4   (N≥1),
    tr_(d_N)(R_N(W²)-R_N(W)²)=(d_N+1)/(8d_N)>1/8.

Thus this family retains cyclic histories but its uniform-trace second
moment never converges to the full trace second moment: its limit is1/8.
The finite canonical-vector state cannot be silently replaced by the matrix
trace used for the Schur entropy receiver. The normalized trace identities
of the UCP pair are correct **for one application**, not multiplicativity.
The exact checker records all three quantitative trace defects. A further
state/reference adapter is a real remaining operand, not a growing-window
limit inferred from candidate proximity.

The trace-adjoint roundtrip has an even more direct exact failure. For one
of the actual first generators,

    S_N R_N(λ_a)=c_N λ_a,
    c_N=|F_N ∩ a F_N|/d_N=(3^N-1)/(2·3^N-1)→1/2.

Every contributing compressed matrix entry has `g=ah`, so synthesis returns
the same `λ_a`; its coefficient is the number of surviving oriented edges
divided by `d_N`. Count them as follows. For `h` starting in `a^(-1)`,
left multiplication cancels and all such words of lengths1,…,N survive:
their count is `Σ_(j=1)^N3^(j-1)`. The empty word and all other starting
letters of lengths1,…,N-1 survive, with count
`1+3Σ_(j=1)^(N-1)3^(j-1)`. Their sum is `3^N-1`.
The checker counts the actual intersections2,8,26 independently. Thus
`||λ_a-S_NR_N(λ_a)||=1-c_N>1/2`, despite increasing `N`. This specified
normal trace-preserving CP pair does not recover even the first free
generator in operator norm or L2. It does not exclude a different observer,
different weights, a retained cyclic readout, or a bimodule construction.

This new free-fibre observer and the seven-mode central observer retain
different parts of the original group receiver. A successor should combine
them in a declared bimodule/direct-sum channel, check its state and E square,
and retain the actual original deck/chain and initialized-history maps before
claiming a poly, Work2, Fold or original81 adapter. Merely taking a larger
matrix does not supply those maps or the original Hodge/geometry benchmark.
