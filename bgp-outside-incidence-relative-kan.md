# Outside BGP incidence is measured by relative Kan unit/counit residuals

Status: exact finite-quiver comparison at Work 2140.

Regard representations of a quiver as functors from its path category to
vector spaces.  Include the supported `A2` path

\[
 Q_S=(1\longrightarrow2)
 \quad\xhookrightarrow{i}\quad
 Q=(1\longrightarrow2\longrightarrow3).                           \tag{2140.1}
\]

Pointwise Kan extension exposes the outside vertex rather than hiding it.
For `F=(V1->V2)`:

\[
 (\operatorname{Lan}_iF)_3\cong V_2,
 \qquad
 (\operatorname{Ran}_iF)_3=0.                                    \tag{2140.2}
\]

The left comma category contains the paths from the support to `3` and has
terminal representative `2->3`; the right comma category is empty.  Thus
right Kan is extension by zero for this sieve inclusion, while left Kan is
free outward continuation.  Reversing the outside arrow reverses which Kan
extension is zero.

## The ambient comparison packet

For an ambient representation `X` with outside arrow `h:V2->V3`, the left
Kan counit at vertex `3` is exactly

\[
 \varepsilon_3:(\operatorname{Lan}_ii^*X)_3=V_2
 \mathrel{\mathop{\longrightarrow}^{h}}V_3.                       \tag{2140.3}
\]

Its kernel and cokernel are the outside-incidence residual.  `X` is freely
left-Kan reconstructed at the outside vertex iff `h` is an isomorphism; it
lies in the extension-by-zero supported subcategory iff `V3=0`.  A general
nonzero outside arrow satisfies neither condition.

The exact witness uses dimensions `(1,2,1)` with `h=(1,1)`.  Its left-Kan
residual has kernel dimension one and cokernel dimension zero.  Extension by
zero instead discards the entire outside vertex and arrow.

## Consequence for BGP reflection

The shifted adjacent BGP braid from Theory 99 remains natural in the
supported derived `A2` category and after the exact fully faithful
extension-by-zero embedding.  Vertex `2` is not a sink in the ambient quiver
of (2140.1), so the same sink-reflection formula is not an ambient functor on
arbitrary `Q` representations.  Relative Kan supplies the missing comparison
cell and its defect; it does not erase the incidence.

This resolves the requested **outside-incidence analysis**, but rejects the
stronger unconditional ambient BGP promotion.  A future mutation/reflection
of the whole ambient quiver would be a different operation.

## Boundary

The calculation is over finite-dimensional vector spaces for one acyclic
three-vertex path.  Derived Kan extensions, recollement for arbitrary
quivers, and ambient braid relations are not proved.

> **Freeze evidence, not ontology.**  Supported, freely continued, and
> ambient representations are connected by comparison cells, not identified.

