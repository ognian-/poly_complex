# Guarded enriched-descent transfer theorem

Let `(W,S)` be a finite Coxeter system, `K` a finite simplicial complex on a
subset of `S`, and

`M_W(I) = Z[W^I]`

the parabolic minimal-representative coefficient diagram with its
keep-or-kill structure maps.  Let `B(K;M_W)` denote its normalized strict
face-chain bar construction.

## The theorem

The following statements form one compatible typed packet.

1. The reduced label diagonal `e_w -> e_w tensor e_w` makes `M_W` a diagram
   of coassociative noncounital coalgebras.  Its normalized Alexander--Whitney
   diagonal makes `B(K;M_W)` a dg coalgebra.

2. Right descent gives an exact coalgebra decomposition

   `B(K;M_W) = direct-sum_D Z[F_D] tensor Q_D(K)`,

   where `F_D={w: Des_R(w)=D}` and `Q_D(K)` is the relative quotient by
   chains whose first face meets `D`.  The coalgebra colour law is
   `D -> (D,D)`.

3. Wherever the explicit relative-cone or closure fold is defined, it is an
   integral strong deformation retract.  Its inclusion and projection are
   coalgebra maps.  The transferred binary diagonal is strict and its first
   higher coproduct vanishes.  For the closure fold, every positive transfer
   tree vanishes because the homotopy kills the included image.  A general
   noncoalgebraic contraction instead carries a potentially nonzero ternary
   operation whose `K3` boundary is exactly the binary coassociator.

4. Three multiplicative enrichments exist but are not one multiplication:

   - finite duals of the label coalgebra have pointwise multiplication;
   - relative/Hochster factors have the signed Baskakov product when supports
     are disjoint and the union is a face;
   - descent colours carry Solomon's associative fusion tensor
     `N_DE^F`, obtained from group convolution.

   The support semilattice product is a fourth useful comparison law.  These
   operations have different carriers, zero laws, signs, and colour maps.

5. The additive descent split is not monoidal for Coxeter convolution.
   Minimal representatives are not closed, zero-truncated and
   minimal-quotient products can fail associativity, and `Des_R(uv)` is not
   determined by the two input descent sets.  The positive replacement is
   the weighted ternary incidence `(D,E;F,N_DE^F)`, not a fabricated binary
   colour product.

6. Equivariant, metric, cyclic, and stacky enrichments transfer only with
   their own certificates.  In particular the action must commute with the
   differential, operation, inclusion, projection, and homotopy; a Gram form
   must be transported explicitly; and overlap identifications must preserve
   each decorated operation.  None of these certificates implies another.

7. The natural bookkeeping object is

   `O(D,a,q,r)`,

   with support colour `D`, input arity `a`, chain degree `q`, and coherence
   degree `r`.  Chain and associahedral boundaries lower separate axes.
   Operadic grafting sends `(a,b)` to `a+b-1`; its colour output is determined
   by the selected typed operation, not by dimension.

8. For a Cambrian cover `u<v`, the relative inversion packet

   `P(u,v)=Inv_R(v) minus Inv_R(u)`

   refines the scalar rank jump, with `|P(u,v)|=ell(v)-ell(u)`.  In `I2(m)`
   the sortable Hasse graph is an `(m+2)`-cycle and its unique shortcut packet
   contains all positive roots except one simple root.  Type `B` already
   shows that endpoint descents and jump do not determine the packet.

Together, these clauses define a strict coalgebraic spine with guarded
multiplicative, equivariant, metric, stacky, operadic, and root-geometric
enrichments.  “Enriched” means fibre product of compatible certificates over
one carrier—not that every decoration is always present.

## Proof architecture

The label diagonal is natural because a structure map either fixes a basis
label or sends it to zero.  Splitting the normalized Alexander--Whitney sum
at a face preserves the bad-first-face subcomplex as a coideal, giving the
relative quotient and the descent decomposition.  Direct calculation of the
two fold contractions proves their integral SDR equations and coalgebra-map
conditions.  The homotopy-transfer tree formula then gives the strict and
non-strict alternatives and the first Stasheff identity.

The Hochster sign is fixed by the complement-position gauge.  Solomon
fusion is reconstructed independently in the group algebra.  Their typing
and the explicit counterexamples to descent-union multiplication prove the
monoidal boundary.  Equivariant transfer follows termwise on transfer trees
when all five intertwining squares commute; hostile models show each omitted
square is substantive.  The associahedral cellular boundary and planar-tree
grafting give the `(a,r)` axes.  Finally, right weak-order inclusion is
inclusion of abstract inversion sets, so the relative packet has cardinality
the Coxeter-length jump; alternating normal forms prove the dihedral clause.

## Boundary

This theorem does not supply a counit for killed label maps, identify any two
of the four products, make the keep-or-kill diagram 0-Hecke equivariant,
infer cyclicity or isometry from an SDR, compute a generic `Delta4`, classify
type-`B` Cambrian packets, or turn a shared planar shape into an EML, ETP, or
Work2 semantic equality.  Every such extension remains a separately typed
question.

> **Freeze evidence, not ontology.**
