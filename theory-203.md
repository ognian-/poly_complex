# Theory 203 -- Formal kernels and proof-aware discovery

Theory 203 comprises Works 19361--19616. Its purpose is selective formal
recovery: turn the most reusable algebraic cores of the recent atlas into
Lean theorems, preserve the distinction between proof and evidence, and make
those theorems available to later reflective search.

The campaign does not attempt to formalize every claim from Theories
168--202. It formalizes five stable kernels and installs an authority-safe
bridge between Lean and the global relation atlas:

1. typed claim authority;
2. trace versus supertrace separation;
3. finite graph chains, mapping cones, and common spines;
4. cyclic polynomial representations, cover naturality, and an oriented
   determinant/resultant witness;
5. annular perfect-matching actions, periodic transport, noncrossing guards,
   and a conditional Gram-balance theorem.

The result is a proof-bearing subcomplex, not a retroactive promotion of the
historical atlas.

## 1. Authority is mathematical data

`EnvLean.ClaimAuthority` separates six types of claim packet. Only a
`KernelClaim P` contains a term of `P`. External exact receipts, finite
exhaustions, numerical evidence, source-scoped claims, and proposals contain
metadata but no eliminator to `P`. A reflected Boolean computation can enter
the kernel only through a checked theorem of the form

\[
  \operatorname{decide}(P)=\mathrm{true}\Longrightarrow P.
\]

Hostile `False` clients prove that there is no uniform promotion from any of
the five metadata-only packets. Thus authority is not a confidence score: it
is part of the type and controls which deductions are available.

This is the principal reflective gain of Theory 203. Search may find a route,
an external computation may support it, and a source may authorize it, but
only a kernel proof closes the corresponding proof obligation.

## 2. Positive trace and signed trace are different fibres

For a finite graded trace packet, define

\[
  T(q)=\sum_i q^{d_i}\operatorname{Tr}(F_i).
\]

The kernel proves

\[
  T(1)=\operatorname{Tr}_{\mathrm{tot}}(F),
  \qquad
  T(-1)=\operatorname{Str}(F).
\]

It then formalizes the two Theory-202 cancellation clients

\[
  (\operatorname{Tr}_{\mathrm{tot}},\operatorname{Str})=(2,0),
  \qquad (8,0),
\]

including a client built from actual finite-dimensional linear traces. For a
nonzero unital star ring, a faithful positive trace is strictly positive on
the unit. It therefore cannot equal a functional that vanishes there. The
explicit \(\mathbb R\times\mathbb R\) witness separates faithful positive
trace from parity supertrace.

The theorem is a no-go statement against an untyped identification, not a
claim that the two traces differ on every graded packet. Characteristic two,
even-only packets, and the nonfaithful zero functional are retained as exact
boundary controls.

## 3. Graph chains and the common-spine cone

An addressed finite quiver gives the incidence boundary

\[
  \partial[e]=[t(e)]-[s(e)].
\]

Theory 203 proves that its image lies in the augmentation kernel and packages
connectedness as an algebraic lifting certificate. From this certificate it
derives the connected graph formula

\[
  \dim H_1=|E|-|V|+1.
\]

For a map of two-term complexes it constructs the mapping cone with

\[
 d_2(x)=(f_1x,-d_Cx),\qquad d_1(y,x)=d_Dy+f_0x,
\]

proves \(d_1d_2=0\), identifies cone \(H_2\) with the kernel on source
one-homology, proves cone \(H_0=0\) under surjectivity of \(f_0\), and derives
the finite Euler-rank identity.

A common-spine comparison adds a retraction on the source side and an
injection on the target side. The induced image is exactly the transported
common cycle space. Consequently, the kernel, image, cokernel, and cone Betti
dimensions are independent of path choices within this certified class.

The conditional \(K_7/TL_6\) client now derives

\[
\begin{array}{c|ccc}
 & \text{common} & K_7 & TL_6\\
\hline
\beta_1 & 79 & 199 & 345
\end{array}
\]

and hence

\[
  (\dim H_2,\dim H_1,\dim H_0)=(120,266,0).
\]

This is a kernel theorem from actual finite quivers, connected-chain
certificates, cardinalities, and a spine comparison. The existing Python
enumeration supplies external evidence for those premises; it has not yet
been reflected into a native Lean enumerator. The theorem concerns the graph
one-skeleton and does not construct the missing facet-to-tube two-chain map.

## 4. Cyclic actions retain variance and orientation

The cyclic shift gives a genuine ring homomorphism

\[
  R[X]\longrightarrow
  \operatorname{Mat}_{\mathbb Z/N}(R),
  \qquad X\longmapsto S_N.
\]

For \(M\mid N\), pullback along
\(\mathbb Z/N\to\mathbb Z/M\) intertwines every polynomial in the two shifts.
The tower law is proved with its contravariant order. The shift is also
bundled as a unit, making the construction Laurent-ready, although a Laurent
polynomial homomorphism and negative-power theory remain open.

The determinant/resultant theorem is formalized for the linear polynomial
\(X-a\), with the order of resultant arguments retained. The odd hostile
control is

\[
\det(S_3-2I)=-7,
\]

while the reversed resultant is \(+7\). The historical Theory-202 receipt
stored an absolute determinant \(+7\). Theory 203 therefore records a mapped
comparison

\[
  |-7|=7,
\]

not a false signed equality. A uniform characteristic-polynomial theorem,
arbitrary polynomial resultants, Laurent evaluation, and the analytic Mahler
limit are successor obligations.

## 5. An annular matching/action kernel

A perfect matching is represented by a fixed-point-free involution.
Reconnection is natural under relabeling, pairs the selected endpoints, and
is idempotent. The weighted basis action proves the quadratic law

\[
  e^2=\delta e.
\]

An abstract rotation system carries a supplied positive period and proves
that simultaneous transport of the matching and its two ports intertwines the
basis action. This is port-transport covariance; a successor-generator
interpretation requires a separate cyclic port interface.

Noncrossing is invariant under order isomorphism, and the already-paired
branch preserves it. Overlay components define a symmetric,
relabel-invariant scalar Gram kernel. Given an explicit three-clause surgery
law, generator action is Gram-balanced.

Five firewalls remain:

- the concrete overlay statistic has no proved surgery-law instance;
- adjacent and distant Temperley--Lieb relations are not formalized;
- cyclic-cut noncrossing closure is not formalized;
- entrywise positivity is not matrix positive semidefiniteness;
- TL4/TL6 Catalan enumeration remains an external exact client.

Accordingly, this is an annular matching/action kernel with conditional
closure balance, not a completed annular category, TLJ standard invariant, or
Jones theory.

## 6. Proof-node publication

The fifteen modules--fourteen mathematical modules plus one integration
barrel--enter the default `EnvLean` build through
`EnvLean.Theory203Kernel`. A separate Lean environment exporter inventories
668 public owned declarations:

- 266 theorems;
- 315 definitions;
- 24 inductives;
- 39 constructors;
- 24 recursors.

For every declaration it records the exact owning module, fully qualified
name, elaborated type, and transitive axiom dependencies. The only reported
foundational dependencies are `propext`, `Classical.choice`, and `Quot.sound`.
No theorem authority is inferred from a source regex.

The resulting formal dependency complex has 683 nodes and 692 incidence
arrows. The atlas delta adds 546 nodes, 546 edges, six higher relation cells,
278 proof/search routes, and twelve retained residuals. Its grammar delta has
284 proposal-only or record-only productions. No production is called
executable without a registered executor.

Publication is guarded by fifteen checks: exact parent pins, all eight phase
panels, an immutable SHA-256 index over all 256 receipts, claim documents, and
Work records, source hostiles,
successful Lean build and environment export, declaration uniqueness, actual
cross-language value comparisons, staged grammar and atlas reconstruction,
referential integrity, and zero automatic promotion. Differing tracked
publication bytes cannot be overwritten.

## 7. Independent review

Three mathematical reviews and one publication review were conducted by
separate agents. They found no defect in the formal kernels. Their main
contribution was to sharpen scope:

- the \(K_7/TL_6\) theorem remains conditional on native finite certificates;
- common-spine invariance concerns Betti dimensions inside the certified
  retraction class;
- the cyclic theory is polynomial and Laurent-ready, not yet Laurent;
- the annular theory proves the quadratic action law, not all TL relations;
- Gram adjointness is conditional on surgery, and scalar positivity is not
  matrix positivity.

The original publication review also found four genuine boundary defects:
regex-derived declaration authority, file-existence-only reconstruction,
nontransactional overwrite, and missing atlas integrity checks. The v2
publication layer replaces all four.

## 8. Frontier

The comprehensive, curated repository-bounded successor catalog contains 23
themes. It is not claimed to be a mechanically exhaustive residual inventory:
six P0, ten P1, and seven P2. Its recommended first bundle is:

1. reflect the native \(K_7/TL_6\) finite graph certificates into Lean;
2. complete the authority-aware atlas-to-Lean-to-atlas round trip;
3. extend cyclic evaluation toward finite-abelian/Laurent resultants while
   retaining the Mahler zero guard;
4. close the finite annular TL relations and Catalan clients;
5. then attempt the oriented \(K_7\) facet-to-tube two-chain lift.

The next tier uses the cone kernel as a theorem generator for bounded chain
complexes, secondary path-choice classes, RDIC spectral residuals, folded EML
DAGs, response relations, Grove substitution, Morse flow, and formal
obligation automata. Long-range guarded fronts include nonabelian
\(L^2\)-torsion, standard invariants, quantitative superrigidity,
condensed-perfectoid comparison, Langlands, classic Hodge cycle passage, and
factorization/primality.

Theory 203 therefore restores Lean where it has maximal reuse without
pretending that source-scoped analytic or categorical theorems have been
formalized. Its principal new object is a typed proof-incidence layer that
can guide discovery at declaration/module resolution while preserving every
authority boundary. Theorem-level proof-term dependency mining remains a
successor rather than a feature attributed to this publication.
