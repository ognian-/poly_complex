# Integral period laws on finite torus grids

This is a new root derivation following the frozen question and source proposal.
Independent review and exact cellular controls are still required before atlas
admission. No native search executor or original receiver adapter is installed.

Let N≥1. Give T⁴=R⁴/Z⁴ its product N-grid and let X_N be its three-skeleton.
Its oriented degree-three cells form a free abelian cochain group of rank 4N⁴.
Write G_N=(N⁻¹Z⁴)/Z⁴ for its actual translation group. A cochain has zero
puncture charge when it evaluates to zero on the boundary of every grid
four-cell. This is exactly the condition that the same cochain is a cocycle on
the full torus. All arguments below use this condition atom by atom.

Fix Ω=dx₁∧dx₂∧dx₃∧dx₄. Identify H³(T⁴;Z) with Z⁴ by k↦ι_kΩ.
Thus if the four compact cycles use the increasing-coordinate orientation on
the face omitting coordinate i, their period tuple is p_i=(−1)^(i−1)k_i.
This sign convention changes no gcd. Translations are isotopic to the identity,
so the action preserves the compact class and the zero-puncture condition.

**Claim 1: exact subgroup criterion.** For H≤G_N of order m, put
L_H={x∈N⁻¹Z⁴:x mod Z⁴∈H}. There is an H-invariant integer cellular cochain
with zero puncture charge and compact vector k if and only if k∈mL_H.

The action of H on the oriented open grid cells is free and orientation
preserving. Consequently integer cochains on the quotient cell complex are
exactly the H-invariant integer cochains upstairs, and this identification
commutes with the cellular coboundary. The quotient full torus is R⁴/L_H.
The quotient three-skeleton, together with its actual four-cell attachments,
therefore supplies the integral cocycle criterion; averaging over Q is not used.

For a lattice L, the integral cohomology ring of R⁴/L is Λ*L*, naturally for
linear covering maps. This standard input follows from the product torus ring
and naturality (Hatcher, Algebraic Topology, Theorem 3.15 and Example 3.16,
printed p.216). The pullback image in degree three is exactly Λ³L_H* inside
Λ³(Z⁴)*. Here covol(L_H)=1/m. Its positively oriented integral top form is
Ω_H=mΩ, and contraction identifies Λ³L_H* with
{ι_lΩ_H:l∈L_H}. For example, in any positive lattice basis b₁,…,b₄ with dual
b₁*,…,b₄*, contraction by b_i removes b_i* with the usual alternating sign.
Under the fixed Ω identification this is precisely mL_H. Every integral
cohomology class of the quotient has an integral cellular cocycle representative;
lifting it proves sufficiency on the actual original cell structure. This does
not claim that an auxiliary GL₄(Z) basis change preserves the physical grid.

**Claim 2: largest attainable stabilizer.** Put c=gcd(k₁,k₂,k₃,k₄), with c=0
when k=0, and M=N gcd(N³,c). The maximum stabilizer order of an admissible
cochain is exactly M.

If H stabilizes a cochain, Claim 1 gives k/m∈L_H⊂N⁻¹Z⁴. Hence m divides
each Nk_i. Also m divides |G_N|=N⁴. Thus m divides
gcd(N⁴,Nk₁,…,Nk₄)=M, including k=0. This is stronger than merely m≤M.

Conversely, k/M lies in N⁻¹Z⁴ because M divides every Nk_i. Let h₀ be its
class in G_N. Its order is M/gcd(M,k₁,…,k₄), which divides M. There exists
a subgroup H≤G_N of order M containing h₀: take a subgroup of order
M/|⟨h₀⟩| in the finite abelian quotient G_N/⟨h₀⟩ and take its inverse image.
For completeness, a finite abelian group has a subgroup of every order dividing
its cardinality: decompose into its primary groups; for a nontrivial finite
abelian p-group, an element of order p generates a normal subgroup, and induction
on the quotient supplies every p-power subgroup order. Products across primes
finish the assertion. No field or vector-space hypothesis is needed.

For this H, k/M∈L_H, so Claim 1 constructs an H-invariant admissible cochain.
Its full stabilizer cannot have order larger than M by the bound already proved.
Since it contains H, its full stabilizer has order M. For k=0 one can simply
use the zero cochain. For N=1 there is a trivial group and the same formulas hold.

**Claim 3: sharp Shannon entropy and equality.** Among all G_N-invariant
probability laws on integer cochains with the fixed compact tuple k and zero
puncture charge at every atom, the minimum Shannon entropy is

    log(N³ / gcd(N³,k₁,k₂,k₃,k₄)).

This uses natural logarithms; infinite entropy is allowed. The cochain set is
countable. Every invariant law is uniform inside each of its finite G_N-orbits.
Let w_O be the orbit masses. By the nonnegative countable entropy decomposition,

    H(law) = H((w_O)_O) + Σ_O w_O log|O|.

Claim 2 gives |O|=N⁴/|Stab(a)|≥N⁴/M for every orbit. Hence the displayed
lower bound follows, and Claim 2 supplies an orbit attaining it. Equality occurs
exactly for the uniform law on one orbit of minimum size. Indeed the entropy
of the orbit masses vanishes only for a point mass, and its chosen orbit must
have the minimum size. This classifies equality in the law, not all cellular
representatives of the minimizing orbits.

For N=3, the result answers arbitrary four-compact-period tuples:
log(27/gcd(27,k₁,k₂,k₃,k₄)). If H has F₃-rank d≥1, the subgroup criterion
can also be written

    k ∈ 3^(d−1) {v∈Z⁴ : v mod3∈H}.

This follows directly from L_H=Z⁴+(1/3)H and m=3^d. The trivial subgroup
admits every k. In particular the best stabilizer rank is min(4,1+v₃(c))
for c≠0, with rank4 when c=0. Mixed period directions impose the actual
subspace membership condition; separate coordinate divisibility tests alone
miss it.

Examples: N=3 and k=(1,1,0,0) require a minimal orbit of size27, attainable
with H generated by (1,1,0,0) modulo3. N=4 and k=(2,2,0,0) have M=8 and
minimal orbit32; take H generated by (1,1,0,0) and (0,0,2,0) modulo4.
N=6 and k=(4,2,0,0) have M=12 and minimal orbit108; the criterion explicitly
uses both prime factors. These are targets for exact cellular reconstruction,
not substitutes for it.

The proof also works in dimension d≥2 on the (d−1)-skeleton with all top-cell
boundary charges zero: replace N³ by N^(d−1) and the four-vector by the
orientation-dual degree-(d−1) class. The same contraction and subgroup argument
gives minimum entropy log(N^(d−1)/gcd(N^(d−1),k₁,…,k_d)). This extension
is a mathematical dimension family; it does not identify the project's original
object-per-dimension operations with these torus skeleta.

Controls and remaining questions: dropping atomwise integrality permits an
invariant rational average, so this lower bound is not a real-cochain theorem.
Allowing variable period tuples or nonzero varying puncture profiles changes
the sample space and needs a new classification. A GL₄(Z) cohomology basis
calculation is not a native map of X_N. Cochain variance is contravariant and
does not identify this lattice with the homological invariant lattice. Shannon
entropy of the retained finite choices is not von Neumann entropy, an RDIC
constant, a Work2 minimax radius or a formal proof about the original Fold.
Actual operation maps, exact equivariant selectors on full history, energy/state
comparison, and original receiver adapters remain pending. The minimum formula
does not count or construct every minimizing orbit.

Source boundary: the mirrored 2609.24512v1 torus-resolution passage motivates
integral group/cellular reasoning; its global cohomological-dimension theorem
is not invoked. Hatcher supplies the standard natural torus ring and finite
cover background. The stabilizer optimization and entropy theorem above are
receiver-local derivations, not claims quoted from those sources. Source reads,
byte pins and actual current-atlas exposure are recorded separately.
