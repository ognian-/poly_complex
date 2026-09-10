# Theory 114 singularity-source contract

Status: prospectively frozen. Date: 2026-09-10.

The durable sources live in the read-only-for-ingestion archive
`../poly-assist/sources/arxiv/`.  The following byte pins and theorem
boundaries are authoritative for this campaign.

## Efimov--Positselski

- arXiv:1102.0261v11, source SHA-256
  `a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4`.
- The relative singularity category of a finite-flat-dimension closed
  embedding is the bounded coherent derived category modulo the thick image
  of derived restriction from the ambient scheme.
- A finite-flat-dimension morphism induces contravariant pullback on absolute
  and relative singularity categories.  The relative base-change statement
  additionally requires a derived Cartesian square and perfect closed
  embeddings.
- When the ambient scheme is regular, relative and absolute singularity
  categories agree.

This does **not** supply a generic-to-special functor, an equivalence between
the two fibres, or conservativity of either leg of the cospan.

## Pippi

- arXiv:2006.06301v1, source SHA-256
  `5fb360b73d06a051cfdd5eb4d466a41b5d1408fb2370f56914802fa85ee05ea6`.
- An affine multi-potential has a Koszul cdga model for its derived zero
  locus.  The relative singularity dg category is the kernel of pushforward
  to the ambient singularity category and, for regular ambient space, agrees
  with the singularity category of that *derived* zero locus.
- For an \(n\)-potential, every object is a retract of one represented by a
  Koszul-dg module in \(n+1\) consecutive degrees.

This does **not** identify a three-potential derived zero locus with its
classical truncation or with a minimal two-potential enhancement.

## Arinkin--Gaitsgory

- arXiv:1201.6343v4, source SHA-256
  `f10cac88ddc99cd48ecbec728efc94a1eac304d37368f1a80b69ba1c8d2a96f5`.
- A derived zero locus presented as a fibre over a smooth target is
  quasi-smooth; its classical truncation need not be lci.
- For quasi-smooth \(Z\),
  \(\operatorname{Sing}(Z)=\operatorname{Spec}_{Z^{cl}}
  \operatorname{Sym}(H^1(T_Z))\), with functoriality governed by the
  singular codifferential.

The singular scheme depends on the derived enhancement.  A constant fibre
rank along one section is not permission to declare the family singularly
constant.

Everything specialized to the Theory 114 rings, modules, syzygies, and
fibres is project computation, not a quoted result.

> **Freeze evidence, not ontology.**
