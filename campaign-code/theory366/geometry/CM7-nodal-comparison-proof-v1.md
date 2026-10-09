# An explicit nodal receiver retaining the CM7 middle lattice

This is an author advisory proof, for root adjudication. Sources were read and
pinned in `source-selection-v1.json` before the constructor was selected.
The imported foundations are affine blowup charts (Stacks 01OF), base change
of nodal families (Stacks 0C58), ordinary integral singular cohomology and
the usual comparison for a constant smooth proper complex family. The
log-CY geodesic theorem of 2609.22737 is not applied: our curve has genus 3.
No native marked matrix, standing Hodge target or formal Lean theorem is
asserted. All coefficients and fields below are explicit.

Let C/Q be the smooth projective curve v²=u⁷−1 with its rational infinity
point p. Write the weighted model [u:v:w] with weights (2,7,1). For one
parameter t put

    F_t: Y²−X⁷+t¹⁴ Z¹⁴=0 in P(2,7,1).

On t≠0 there is the Q-defined isomorphism C×G_m→F|G_m given by
[u:v:w]↦[t²u:t⁷v:w]. Thus its integral H1 local system is already constant;
its monodromy is identity. The earlier cusp central fibre does not change
this conclusion about the punctured family.

There is a proper birational comparison defined on an actual nodal model,
not merely a rational map or a dimension count. Set

    B=Bl_(p,0)(C×A¹_t).

Away from (p,0), the scaling formula defines the map B→F. Near p choose the
degree-zero local parameter z=w u³/v and the unit A=u⁷/v². Trivializing the
weighted coordinates by u³/v gives [A:A³:z] and

    A⁶(A−1)=z¹⁴.

In particular A=1 at p, and the implicit-function derivative there is 1;
z is a genuine uniformizer. Blow up the ideal (z,t). Its two charts are:

    U_t: z=t η,  A⁶(A−1)=t¹⁴η¹⁴,
         [X:Y:Z]=[A:A³:η];
    U_z: t=z ξ,  A⁶(A−1)=z¹⁴,
         [X:Y:Z]=[ξ²A:ξ⁷A³:1].

Both formulas satisfy the target equation. They agree on the overlap by
weighted rescaling, and neither has a common zero: A is a unit in U_t and
Z=1 in U_z. Thus they resolve the only base point and glue with the formula
away from infinity. The map is proper because B is proper over A¹ and F is
separated over A¹. It is an isomorphism over G_m.

The central fibre is C union E, where E≅P¹ is the exceptional divisor.
These meet transversely at one point. In U_z the base parameter is exactly
t=z ξ; hence the total space is regular near the node and the central
fibre is reduced. On E, U_t gives [1:1:η]. This is the normalization of the
central cusp, with affine normalization parameter a=η⁻¹. The C component
is contracted to [0:0:1]. Consequently the model distinguishes two maps:

    B_0=C∪P¹ → C                  (blowdown to the constant curve),
    B_0=C∪P¹ → F_0, Y²=X⁷       (contract C, normalize with P¹).

The first is an integral H1 isomorphism. The second kills all of H1. They
must not be substituted for one another in a period or cycle interface.

Indeed the Mayer–Vietoris sequence for C∪P¹ with one connected intersection
has H1(B_0,Z)=H1(C,Z)=Z⁶. Its dual graph is a tree, so there is no weight-zero
graph contribution. The family projection B→C is an isomorphism on H1 of
every fibre. A geometric marking can be carried without abstract Smith
vectors: choose six double-cover loops over consecutive arcs between the
seven roots of unity, orient successive intersections +1, and avoid p.
Their intersection form is the 6×6 skew adjacency matrix J with
J_(i,i+1)=1 and J_(i+1,i)=−1. It has determinant 1, so these six independent
cycles are a full integral basis, not an index-n sublattice. Each loop
γ×{t} lifts to B and limits to the corresponding loop on its C component.
Under B→F the same loops collapse to the cusp when t=0.

An alternative proof of the integral comparison does not choose arcs: the
blowdown B→C×A¹ is an isomorphism on every smooth fibre and collapses only
a rational tail on the central fibre. Relative degree-one cohomology is
therefore the constant H1(C,Z). In particular the limiting Hodge structure
is pure of weight 1, with N=0, on this explicitly marked isotrivial family.
This invokes constant-family Hodge comparison, not flatness alone.

The Hodge frame is explicit. On t≠0,

    t⁵ dX/Y = du/v,
    t³ X dX/Y = u du/v,
    t X² dX/Y = u² du/v.

These three forms on C form a basis of H0(C,Ω¹). Their pullbacks to B
extend as relative dualizing forms. At the nodal central fibre they are
the indicated holomorphic forms on C and zero on E; their node residues
are zero. Their periods against the carried integral cycles are constant.
The unscaled forms dX/Y, XdX/Y, X²dX/Y have poles in the base and are not a
regular Hodge frame. This is a concrete normalization guard for the
geometric compiler.

Over K7=Q(ζ7), the actual graph action Φ(u,v,w)=(ζ7u,v,w) has A fixed and
z↦ζ7³z. Its lift to the blowup is

    U_t: η↦ζ7³η, A fixed;
    U_z: z↦ζ7³z, ξ↦ζ7⁻³ξ, A fixed.

The target has X↦ζ7X, Y,Z fixed. The U_t formulas agree with this action
by weighted rescaling with ζ7⁴, and the U_z formulas agree literally.
Thus the comparison is K7-equivariant with no averaging or field change.
On the C component the original order-seven action is retained, while on
the rational tail its affine parameter has action a↦ζ7⁴a. The actual graph
family extends; its singular target middle realization still vanishes.

For the inherited triple-Rees family, base change by
t=τ=t1 t2² t3³. This map A³→A¹ is flat: Q[t1,t2,t3] is torsion-free over
the injectively embedded PID Q[t]. Stacks 0C58 then supplies a proper flat
nodal family B_τ with the same geometric fibres and chart z ξ=τ. The
total space is not asserted regular at the intersections of coordinate
divisors. Along a DVR arc ti=s^ni times a unit, the node has thickness
n1+2n2+3n3; the three valuation directions remain dependent. The smooth
constant family C×A³ is its stabilized good-reduction receiver; the
rational tail is unstable and contracts. No new logarithmic CY
hypotheses or independent rank-three valuations result.

The construction also gives honest graph and divisor transport for the
fixed CM7 compiler. Let J=Jac(C), with the rational infinity point fixing
the Abel map. The map B→C→J is defined over Q, and its K7-labelled graphs
commute with Φ. On the constant smooth surface C×C×A³ all previous four
Abel maps, actual graph operators and normalized Poincaré divisor kernels
extend by base change. Their rational Betti cup coefficients and algebraic
cycle contractions are unchanged. Composing B_τ×B_τ→C×C with these maps
retains that surface witness on the genus-three component. This proves
transport for this fixed carrier and its actual constant Jacobian; it
does not define a smooth Chow motive for the cusp, produce cycles on
329/octic/Kuga–Satake receivers, or algebraize an unspecified period witness.

The remaining parent obligations are the physical native marks, integral
filtered-chain inverse for the original affine Fermat carrier, other-target
correspondences, general independent log-CY valuations and family-level
comparison beyond the displayed isotrivial source. Those are separate,
persistent inputs. The new producer is the explicit B_τ→F_τ comparison,
its integral degree-one marking and its regular Hodge frame.
