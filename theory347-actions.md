# Theory347 — native action and finite-index correspondence first tests

Baseline: `03b41f7af7ad094b7f20c257a9759e152f1850d6`. This is a conditioned,
receiver-local branch of Theory347. Its two output types are
`NativeHamiltonianMomentGroupoid` and `NativeTwistedLatticeCorrespondence`;
the callable family reports `NativeHamiltonianAndLatticeCorrespondenceTests`.
The constructions below are proved by elementary calculations, with bounded
exact computational receipts. Neither global source theorem is promoted.
`automatic_promotions = 0`.

## 1. A closed spin Hamiltonian carrier with the correct signs

Take $G=S^1$, $Y=S^2\subset\mathbb R^3$, with its outward oriented area
form
$\omega_y(u,v)=\det(y,u,v)$. Let $R_\theta$ rotate the first two
coordinates positively. On the nonpolar chart write
$y=(\sqrt{1-z^2}\cos\phi,\sqrt{1-z^2}\sin\phi,z)$; then
$\omega=d\phi\wedge dz$. The source defines the infinitesimal generator
using $\exp(-t v)$, so $1^\#=-\partial_\phi$. Its Hamilton equation is
$\iota_{1^\#}\omega=d\mu$, hence **$\mu(y)=-z$**. This also follows
globally by contracting the determinant area form. The moment map is
equivariant because rotation preserves height and the circle coadjoint action
is trivial. The action is nontrivial, with precisely the two poles fixed.

A translation of a symplectic two-torus is an unsuitable replacement: for
$\omega=dq\wedge dr$, the contraction with $-\partial_q$ is
$-dr$, whose period on the $r$-circle is nonzero. It cannot be $d\mu$.
More generally, a nontrivial Hamiltonian circle action on a connected compact
surface has fixed extrema. At each fixed point the nontrivial rotation
linearization has vector-field index $+1$; a trivial linearization would,
using an invariant metric and its exponential chart, make the whole action
trivial. Thus fixed points are isolated, and Poincare–Hopf forces positive
Euler characteristic. This excludes $T^2$. The torus control is a surface
argument; this receipt does not claim a new all-dimensional torus theorem.

The source uses $\Omega=-\omega_{can}$ on left-trivialized $G\times
\mathfrak g^*$, then the ambient form is
$(-\Omega)\oplus(-\omega)\oplus\omega$. With coordinates
$(\theta,p,\phi,z,\psi,w)$, its actual circle specialization is

\[
 W=d\theta\wedge dp-d\phi\wedge dz+d\psi\wedge dw.
\]

Define the global embedding

\[
 e:S^1\times S^2\longrightarrow X=S^1\times\mathbb R\times S^2\times S^2,
 \qquad e(g,y)=(g,-y_3,y,R_g y).
\]

Its image $L_\mu$ is the action moment correspondence. Locally,
$e(\theta,\phi,z)=(\theta,-z,\phi,z,\phi+\theta,z)$, and

\[
 e^*W=-d\theta\wedge dz-d\phi\wedge dz
       +(d\phi+d\theta)\wedge dz=0.
\]

The $(g,y)$ projection is a smooth left inverse, so $e$ is an immersion;
the compact domain makes it a closed embedding. It has dimension 3 in the
six-dimensional symplectic $X$, so isotropy proves it is Lagrangian.
The chart calculation extends across both poles because all global maps and
forms are smooth. Choosing $\mu=+z$, or reversing just the cotangent sign,
gives the explicit nonzero pullback $2d\theta\wedge dz$. These are checked
hostile controls, not alternative conventions silently mixed with the source.

## 2. Actual groupoid, involution, and retraction

Write an arrow $q=(g,p,y,z)$. The source groupoid specializes to

\[
 s(q)=(g,R_g^{-1}z),\quad t(q)=(g,y),\qquad
 i(q)=(g,-z_3-y_3-p,R_g^{-1}z,R_g y).
\]

For composable $q_1=(g,p_1,y_1,R_g y_2)$ and
$q_2=(g,p_2,y_2,z_2)$, set

\[
 q_1q_2=(g,p_1+p_2+(y_2)_3,y_1,z_2).
\]

The composability condition retains the actual circle element and sphere
points. In the gauge coordinate
$c(q)=p+(y_3+z_3)/2$, inversion changes $c$ to $-c$, and multiplication
adds $c$. The remaining coordinates form the pair groupoid of $S^2$ over
each fixed $g$. This proves associativity, units, inverses and source/target
axioms globally. It also gives $i^2=\mathrm{id}$.

In the local six-coordinate chart,

\[
 i(\theta,p,\phi,z,\psi,w)
   =(\theta,-z-w-p,\psi-\theta,w,\phi+\theta,z).
\]

Substitution gives

\[
 i^*W=d\theta\wedge(-dz-dw-dp)
       -(d\psi-d\theta)\wedge dw+(d\phi+d\theta)\wedge dz=-W.
\]

On the composable chart, the intermediate sphere point has coordinates
$(\phi_2,z_2)$, while the first output point has
$(\phi_2+\theta,z_2)$. Thus

\[
 W_1+W_2=d\theta\wedge d(p_1+p_2+z_2)
           -d\phi_1\wedge dz_1+d\psi_2\wedge dw_2=m^*W.
\]

These identities are also checked as exact integer skew-matrix pullbacks.
The fixed-point equations of $i$ first give $z=R_g y$, then
$2p=-2y_3$. Consequently $\mathrm{Fix}(i)=L_\mu$, without extra fixed
components. Finally $r=e\circ t:X\to L_\mu$ satisfies $r\circ e=e$, and
is an actual global retraction.

Topology and spin are explicit. $L_\mu\cong S^1\times S^2$, and
$X\cong S^1\times\mathbb R\times S^2\times S^2$.
Both fundamental groups are $\mathbb Z$, and inclusion preserves the
circle coordinate, giving the identity on $\pi_1$. For $S^2$, the
Euler class evaluates to 2, so $w_2(TS^2)=0$; its spin structure is unique
because $H^1(S^2;\mathbb Z/2)=0$. The circle and real line are
parallelizable. Whitney sums therefore show $X$ and $L_\mu$ are spin;
the latter has two spin structures, parametrized by
$H^1(S^1\times S^2;\mathbb Z/2)=\mathbb Z/2$. In particular relative spin
may use the zero background class. No holomorphic-disc counts, Novikov
completion, Floer $A_\infty$ operations, or proof of $m_0=0$ are supplied.

This branch is a native geometric action correspondence. Theory346's finite
metric response receiver has vector-space dimensions $(2,2,1)$, ordinary
finite trace, and an actual finite cochain differential. No supplied map
identifies it, the earlier finite signed Hom witness, or the standing
categorical Kähler carrier with this sphere/groupoid receiver. Off-diagonal
entries and a Lagrangian embedding do not prove the benchmark's named full
response identity, nonlinear moment correspondence, or categorical/Floer
functor. Those comparison obligations remain open. This is also distinct
from the moment-level correspondence to the reduced space $Y\sslash G$.

The comparison retains concrete response data, not just a missing-map label.
For $a(\theta,\phi,z)=(r\cos(\phi+\theta),r\sin(\phi+\theta),z)$,
$r=\sqrt{1-z^2}$, at $\theta=\phi=0$, $z=3/5$, $r=4/5$,

\[
 a_\theta=(0,4/5,0),\quad a_{\theta\phi}=(-4/5,0,0),\quad
 a_{\theta z}=(0,-3/4,0),\quad \mu_z=-1,\quad\mu_{\theta z}=0.
\]

Thus the same actual sphere action has a nonzero mixed latitude response.
The output vectors and their base point live in the sphere's extrinsic
three-coordinate tangent/jet receiver, with curvature compatibility
$y\cdot a_{\theta\phi}=-\lVert a_\theta\rVert^2=-16/25$.
They are checked exactly. They have no supplied map to the finite cochain
response matrix or the conjecture's named full response identity. The first
and mixed jets do not establish a nonlinear categorical moment relation.

## 3. An actual index-seven lattice correspondence

Let $\Gamma=\Lambda=\mathrm{SL}_3(\mathbb Z)$ and
$g=\operatorname{diag}(2,1,1)\in\mathrm{GL}_3(\mathbb Q)$. Set

\[
 A=\Gamma\cap g^{-1}\Gamma g,\quad B=gAg^{-1},\quad \delta(a)=gag^{-1}.
\]

For $a\in\Gamma$,
$\delta(a)_{ij}=(g_i/g_j)a_{ij}$. The only possible denominators occur in
entries $21,31$, so

\[
 A=\{a\in\Gamma:a_{21},a_{31}\text{ are even}\}.
\]

Conversely $g^{-1}bg$ is integral exactly when $b_{12},b_{13}$ are even,
and has determinant 1; hence

\[
 B=\{b\in\Gamma:b_{12},b_{13}\text{ are even}\}.
\]

These formulas prove $\delta:A\to B$ is an actual group isomorphism, with
the displayed inverse. Under mod-2 reduction $A$ is the stabilizer of the
**line** $\langle e_1\rangle$; $B$ is the stabilizer of the **plane**
$\langle e_2,e_3\rangle$. They are not interchangeable. Reduction
$\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_2)$ is surjective:
Gaussian elimination over $\mathbb F_2$ uses elementary transvections,
each lifted by the determinant-one integral transvection with the same word.
There is no diagonal scaling step because $\mathbb F_2^*=\{1\}$.

\[
 |\mathrm{SL}_3(\mathbb F_2)|=(8-1)(8-2)(8-4)=168.
\]

It acts transitively on the seven nonzero vectors (the seven lines), and on
the seven hyperplanes. Both stabilizers have order 24, so
$[\Gamma:A]=[\Lambda:B]=7$. The exact program independently enumerates
all 512 binary matrices and all elementary-word lifts, checks their equality,
and records seven integral representatives for $\Gamma/A$.
The plane coset label for $\gamma B$ is the covector
$e_1^T\gamma^{-1}\bmod2$, not the first row of $\gamma$.

ICC, the arithmetic-lattice property, and Kazhdan property $T$ of this
classical group are imported inputs. They are not generated or proved by
mod-2 enumeration. For the source's ambient adjoint convention one uses
$\mathrm{PGL}_3(\mathbb R)^+$, identified with
$\mathrm{SL}_3(\mathbb R)$ by real determinant normalization. Conjugation
by $g$ is retained as an actual rational projective ambient conjugation.
The elementary construction below does not use arithmetic exhaustion.

## 4. Explicit cocycles, scalar fibre, and the Hilbert bimodule

Define normalized unit scalar cochains

\[
 f(\gamma)=\exp(2\pi i\gamma_{12}/5),\qquad
 h(\lambda)=\exp(2\pi i\lambda_{21}/7),
\]

and cocycles $\mu=df$, $\omega=dh$, where
$df(a,b)=f(a)f(b)/f(ab)$. Their cocycle identities follow by cancellation
for all group elements, not just for the checked samples. They are
nonconstant: $\mu(E_{13}(1),E_{32}(1))=\exp(-2\pi i/5)$, and
$\omega(E_{23}(1),E_{31}(1))=\exp(-2\pi i/7)$. They are nevertheless
**cohomologically trivial**, with their explicit trivializations retained.
No genuinely nontrivial $H^2$ class is constructed.

Put $V=\mathbb C$ and

\[
 \sigma(a)=f(a)/h(\delta(a)),\qquad
 \beta(a,b)=\mu(a,b)/\omega(\delta(a),\delta(b)).
\]

Then
$\sigma(a)\sigma(b)=\beta(a,b)\sigma(ab)$, exactly the source's
projective-ratio requirement. On $V\otimes L^2(N)$, where
$N=L_\omega(\Lambda)$, the subgroup action is
$u_a(\xi\otimes\eta)=\sigma(a)\xi\otimes v_{\delta(a)}\eta$.
Its multiplier is $\beta\,\delta^*\omega=\mu|_A$.

The algebraic finite-Fourier balanced model is

\[
 \mathbb C_\mu[\Gamma]\otimes_{\mathbb C_\mu[A]}
        (V\otimes\mathbb C_\omega[\Lambda]).
\]

Choose the seven integral representatives $r_i$ of $\Gamma/A$. Balancing
gives a unique finite expansion in vectors
$|i,\lambda\rangle=u_{r_i}\otimes(1\otimes v_\lambda)$.
Give these vectors the orthonormal inner product; completion is the actual
separable Hilbert space

\[
 H=\bigoplus_{i=1}^7\ell^2(\Lambda).
\]

For $k r_i=r_j a$, $a\in A$, the actual actions are

\[
 u_k|i,\lambda\rangle=
  \frac{\mu(k,r_i)}{\mu(r_j,a)}\sigma(a)\omega(\delta(a),\lambda)
      |j,\delta(a)\lambda\rangle,
 \qquad |i,\lambda\rangle v_b=\omega(\lambda,b)|i,\lambda b\rangle.
\]

All coefficients have modulus one; each action permutes the orthonormal
basis. The program computes these scalar phases as exact elements of
$\mathbb Q/\mathbb Z$, rather than floating approximations. Left
multiplication has multiplier $\mu$, and the two actions commute by the
$\omega$ cocycle identity. For the source convention
$\rho(b)\xi=\xi v_b^*$, retain

\[
 v_b^*=\omega(b^{-1},b)^{-1}v_{b^{-1}},\qquad
 \rho(b)\rho(c)=\overline{\omega(b,c)}\rho(bc).
\]

Normality and dimensions can be reconstructed without a rigidity theorem.
The diagonal unitary
$T|i,\lambda\rangle=f(r_i)h(\lambda)|i,\lambda\rangle$
identifies the actions with the untwisted permutation model, with scalar
factors $f(k)$ and $h(b)$ at the endpoints. Indeed the displayed left
phase reduces to
$f(k)f(r_i)h(\lambda)/(f(r_j)h(\delta(a)\lambda))$.
This is exactly the normal factor isomorphism
$u_k\mapsto f(k)\lambda_k$, and similarly for $N$.

The right $\Lambda$ action is free, with one orbit for each $i$. The
left $\Gamma$ action is also free: fixing $(i,\lambda)$ requires
$\delta(a)\lambda=\lambda$, hence $a=e$ and $k=e$.
Its orbits are indexed by $\lambda^{-1}B\in\Lambda/B$, because left
transport changes $\lambda$ by an element of $B$, and every such change
is realized by $\delta^{-1}$. Thus each endpoint decomposes $H$ into
seven twisted regular modules. The actions extend normally to $M$ and
$N$, commute, and are unital. With the ordinary factor trace and
**unnormalized matrix trace**, each regular module has dimension 1, so

\[
 \dim_M H=7,\qquad \dim H_N=7.
\]

This identifies the constructed completion with the elementary Connes-product
model $E(A,B,\delta,\sigma)$: the finite-index conditional expectation
has $E_A(u_{r_i}^*u_{r_j})=\delta_{ij}1$, so its relative-product inner
product is precisely the orthonormal one above. Its complex Hilbert dimension
is infinite, not 7. No claim of irreducibility or mutual-commutant endpoint
actions is made.

## 5. Hostile controls, exact bounds, and residuals

The subgroup trap $E_{21}(1)$ lies in $B$ but not $A$; its conjugate
has entry $21=1/2$. An extension of $\delta$ to all integral endpoint
matrices must therefore be rejected. $E_{12}(1)$ distinguishes the opposite
membership direction. For $a=E_{23}(1)$, $b=E_{31}(2)$, both in $A$,
the projective ratio has phase $1/7$, whereas replacing the quotient by a
product gives $6/7$. The trivial fibre representation $\sigma=1$ fails
the declared ratio as well. These are explicit multiplier falsifiers.

The finite certificate checks 4394 endpoint-cocycle triples on identity plus
twelve signed transvections; 169 subgroup-isomorphism and projective-ratio
pairs; and 4732 instances each of the left projective identity, commuting
actions and right-adjoint multiplier. The bounded instances support the
formula implementation. The cancellation, conjugation, orbit and gauge
arguments above prove the general elementary construction. Changing the
group, receiver, coefficient, sign, trace or cocycle authority requires a new
guarded packet; these tests give no property $T$ producer for changed groups.

Residuals retained:

- `T347-moment-floer`: source's Floer involution criterion, tame analytic
  foundations, disc operations and $m_0=0$ have not been reconstructed.
- `T347-moment-categorical-receiver`: no same-carrier comparison or native
  categorical/Floer functor reaches the standing Kähler receiver.
- `T347-lattice-nontrivial-twist`: no nonzero cocycle cohomology class is
  supplied; both endpoint twists and the ratio are explicit coboundaries.
- `T347-lattice-exhaustion`: arbitrary correspondences have not been
  classified, nor finite sums/summands independently exhausted.
- `T347-lattice-globalization`: no incidence-compatible building chain map,
  measurable boundary map, apartment overlap/opposition coherence, or new
  arithmeticity/rigidity theorem is constructed. The native subgroup graph
  and normal bimodule do not erase those standing gates.

## 6. Pinned provenance and execution

The moment source is the read-only
`../poly-assist/sources/arxiv/2609.12033/source/main.tex`, SHA-256
`3a562880003f1b777e6e3ce65ee3383e437b9f57dadf769652c72a04322f0f84`.
Relevant spans: 286–301 (generator/cotangent convention), 323–338 (signed
moment definition), 369–420 (groupoid formulas and multiplicativity),
450–454 (source's Floer argument), and 524–541 (cotangent form).
The conditioned lead was
`literature/october-2026-high-value/mechanisms/batch-0001-searchable-a-v1.jsonl:1`.
The source theorem remains source-scoped; only the explicit $S^1/S^2$
specialization is reconstructed here.

The lattice source is the read-only raw clone under
`/home/ogi-agent/github/openai/math/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/build/sections/`:

| File | SHA-256 | Used scope |
|---|---|---|
| `00-introduction.tex` | `90005d235790d74e407a1cef54f8a0f3a42cbd016cbec8d03c3484798973aaf8` | class guards, scalar ratio, model and elementary dimensions |
| `00-models.tex` | `81d41103463e1bc697f21bddd3ed2559908d39bc741cb3e5c35bd8b57879aec9` | whole 206-line elementary-model argument |
| `01-setup.tex` | `2fb4e18601c6207eeb68ca7ad2e2787ec34bbe61c11cc18b7a86519725969a44` | first 150 lines, right-adjoint and absorption conventions only |

The lead was
`literature/october-2026-high-value/readings/batch-0169-searchable-u-v1.jsonl:3`.
No raw mirror bytes were changed, source programs run, or global arithmetic
proof read as an established local theorem. Local executable and evidence:
`apoly/theory347_actions.py`, `tests/test_theory347_actions.py`, and
`theory347-actions-evidence.json`. Test receipt and exact certificate are in
the evidence file. Root review is the publication boundary.
