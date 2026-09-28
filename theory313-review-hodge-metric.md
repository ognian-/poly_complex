# Theory313 — independent Hodge, metric and CM-zero review

Advisory skeptical review against campaign baseline
`7c3180e319b03915b24ea2b0dbb0f32ff07733f0`. Exact checked artifact and
necessary-input hashes are in the companion JSON. `automatic_promotions=0`.
Only these two review files are authored by this lane; authoritative integration
belongs to the main agent. No historical test suite, corpus mirror or external
source was replayed/read. The local predecessor proofs were read only where
needed as inputs to the new claims.

## Verdict and limits

No blocking mathematical fault was found in either checked packet. The
special-locus rank2 non-Tate cycle span, its native Gram `4096 I_2`, the rank8
receiver, the coupled metric response, and the exact integer minimum25 all
survive independent reconstruction. The frozen blind CM-zero proposal also
gives the separately scoped32-cycle Tate-surface basis it claims.

These are written geometric proofs with exact arithmetic corroboration, not
formal proofs, integral generation, absolute native period calibration or a
uniform increase of10635. In particular the new rank2 construction is at
`s^2=t^2=-49/8`, whereas the CM-zero basis is at `s=t=0`; they are not34
classes on one claimed fibre. Neither changes uniform complement rank4072.

Two nonblocking observations were reported before writing this review:

- With the convention `R(z)=sum w_j/(lambda_j-z)`, spectral weights are
  positive but complex-analytic residues in z are `-w_j`. The metric prose's
  reference to a positive spectral measure is correct in that convention;
  it should not be read as positive analytic residues.
- The metric producer contains a vacuous exploratory assertion before the
  genuine cross-product checks. It supplies no evidence. The real gcd checks
  and the independent computations below suffice without it.

## Independent geometric reconstruction

For `Q:x^8-y^8=z^8`, set
`q=a^2 x^2 y^2/z^4`, `r=(x^8+y^8)/z^8`, `a^8=4`. The difference
`r^2-1-q^4` vanishes by `(x^8-y^8)^2=z^16`. A generic target fixes
`x^8=(r+1)/2`, `y^8=(r-1)/2` on z=1. There are two choices of xy and
eight choices of x for each, hence degree16, not8. Differentiating the
curve equation gives `dy=x^7 dx/y^7` and consequently

    p^*(dq/r)=2a^2 x dx/y^6.

Its diagonal characters are `(2,2,4)` and `(6,6,4)`. The explicit surface
map pulls beta to `(a,c,-a-c)` and `(d,b,-d-b)`, so the two N characters
pull back to precisely these p and p' images. This identifies literal map
images and cannot be replaced by an abstract isogeny-type assertion.

For the surface resolution, the64 points z=w=0 have local base ideal
`(z,w)`. Common phases of x,y and u,v fix each point and its exceptional
divisor class. Both relevant pair sums are4 mod8, so the exceptional H2
has no N component. If b is the blowdown and f the resolved degree8 map,
then `f^*x=b^*Gamma_chi^*x` on N. Cup integration on the blowup now gives

    <Gamma_chi^*x,Gamma_chi^*y>=8<x,y>.

This is a resolved-map argument, not an assumed identity for rational maps.
For `F=p x p'`, degree256, the character computation already showed
`Gamma_chi^*N` is contained in `im F^*`. Trace/pullback therefore gives
`F^*F_*=256` on that image. By adjunction,

    <F_*Gamma_chi^*x,F_*Gamma_chi^*y>=256*8<x,y>.

Thus `L^dagger L=2048 id_N` follows geometrically. The producer's auxiliary
matrix `L=32W` was not used as a premise for this step. The complete rational
orbit projector is self-adjoint, and its image has rank2. The associated
cycle has H2-by-H2 pairing `Tr(L^dagger L)=4096`. There is no extra sign in
this even-degree tensor-to-map identity; the internal H1-by-H1 cup pairing
is still `-J tensor J`. A-scaling has trace0 on N and preserves its pairing,
so the surface Gram is `4096 I_2`.

The varying maps needed here are the literal degree16 maps of Theory312.
Their trace matrix is `16 delta_ij`, with deck matrix
`M=[[0,1],[-1,0]]` on the multiplicity basis. Normalizing the stated cubic
and translating x by8/3 at u=7/9 gives
`y^2=X^3-(64/9)X`. Scaling by `k=8/3` gives `y0^2=x0^3-x0`. For
`q=y0/(sqrt(2)x0)`, `r=x0-q^2`, direct substitution gives `r^2=1+q^4`;
the inverse is `x0=r+q^2`, `y0=sqrt(2)q x0`. These rational inverse maps
extend on the smooth compact curves. This proves an isomorphism, not merely
a j coincidence. The branch equations imply
`81s^2/49=s^2-4`, hence `s^2=-49/8`; conversely the stated labelled branch
does satisfy `c^4=s^2-4`. No singular fibre or zero c is admitted.
The source plane octic has genus21, so Riemann--Hurwitz gives total
ramification40 for each map to an elliptic curve; no etaleness is needed
for its degree16 trace identity.

## K survival, native normalization and the overcount hostile

An independent smaller calculation uses just the multiplicity/N space
`Q^2 tensor Q^2 tensor N`, of dimension8. Put

    Ks=M tensor I tensor M, Kt=I tensor M tensor M,
    P=(I+Ks)(I+Kt)/4.

Here Ks,Kt are commuting involutions: the actual order64 group has a
nonfaithful representation on this particular summand. Its average is P,
not a claim that the geometric group itself has order4. Direct rational
arithmetic gives `P^2=P`, rank(P)=2, and rank8 after restoring the two
elliptic H1 factors. For the plus/minus basis, with g acting on N,

    P(-,+)=g P(+,+), P(+,-)=g P(+,+), P(-,-)=-P(+,+).

These are identities of the channel-embedding maps on N; they do not rely
on a specially chosen L matrix. Equivalently, for eigenvalue lambda,
`P_lambda e_-=-lambda P_lambda e_+`, and K selects lambda inverse to the
surface eigenvalue. Every plus/minus seed has nonzero selected projection.
Together with the nonzero geometric L coefficients this proves survival.

There is also a short norm reconstruction. In the two varying channels the
unaveraged seed square is `16^2 Theta_N^2`. The three nonidentity terms in
the involution average pair that seed with an orthogonal channel in at
least one curve. Hence its averaged square is one quarter of the original,
namely `64 Theta_N^2`. This agrees with the separately checked opposite
eigenprojection pairing `1/2` per multiplicity slot, or8 per native curve.
The native exceptional exclusion applies because both first surface residues
are nonzero: the64 surface centres, A=0/B=0 centres and512 final P1 centres
are rejected by exactly the characters described in Theory297. Theory298's
equal-rank receiver identification then makes the resolved native pullback
onto this invariant source receiver, with inverse pushforward/64.

Consequently native pairings are source pairings/64, and

    Gram(C,g^*C)=4096 I_2.

The A-scaling descends concretely by scaling the first two native coordinates
together. The rational complete-orbit projector, finite group averages,
graph operations and Q coefficients make these rational cycle classes over
C; individual roots and cycles need not descend to the unlabelled base.
Nonzero conjugate coefficients and eigenvalues i,-i prove the two classes
independent. All four channel pairs and their translates span exactly these
two directions, not eight. No Chow equality is inferred from the channel
class identities.

For each surface character, both elliptic H1 factors survive and contribute
dimensions1,2,1 in consecutive Hodge degrees. The two conjugate surface
characters therefore give `(1,2,2,2,1)`. Thus h22=2, and the two rational
classes exhaust the rational middle Hodge space on the named special locus.
The rank8 projector is disjoint from6300 by its non-Tate surface orbit,
from3871 by its nonzero first entries, and from464 by orthogonality of the
varying and fixed curve projectors. This remains true after specialization:
an accidental isomorphism of elliptic targets does not merge orthogonal
source images. The construction therefore really crosses the inherited
divisor-product obstruction, while making no all-fibre rank increment.
Indeed the rational algebraic N projector kills every surface divisor
class, since N has only types(2,0),(0,2), and kills surface H0,H4 by its
nontrivial character. Every exterior cycle product across E-squared|T is
therefore killed, whereas the constructed class has nonzero N component.

## Independent coupled metric and integer reconstruction

Starting from F and S alone, reconstruct
`G=8 F^-t F^-1`, `A=16 F^-t S F^-1`. Both match the checked packet.
Since `F^t b=4e1`, the response is twice the (1,1) cofactor of
`2S-zI` divided by its determinant. This gives the stated numerator and
cubic denominator. Independent exact calculations give Krylov determinant1,
coprime numerator/denominator and cubic discriminant9472. Symmetry and
cyclicity imply three distinct visible modes, with positive spectral weights.

At z=10 the normalized W pivot, hidden-block determinant and full determinant
are respectively `(0,-4,40)`; response is `-1/5`. V-first uses the nonzero
pivot -2 and a nonzero subsequent hidden pivot. Thus the W-first failure is
a domain failure of that realization, not a full spectral pole. Equality
of cancelled rational functions does not authorize that zero inverse.

Direct inversion of F gives the glue generator `(1/4,-1/4,1/2)` of order4
mod Z3. Cross-product gcds for UV,UW,VW are respectively2,1,1. Saturating
each pair therefore gives first-stage indices2,1,1 and remaining indices2,4,4.
The total quotient is cyclic order4, so the UV flag is a nonsplit extension
of two order2 groups; the other two pair planes are already saturated.

The boundary equation means q1=1/4. Integrality of
`Fq=(q1+q2,2q2+q3,2q3)` is equivalent to exactly the two displayed
congruences for q2,q3. Independently, S-I has positive leading minors2,5,17,
which proves the bound `q^t S q >= ||q||^2`. Energy at most25 forces each
coordinate into [-5/4,5/4]. The congruences give exactly six candidates,
with energies `129,97,25,25,49,81`. Thus the two listed integer minimizers
are exhaustive. The continuous constrained minimizer reconstructed from
`A^-1 b/(b^t A^-1 b)` has split coordinates `(1/4,-1/19,-3/76)` and
energy50/19; it violates the lattice congruences. No bounded search is
being mistaken for proof of a global integer minimum.

## Frozen blind CM-zero corollary

On s=t=0 with the same labelled c, the inherited actual map is a pointed
self-isogeny psi, satisfying `psi^2=-2`, `psi^dagger=-psi`. On rational H1,
any nonzero v and psi(v) form a basis, giving matrix `[[0,-2],[1,0]]`.
Its determinant is2 and `det(I-psi)=3`. The mixed graph Gram is therefore
`diag(-2,-4)` with zero cross term. Since a complex elliptic curve's rational
endomorphism algebra has dimension at most2, id,psi form a full rational
Hom basis. This is not inferred from the number j8000.

Theory312's native pairing, applied to its six Tate orbits of sizes
`(4,4,2,2,2,2)`, gives `diag((q/4)I_q,(q/2)I_q)` and hence32 independent
cycles, with dual multipliers4/q and2/q. Different orbit blocks are
orthogonal. This accepts only the named rank64 receiver at the CM-zero
fibre. It lies inside6300 and does not overlap or enlarge the present
special non-Tate claim by arithmetic addition across distinct fibres.

## Exact validation and authority

All seven Hodge and six metric tests pass under the inherited audited
interpreter. A separate script importing only SymPy, itertools, fractions
and json reconstructed the metric determinants, minimization certificate,
the8-dimensional multiplicity average/channel relations, non-Tate minimal
orbit size and CM degree arithmetic. Its exact outputs are frozen in JSON.
All eleven Hodge dependency/artifact pins and the metric producer pin match;
fresh in-memory producer packets equal their checked JSON receipts after
excluding validation/producer metadata. Those reproduction checks are not
substitutes for the independent derivations above.

Reopening triggers: changed literal map or degree; a different root branch;
changed group/character, resolution or cup orientation; loss of curve-channel
orthogonality; changed native source rank; absolute/integral calibration;
different metric, port or lattice embedding; extension beyond the named
frequency service; or any assertion of a uniform Hodge-rank gain. Main
campaign owns the recurring halo, literature and policy lanes; this bounded
review neither reran nor replaced them.
