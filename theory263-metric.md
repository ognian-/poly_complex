# Theory263 — a metric survives a fold through a graded observer algebra

Wave35's congruence-spectrum paper2609.28495 motivates reconstruction from
function algebra and quotient data. Our native pilot is finite metric
geometry, not the paper's full tropical-curve rational-function spectrum.

## Why plain finite evaluation cannot suffice

On a finite labelled set V, all tropical-valued functions form T^V under
pointwise maximum and addition. This algebra does not depend on a chosen
metric. Two points at distance1 and distance2 have identical unfiltered
function algebras. Finite evaluation therefore cannot, on its own, inherit
the source's metric reconstruction theorem for full curve function semifields.

The missing datum is concretely supplied by the Lipschitz grade

    L_d(f)=max_(x≠y) |f(x)−f(y)|/d(x,y)

on finite real-valued functions, with constant functions of grade0. Its
filtration obeys L(max(f,g))≤max(L(f),L(g)) and L(f+g)≤L(f)+L(g).
Thus the unit ball is not a semiring under tropical multiplication; the
whole **graded** algebra retains the operation. Real observer grade is
distinct from chain degree or geometric cell dimension.

For each z, the function d(-,z) has grade≤1. Triangle inequality gives
|f(x)−f(y)|≤d(x,y) for every unit-grade f, and z=y realizes equality.
Consequently d(x,y)=sup_(L_d(f)≤1)|f(x)−f(y)|, already attained among
the finite family of distance functions. This elementary duality is the
native theorem; it is not claimed new as a general metric theorem.

## Exact fold law

Let q:V→B be a surjection. Put

    w(A,B)=min {d(x,y): q(x)=A, q(y)=B},
    δ(A,B)=shortest-path distance for the complete graph weighted by w.

Finite positivity makes δ a metric on distinct quotient classes. It is the
largest metric making q nonexpanding: any such metric is bounded by w and,
by triangle inequality along every quotient path, by δ. Conversely δ≤w≤d
on every chosen pair of original points, so it is admissible.

The exact observer-transport law is

    q^* Lip_a(B,δ) = Lip_a(V,d) ∩ {functions constant on q-fibres}

for every real a≥0. In one direction nonexpansion proves the inequality.
In the other, a fibre-constant observer bounds differences by aw(A,B), hence
by aδ along paths. This proves equality of the graded Lipschitz structures
on the descended subalgebra, not preservation of every original observer.
The quotient distance functions give finite exact reconstruction witnesses.

The retained residual R(x,y)=d(x,y)−δ(qx,qy) is nonnegative. Together with q
and δ it reconstructs d exactly. Discarding it destroys metric information.
An arbitrary partition need not retain original distances even between
distinct fibres; erasing within-fibre distances is not the only possible loss.

## Native witness and limits

Take points0,1,9,10 on the line, and identify1 with9. Raw inter-fibre minima
are w(A,B)=1, w(B,C)=1, w(A,C)=10, so they violate triangle inequality.
The quotient repairs the latter to δ(A,C)=2, producing residual8 on the
outer pair. Merely copying minimum distances would not produce a metric.
The exact implementation retains both the triangle-repair and original-pair
residual matrices, plus the unit-grade observers that certify δ.

This gives a concrete metric/fold/RDIC receiver and a falsifier for an
unfiltered finite-sampling transplant of2609.28495. The source reconstructs
the geometry of its full rational-function semifield with integral slope
structure, geometric primes and parallel-ray data; this pilot neither
constructs those spectra nor replaces their hypotheses by finite sampling.
