# Theory 71 — homotopy-transferred descent and root-impedance folds

Status: promoted scoped theory. Date: 2026-09-04.

## 1. A strict spine with independently guarded enrichments

Let `(W,S)` be a finite Coxeter system, `K` a finite labelled simplicial
complex, and `M_W(I)=Z[W^I]` the keep-or-kill diagram of minimal parabolic
representatives.  Theory 71 enriches the additive reconstruction of Theory
70 without turning its adjacent structures into one algebra.

The central packet is

\[
\mathfrak E(W,K)=
(B(K;M_W),\Delta,p,i,h,
 \{\Delta_a\},\{\mu_\tau\},\rho,G,\langle-,-\rangle,
 \mathcal P,\mathcal R,\Gamma).
\tag{71.1}
\]

Here `Delta` is the normalized coalgebra diagonal, `(p,i,h)` is an explicit
integral contraction, `Delta_a` are transferred operations when earned,
`mu_tau` ranges over separately typed products, `rho` is an action receipt,
`G` and the pairing are metric/cyclic receipts, `P` contains relative root
packets, `R` contains every residual, and `Gamma` contains side, domain,
normalization, support, equivariance, realization, and positivity guards.

The theorem is that these components form a compatible fibre product of
certificate spaces over a strict coalgebraic spine.  It is not a claim that
every component exists automatically.

## 2. Coxeter labels give a reduced coalgebra, not a stalk algebra

Each retained label is group-like:

\[
\Delta(e_w)=e_w\otimes e_w.
\tag{71.2}
\]

A parabolic structure map either fixes `e_w` or kills it, hence commutes with
(71.2).  It cannot preserve the stalkwise counit when it kills a label, so
the natural diagram is coassociative and noncounital.  Finite duals have
pointwise multiplication; this is not Coxeter group convolution.

On normalized strict face chains the support-aware Alexander--Whitney map is

\[
\Delta[w;I_0<\cdots<I_q]
=\sum_r [w;I_0<\cdots<I_r]\otimes
[p_{I_0I_r}(w);I_r<\cdots<I_q],
\tag{71.3}
\]

with a summand omitted exactly when its propagated label is killed.  It is a
strict chain map and strictly coassociative.  The campaign checked 510 bar
generators across type `A`, type `B`, and dihedral fixtures.

## 3. Descent blocks are relative dg coalgebras

For a right descent set `D`, let `A_D` be the subcomplex of face chains whose
first face meets `D`.  Alexander--Whitney splitting makes it a coideal,

\[
\Delta(A_D)\subseteq A_D\otimes C+C\otimes A_D,
\tag{71.4}
\]

so the diagonal descends to `Q_D=C/A_D`.  The exact descent factorization is
therefore coalgebraic:

\[
B(K;M_W)\cong
\bigoplus_{D\subseteq S}\mathbb Z[F_D]\otimes Q_D(K),
\qquad F_D=\{w:\operatorname{Des}_R(w)=D\}.
\tag{71.5}
\]

Its colour law is `D -> (D,D)`, not union.  The relative-cone and closure
folds are integral SDRs on these blocks.  Their inclusions and projections
are coalgebra maps; the transferred binary diagonal is strict and the first
higher coproduct vanishes.  In the closure fold, `hi=0` makes all positive
transfer trees vanish.  This strictness is a property of the chosen folds,
not of arbitrary contractions.

## 4. Homotopy transfer makes lost associativity into a cell

For a general contraction, the exact transfer engine gives

\[
\Delta_2=(p\otimes p)\Delta i
\tag{71.6}
\]

and, with the Koszul sign,

\[
\Delta_3=p^{\otimes3}
\bigl((\Delta h\otimes1)\Delta-(1\otimes\Delta h)\Delta\bigr)i.
\tag{71.7}
\]

The first Stasheff identity is

\[
\operatorname{Assoc}(\Delta_2)+d\Delta_3+\Delta_3d=0.
\tag{71.8}
\]

Thus the `K_3` interval is occupied by a nonzero filler in a hostile
noncoalgebraic cancellation and factors through a point for the strict
descent fold.  At arity four the five binary bracketings form the `K_4`
pentagon; all five agree in the strict fixture.  No generic `Delta_4` is
inferred from that combinatorial boundary.

## 5. Four multiplications remain four

The nearby products have distinct contracts.

1. Pointwise multiplication is dual to the group-like label diagonal.
2. Support semilattice multiplication sends `(D,E)` to `D union E` and
   allows overlap.
3. The Hochster--Baskakov product is a signed join, zero unless supports are
   disjoint and their union is a face.
4. Coxeter convolution sends `(u,v)` to `uv`; its output descent is neither
   the union nor a function of the two input descent sets.

The complement-position gauge supplies the exact integral Hochster sign.
Naive join signs disagree in 810 checked cases.  Coxeter multiplication
produces 2,505 descent-union mismatches and 84 ambiguous input-colour pairs
in the bounded systems.

Solomon's descent algebra supplies the correct positive aggregation.  In its
`x_I` basis the structure constants are nonnegative and associative.  At the
colour level this is a weighted ternary incidence

\[
(D,E;F,N_{DE}^{F}),
\tag{71.9}
\]

not a binary law `D*E=F`.  Minimal representatives are not closed, and both
zero-truncated and minimal-quotient candidate products can fail
associativity.  The additive descent split is therefore not monoidal for
Coxeter convolution; (71.9) retains its exact obstruction.

## 6. Actions, metrics, and cyclicity are certificate axes

Right up/down 0-Hecke operators satisfy their relations, but the natural
parabolic diagram for the left action uses minimal-coset quotient maps.  The
keep-or-kill diagram fails 814 action squares.  A transfer tree is equivariant
only when the action commutes with the differential and source operation and
when `p`, `i`, and `h` all intertwine.  The proof is induction over transfer
trees.  A hostile tetrahedral fixture with equivariant `p` but non-equivariant
`i,h` makes even `Delta_2` fail equivariance.

Metric transfer is similarly explicit.  Pullback makes `i` isometric, but a
unit Gram matrix need not make `p=i^dagger`.  In the adapted split frame
`[im(i),ker(p)]`, an exact Gram receipt does.  Pointwise multiplication is
cyclic for its Euclidean pairing.  Group convolution instead uses the
inverse pairing `delta_(uv=e)`, which is cyclic but generally indefinite;
its Solomon restriction can be degenerate.

Higher, equivariant, metric, and cyclic structures consequently form a fibre
product of four certificate spaces.  Finite overlap gluing applies to each
decoration separately.  No certificate implies another.

## 7. The common higher syntax is typed planar substitution

Homotopy-transfer trees, EML expressions, ETP substitutions, and Work2
histories share ordered ports, arity, boundary, and planar grafting.  Their
semantic cells remain different.  At arity three, two EML bracketings differ
by `e` at the test point; a Coxeter ETP braid has equal folded endpoints; and
the corresponding Work2 histories have the same terminal state but distinct
intermediate paths.

A valid adapter therefore consists of a shape map plus a native evaluation
or proof morphism and its residual packet.  Branch and relift data, occurrence
addresses, and parented state histories are never reconstructed by tree
shape alone.

## 8. Object-per-dimension becomes object-per-arity/coherence

The correct multi-axis object is

\[
\boxed{O(D,a,q,r)},
\tag{71.10}
\]

where `D` is support colour, `a` is input arity, `q` is chain degree, and `r`
is coherence degree.  The two boundaries act separately:

\[
d:O(D,a,q,r)\to O(D,a,q-1,r),\qquad
\partial:O(D,a,q,r)\to O(D,a,q,r-1).
\tag{71.11}
\]

Operadic grafting sends arities `(a,b)` to `a+b-1` and adds chain/coherence
degrees, with the colour output supplied by the chosen typed operation.  In
particular `K_4` contains objects in coherence degrees zero, one, and two at
one arity.  Cell dimension organizes incidence; it does not name a universal
operation.

## 9. Non-type-A Cambrian covers carry relative root objects

Standard `c`-sorting words in `B2`--`B4` and `I2(5)`--`I2(10)` reproduce the
generalized Catalan counts and Narayana descent distributions.  Their covers
nevertheless have type- and orientation-sensitive Coxeter rank skips.

The invariant lift is the relative inversion packet

\[
P(u,v)=\operatorname{Inv}_R(v)\setminus\operatorname{Inv}_R(u),
\qquad |P(u,v)|=\ell(v)-\ell(u).
\tag{71.12}
\]

Reflection identities and depth multisets outlive the scalar jump and
endpoint descent colours.  Reversing the standard type-`B` Coxeter word can
change the jump spectrum while preserving Catalan and cover counts.

For every `m>=3`, alternating normal forms prove

\[
\operatorname{Sort}_{st}(I_2(m))=
\{e,t,s,st,sts,\ldots,w_0\}.
\tag{71.13}
\]

Its Hasse graph is an `(m+2)`-cycle.  One shortcut `t<w_0` has jump `m-1` and
carries all positive roots except the simple root already carried by `t`.
In type `B`, endpoint colours and jump can still collide while root-depth
packets differ, so no uniform scalar substitute is promoted.

## 10. Reflection discovered a metric fold that retains the packet

The enlarged atlas has 76 nodes, 125 adapters, 36 higher cells, 32 residual
species, and 48 guarded productions.  Four new sieves test Stasheff filling,
equivariance, metric/cyclic receipts, and carrier/colour legality while the
homological and holonomy sieves remain active.

Blind search saw twelve anonymous candidates and retained 1,534 proof paths
and 60 attack paths.  It uniquely prioritized a four-channel coincidence.
Only after ranking was frozen did reveal identify the dihedral root packet,
deleted weak chain, polynomial coefficient, and metric boundary response.
Search promoted nothing.

Clean-room reconstruction gives a new theorem.  Restore the deleted weak
chain between `t` and `w_0`.  Each weak cover adds one root `rho`; assign its
edge the formal resistance `X_rho`.  Exact Kron reduction gives

\[
\boxed{
Z_{P(t,w_0)}=\sum_{\rho\in P(t,w_0)}X_\rho.
}
\tag{71.14}
\]

The proof is repeated use of the two-edge Schur identity

\[
R_{\rm series}(a,b)=a+b.
\tag{71.15}
\]

Equivalently, a path has one weighted spanning tree and one
endpoint-separating forest per edge; their Kirchhoff ratio is (71.14).

This one polynomial coefficient has several compatible readings:

\[
\begin{array}{rcl}
X_\rho=1&\Rightarrow&Z_P=|P|=m-1,\\
X_\rho=T^{\operatorname{depth}(\rho)}&\Rightarrow&
Z_P=\sum_\rho T^{\operatorname{depth}(\rho)},\\
X_\rho>0&\Rightarrow&Z_P=\text{effective resistance},\\
M_P=\prod_\rho X_\rho&\Rightarrow&
\text{one squarefree prime factor per root}.
\end{array}
\tag{71.16}
\]

Thus a fold can preserve the information erased by its shortcut by moving it
into a richer coefficient object.  Poly/factorization records root support,
metric reduction preserves boundary Dirichlet energy, Cambrian incidence
supplies the packet, and fold supplies elimination.

## 11. The hostile boundary opens a network-valued frontier

The additive formula is exactly a series law.  Parallel paths give rational
effective resistance, dangling branches can be invisible at the boundary,
repeated variables require multiplicity coefficients, unit and depth
specializations lose root identity, and nonpositive weights lose the metric
interpretation.  The commutative sum/product also forget edge order.

Actual type-`B` controls make the boundary decisive.  A `B3` Cambrian cover
with jump six has two saturated weak paths and unit effective resistance
five.  A `B4` cover with jump ten has twelve paths and resistance `97/15`.
Consequently (71.14) does not extend to arbitrary Cambrian covers as a scalar
sum.

The failure suggests the right replacement:

\[
\boxed{
\text{retain the root-labelled electrical network and its full
Dirichlet-to-Neumann matrix}.}
\tag{71.17}
\]

Series impedance is then one chart.  Parallel composition, Schur-complement
order, Kirchhoff forest polynomials, and higher elimination coherence become
new cells rather than exceptions.

## 12. Consequences for the unified lineages

The poly complex now does more than evaluate a face sum: it can provide the
coefficient ring in which a fold stores its lost root data.  Factorization
separates squarefree root variables and supplies Kirchhoff forest
polynomials.  ETP and Work2 retain the law occurrence and elimination
history that commutative impedance forgets.  EML shares the same arity and
coherence carrier, while its analytic associators and branches remain native
coefficients.  The fold now has three compatible meanings:

- an integral chain SDR retaining `p,i,h`;
- an operadic transfer retaining higher Stasheff cells;
- a metric Schur fold retaining boundary response.

ETP supplies proof cells, EML supplies uniform analytic operation cells,
factorization supplies coefficient decompositions, object-per-arity supplies
the multi-axis address, and the global relation complex stores their exact
adapters and failed identifications.  Arrangement is therefore not merely a
container for operations: its incidence determines which information becomes
boundary-visible, which becomes higher coherence, and which must survive as
a residual coefficient.

## 13. Open frontier

The next high-impact campaign should develop **root-labelled
Dirichlet--Stasheff networks**.  It should:

1. replace the dihedral series path by bounded type-`B` and other Cambrian
   weak intervals and compute their root-labelled Dirichlet-to-Neumann
   matrices;
2. prove coherence for different Schur-elimination orders and identify its
   associahedral or graph-associahedral carrier;
3. compare matrix-tree and separating-forest polynomials with Hochster and
   Solomon support/fusion data;
4. test 0-Hecke equivariance on the quotient-action diagram using all five
   transfer intertwiners;
5. connect the network Laplacian to the existing Kähler spanning-tree chart,
   while retaining positivity, realization, and source-paper guards;
6. expose matrix-valued features to blind grammar search only after exact
   carrier and hostile controls are frozen.

Still open are a generic `Delta_4`, arbitrary equivariant/cyclic transfer,
classification of type-`B` root packets, a complete EML germ rewrite theory,
network reconstruction from boundary response, geometric angle/curvature
realizations, and the longer Kähler, condensed, and perfectoid comparison
frontiers.

> **Freeze evidence, not ontology.**
