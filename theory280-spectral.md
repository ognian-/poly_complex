# Theory280 — persistent Fourier relations, disconnected limits and reduced determinants

Main working mathematics for independent review. The receiver is the positive
three-character multiplier on a compact abelian group, not an arbitrary
nonabelian determinant approximation. Integer chain degree is unchanged.

## 1. The limit object is a closed subgroup, not necessarily a subtorus

Let H_n be finite subgroups of T² with uniform probability measures and let
Λ_n={h in Z² : χ_h|H_n=1}. A sequence converges weakly if and only if, for
every h, membership h∈Λ_n is eventually constant. In that event put
Λ={h : h∈Λ_n eventually} and K=Λ^⊥. The limit is Haar probability on K.

Proof: each Fourier coefficient is the indicator of membership, hence a
convergent coefficient in {0,1} is eventually constant. The eventual set is
a subgroup (use a common finite tail for addition and negation). Conversely
its indicator is the Fourier transform of Haar on its annihilator K; uniform
approximation by trigonometric polynomials proves convergence. Every sequence
has such a subsequence by diagonal selection over the countable group Z².
These are subsequential classifications, not an algorithm deciding an infinite
sequence from a finite prefix.

The lattice Λ need not be saturated. Its saturation records the identity
component, but Λ itself records finite components. If its rank is r, then
dim K=2-r and the number of components is [sat(Λ):Λ]. Erasing this finite
index can erase positive trace mass. For example Λ=< (0,d) > gives
K=T×μ_d, not T. This topology is independent of the ordinary two-term chain
degree and of von Neumann trace rank.

## 2. Continuity of the reduced determinant in this particular family

Fix positive real a,b,c and

  λ(u,v)=|1-u|^(2a)|1-v|^(2b)|1-uv|^(2c).

Let χ_i be u,v,uv. On H_n let d_i be their orders, M=|H_n| and w=(a,b,c).
Their pairwise kernel intersections are the identity, since u,v separate
points of a subgroup of T². Theory279's finite product formula, divided by
the common covering multiplicity, reads

  z_n=mass{λ=0}=Σ_i 1/d_i - 2/M,
  L_n=(1/M)log pdet λ
     =2Σ_i w_i[log(d_i)/d_i - (1/M)Σ_(j≠i)log(M/d_j)].       (1)

Empty nonzero spectrum has pdet1 and L_n=0. This is the **reduced** logarithmic
determinant, omitting the kernel, not the ordinary determinant (zero whenever
z_n>0). The inherited exact cyclotomic identity proves (1), not weak
convergence of an unbounded logarithm.

Assume H_n→K as in §1. The order of χ_i|K is either a finite d or infinite.
In the finite case its order on H_n is exactly d eventually: dχ_i∈Λ and
each smaller positive multiple is eventually absent. In the infinite case
these orders tend to infinity. If K is finite, its full-rank Λ has finitely
many generators; eventually H_n⊂K. Membership stabilization for finitely many
characters distinguishing the finitely many subgroups of K gives H_n=K
eventually. Thus all spectral quantities eventually agree in this case.

If K is infinite, M→∞. Otherwise a subsequence of bounded-size subgroups
would lie in one finite torsion grid and could only have a finite limit.
The correction terms in (1) are bounded in absolute value by
4(a+b+c)log(M)/M and tend to zero. Consequently

  z_n→Σ_(χ_i finite) 1/d_i,
  L_n→2Σ_(χ_i finite) w_i log(d_i)/d_i.                     (2)

At most one of these three characters is finite on an infinite K: two finite
orders force both u and v to have finite images and hence K finite. If no
χ_i is finite, each nontrivial restriction has Haar circle distribution.
The zero sets have measure zero and the circle integral of log|1-z|² is0;
the reduced logarithmic integral is0. If exactly χ_i is finite of order d,
its kernel has mass1/d. The other two characters are nontrivial on K⁰,
so on every component their circle logarithmic means are0. Summing over
the nonzero d-th roots for χ_i gives log(d²)/d. This proves that (2) equals
the actual zero mass and reduced logarithmic integral on K. For d=1 the
entire multiplier is zero and both reduced logarithms are0.

Thus **Haar convergence of finite subgroups implies convergence of zero mass
and reduced determinant for this fixed three-factor family**, even at
disconnected limits. This is stronger than applying the all-three-orders
escape guard, but is not a general continuity theorem for determinants.
Pushforward weak convergence of the spectral laws and fixed-time heat follows
from continuity of λ. Positive integer weights additionally realize λ by the
actual integral group-ring boundary; arbitrary positive weights do not.

## 3. Exact moments need only finitely many Fourier relations

For integer weights write λ^p=Σ_h c_h χ_h, a finite Laurent polynomial.
Then its p-th Haar moment on K is exactly Σ_(h∈Λ)c_h. For any fixed p,
membership of the finitely many h in this support stabilizes, so the finite
H_n moment is eventually **exactly** the limit moment. This is not merely
numerical convergence. It provides a bounded exact receiver given a supplied
relation lattice; it does not prove that lattice is the persistent lattice
of an unspecified sequence. Several low moments can still miss distinctions.

## 4. A disconnected heat law and an exact lost-isotropy witness

Take N divisible by d, A_N=diag(1,N/d), and fixed d≥2. The finite image is
μ_N×μ_d; Λ converges to <(0,d)> and K=T×μ_d. In particular

  zero mass→1/d,   reduced determinant→d^(2b/d).             (3)

For d=2 and (a,b,c)=(1,2,1), the v=1 component is zero, while on v=-1

  λ(e^(iθ),-1)=64 sin²θ.

The limiting law is half δ_0 plus half the arcsine law on [0,64]. Its
positive moments are (1/2)16^p binom(2p,p); in particular16 and768 for
p=1,2. Its reduced determinant is4. For even N the actual finite image has
2N points and

  rank= N-2,  zero fraction=(N+2)/(2N),
  pdet=16^(N-2)(N/2)^4,
  L_N=((N-2)log16+4log(N/2))/(2N).                          (4)

The source (Z/N)² chain has covering multiplicity N/2, so its rank and
log-product multiply by N/2 but its normalized law is the same. N=2 has
empty support and correctly gives pdet1. No division by a zero value occurs.

The heat trace, including the kernel, is

  H(t)=1/2+(1/2)e^(-32t) I_0(32t),
  H(t)-1/2 ~ 1/(16 sqrt(πt)).                              (5)

Here the first equality may define I_0 by its circle integral. The second
follows directly by splitting small neighborhoods of θ=0,π and using
sin²θ=θ²+O(θ⁴); the complement is exponentially small. It is not inferred
from the pseudodeterminant. Forgetting the component group replaces K by
T×{1}, whose multiplier is identically zero: it loses the entire positive
half-spectrum and changes reduced determinant4 to1. This is a concrete
fold residual, not a fractional point-set cell.

## 5. Boundaries and next inputs

The general proof assumes actual finite subgroups, their Haar measures and
fixed positive weights. It does not give finite-prefix certification of
persistent relations, universal spectral completeness, nonabelian/Hecke
approximation, or a Ricci evolution. Native input checks must distinguish an
arbitrary supplied lattice from a proved limit lattice. The next extension is
control for more divisor characters and actual nonabelian receivers; additional
intersections and singular-log behavior cannot be discarded.
