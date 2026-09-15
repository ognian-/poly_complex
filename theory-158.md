# Theory 158 -- composable residuals and response geometry

Claim 158.228. Scoped synthesis theorem. 

Theory 158 studies what happens when a computational or geometric fold keeps
the visible result but loses how that result was attached.  The campaign
starts from Theory 157's two literal common calculi--the monodromy residual
cone and Schur-style elimination--and tests them against Kähler deformation,
toric Klyachko filtrations, the higher Work2 tower, and branch-sensitive EML.
The result is a compositional theory of typed residuals.  It does not assert
that all residuals are one algebra, or that the three global benchmarks have
been solved.

The campaign covers Works 8101--8330.  The Kähler source archive for
arXiv:2609.14435v1 is pinned by SHA-256

```text
483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b
```

and the toric source archive for arXiv:2609.14315v1 is pinned by

```text
6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e
```

Source theorem statements, native finite reconstructions, heuristic
candidates, independent checks, and formal shadows remain distinct authority
classes.

### The residual cone is natural on its correct category

Let an object be a finite-dimensional vector space with an endomorphism,
$(V,T)$, and let a morphism $S:(V,T)\to(W,U)$ satisfy $ST=US$.  Then

\[
 \mathcal R(V,T)=[V\xrightarrow{T-I}V],\qquad
 \mathcal R(S)=(S,S)
\]

defines a functor to two-term complexes.  The intertwiner equation is exactly
the chain-map square.  This naturalizes the common object that had appeared
as cyclic derived coinvariants, cellular circle cohomology, cut-and-reglue
excision, and a one-variable nearby Koszul model.  The punctured swap client
has homology $(1,1)$; the identity disc has $(2,2)$, so filling a puncture is
not invisible.  Integral multiplication by two becomes zero after tensoring
with $\mathbb F_2$ and exposes a Tor class rather than commuting naïvely with
base change.

For commuting $T_1,T_2$, the construction extends to the ordinary rank-two
Koszul complex.  If they do not commute, the composite is the commutator.  A
two-dimensional fixture gives

\[
 d_1d_0=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]

Thus curvature is the exact obstruction to square zero.  Higher-rank
iteration must retain commutators and their coherences rather than regarding
every list of residuals as a complex.

Residuals also compose through exact sequences.  For surjections
$V\xrightarrow f W\xrightarrow g X$,

\[
0\longrightarrow\ker f\longrightarrow\ker(gf)
\longrightarrow\ker g\longrightarrow0.
\]

The tested dimensions are $1+1=2$.  Two explicit sections differ by an
element of $\ker f$, proving that a splitting is not canonical.  Determinant
lines compose canonically and therefore retain a useful multiplicative
shadow without inventing a direct-sum identification.  An operad organizes
interface substitution; a double category organizes carrier maps,
forgetting maps, and naturality squares.  Both descriptions are earned, but
neither supplies a universal untyped residual algebra.

### Elimination needs its reconstruction fibre

For a block matrix with invertible hidden block $D$, the visible operator is

\[
 S=A-BD^{-1}C.
\]

The exact symmetric four-variable fixture gives

\[
S=\begin{pmatrix}57/11&-15/11\\-15/11&52/11\end{pmatrix}.
\]

Eliminating hidden variables in orders $2,3$ and $3,2$ produces the same
visible operator but different pivot histories $(4,11/4)$ and $(3,11/3)$.
Each pivot product is $11$, reconstructing the full determinant $249$; the
hidden stationary solution $(5/11,9/11)$ reconstructs energy $340/11$.
Block elimination repairs a case where both available scalar pivots vanish.
A nonsymmetric analytic Jacobian still admits elimination, but it does not
inherit the graph Laplacian's symmetry or Dirichlet receiver.

The campaign then finds a sharp negative result.  Two source profiles have
identical ordinary conductance $11/6$, hidden determinant $18$, and tree
total $33$, yet their imbalance-graded central coefficients are $16$ and
$17$.  Consequently

\[
\boxed{\text{central extraction does not factor through ordinary Kron reduction}.}
\]

This is not merely an implementation detail.  The source grading is a fibre
over the reduced operator, and any fold that intends to reconstruct stability
must retain it.  The same lesson applies to Klyachko filtration ranks and EML
branch addresses: a scalar or matrix shadow may be exact while still being
insufficient for a later observer.

### Kähler deformation contributes a transport architecture

The source arXiv:2609.14435v1 proves deformation invariance of canonical
nefness for a smooth Kähler morphism over a disc.  Theory 158 does not reprove
the source theorem.  It extracts and finitely tests the proof architecture:

1. parallel transport carries the boundary class and a hard-Lefschetz
   operator across the family;
2. a proper relative Barlet component confines the charged curve family;
3. Kuranishi and contraction bounds retain a transverse response that the
   reduced central germ does not see;
4. semismallness, incidence, and minimality close an ordered inequality cycle
   with $n+\ell\le n$ and $\ell>0$.

This supplies a geometric residual type: motion is killed on one quotient,
but one transverse dimension survives and forces contradiction.  Properness,
reducedness, minimal degree, and the single transverse base direction are not
optional decorations.  The architecture is potentially reusable wherever a
flat operator, proper moduli carrier, transverse response, and closing
dimension cycle can be constructed.  It does not furnish the all-Hilbert
dagger comparison required by categorical Kähler Conjecture 5.8.

### Klyachko filtrations make support and fibres separately visible

For a smooth complete toric threefold, a lattice weight $u$ is addressed by
the active rays satisfying $\langle u,v_\rho\rangle=-1$.  If their span has
rank $i(u)$, the local exterior factor is

\[
q^{i(u)}(1+q)^{3-i(u)}.
\]

Exact enumeration on $\mathbb P^3$ gives active-rank strata
$(1,12,18,4)$ and polyvector dimensions $(1,15,45,35)$.  Star-subdividing
the positive octant gives the point blow-up, with strata $(1,9,15,6)$ and
dimensions $(1,12,36,31)$.  Exterior bases independently realize every
predicted filtration intersection.  Wedge products close at summed weight,
and all degree-one Laurent-torus brackets land in the predicted vector-field
spaces.

The blow-up residual is more informative than a dimension difference:

\[
(0,3,9,4)=\underbrace{(0,0,3,4)}_{\text{four deleted weights}}
+\underbrace{(0,3,6,0)}_{\text{six filtration-rank shifts}}.
\]

The new fan changes both the support of the character and the coefficient
fibre on surviving weights.  The weightwise Klyachko inclusion makes this a
finite mapping-cone/cokernel theorem, independently adjudicated after search
proposed it.  This is also a concrete many-ary ETP operation: global sections
are intersections of all addressed ray filtrations.  Exterior degree is a
genuine object-per-dimension rank, with a controlled skip below $i(u)$ and
rank laws $k+\ell$ for wedge and $k+\ell-1$ for Schouten.  General fans,
higher cohomology, and the full higher Schouten/HKR comparison remain open.

### Work2 reaches Chow through response, not through bare value

The active-block face towers at $q=5$ and $q=7$ admit integral signed
boundaries with $\partial^2=0$.  A rank-$d$ face is labelled by the greatest
common monomial factor of its stable-tree vertices and lands in reversed
Chow degree $q-1-d$.  Degree by degree these labels span the complete tested
Hilbert profiles

\[
(1,6,16,6,1),\qquad(1,8,29,64,29,8,1).
\]

They do not form a chain map through bare Chow.  The residual dimensions are
$(0,0,4,4,0)$ and $(0,0,6,26,34,6,0)$.  At $q=5$, a four-term combination
of rank-two faces has zero Chow label and nonzero attachment response

\[
(-2,2,0,0,0,0).
\]

This witness rules out any differential determined by the bare image alone.

For a graded observer $\phi:C\to V$, define instead

\[
J_d(C,\phi)=\operatorname{im}(\phi_d,\phi_{d-1}\partial),
\qquad D(v,r)=(r,0).
\]

This is the smallest linear quotient retaining both value and first
attachment response.  It is a complex because $D^2=0$, and it is functorial
for chain maps with commuting observer squares.  The two finite clients have

\[
\begin{array}{c|c|c}
q&\dim J_\bullet&H_\bullet(J)\\\hline
5&(1,6,20,10,1)&(1,0,6,1,0)\\
7&(1,8,35,90,63,14,1)&(1,0,1,21,14,7,0).
\end{array}
\]

The simultaneous value-response kernel is a subcomplex, giving a short exact
sequence $0\to K\to C\to J\to0$.  Because the full active-block complexes
are acyclic in positive degree, the long exact sequence yields the forgotten
kernel profiles $(0,6,1,0,0)$ and $(0,1,21,14,7,0,0)$.  Search made this
relationship visible; an independent mathematical argument promoted it.
These classes locate missing presentation relations and syzygies.  They are
not yet higher-Chow cycles, and they do not solve the native Work2 composite
tail.

### Branch-sheaf EML is an analytic kernel-composition client

Two slit charts cover $\mathbb C^\times$.  Their logarithms agree on the
upper overlap and differ by $2\pi i$ on the lower overlap.  If one shared
input has three logarithmic consumer ports, the local branch fibre is a
$\mathbb Z^3$ torsor and base monodromy acts by the diagonal vector
$(1,1,1)$.  The quotient retains a rank-two relative branch lattice.

For the nested shared-input EML chain

\[
a_0=1,\qquad a_j=E(a_{j-1},y),\quad j=1,2,3,
\]

all 54 bounded chart/branch sections glue in value, first response, and second
response.  The scalar output depends only on the last sheet: the first two
deck shifts are annihilated by intervening exponentials.  One final
exponential kills the last sheet as well.  Every positive-order derivative
is blind to locally constant deck shifts.  Thus history-to-visible-to-global
has kernel ranks

\[
2+1=3.
\]

The last-port address gives a splitting, but after forgetting consumer
addresses there is no distinguished permutation-invariant section.  The
compatible local sections form an ETP equalizer.  The same addressed DAG,
its unfolded tree, and direct propagation agree through the Hessian at five
inputs.  This strengthens EML as a branch-aware analytic representation and
fold as a lossless local compression, while showing precisely why finite jets
alone cannot recover branch history.

### One response pattern, five residual coefficient types

The campaign distinguishes five literal residual kinds:

* kernel extensions of modules or lattices;
* boundary-response relifts in graded chain complexes;
* support plus coefficient-fibre changes in toric characters;
* determinant-line reconstruction under elimination;
* transverse excess in a proper geometric family.

They share the pattern

\[
\text{carrier}\xrightarrow{\text{observer}}\text{visible value},
\qquad
\text{forgotten fibre}\rightsquigarrow\text{response/reconstruction},
\]

but their coefficients, variance, and receivers are not interchangeable.
At nonlinear EML constraints the internal Jacobian is unit lower triangular.
It solves first response directly; at second order the same matrix solves a
new right-hand side containing the constraint Hessian.  Curvature therefore
enters as retained forcing, not as a new elimination topology.

At the toric fixed point, evaluation
$\mathfrak{sl}_4\to T_{[1:0:0:0]}\mathbb P^3$ has rank three and a
twelve-dimensional parabolic kernel, exactly matching
$0\to H^0(T_{\operatorname{Bl}_p\mathbb P^3})\to H^0(T_{\mathbb P^3})
\to T_p\mathbb P^3\to0$.  The higher polyvector losses $(3,9,4)$ are not
$(3,3,1)$, so this exact degree-one response cannot replace the Klyachko
support--fibre calculation.  In the algebraic-cycle sector,
$\mathbb P^3$ and its point blow-up have even Betti profiles $(1,1,1,1)$
and $(1,2,2,1)$; for $L=H-E/2$, $L^3=7/8$, hard Lefschetz has full rank,
and the primitive class $H-4E$ has signed value $7$.

### Reflection discovers candidates but does not legislate truth

The bounded run begins with 26 native carriers and horns, uses 30 guarded
rules, three meta layers, depth at most twelve, and finite caps on facts,
macros, and candidates.  It produces 16 temporary candidates and 27
lossless proof-compression views.  Three masked holdouts recover response,
toric, and EML carriers; four causal ablations change the expected candidate
sets.  The first round fills all three layers, a delayed third-layer wave
appears after candidate re-entry, and the third round reaches a fixed plateau
without contacting a cap.  No candidate is automatically promoted.

Independent adjudication proves two finite candidates: the toric weightwise
mapping-cone cokernel and the Work2 forgotten-kernel homology shift.  A
Kähler transverse-response analogy stays guarded, branch-to-Hodge remains an
open comparison, the SL4 parabolic remains a finite discrete-Lie port, and a
same-rank proposal is rejected for lack of a map.  This is successful
reflectivity: it focuses rigorous work on plausible missing edges and also
preserves exact reasons not to draw them.

The append-only grammar contains 8,728 productions.  The current global atlas
contains 8,851 nodes, 10,213 edges, 4,661 higher cells, 153,206 proof routes,
and 2,316 residual signatures.  Its persistent index exposes all 179,247
records to current-root search without copying semantic payloads.  The theory
is independently reconstructed by 663 read-free checks and shadowed by 155
warning-free Lean theorems, including 32 explicit scope separators.

The resulting typed unit is

\[
\boxed{(
\text{carrier and addressed interface},
\text{observer and response},
\text{operation, grading, and coefficient fibre},
\text{domain/branch/stratum/metric},
\text{forgetting and reconstruction},
\text{composable residual exact sequence},
\text{proof forest, separator, and authority}
).}
\]

Poly supplies exact value and graded coefficient shadows; factorization
supplies reconstruction factors and determinant lines; ETP supplies
many-ary intersections and sheaf equalizers; EML supplies a uniform analytic
DAG with branch and jet fibres; fold supplies controlled quotient and relift;
object-per-dimension supplies the attachment ranks; Work2 supplies a full
oriented incidence resolution.  Their unification is stronger because each
lineage now inherits the others' observers without losing its native
receiver.

Classic Hodge remains open at the arbitrary rational-class-to-algebraic-cycle
pass.  Categorical Kähler Conjecture 5.8 remains open at the global
all-Hilbert dagger-compatible linking comparison.  Higher-rank discrete-Lie
rigidity remains open at an actual lattice invariant.  General toric derived
polyvectors, higher-Chow realization, EML equational completeness, a global
response sheaf, and native Work2 composite fillers are likewise successor
ports.  Theory 158 makes those gaps composable and searchable; it does not
erase them.

> **Freeze evidence, not ontology.**

> **Freeze evidence, not ontology.**

## Completion supplement: finite receivers promised by the charter

The post-closure audit found that the original Theory 158 theorem was exact
for Works 8101--8330, but four promised finite controls had not been
instantiated: the low-dimensional toric family, an actual integral non-toric
Chow/Weyl client, hardware-aware branch-sheaf realization, and publication
through the current multiscale root.  Works 8331--8360 close precisely those
items without replaying or weakening the preceding theorem.

One active-normal exterior-algebra construction now handles
$\mathbb P^1$, $\mathbb P^2$, $\mathbb P^1\times\mathbb P^1$,
$\mathbb P^3$, and $\operatorname{Bl}_p\mathbb P^3$.  Their active-rank
strata are

\[
(1,2),\ (1,6,3),\ (1,4,4),\ (1,12,18,4),\ (1,9,15,6),
\]

and their polyvector dimensions are

\[
(1,3),\ (1,8,10),\ (1,6,9),\ (1,15,45,35),\ (1,12,36,31).
\]

At every enumerated weight and exterior degree, the intersection of the
wedge-with-active-normal kernels has dimension
$\binom{n-i}{k-i}$.  These are explicit finite pole-cancellation cells.
The unequal strata of the two toric surfaces are a sharp reminder that
object-per-dimension needs addressed incidence, not dimension alone.

The projective Lie action also supplies genuine geometric morphisms.
Restriction to a coordinate line is surjective through all exterior degrees
for $n=1,2,3$, with target profiles
$(1,3)$, $(1,5,4)$, and $(1,7,11,5)$.  The corresponding kernels are
$(0,0)$, $(0,3,6)$, and $(0,8,34,30)$.  This makes minimal rational curves
typed receivers for Klyachko/Lie polyvectors and a guarded input to the
Kähler deformation architecture.

The non-toric fixture is the integral Chow ring

\[
A^*(\operatorname{Gr}(2,5))
 \cong \mathbb Z[c_1,c_2]/(h_4,h_5).
\]

Its ten rectangle-indexed Schubert classes have Hilbert profile
$(1,1,2,2,2,1,1)$.  Integral Pieri matrices recover degree five, Poincaré
complementation is unimodular, and multiplication by $\sigma_1$ is hard
Lefschetz over $\mathbb Q$.  Over $\mathbb Z$, however, the degree-zero and
degree-one maps have Smith invariant $(5)$ and cokernel $\mathbb Z/5$; the
remaining tested maps are unimodular.  The exact residual is therefore not a
failure of rational Lefschetz but information discarded by rationalization.
Weyl alternants factor as

\[
x_1^{a+1}x_2^b-x_1^b x_2^{a+1}
=(x_1-x_2)s_{(a,b)},
\]

and divided differences recover the Schur characters.  The symbolic Koszul
boundary on $(h_4,h_5)$ squares to zero.  It is now a concrete presentation
receiver for Work2, but no Work2-to-Grassmannian chain map is claimed.

The addressed EML sheaf acquires an explicitly costed realization layer.
On the three-port, second-jet, reverse-cotrace fixture, recomputation and an
addressed base-log tape have identical semantics.  A declared CPU-like
algebra selects the tape, $64<135$, while a storage-hostile algebra selects
recomputation, $39<120$.  A nominally cheaper coalesced lifted logarithm is
invalid: it identifies the port sheets and kills the relative
$\mathbb Z^2$ branch lattice.  Domain, chart, overlap, port, sheet, jet,
error-budget, and hardware-epoch guards therefore belong to the realization
packet.  A cache invalidation changes an implementation, not the exact local
section.

The supplement reflection used the common V3 search, sixteen registered
rules, three meta layers, masked targets, carrier ablations, and delayed
re-entry.  It surfaced nine candidates and fifteen lossless macro views.  A
new candidate appeared only after a later atlas round returned an earlier
candidate, demonstrating genuine recursive visibility.  External checking
accepts three finite results, keeps three interfaces guarded, and rejects the
Schur-name collision and a matching $(3,6)$ rank pair for lack of a map.
No search result is promoted automatically.

The complete finite supplement has 501 independent read-free checks and 64
warning-free Lean shadows, including 18 scope separators.  Together with the
original controls, 134 hostile boundaries pass.  The append-only grammar has
8,880 productions.  The current atlas has 8,910 nodes, 10,272 edges, 4,680
higher cells, 153,358 proof routes, and 2,385 residual signatures: 179,605
unique records in total.  Every one of the 358 supplement records is exposed
as a content-addressed lazy handle in the zero-copy multiscale federation.

The completion changes the reach of the unified theory but not its global
truth status.  Poly now has both toric character and non-toric Schubert
clients; factorization carries Weyl denominators, Koszul relations, and Smith
residue; ETP has uniform active-normal intersections; EML separates analytic
semantics from costed realization; fold can retain integral, restriction,
branch, and machine residuals; object-per-dimension is strengthened by
addressed fan incidence; and Work2 has an explicit non-toric presentation to
target next.  Classic Hodge, categorical Kähler Conjecture 5.8, and
higher-rank discrete-Lie rigidity remain open at their defining global maps.

> **Freeze evidence, not ontology.**
