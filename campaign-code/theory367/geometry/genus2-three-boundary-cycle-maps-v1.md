# Three further literal codimension-two cycles on the unmarked genus-two Jacobian

Author advisory; root adjudication and an independent skeptic are required.
Automatic promotions are zero. The constructor was frozen in
constructor-choice-v1.json after the root gate and the exact primary spans.

Fix the same receiver as Theory366: the rigidified fine compactified universal
Jacobian \(\overline J_2(\sigma)\), \(\sigma=0,\chi=-1\), over the complex
unmarked stack \(\overline{\mathcal M}_2\). It has dimension five. Work in
rational Chow groups of this Deligne--Mumford stack. The marked receiver
\(\overline J_{2,1}\) has dimension six and is a different problem.
The source's degree convention is \(d=\chi+g-1=0\).

The exact primary stratification in
sources/jacobian-universal-345-472.tex identifies each relative toroidal
stratum by a stable graph \(\Gamma\), a connected spanning subgraph \(G\),
and the *actual* PT-assignment \(\underline d\). Its normalization map is
a principal torus of dimension \(b_1(G)\) over the corresponding product
of normalization Jacobians. Component counts are graph complexities.
The new construction uses this source-scoped moduli foundation, then gives
the sheaves and cycle maps explicitly. It does not infer Chow independence
from an Euler characteristic.

## The rational curve with two self-nodes

Let \(\Gamma_A\) have one genus-zero vertex and two loops. On its ordered
cover \(S_A=\mathcal M_{0,4}\), identify the first two marked points and
the last two marked points of the universal \(\mathbb P^1\).
For \((\lambda,\mu)\in\mathbb G_m^2\), glue \(\mathcal O_{\mathbb P^1}\)
across the two pairs with these gluing scalars. More explicitly, take
the kernel of the two evaluation differences on the finite normalization
pushforward. It is an invertible sheaf on the nodal curve, of total
degree zero, with
\[
\chi(\mathcal O_{\mathbb P^1})-2=1-2=-1.
\]
The kernel definition is invariant under changing a trivialization;
ordered coordinates are a chart for the torus bundle, not a claim that
every relative torus bundle is globally a product.

There is one normalization component, so the unique stable locally free
multidegree is zero. The graph has exactly one spanning tree (the empty
edge set). Hence the compactified Jacobian of this graph has one
irreducible component. The finite graph automorphism group exchanges the
node pairs and inverts their gluing coordinates upon branch reversal.
It preserves the full locally free stratum. Passing to that quotient
therefore gives an actual locally closed substack
\[
J_A^\circ\longrightarrow\overline J_2.
\]
It has dimension \(1+2=3\). Its closure defines
\(Z_A=[\overline{J_A^\circ}]\in CH^2(\overline J_2)_{\mathbb Q}\).
Taking the closure in the proper receiver supplies the proper cycle;
the open gluing map itself is not asserted proper.

## An elliptic component joined to a rational self-node

Let \(\Gamma_B\) have a genus-one vertex and a genus-zero vertex, a
separating edge between them, and a loop on the genus-zero vertex.
The ordered base is
\(S_B=\mathcal M_{1,1}\times\mathcal M_{0,3}\), of dimension one.
Its graph complexity is one: the separating edge is the sole spanning
tree, and a loop never belongs to a spanning tree. The source PT-assignment
thus selects one locally free stable multidegree
\((d_E,d_R)\), with \(d_E+d_R=0\). Retain that PT label. No unverified
numerical tuple is substituted for it.

Take \(L_E\in\operatorname{Pic}^{d_E}(E)\) and
\(L_R=\mathcal O_{\mathbb P^1}(d_R)\). Normalize at the separating
section and glue by its evaluation quotient, as in the inherited
separating-node construction. Glue the remaining two rational branches
with a nonzero scalar \(\lambda\). The result is the kernel of the two
node evaluation quotients in
\(\nu_*(L_E\oplus L_R)\). Since both quotients have length one,
\[
\chi(F)=d_E+(d_R+1)-2=d_E+d_R-1=-1.
\]
Only the loop scalar survives after rescaling the normalization line
bundles; the separating gluing scalar is removed by their relative
rescaling. This gives the actual relative locally free toroidal stratum,
a \(\mathbb G_m\)-bundle over \(\operatorname{Pic}^{d_E}(E)\).
Its dimension is \(1+1+1=3\). Branch reversal acts by inversion on its
torus coordinate and preserves the whole stratum. Its quotient closure
defines
\[
Z_B=[\overline{J_B^\circ}]\in CH^2(\overline J_2)_{\mathbb Q}.
\]
This map is operationally specified by the unique PT label rather than
a guessed chamber. A compiler requesting a numeric degree tuple must
still resolve the cited PT definition; the cycle exists and is uniquely
specified in this already fixed moduli receiver.

## The non-locally-free stratum over the irreducible nodal divisor

On the ordered cover \(S_N=\mathcal M_{1,2}\), let \(E\) have marked
points \(p,q\), and identify them to form an irreducible genus-two nodal
curve \(X\). For \(L\in\operatorname{Pic}^{-1}(E)\), set
\[
F=\nu_*L,\qquad \nu:E\longrightarrow X.
\]
This sheaf is rank-one torsion-free and non-locally-free at the node.
Finite pushforward preserves its Euler characteristic:
\(\chi(F)=\chi(L)=-1\). Its endomorphisms are scalars, and the
irreducible receiver has no proper connected union of components on
which a separate multidegree inequality could fail. In the pinned
PT stratification it is precisely the stratum obtained by deleting the
loop: its normalization degree is \(d-1=-1\), as required by
\(d-|E(\Gamma)\setminus E(G)|\).

Exchange of \(p,q\) preserves \(\nu_*L\), so this map descends to the
unordered nodal divisor. The relative Picard torsor has dimension one;
the base has dimension two. Thus its quotient closure defines the
actual third class
\[
Z_N=[\overline{\nu_*\operatorname{Pic}^{-1}(E)}]
       \in CH^2(\overline J_2)_{\mathbb Q}.
\]
The exact primary span sources/jacobian-universal-534-676.tex explicitly
contains this codimension-one toroidal stratum over the nodal divisor
and the two codimension-two stable graphs above.

## A useful failed mixed-cycle shortcut

The inherited generic separating fibre is \(E_1\times E_2\) over the
two-dimensional ordered base \(\mathcal M_{1,1}^2\). Suppose one tries
to replace its missing mixed degree-two invariant by the graph of an
isogeny \(E_1\to E_2\). A specified-degree isogeny occurs over a modular
curve, of dimension one. Its relative graph has fibre dimension one.
The total graph cycle therefore has dimension two, hence codimension
three in the five-dimensional unmarked receiver. It cannot be added to
a codimension-two list without an explicitly supplied degree-changing
correspondence. Allowing all isogeny degrees gives a countable collection,
not an algebraic family filling the two-dimensional base.

The new three cycles, together with the two inherited literal candidate
cycles, give five actual candidate maps to the correct unmarked
receiver. No rank-five span, nonzero class, independence, six-element
basis, marked rank-fifteen answer, integral stack descent, or standing
Hodge target map is claimed. Localization relations and global pairings
can kill or identify closures; these are the decisive remaining operands.
The deterministic graph/Euler/dimension checker is
check_genus2_cycles_v1.py with receipt genus2-cycle-check-receipt-v1.json.
It verifies those finite arithmetic guards, not the imported existence
theorems for the moduli stack or a Chow basis.
