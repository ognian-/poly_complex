# Theory281 — a native dihedral spectral family and its Mellin receiver

Main working proof, subject to independent review. This is a new receiver in
this atlas, not a claim of a new theorem in group harmonic analysis.

## 1. Keep the reflection, not just the quotient circle

Let Γ=⟨r,s | s²=1, srs=r⁻¹⟩, the infinite dihedral group. It acts discretely
on the real line by r(x)=x+1 and s(x)=−x. Thus it is a genuine nonabelian
discrete subgroup of the (disconnected) Lie group Isom(R), not a higher-rank
semisimple lattice or building. For integer a≥1 take the bounded group-ring
boundary b_a=(1−r)^a(1−s) on ℓ²Γ, with integer chain degrees1→0.
Its Laplacian is

    Δ_a=b_a* b_a=2(2−r−r⁻¹)^a(1−s).

Indeed q=2−r−r⁻¹ is fixed by conjugation by s, and (1−s)²=2(1−s).
The canonical finite von Neumann trace is the coefficient of the identity,
normalized by τ(1)=1. The projection e−=(1−s)/2 has trace1/2, and
Δ_a=4q^a e−. For any Laurent polynomial f(r), τ(f(r)e−) is half its
constant coefficient: no r^k s is the identity. Polynomial approximation
therefore gives the EXACT trace spectral law

    μ_a = (1/2)δ_0 + (1/2)(θ ↦ C_a sin^(2a)θ)_* dθ/(2π),
    C_a=4^(a+1).                                           (1)

This is functional calculus for an actual positive bounded operator, not a
candidate measure fitted to moments. Since the only zero of q on the circle
has measure zero, dim_NΓ ker b_a=1/2. The kernel of b_a* also has dimension1/2
(polar decomposition and equal source/target dimensions). These are Betti
numbers of THIS two-term module complex, not group Betti numbers of Γ.

## 2. Finite covers, moments and logarithms

For n≥3 let Γ_n=⟨r,s | r^n=s²=1,srs=r⁻¹⟩, of order2n. The same trace
argument, now coefficient modulo r^n−1, gives n zero eigenvalues together
with 4^(a+1) sin^(2a)(πk/n), k=0,…,n−1. Hence

    rank Δ_a,n=n−1,  zero mass=(n+1)/(2n),
    pdet Δ_a,n=4^(n−1) n^(2a),
    (1/(2n))log pdet → log2.                               (2)

The product follows from ∏_(k=1)^(n−1)4sin²(πk/n)=n². It independently
controls the singular logarithm, not a weak-convergence shortcut. On Γ,
the reduced logarithmic integral is (1/2)log4 + (a/2)∫log q = log2;
integrability follows from log θ near the finitely many zeros. The reduced
Fuglede–Kadison determinant of Δ_a is2. The ordinary determinant including
the positive kernel mass is0; the reduced determinant of |b_a| is√2.

For p≥1 the limiting moment is

    m_p=4^p binom(2ap,ap)/2.                               (3)

For n>ap this is ALREADY exactly the finite moment, since q^(ap) has Laurent
support [−ap,ap]. At n≤ap aliasing may occur. For p=0 the moment is1, not1/2.
This exact persistence is a nonsaturated/finite-component mechanism from
Theory280 realized now by a crossed-product group ring with a reflection.
Forgetting s, or mapping s to1 in an abelian quotient, sends b_a to0 and
erases the entire positive half of the law. Equal scalar profiles do not
identify this receiver with the earlier abelian chain complex.

## 3. Same Betti/determinant, distinct heat and Mellin poles

The heat trace is

    H_a(t)=1/2 + (1/2)∫exp(−t C_a sin^(2a)θ)dθ/(2π).

For a=1 this is 1/2+(1/2)e^(−8t)I_0(8t). By rescaling near θ=0,π,

    H_a(t)−1/2 ~ Γ(1/(2a))/(2πa C_a^(1/(2a))) t^(−1/(2a)). (4)

The complement is exponentially small. Thus all a have the same kernel
dimension and reduced determinant, but genuinely different low-frequency
exponents. The continuous spectral-density excess likewise is
N_a(λ)−1/2 ~ C_a^(−1/(2a)) λ^(1/(2a))/π.
This statement fixes the Laplacian convention explicitly; conventions that
use |b| rather than Δ double the exponent.

For Re z<1/(2a), omitting the zero atom, beta integration gives

    ζ_a(z)=∫_(λ>0) λ^(−z)dμ_a
      = C_a^(−z) Γ(1/2−az)/(2√π Γ(1−az)).                 (5)

For 0<Re z<1/(2a), Fubini on absolute values gives the actual heat-Mellin map

    ∫_0^∞ t^(z−1)(H_a(t)−1/2)dt = Γ(z) ζ_a(z).           (6)

This is a concrete gamma-ratio macrocell attached to a native nonabelian
trace, not a guessed Fox-H realization. Its first right pole at z=1/(2a)
has residue minus the coefficient in (4). Mellin inversion on any interior
vertical line recovers H_a−1/2 (alternatively obtain it from the usual
e^(−x) inversion and the finite beta integral). Moving that upward line to
the right contributes MINUS crossed residues. Removing the kernel before
the transform is essential: the kernel's constant heat contribution prevents
any common Mellin strip at both zero and infinity.

## 4. Scope

This supplies actual bounded Laplacians, finite quotients, determinant-class
control and heat/Mellin data for a virtually cyclic nonabelian family. It
does not construct a tube algebra, imply Margulis rigidity, prove general
determinant approximation, or solve any global standing benchmark. It does
give a rigorous spectral–Fox-H–fold interaction and an explicit demonstration
that trace rank plus determinant is not a complete RDIC spectral invariant.

Exact companions use independent finite regular-representation matrices,
integer group-ring moments and exact characteristic polynomials. Numerical
heat integrals, if used, are diagnostics only.
