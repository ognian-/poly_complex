# Theory304 — quotient-first residual-supported homology refinement

Source mechanism: Grego–Vitek–Willwacher, arXiv2609.30872, computational
methods and the special Out(F9) calculation. Their graph-specific claims and
large computations are source-scoped. The following finite linear-algebra
theorem is independently reconstructed, not a claim of new priority.

Let B:C_(k+1)->C_k and A:C_k->C_(k-1) be finite rational chain matrices,
AB=0. Choose coordinate subspaces U_k,U_(k-1) with A(U_k) contained in
U_(k-1). They define a two-degree core (take U_(k+1)=0). Let Q be the
induced quotient differential. Lift a basis of ker Q by zero core coordinates,
and let V be U_k plus their span. Alternatively take the larger coordinate
space supported on every such basis vector. Then

    ker A subset V,                 im B subset V.

Indeed any cycle maps to a quotient cycle and differs from its lifted
linear combination by a core vector. The second assertion follows from AB=0.
If E embeds a basis of V in C_k, there is a unique B' with EB'=B.
In kernel-basis mode AE lands in U_(k-1); let A' be that core restriction.
In support mode retain all target rows instead. With F the target embedding,

    AE=FA',    EB'=B,    A'B'=0.

Thus E induces an isomorphism

    ker A' / im B'  ->  ker A / im B

in the named degree. Every representative and boundary is reconstructible.
The algorithm does not equate a quotient cycle with a genuine lifted cycle:
its boundary inside the core still has to cancel. Nor does it throw away
the incoming boundary map after computing a kernel.

The exact service accepts literal rational matrices and coordinate-core
indices. It checks all identities and actual kernel lifts, and reports
matrix dimensions/entry counts. Two independent finite families test omitted
cycles and quotient lifts with nonzero core boundary. The first reduces the
middle dimension15->3 while retaining Betti number2. This is a scoped
computation reduction, not a measured improvement to whole-atlas retrieval.

## Relation to fold, Work2 and search

The quotient is a useful observer, but its kernel residual determines what
must be restored before native cycle reconstruction. Source-derived
proposals can now request this constructor only after supplying a real chain
complex and a checked core. Arbitrary incidence graphs, absent boundaries,
or an unproved chain condition are not accepted by resemblance.

Only rational homology in one degree is certified. The construction does not
preserve a chosen inner product, Laplacian spectrum, integral torsion or all
homology groups automatically. A future integral or metric refinement must
carry those extra structures and prove the corresponding comparison.
All source and post-proof search attributions remain explicit;
automatic_promotions=0.
