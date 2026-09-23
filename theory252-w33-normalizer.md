# Theory 252 — a full-normalizer-stable W(3,3) overlap

The first moved-adjacent-apartment overlap of Theory 251 was stable under one
pointwise-apartment-kernel element, but its 14-vertex source was not equipped
with an action of the **full** apartment normalizer. The finite construction
here closes that overlap under the entire normalizer, retaining the actual
point/line incidences and integral orientation signs. It is a native finite
incidence result, not a building-globalization or superrigidity theorem.

Let (W(3,3)) be the incidence graph of the 40 projective points and 40
totally isotropic lines in the standard four-dimensional symplectic space over
\(\mathbf F_3\), with one oriented edge from each incident point to its line.
Let (A) be the canonically first apartment and (A') the first moved
adjacent apartment addressed in [Theory 251](theory251-w33-kernel-slice.json).
The exact [Sage constructor](apoly/theory252_w33_normalizer.py) enumerates
the stabilizer (N=N_{\mathrm{Sp}_4(3)}(A)), closes (A') under (N), and takes
the union (X_N) of those apartments and (A). The
[addressed certificate](theory252-w33-normalizer.json) includes all node and
edge addresses, eight orbit apartments, all 32 group matrices, and all
vertex/edge permutations. A separate
[Sage-free reconstruction](apoly/test_theory252_w33_normalizer.py) rechecks
the matrix actions, symplectic pairing, 1,024 group laws, oriented boundaries,
connectivity, and rational character calculations.

**Finite equivariant-chain theorem.** (N) has order 32; its action on the
base apartment has image of order 8 and pointwise kernel (K) of order 4.
The (N)-orbit of (A') consists of eight apartments. (X_N) is connected
with 20 vertices and 24 edges. Its integral chain groups are free and its
incidence map \(d_1:\mathbf Z^{24}\to\mathbf Z^{20}\) has rank 19. Thus
\(H_1(X_N;\mathbf Z)\cong\mathbf Z^5\), while the ambient graph has
\(H_1(W(3,3);\mathbf Z)\cong\mathbf Z^{81}\). For every (g\in N), the
signed/permutation chain actions satisfy (d_1g_1=g_0d_1), and the ordinary
subgraph inclusion (i:X_N\hookrightarrow W(3,3)) is an **integral
\(N\)-equivariant chain map**. Its (H_1) image is primitive in the ambient
cycle lattice: if an ambient cycle has a nonzero multiple supported on the
subgraph, all exterior edge coefficients already vanish.

The pointwise apartment kernel has a nontrivial action after closure. The
selected (k=\operatorname{diag}(1,2,2,1)) has trace 1 on the five-dimensional
rational (H_1(X_N)), hence \(\operatorname{rank}(k-I)=2\). The four (K)
members have traces (5,1,1,5), giving
\(\dim H_1(X_N;\mathbf Q)^K=3\). The sum of traces over all 32 normalizer
elements is zero, so \(\dim H_1(X_N;\mathbf Q)^N=0\). The scalar (-I)
is projectively invisible, but this does **not** license quotienting out all
of (K): the other two elements move the overlap cycles.

The rank and character steps use only graph theory: for a connected graph,
\(\operatorname{tr}(g\mid H_1)=1-\#\operatorname{Fix}(V)+
\#\operatorname{Fix}(E)\), and averaging traces computes invariant dimension
over characteristic zero. Since no edge orientation is reversed by the
type-preserving symplectic action, these fixed-edge terms have positive sign.
The independent reconstruction checks the endpoint relation for every moved
edge instead of trusting that formula alone.

This repairs the **finite overlap carrier** deficiency of Theory 251. It does
not retroactively put an (N)-action on the earlier frozen 14-vertex source;
does not construct an (N)-equivariant retraction, measurable boundary map,
or algebraic extension of a lattice representation; and does not close any
standing discrete-Lie hard gate. The old (D_8)-only projection and an
unsigned incidence matrix are hostile shadows: they forget the pointwise
kernel action or the native chain orientation respectively. The precise new
candidate for the next step is an action-compatible overlap-gluing map from
this finite source into a second, independently addressed receiver.

Authority: exact finite enumeration, integral matrix identities, independent
Sage-free reconstruction and a graph-theoretic proof of the displayed ranks.
No claim about infinite buildings follows from this packet.
