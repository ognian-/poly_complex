# Formal-local guarded adapters

Status: native typed construction. Date: 2026-09-10.

## 1. The index-history adapter

Let `X=Spec R`, `Z=V(t)`, `C=Coh_Z(X)`, and retain the marked normalized
generic generator `zeta`. The first guarded composite is

```text
MarkedLatticePair
  --RelativeTate--> RelativeSatoSimplex
  --Index---------> SupportedCyclicObject
  --tAdicFlag-----> ExactHistory
  --KTheory-------> SupportedKClass.
```

On `t^m R zeta -> R zeta`, it evaluates as

\[
 (t^mR\zeta\subset R\zeta)
 \longmapsto R/(t^m)
 \longmapsto S_m(\operatorname{Coh}_Z(X))
 \longmapsto m[\mathbb Q].                         \tag{115.22}
\]

The **index-history adapter** requires a marked lattice pair, the
right-s-filtering exact-category hypotheses of the relative index, and a
quotient supported on `Z`. Its first arrow is category-valued; its last
arrow loses the nonsplit extension shape.

## 2. The attachment span

For `m=2`, the lattice quotient

\[
 Q_L=R\zeta/t^2R\zeta
\]

and the Koszul torsion

\[
 Q_K=R/(t^2)\{[s_1]\}
\]

have the same isomorphism class in `C`, but no unmarked canonical
identification. A choice of both generators gives an isomorphism
`Q_L -> Q_K`; changing either marking changes it by an automorphism. Their
intrinsic relationship remains the higher incidence

\[
 b_{12}=t^2s_1+(x-ty)s_2,
 \qquad s_2=t^2\zeta.                               \tag{115.23}
\]

The **marking-guarded attachment span** therefore has two outputs: an
isomorphism only in the marked cyclic-object type, and a canonical boundary
cell at the project level. Forgetting the marking keeps the isomorphism
class but removes the chosen arrow; forgetting the attachment loses which
rank each cyclic object came from.

## 3. Formal gluing does not bypass the variance wall

The derived and classical `Perf` fracture diagrams are connected by
extension along the augmentation. This **formal-gluing adapter** is a
morphism of pullback diagrams. It cannot be composed with a classical
singularity-quotient functor: restriction fails to preserve the perfect
denominator and extension fails to preserve bounded coherence. Nor can the
generic mapping defect recover `m`, since the normalization has already
inverted `t`.

Thus the sound composite does not run through a singularity quotient. It
runs through the relative lattice and its supported exact category:

\[
 \boxed{\text{generic exterior direction + integral lattice}
 \longrightarrow\text{relative index object}
 \longrightarrow\text{exact history}.}
\tag{115.24}
\]

This is an adapter, not an identification of all carriers.

> **Freeze evidence, not ontology.**
