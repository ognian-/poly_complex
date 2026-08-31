# Theory 41 — Bifiltered extensions and quadratic realization

Status: promoted synthesis after Works 580–595. Date: 2026-08-31.

## 1. From a one-axis sieve to an exact-quadratic ladder

Theory 40 classified split elementary \(q\)-primary blocks by their complete
jet profiles and found that Whitehead's quadratic functor can change the
first visible depth. It left three precise gaps:

1. coefficient exponent and \(q\)-order had not been treated as a genuine
   bifiltration;
2. transition-sensitive nonsplit modules lay outside the block theorem;
3. the computed quadratic groups had not been realized as \(\pi_3\).

This campaign closes all three gaps in one rank-two family. Put

\[
R=\mathbb Z[z,z^{-1}],\qquad q=z-1.
\tag{41.1}
\]

The resulting architecture is

\[
\boxed{
\text{bifiltered observation}
\longrightarrow
\text{extension coordinate}
\longrightarrow
\text{exact presentation/syzygy}
\longrightarrow
\text{quadratic transport}
\longrightarrow
\text{finite CW realization}.}
\tag{41.2}
\]

Each arrow has a loss contract. The common ladder is exact on the displayed
family, but it is not declared a universal ontology for every project
lineage.

## 2. Exact \(p/q\)-derived kernel

For a prime \(p\) and positive integers \(a,m\), define

\[
C_{p,a,m}=R/(p^a,q^m).
\tag{41.3}
\]

Observe it through the finite ring

\[
A_{p;b,k}=(\mathbb Z/p^b)[q]/q^k.
\tag{41.4}
\]

Let \(r=\min(a,b)\) and \(s=\min(m,k)\). Literal base change of the
two-generator Koszul resolution gives

\[
\boxed{
H_0\cong(\mathbb Z/p^r)^s,qquad
H_1\cong(\mathbb Z/p^r)^{2s},\qquad
H_2\cong(\mathbb Z/p^r)^s.}
\tag{BQR-1}
\]

This formula was checked in 450 parameter records and 32 direct finite-group
complexes. Ordinary tensor product supplies only \(H_0\); the two higher
Tor groups are not optional duplicates.

The adjacent maps in coefficient depth and \(q\)-depth have different top
components. For \(b\mapsto b-1\), the \(H_0\) exponent is
\(\min(a,b-1)\), while the top component has exponent
\(\min(a-1,b-1)\). For \(k\mapsto k-1\), the corresponding multiplicities
are \(\min(m,k-1)\) and \(\min(m-1,k-1)\). Thus dimensions, directional
maps, and the full derived object remain distinct.

The scalar mixed observer is

\[
h_M(b,k)=\log_p|M/(p^bM+q^kM)|.
\tag{41.6}
\]

## 3. Marginal equality loses coupling

The coefficient-only marginal and the mod-\(p\) \(q\)-marginal do not jointly
determine (41.6). An explicit four-block control has both marginals equal but

\[
h_X(2,2)=11,qquad h_Y(2,2)=10.
\tag{BQR-2}
\]

This is the two-dimensional analogue of equal row and column sums with
different incidence. Neither axis remembers which \(q\)-length belongs to
which coefficient depth.

The frozen discovery grammar used \(p=3\), coefficient depths \(1,2\), two
blocks of total \(q\)-length six in each depth, and maximum block length
five. It has 25 ordered objects and nine objects after permutations within
each fixed depth colour. The census contained no candidate and no score.

All 36 quotient pairs were subsequently compared by a property-only rule:
same underlying primary group, same two marginals, unequal mixed grid, then
latest first separation and greatest number of equal grid entries. Three
pairs were eligible and one uniquely maximized the rule.

## 4. The selected coupling window

The selected modules are

\[
\begin{aligned}
M={}&C_{3,1,4}\oplus C_{3,1,2}
\oplus C_{3,2,3}\oplus C_{3,2,3},\\
N={}&C_{3,1,3}\oplus C_{3,1,3}
\oplus C_{3,2,4}\oplus C_{3,2,2}.
\end{aligned}
\tag{41.7}
\]

They have the same underlying group

\[
(\mathbb Z/3)^6\oplus(\mathbb Z/9)^6
\tag{41.8}
\]

and identical one-axis marginals. Their first mixed difference is

\[
h_M(2,3)=17,qquad h_N(2,3)=16.
\tag{BQR-3}
\]

Equivalently,

\[
M/q^3M\cong(\mathbb Z/3)^5\oplus(\mathbb Z/9)^6,
\qquad
N/q^3N\cong(\mathbb Z/3)^6\oplus(\mathbb Z/9)^5.
\tag{41.10}
\]

The \(q\) and \(q^2\) quotients agree. At \(q^4\) the abelian quotients
agree again and stay equal after saturation. Separation is therefore a
window, not a monotone tail.

The characteristic subgroup \(3M\) gives a basis-free witness: its
\(q\)-partition is \((3,3)\), while that of \(3N\) is \((4,2)\). The
annihilator and first Fitting ideals separate accordingly.

## 5. Exact reconstruction in the split rectangular category

Write \(c(a,m)\) for the multiplicity of \(C_{p,a,m}\) in a finite direct
sum. Then

\[
h(b,k)=\sum_{a,m}c(a,m)\min(a,b)\min(m,k).
\tag{41.11}
\]

Its double first difference is the upper-right survival count

\[
s(b,k)=\Delta_b\Delta_kh(b,k)
=\sum_{a\ge b,\ m\ge k}c(a,m).
\tag{41.12}
\]

A second two-dimensional difference recovers every block:

\[
\boxed{
c(a,m)=s(a,m)-s(a+1,m)-s(a,m+1)+s(a+1,m+1).}
\tag{BQR-4}
\]

Consequently the complete mixed grid reflects isomorphism on finite direct
sums of the rectangular blocks \(R/(p^a,q^m)\). A bounded grid is complete
when its bounds contain every block. All 815 multisets with
\(a\le3,m\le5\) and at most three blocks were reconstructed, and all 815
profiles were distinct.

This positive theorem is exactly scoped. It does not classify nonsplit
extensions or arbitrary Laurent modules.

## 6. Arbitrarily delayed mixed separation

For \(d\ge1\), let

\[
\lambda_d=(d+2,d),\qquad \mu_d=(d+1,d+1).
\tag{41.14}
\]

Place \(\lambda_d\) at coefficient depth \(c\), \(\mu_d\) at depth \(e\),
and exchange them in the second module, where \(c<e\). The coefficient and
mod-\(p\) marginals agree. The first mixed difference occurs at

\[
(b,k)=(c+1,d+1),
\tag{41.15}
\]

has magnitude \(e-c\) at full coefficient depth, and disappears again at
\(k=d+2\).

\[
\boxed{
\text{bounded two-dimensional reflection and arbitrary delayed failure
coexist.}}
\tag{BQR-5}
\]

## 7. Nonsplit extensions cross the reconstruction boundary

Now fix

\[
G=(\mathbb Z/9)^2,qquad q=3A,qquad A\in M_2(\mathbb F_3).
\tag{41.17}
\]

Then \(q^2=0\) and \(z=1+q\) is invertible. Exact quotient by
\(GL_2(\mathbb F_3)\)-similarity partitions all 81 matrices into 12 classes.
Two such Laurent modules are isomorphic exactly when their matrices are
similar.

The complete scalar grid depends only on \(r=\operatorname{rank}A\):

\[
\begin{pmatrix}2&2\\4-r&4\end{pmatrix}.
\tag{41.18}
\]

There are three distinct rank-one similarity classes. Scalar bifiltration
therefore ceases to reflect as soon as nonsplit transition data is admitted.

The property-selected nonzero nilpotent class \(N\) and nontrivial
idempotent class \(E\) both have grid

\[
\begin{pmatrix}2&2\\3&4\end{pmatrix}
\tag{41.19}
\]

and cokernel \(G/qG\cong\mathbb Z/9\oplus\mathbb Z/3\). Their coefficient
sequence

\[
0\to3G\to G\to G/3G\to0
\tag{41.20}
\]

is nonsplit even as a sequence of abelian groups.

## 8. The normalized connecting map

Because \(qG\subset3G\) and \(q(3G)=0\), division by three defines

\[
\boxed{
\beta_q:G/3G\longrightarrow3G,qquad
\beta_q([x])=qx/3=A[x].}
\tag{BQR-6}
\]

An \(R\)-module isomorphism induces similarity of \(\beta_q\). The selected
nilpotent has minimal polynomial \(x^2\), while the idempotent has
\(x(x-1)\). This proves nonisomorphism despite the complete scalar collision.

Fold reversal sends

\[
q\longmapsto z^{-1}-1=-q+q^2-\cdots=-q
\tag{41.22}
\]

on this square-zero family, hence \(A\mapsto-A\). The nilpotent class is
fixed up to similarity. The trace-one idempotent moves to the trace-two
semisimple class. Its scalar grid remains fixed. Fold invariance of an
observer is therefore not fold invariance of the object.

## 9. Odd-primary quadratic transport

For odd \(p\), let

\[
G_p=(\mathbb Z/p^2)^2,qquad q=pA.
\tag{41.23}
\]

The universal quadratic group is

\[
\Gamma(G_p)\cong\operatorname{Sym}^2(G_p)
\cong(\mathbb Z/p^2)^3.
\tag{41.24}
\]

In the quadratic basis, the normalized induced deck action is

\[
\boxed{
L_A=\frac{\Gamma(1+pA)-1}{p}
=A\odot1+1\odot A.}
\tag{BQR-7}
\]

For the nilpotent/idempotent pair both \(L_A\) have rank two and identical
scalar grids

\[
\begin{pmatrix}3&3\\4&6\end{pmatrix}.
\tag{41.26}
\]

They are not similar. The nilpotent action has nilpotence index three; the
idempotent action is diagonal semisimple with eigenvalues \(0,1,2\).

There is a characteristic-three resonance:

\[
\operatorname{tr}L_A=3\operatorname{tr}A.
\tag{41.27}
\]

At \(p=3\), trace vanishes on both actions, while their full similarity types
remain distinct. At \(p=5\), their traces are zero and three and already
separate. Quadratic transport can preserve hidden data while a chosen scalar
observer loses it.

## 10. Two-primary amplification

At two the quadratic group is not an ordinary symmetric square:

\[
\boxed{
\Gamma((\mathbb Z/4)^2)
\cong\mathbb Z/8\oplus\mathbb Z/8\oplus\mathbb Z/4.}
\tag{BQR-8}
\]

The induced \(q\)-images for the nilpotent and idempotent actions have orders
four and two. Their scalar log-order grids are

\[
\begin{aligned}
N &: ((3,3),(5,6),(6,8)),\\
E &: ((3,3),(5,6),(7,8)).
\end{aligned}
\tag{41.29}
\]

The first two coefficient depths collide; the full coefficient depth at
\(q^1\) separates. Both return to eight after \(q^2\). The order-eight
quadratic directions turn extension information into a scalar witness, but
again only in a finite window.

## 11. Exact free resolution

For any prime \(p\) and \(A\in M_2(\mathbb F_p)\), set

\[
P_A=\begin{bmatrix}p^2I&qI-pA\end{bmatrix},
\qquad
S_A=\begin{bmatrix}-(qI-pA)\\p^2I\end{bmatrix}.
\tag{41.30}
\]

Then \(P_AS_A=0\). If \(p^2u+(qI-pA)v=0\), reduction modulo \(p\) and
regularity of \(q\) give \(v=pv_1\). Repeating gives \(v=p^2w\), and
cancellation yields \(u=-(qI-pA)w\). The lower block makes \(S_A\)
injective. Therefore

\[
\boxed{
0\to R^2\xrightarrow{S_A}R^4\xrightarrow{P_A}R^2
\to M_A\to0}
\tag{BQR-9}
\]

is exact, where \(M_A=(\mathbb Z/p^2)^2\) and \(q=pA\).

## 12. A finite CW realization

Begin with the finite two-complex

\[
\langle x,z\mid A:x,B:x,C:x\rangle.
\tag{41.32}
\]

Its fundamental group is \(\mathbb Z\), generated by \(z\), and its
universal cover has free second homology with basis
\(S_1=A-B,S_2=B-C\). Attach four \(3\)-cells along the four columns of
\(P_A\). These are actual spherical classes by the degree-two Hurewicz
isomorphism in the simply connected cover.

The resulting third homology is generated by the two columns of \(S_A\).
The Hurewicz map \(\pi_3\to H_3\) of the simply connected three-skeleton is
onto; choose spherical preimages and attach two \(4\)-cells along
representatives.

With

\[
B=\begin{pmatrix}1&0\\-1&1\\0&-1\end{pmatrix},
\tag{41.33}
\]

the universal-cover cellular complex is

\[
0\to R^2\xrightarrow{S_A}R^4\xrightarrow{BP_A}R^3
\xrightarrow{d_2}R^2\xrightarrow{d_1}R\to0.
\tag{41.34}
\]

Its homology is

\[
H_4=H_3=0,qquad H_2=M_A,qquad H_1=0,qquad H_0=\mathbb Z.
\tag{BQR-10}
\]

The quotient is a finite twelve-cell CW complex. No regular-CW structure,
preferred embedding, or canonical choice of spherical representatives is
claimed.

## 13. The actual \(\pi_3\) theorem

For the integral simply connected universal cover \(Y\), Whitehead's
low-degree exact sequence is

\[
H_4(Y)\longrightarrow\Gamma(\pi_2Y)
\longrightarrow\pi_3Y\longrightarrow H_3(Y)\longrightarrow0.
\tag{41.36}
\]

See [J. H. C. Whitehead, *A Certain Exact Sequence*
(1950)](https://doi.org/10.2307/1969511). Since both outside groups vanish,

\[
\boxed{
\pi_2(X_A)\cong M_A,qquad
\pi_3(X_A)\cong\Gamma(M_A)}
\tag{BQR-11}
\]

naturally for the deck action. The characteristic-three full-action
separator and two-primary scalar separator are now actual \(\pi_3\)-module
distinctions. This is stronger than computing an abstract quadratic group:
it realizes the computation in topology.

## 14. Factorization sees another shadow of the same extension

For the selected characteristic-three pair,

\[
\operatorname{Fitt}_1(M_N)=
\operatorname{Fitt}_1(M_E)=(3,q),
\qquad
\sqrt{\operatorname{Fitt}_0}= (3,q).
\tag{41.38}
\]

The zeroth Fitting ideals differ:

\[
\boxed{
\begin{aligned}
\operatorname{Fitt}_0(M_N)&=(3^3,3^2q,q^2),\\
\operatorname{Fitt}_0(M_E)&=(3^3,3^2q,q(q-3)).
\end{aligned}}
\tag{BQR-12}
\]

Thus the nilpotent action gives a double \(q\)-direction, while the
idempotent action gives the characteristic factor \(q(q-3)\). Reduced
support loses the distinction. Fitting thickness, the normalized map \(A\),
and the quadratic action \(L_A\) are complementary representations of the
same extension data; none is declared globally complete.

## 15. Consequences across the unified lineages

The campaign gives one exact **presentation–extension–quadratic–realization
ladder**:

\[
A\rightsquigarrow(P_A,S_A)\rightsquigarrow M_A
\rightsquigarrow\Gamma(M_A)\rightsquigarrow(\pi_2,\pi_3).
\tag{41.40}
\]

It strengthens the lineages as follows.

- **Poly complex:** polynomial entries assemble a matrix presentation and its
  complete first syzygy on the face-difference basis.
- **Factorization:** \(\det(qI-pA)\), Fitting thickness, normalized action,
  and quadratic representation form a comparison triangle.
- **Fold:** deck reversal acts on a realized \(\pi_2/\pi_3\) tower and may
  preserve scalar observers while moving the extension.
- **ETP:** columns of \(P_A\) are relations and columns of \(S_A\) become
  actual higher cells only after spherical lifts are supplied.
- **EML/action:** \(T=1+pA\), \(\beta=A\), and
  \(L_A=A\odot1+1\odot A\) give value, first-layer, and quadratic action
  charts, not yet a nonlinear analytic theorem.
- **Systems:** the constraint matrix is accompanied by a complete syzygy
  generator; exact resolution replaces rank alone.
- **Object per dimension:** \(2\)-cells supply generators, \(3\)-cells
  relations, and \(4\)-cells spherical relations among relations.
- **Work2 topology:** a finite realized fragment carries \(\pi_1=\mathbb Z\)
  and consecutive deck modules \(\pi_2,\pi_3\), not a complete Postnikov
  tower.
- **Reflective discovery:** a scalar collision grows through exact
  observers, extension maps, constructors, and realization gates.

The object-per-dimension consequence is particularly sharp: the \(4\)-cells
kill linear cellular \(H_3\) while exposing, rather than killing, the
quadratic \(\pi_3\cong\Gamma(\pi_2)\) residue. Dimension records relation
degree here; it does not name one universal operation.

## 16. Reflective r4

Reflective r3 made positive reflection and `stable_under` claims
proof-carrying. Additive r4 does the same for constructors. Every constructor
declares its source, target, scope, preconditions, postconditions, retained
and forgotten information, realization level, and external obligation.

Two composable routes reach the same quadratic target:

\[
\begin{array}{ccccc}
A&\to&(P_A,S_A)&\to&M_A\to\Gamma(M_A),\\
&&\downarrow&&\uparrow\\
&&X_A&\to&\pi_3(X_A).
\end{array}
\tag{41.41}
\]

Their comparison is licensed by the exact resolution, actual attaching maps,
and Whitehead hypotheses. Search remains heuristic-only and the reflective
archive cannot certify itself.

## 17. Adversarial and independent checks

The 17 promoted scopes survived 108 adversarial attacks in 20 categories.
The attacks target mathematics—nonmonotonicity, extension loss, modular
resonance, attaching-map existence, integral-cover hypotheses, Fitting
thickness, and constructor composability—not trust in a working environment.

A standard-library-only clean room independently rebuilt the 450 block
formulas, nine-object/36-pair search, all 815 rectangular reconstructions,
all 12 extension classes, odd and two-primary quadratic actions, cellular
matrix products, Fitting minors, both reflective routes, and all 108 attacks.
All 61 independent checks pass.

## 18. Exact theorem boundary

Theory 41 does not claim:

- that one-axis or finite mixed scalar data classifies arbitrary modules;
- that split rectangular reconstruction extends to nonsplit extensions;
- that separation is monotone in either depth;
- that \(\Gamma\) always amplifies visibility;
- that trace is complete in characteristic three;
- that an algebraic \(\Gamma\) computation is automatically \(\pi_3\);
- that the finite CW realization is regular or canonical;
- that \((\pi_1,\pi_2,\pi_3)\) is the complete Postnikov tower;
- that the EML/action adapter is a nonlinear analytic theorem;
- that Fitting ideals classify arbitrary presentations;
- that r4 or a search procedure is a proof authority;
- or that the ten lineages are one ontology.

These are frozen boundaries, not declarations of permanent impossibility.

## 19. Constructive frontier

The attacks found a particularly strong reopening. For a nonzero integer
\(n\), dimension \(d\), and \(A\in M_d(\mathbb Z/n)\), the same matrices

\[
P_A=[n^2I_d\mid qI_d-nA],
\qquad
S_A=\begin{bmatrix}-(qI_d-nA)\\n^2I_d\end{bmatrix}
\tag{41.42}
\]

satisfy \(P_AS_A=0\). Regularity of \(q\) modulo \(n\) suggests that the
exactness proof extends without primality. A base with \(d+1\) repeated
faces, \(2d\) relation cells, and \(d\) syzygy cells would have

\[
4d+4
\tag{41.43}
\]

cells. This is a theorem candidate, not part of the promoted scope.

Other live directions are orientation-free homotopy inequivalence, joint
reflection by Fitting/extension/quadratic data, controlled nonsplit
reconstruction, higher-rank and higher-exponent \(\Gamma\), the next
Postnikov invariant, and nonlinear EML cotangent/branch transport.

The preferred successor is the rank-\(d\) realization theorem together with
an orientation-free homotopy classification control. It directly extends
the strongest new bridge while leaving the broader extension and analytic
frontiers open.

> **Freeze evidence, not ontology.**
