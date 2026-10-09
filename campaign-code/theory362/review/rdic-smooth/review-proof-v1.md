# Independent skeptical reconstruction of the smooth chiral RDIC family

This review owns only `campaign-code/theory362/review/rdic-smooth/`.
The campaign baseline is `4183f1fd4142a42048b8e6ebdd7cc9f0d4f93913`; the
reviewer began at `f13f249ba0c52ca22d0de318fd3fc270a1743479`. The root
draft, exact receipt, actual carrier prerequisites and current atlas/grammar
are pinned in `review-scope-v1.json`. This is advisory written reconstruction.
Root alone admits claims; `automatic_promotions=0`. No old producer check is
replayed, and no numerical elliptic eigenfunction or executable native spectral
constructor is obtained. The independent exact checker tests new address,
coefficient and hostile statements, not the analytic spectral/domain proof.

## Actual receiver, expectation, and spectral existence

Retain `K=T^3×C3`, `G=C3^4`, rational `epsilon>0`, `3epsilon^3<1`, the
principal branch on `Re h>0`, and the full tensor `H=I+uu^t+vv^t` from the
actual Theory361 carrier. Its smooth positive uniformly elliptic density is

    dτ_K=μ(θ)dθ/(3Z), μ=√det H, Z=∫_(T3)μdθ.

The metric and density are independent of the branch index and invariant
under angular shifts by `1/3`. Each branch has actual mass `1/3`. No Haar
measure is substituted. Use `α_g f(x)=f(g^−1x)` and
`λ_gfλ_g*=α_g(f)` in the canonical finite crossed product. The inherited
coefficientwise geometric Markov extension is normal UCP and trace preserving;
its kernel consists of coefficient functions constant on each branch. This
consumes the selective actual proof in Theory361, not its old finite receipts.

The bounded deck generator is `Σ_j(2Id−Adλ_ej−Adλ_ej*)`. It commutes with
geometric heat because the full metric and state are G-invariant. For `q>0`,
`A=L_geo+qL_deck` therefore has fixed algebra `C[G]`. Geometric averaging
first retains the angular mean on each branch; deck averaging then averages
those branch means. The actual joint expectation is

    E∞(Σ_sf_sλ_s)=Σ_s(∫_Kf_sdτ_K)λ_s.

The original Bernstein clock has `Ψ(0)=0`, `Ψ(t)>0` for `t>0`; hence `Ψ(A)`
has this same expectation. The `q>0` guard matters: with `q=0`, unequal
branch constants remain fixed. These statements do not create a primitive
scalar fixed algebra.

Let `u0(θ,k)=exp(2πiθ1)` and `χ(g)=ω^(−g1)`. The isotypic space is nonzero
because it contains `u0`. Unitary G-actions commute with the closed geometric
operator and its spectral projections, so this space is reducing. It contains
no geometric kernel: the latter is angularly constant and has trivial first
angular character. Smooth uniform ellipticity on the compact branches gives
compact resolvent: the resolvent maps into `H2`, whose inclusion into weighted
`L2` is compact. The nonzero reducing space has discrete positive spectrum.
Spectral completeness supplies some nonzero projection of `u0`, and lack of
finite spectral accumulation supplies a least such eigenvalue `ell>0`.

For `v=P_ell u0`, iterated elliptic regularity makes `v` smooth. Its finite
positive supremum norm permits `f=v/||v||∞`. The projection commutes with the
branch shift `e4`, so `f` remains equal on all branches. Thus `||f||∞=1`,
`L_geo f=ell f`, `α_gf=χ(g)f`. State invariance gives `∫f dτ_K=0`.
Conjugation commutes with the real geometric operator and supplies the inverse
character at the same eigenvalue. Since `f` is continuous and nonzero and
the state has full support, `m2=∫|f|²dτ_K>0`. This construction uses a
specified spectral projection, even in a degenerate eigenspace. It does not
make an ordinary Fourier function an eigenfunction of the nonconstant metric.

For every displacement `s`, commutativity of `G` gives
`Adλ_g(fλ_s)=χ(g)fλ_s`. Its deck eigenvalue is `2−ω−ω^−1=3`; the adjoint
has the same eigenvalue. Therefore

    A(fλ_s)=(ell+3q)fλ_s,
    L(fλ_s)=rfλ_s, L=Ψ(A), r=Ψ(ell+3q)>0.

The original clock is strictly increasing and strictly subadditive on positive
arguments. Indeed `1+c(a+b)<(1+ca)(1+cb)` for `c=3/(4x²)>0`; logarithms
and positive integration give `Ψ(a+b)<Ψ(a)+Ψ(b)`. Thus separately clocked
geometric/deck terms change the rate and cannot replace the stated joint clock.
The clock remains `Ψ(t)=½∫_0∞e^−xlog(1+3t/(4x²))dx` throughout.

## Crossed block, faithful smooth domains, entropy

For `W=fλ_s`, character covariance makes `|f|²` G-invariant, so

    WW*=|f|², W*W=α_−s(|f|²)=|f|².

`W` is normal; it is not asserted to be unitary. Put
`V=[[0,W],[W*,0]]`, `J=diag(1,−1)`. Then `V*=V`, `JVJ=−V`,
`V²=|f|²I2`, `||V||=1`. For `0<a<1`, `ρ_a=I+aV≥(1−a)I`, has
normalized ancillary trace one, and `(Id⊗E∞)ρ_a=I`. Its coefficients are
globally smooth on the actual torus branches and match geometric seams in
every Borel presentation. No discontinuous cell projection is a form input.

Let `c=|f|²`. Functional calculus, split into even and odd powers, yields

    logρ_a=(1/2)log(1−a²c)I2+F_a(c)V,
    F_a(c)=Σ_(n≥0)a^(2n+1)c^n/(2n+1).

Both scalar functions are analytic near `0≤c≤1`. Zeros of `f` cause no
singularity. Their composites are smooth; alternatively every differentiated
series converges because polynomial factors in `n` are dominated by `a^(2n)`.
Compact ellipticity puts smooth coefficients in every geometric spectral-power
domain, and the bounded deck part does the same for `A`. Bernstein monotonicity
and concavity give `Ψ(t)≤Ψ(1)max(1,t)`, so these coefficients also belong to
`Dom Ψ(A)`. All the stated trace products are finite. The actual heat curve is
`ρ_a(t)=I+a exp(−rt)V`, directly from the eigenvector equation.

With normalized ancillary trace, the actual marginal is the identity, and

    D(a)=τ(ρ_a logρ_a)=∫h(a|f|)dτ_K,
    I(a)=τ(Lρ_a logρ_a)=r∫k(a|f|)dτ_K,
    h(x)=Σ_(n≥1)x^(2n)/[(2n)(2n−1)],
    k(x)=Σ_(n≥1)x^(2n)/(2n−1)=x atanh x.

Chiral symmetry cancels all odd moments, and `V²=cI2` supplies the even
moments. Uniform absolute convergence for `|x|≤a<1` permits trace/series
interchange. The coefficient ratio is `2n`, hence `I≥2rD`. Along the actual
heat curve `D'=-I`; Gronwall gives `D(t)≤exp(−2rt)D(0)`. The estimate is
strict at every `a>0` because the fourth-moment coefficient gap is positive
and `∫|f|⁴>0`. Its best rate is nevertheless `2r`, approached as `a↓0`:
`D=(a²/2)m2+O(a⁴)`, `I=ra²m2+O(a⁴)`.

An alternate proof is retained. On `0≤x<1`, `g=k−2h` has
`g'=x/(1−x²)−atanh x`. The derivative of this last expression is
`2x²/(1−x²)²≥0`; both `g(0)` and `g'(0)` vanish. Thus `g≥0`, strictly
for `x>0`, without needing an infinite coefficient comparison.

Embedding one active block in `Mn`, `n≥2`, multiplies entropy and production
by `2/n`; ancillary unitary conjugations preserve both and transform the
grading. These are one specified family of finite ancillary companions.
The term complete cannot mean a CMLSI inequality for every density at every
matrix level. Arbitrary multi-mode matrices, diffuse ancillas and infinite
amplifications are outside the result.

For `U=λ_e1`, `UWU*=ω^−1W`. Both ancillary off-diagonal commutator blocks
have phase difference of modulus square three, so

    ||[I2⊗U,ρ_a]||²_2=3a²∫|f|²dτ_K>0.

After a single block embedding the factor is `2/n`. This is actual crossed
noncommutation, not a comparison of scalar spectral probabilities.

## Fresh production-decay extension on this family

For the same heat curve let `Q(t)=−dI(t)/dt`, a derivative along this family,
not an imported global Fisher functional. Set `x=a exp(−rt)|f|`. Analytic
differentiation gives

    Q=r²∫[x atanh x+x²/(1−x²)]dτ_K
     =r²Σ_(n≥1)[2n/(2n−1)]∫x^(2n)dτ_K ≥2rI.

Consequently `I(t)≤exp(−2rt)I(0)` with sharp family rate `2r`, since
`Q/I→2r` as `a↓0`. It is strict at every finite time with `a>0`. The
alternate proof above also gives `x²/(1−x²)≥x atanh x`. The extension
retains exactly the same ancillary, smooth-domain, clock and chiral guards.
It is independently reconstructed advisory mathematics for root admission.

## A stronger hostile on the very same smooth receiver

Lift the three-point hostile without Borel cell projections:

    b(θ,0)=3/2, b(θ,1)=b(θ,2)=3/4.

These constants are smooth on disconnected branches, faithful, in every
geometric domain, and have actual mean one because each branch has mass `1/3`.
The angular metric density is retained and its integral cancels correctly.
Also `E∞b=I`. The first three deck summands vanish, while the fourth is
`2b_k−b_(k−1)−b_(k+1)=3(b_k−1)`. With `r0=Ψ(3q)>0`,

    L_geo b=0, Lb=r0(b−1),
    D(b)=log(9/8)/2, I(b)=r0log(2)/6.

The integer comparison `9^6−2·8^6=7153>0` proves `I(b)<2r0D(b)`.
Since `ell>0` and the original clock is strictly increasing, `r0<r`; thus
`I(b)<2rD(b)` too. Any all-density relative constant, and therefore any
complete constant, has upper bound

    r0log(2)/[3log(9/8)] < 2r0 < 2r.

This is an upper bound, not the optimum. The selected chiral rate is not
asserted to be the joint spectral gap; the branch mode itself supplies `r0`.

Along `b(t)=1+exp(−r0t)(b−1)`, actual production differentiation gives

    −I_b'(0)=r0²[log(2)/6+1/9],
    (1/3)Σ_k(b_k−1)²/b_k=1/9.

The positive series `log2=2atanh(1/3)>2/3` proves
`−I_b'(0)<2r0I_b(0)<2rI_b(0)`. Its first two terms give the exact lower
bound `56/81>2/3`. Thus the same literal smooth receiver also rejects
extending the chiral production-decay rate to all densities.

## Commuting-expectation entropy appendix

This appendix responds to a later root request based on the fresh corpus
reader's source20753 mechanism. It is a receiver-local reconstruction, not an
import of the source's finite-dimensional theorem into the diffuse receiver.
The source reader reports that `HC_EC_AT.tex` lines 763–805 set up finite
dimensional expectations with a common faithful reference state; lines 806–813
derive the forward average-channel contraction from approximate tensorization.
Exact versioned source anchors belong to that reader's separate pinned packet.

Let `E_geo` be the long-time geometric expectation: it takes each coefficient
to its angular mean on its own branch with actual weight `μ/Z`. Let
`E_deck=|G|^−1Σ_gAdλ_g`. Each is an actual normal unital trace-preserving
conditional expectation, with fixed algebras supplied by their Markov limits.
Equivariance proves `E_geo E_deck=E_deck E_geo=E∞`. This is a commuting
square of actual receiver maps; it does not use a Borel smooth trivialization.
At any finite ancillary level, let `ρ` be a normalized bounded faithful
density, `cI≤ρ≤CI` for `0<c≤C<∞`, and put `σ=E∞ρ`. Unital positivity
preserves these bounds under every expectation, making all logarithms bounded.

Use Umegaki relative entropy `D(ρ||η)=τ[ρ(logρ−logη)]`. The conditional
expectation chain rule is exact:

    D(ρ||σ)=D(ρ||E_geoρ)+D(E_geoρ||σ).

Indeed `log(E_geoρ)` and `logσ` lie in the range algebra of `E_geo`, and
trace self-adjointness annihilates `ρ−E_geoρ` against their difference.
Data processing under the normal trace-preserving `E_geo` gives

    D(E_geoρ||E_geoE_deckρ)≤D(ρ||E_deckρ).

Here data processing is the standard finite-von-Neumann Umegaki theorem for
bounded faithful densities; it is an analytic import, not checked by the
finite-address code. The commuting-square identity identifies the left second
density with `σ`, hence the actual approximate tensorization bound

    D(ρ||E∞ρ)≤D(ρ||E_geoρ)+D(ρ||E_deckρ).

Define `F=(E_geo+E_deck)/2`. It is an average channel, generally not a
conditional expectation: the branch hostile above has `E_geob=b`,
`E_deckb=1`, so `Fb=(b+1)/2`, while `F²b=(b+3)/4≠Fb`.
It preserves the joint marginal `E∞Fρ=σ` and has exactly the joint fixed
space, because `I−F` is the sum of two positive orthogonal-projection
complements in `L2`. Applying the chain rule twice and the preceding bound,

    D(E_geoρ||σ)+D(E_deckρ||σ)≤D(ρ||σ).

Convexity of relative entropy in its first density then yields

    D(Fρ||E∞ρ)≤(1/2)D(ρ||E∞ρ).

The factor is a valid discrete contraction bound; sharpness is not asserted.
It holds at every stated finite ancillary level with the normalized actual
trace. The rate says nothing about the clock semigroup or geometric/deck
heat rates. No global original-clock CMLSI/Fisher constant is obtained.

## Bounded verdict and retained debt

No mathematical break was found in the pinned root claims. The verdict is
an independently reconstructed written analytic construction conditional on
the actual carrier hypotheses. The exact receipt is a finite coefficient
and address shadow. In particular its half-amplitude intervals bound the
unit-amplitude shadow's scalar `h(1/2)` and `k(1/2)`; they do not evaluate
the actual integrals involving `μ` and `|f|`. The independent checker makes
that boundary explicit and additionally treats nonunit central amplitudes.

The production-decay extension, same-carrier smooth hostile, and actual
commuting-expectation entropy inequalities are advisory deductions for root
adjudication. None is automatically promoted. The analytic spectral, smooth
domain and Umegaki DPI statements are not formally kernel checked.

The all-density relative/complete optimum, multiple noncommuting geometric
modes, effective native spectral producer, global affine or diffuse-factor
domain adapters, original law/metric/object adapters and standing benchmark
gates remain pending. Reopen upon changes to the carrier, branch geometry,
full tensor/state, group action, domains, original clock, coefficient
conventions, ancillary target, or actual new spectral/multi-mode producer.
This restricted family does not close its broader inherited parents.
