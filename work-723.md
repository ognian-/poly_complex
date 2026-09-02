# Work 723 — Higher-corank positive-geometry campaign charter

Status: complete. Date: 2026-09-02.

This Work freezes the successor campaign before any new candidate is
constructed or scored.  Works 723–738 will attack Theory 49's sole open
frontier: a polygon with (n) walls has

\[
r=\dim\ker(W^{\mathsf T})=n-3
\]

and a canonical numerator of degree (r), while the quadrilateral theorem
only used one relation vector.  The campaign asks whether the full relation
space, its Gale configuration, complementary minors, and secondary geometry
form the missing degree-(r) typed object.

The executable charter is
[apoly/higher_corank_positive_geometry_charter.py](apoly/higher_corank_positive_geometry_charter.py),
with canonical archive
[evidence/higher-corank-positive-geometry-charter-v1.json](evidence/higher-corank-positive-geometry-charter-v1.json).

## Known theorem versus new question

The existence of a higher-degree numerator is not ours to rediscover.
[Gaetz's account of Warren's adjoint](https://arxiv.org/abs/2504.07272)
states that the canonical numerator of a projective polytope is the adjoint
of its dual cone.  A triangulation of that cone gives

\[
\operatorname{Adj}_{C}(x)
=\sum_{S\in T(C)} |\det S|
  \prod_{v\notin S}(v\!\cdot\!x),
\tag{723.1}
\]

which is triangulation independent and has degree
(|V(C)|-\dim C).  Canonical forms themselves are characterized by
logarithmic singularities and oriented boundary residues in
[Positive Geometries and Canonical Forms](https://arxiv.org/abs/1703.04541).

What remains genuinely open for this project is the adapter:

\[
\boxed{
\ker(W^{\mathsf T})
\longleftrightarrow
\text{Gale/compound data}
\longleftrightarrow
\operatorname{Adj}
\longleftrightarrow
\text{positive certificates and fold provenance}.}
\tag{723.2}
\]

Equation (723.1) will be consumed as an external theorem and independently
checked on exact fixtures.  Equation (723.2) is the discovery target.  This
prevents exhaustive computation from being misreported as rediscovery of a
known adjoint theorem.

## Frozen fixtures and orthogonal probes

The five fixture families are:

1. moment-curve polygons with (4\le n\le8);
2. a nonsymmetric rational pentagon with wall-rescaling controls;
3. a simple rational three-polytope with a quadratic adjoint;
4. one genuine (\mathcal A_{6,3,2}) lift fiber; and
5. projective, determinant-line, and metric transport controls.

Three probes remain live until evidence separates them:

- **exterior/Gale:** can complementary wall minors construct the adjoint in
  a basis-free way?
- **positive/secondary:** do triangulation terms and positive coefficient
  fibers share secondary incidence?
- **fold/residue:** do source kernels, wall relations, deletion residues,
  and higher fillers meet through typed adapters rather than identification?

The bounded (\mathcal A_{6,3,2}) fixture is a genuine higher-(k) test, not
a promised classification.  The fiber perspective follows
[Mohammadi–Monin–Parisi](https://arxiv.org/abs/2010.07254), while planar
adjoint geometry is cross-checked against
[Adjoints and Canonical Forms of Polypols](https://arxiv.org/abs/2108.11747).

## Frozen reflection boundary

Ten query shapes compare degree, complementary minors, secondary cells,
flip/Plücker coherence, fiber divisors, certificate polytopes, source–wall
adapters, residue deletion, projective/metric transport, and guarded ETP/EML
corners.  Work 733 freezes literal rows with no candidate fields.  Work 734
may increase visibility only.  Work 735 reconstructs every candidate without
search imports or visibility scores.

Fifteen nonclaims forbid the main shortcuts.  In particular, no chosen Gale
basis is canonical; a shared exterior notation is not yet a native ETP
constructor; an associahedral carrier does not make raw EML associative; and
finite fixtures do not prove a universal theorem without a proof or an
identified external theorem.

## Reproduction

    python -c \
      'import sys; sys.path.insert(0,"apoly"); import higher_corank_positive_geometry_charter as m; print(m.self_check())'

Frozen report digest:

    c27b77548a7a5b463df4b7ba1a92ca4cac9d4348289c9e79d2a183a5e4f51bd5

> **Freeze evidence, not ontology.**
