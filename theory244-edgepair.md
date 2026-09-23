# Theory 244 — the addressed edge-pair Chow lift and its integral residual

Let (B:C_1(C_8;\mathbb Z)\to C_0(C_8;\mathbb Z)) send the oriented edge
(e_m) to (v_m-v_{m+1}), indices modulo eight. Put
(L=BB^{\mathsf T}) and (P=I_8-\mathbf1\mathbf1^{\mathsf T}/8).
The bi-graded edge-pair carrier has 64 occurrences (e_m\otimes e_n).
Its **mixed corner** is (B\otimes B); this is not the ordinary total
cellular boundary of the square complex (C_8\times C_8). Chain degree
remains integral, while the observed packet rank is 49.

On the actual weighted exceptional fourfold (D_1) from Theory 240, let
(D_{mn}=[Q_{+,mn}]-[Q_{-,mn}]\in CH^2(D_1)). Define the integral Chow
edge-pair class

\[
 E_{mn}=D_{mn}-D_{m+1,n}-D_{m,n+1}+D_{m+1,n+1}.
\tag{1}
\]

Thus (e_m\otimes e_n\mapsto E_{mn}) is a **native cycle-level lift of
the mixed-corner incidence**, not just a map between numerical vectors.
Every (D_{mn}) is an actual algebraic surface difference, so (1) is
an integral algebraic cycle. Each (D_{mn}) has matching restrictions on
the semistable double locus; the same holds for (E_{mn}). This statement
is on the exceptional component and does not yet send a local real
thimble to an algebraic cycle.

## Exact Gram and the period-frame surprise

Theory 240's raw Chow intersections are

\[
 G_D=128(P\otimes P),
 \qquad
 D_{mn}D_{ab}=\begin{cases}
 98&(m,n)=(a,b),\\
 -14&\text{exactly one label agrees},\\
 2&\text{neither agrees}.
 \end{cases}
\]

Because (PB=B), the edge-pair Gram is

\[
 \boxed{G_E=(B\otimes B)^{\mathsf T}G_D(B\otimes B)
       =128(L\otimes L).}\tag{2}
\]

The diagonal, one-adjacent, both-adjacent and separated entries are
(512,-256,128,0). A single-edge orientation reversal changes the
off-diagonal signs; a simultaneous global reversal and the root
half-step phase can remain invisible to a Gram test. Equation (2) is
exactly proportional to Theory 243's *raw* local period-frame identity
(JJ^*=\pi^4(L\otimes L)/9216), before Green whitening. It is a
stronger addressed frame match than mere equality of rank-49 support.
It is **not** a geometric cycle/period map: the period form is Hermitian,
the Chow intersection is rational bilinear, and the local rays and
exceptional surfaces inhabit different receivers.

The rational Green operator (L^+) gives the complementary identity

\[
 B^{\mathsf T}L^+B=P,
 \qquad
 128(P\otimes P)=128(B\otimes B)^{\mathsf T}
             (L^+\otimes L^+)(B\otimes B).\tag{3}
\]

The first equality follows because (B) has kernel (\mathbb Q\mathbf1)
and image (\operatorname{Aug}(\mathbb Q^8)), and (L=BB^{\mathsf T}).
The exact rational 64-by-64 checks, including hostile orientation tests,
are in `apoly/theory244_edgepair.py` and `theory244-edgepair.json`.

## The raw-versus-double-difference integral theorem

For fixed (n), the signed sum of the eight (Q_{\pm,mn}) is the
complete intersection of (x\mp T^4=0) and the second root line. Both
signs have the same Cartier divisor classes, and the eight factors of
the first Fermat binary form occur with multiplicity one. Hence
(\sum_m D_{mn}=0) **integrally in** (CH^2(D_1)); similarly
(\sum_nD_{mn}=0). The relation subgroup is primitive, and the
rank-49 positive raw Gram rules out further integral relations. Thus
the raw span has the free presentation

\[
 \langle D\rangle\cong
 (\mathbb Z^8/\mathbb Z\mathbf1)^{\otimes2}.
\]

The first-seven-label basis has Gram
(2(8I_7-J_7)^{\otimes2}), Smith invariants
(2^1,16^{12},128^{36}), and determinant (2^{301}).
By contrast, (B\otimes B) presents the edge-pair span as
(\operatorname{Aug}(\mathbb Z^8)^{\otimes2}). Seven consecutive
edges per factor give an integral basis, with Gram integrally
congruent to (128(I_7+J_7)^{\otimes2}), Smith invariants
(128^{36},1024^{12},8192), and determinant (2^{385}): this is
Theory 241's displayed double-difference lattice. Since
(I_7+J_7) has Smith form ((1^6,8)), the inclusion has

\[
 \boxed{\langle D\rangle/\langle E\rangle
 \cong (\mathbb Z/8)^{12}\oplus\mathbb Z/64,
 \quad [\langle D\rangle:\langle E\rangle]=2^{42}.}\tag{4}
\]

Consequently the displayed (2^{385})-discriminant lattice is already
nonprimitive inside the *actual* exceptional Chow packet. The raw packet
has determinant (2^{301}), so any further saturation in an integral
same-form ambient lattice is 2-primary of index at most (2^{150}).
Transporting this sharpened bound to nearby or global octic integral
cohomology still requires an integral comparison; (4) is not itself an
ambient-primitivity computation there.

The local real difference-ray cycles (\delta_{mn}) have the same
15 telescoping row/column relations, and Theory 242's rank-49 period
matrix excludes more. Thus (\delta_{mn}\mapsto E_{mn}) is an abstract
labelled isomorphism of the two **presented integral packets**, once
orientations are fixed. Its existence as a homomorphism of presented
groups is not a Gauss--Manin, nearby-cycle, or algebraic cycle-class map.
That native comparison remains a separate, testable residual.

## A further native half-difference overlattice

Let \(\pi:D_1\to\mathbf P^4_{y,T}\) forget \(x\). It is a finite
double cover. For each root-pair plane \(J_{mn}\subset\mathbf P^4\),
its scheme preimage splits as \(Q_{+,mn}+Q_{-,mn}=\pi^*[J_{mn}]=h_D^2\).
The equality holds in integral Chow because the two factors
\(x\mp T^4\) are reduced. Hence

\[
 D_i=2Q_{+,i}-h_D^2,
 \qquad D_i-D_j=2(Q_{+,i}-Q_{+,j}).\tag{5}
\]

Let \(N=\langle D_i\rangle\), and let \(N_0\) be the sublattice
generated by all \(D_i-D_j\). The row/column relation lattice has
coefficient sum divisible by eight; the total-coefficient map
\(N\to\mathbb Z/8\) is therefore well-defined and surjective, with
kernel \(N_0\). Formula (5) supplies actual integral Chow classes for
\(\tfrac12N_0\), not merely formal rational vectors. In the common
rational primitive packet,

\[
 \boxed{[N+\tfrac12N_0:N]=2^{48},\qquad
 [N+\tfrac12N_0:\langle E\rangle]=2^{90}.}\tag{6}
\]

Indeed \([N:N_0]=8\), and \(N_0/(2N\cap N_0)\) has order \(2^{48}\).
The new same-form determinant is \(2^{301-96}=2^{205}\), compared
with \(2^{385}\) for the displayed edge-pair lattice. This is an
explicit **componentwise** 2-primary enlargement in Chow/cohomology;
it does not determine saturation in nearby or global octic cohomology.
The stronger residual same-form saturation bound after this enlargement
is index at most \(2^{102}\) (rather than the earlier raw-packet bound
\(2^{150}\)); it still does not transfer to nearby/global cohomology.
The pullback formula is the geometric guard: omitting the plane class
or treating \(Q_{+,i}\) itself as primitive would yield a false extra
factor of two.

**Authority:** actual exceptional Chow cycles and inherited integral
complete-intersection relations; exact finite lattice and Green proof;
independent Sage reconstruction in `apoly/theory244_independent.sage`
and `theory244-independent.json`. No automatic promotion to global Hodge.
