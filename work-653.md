# Work 653 — Property-only residual-duality tournament

Work 653 is the first stage allowed to query the sealed Work 652 families.
It asks for one conjunction, without weights or a tie-breaker:

\[
\begin{gathered}
\text{typed residual object}+\text{source-intrinsic structure}
+\text{nonconstant observer}+\text{naturality}\\
+\text{character calculus}+\text{source-derived transfer/trace}
+\text{explicit nonreflection boundary}.
\end{gathered}
\tag{RD.1}
\]

Exactly two of seven routes qualify. They are complementary, so the
tournament does not force a winner.

## The two selected spines

### Quadratic action spine

For an even nondegenerate lattice \(L\), the source itself supplies

\[
L\longmapsto(A_L,b_L,q_L)
\longmapsto w_L(x)=e^{\pi i q_L(x)}
\longmapsto\widehat w_L
\longmapsto T_L.
\]

The perfect pairing identifies \(A_L\) with its Pontryagin dual, the
quadratic weight is nonconstant without choosing a diagnostic character,
and completing the square gives

\[
\widehat w_L(s)=e^{-\pi i q_L(s)}G(q_L).
\]

Consequently \(|A_L|^{-1/2}T_L\) is unitary. All 120 bounded lattice
panels realize the entire spine.

### Profinite measure spine

For the marked cyclic \(p\)-power towers, the source supplies compatible
bonding maps and normalized counting measures:

\[
\{C_{p^j}\}_j\longmapsto\mathbb Z_p,
\qquad (\pi_{kj})_*\mu_k=\mu_j.
\]

Every continuous character factors through a finite level, cylinder
integrals are level-independent, and the marked nearest-neighbour transfer
operators intertwine under pullback. Their power traces count closed paths.

The two routes meet at character-diagonalized, source-derived transfer. They
contribute different keys: the lattice route supplies intrinsic self-duality
and a canonical nonconstant action; the profinite route supplies compatible
measure and limiting integration. Work 653 does **not** identify their
objects or claim a pairing-preserving adapter between them.

## The discovered common architecture

The campaign's keystone route survives with a decisive correction:

\[
\boxed{
\text{residual object}
\xrightarrow{\text{source structure}}
\text{observer/action}
\xrightarrow{\text{duality}}
\text{character spectrum}
\xrightarrow{\text{correspondence}}
\text{transfer}
\xrightarrow{\mu,\operatorname{tr}}
\text{integrated or periodic invariant}.}
\tag{RD.2}
\]

The arrows after the residual object are independent typed gates. A finite
group, torsion order, or groupoid cardinality does not supply them. This is
the strongest unifying result of the tournament: **residualization organizes
where information lives; source structure decides what can be done with it.**

## Where the other routes now enter

- Integral ETP reaches a genuine derived residual object through coefficient
  change and the Bockstein, but does not yet supply a perfect pairing or
  intrinsic action weight.
- \(X_A\) supplies an exact relative observer: diagonal transport cancels
  translation, and additive order of the difference descends. Its absolute
  point observer is blocked by transitivity of the full affine envelope; the
  actual topological action remains the reopening datum.
- Algebraic quotients turn inertia into an actual ramification calculation
  only after the invariant-ring map and cotangent complex are supplied. Tame
  panels give \((r-1)[0]\); wild panels retain \(H_{-1}\).
- Arithmetic Gram geometry reflects the integral marked orbit on the proved
  primitive rigid subcategory only after adjoining the signed primitive
  normal. Discriminant data cannot repair an embedding collision because it
  is already a function of Gram.
- The residual-groupoid calculus supplies components, inertia, invariant
  functions, and groupoid mass to every route, but no universal self-duality
  or dynamics.

These are entry adapters and obstruction laws, not losing contestants.

## Rejected overreach and live reopening

The evidence rejects seven promotions: universal intrinsic self-duality;
torsion order determining a discriminant form; an absolute affine-invariant
\(X_A\) point weight; inertia alone determining ramification; global
Gram/Smith classification; equating profinite cylinders with general path
integrals; and inferring general Ruelle or Lorenz dynamics from finite
transfer traces.

Each rejection has a positive trigger: a pairing-preserving ETP adapter, the
actual \(X_A\) action, a cross-lineage algebraic moduli map, a larger
arithmetic conservative subcategory, analytic convergence estimates, or a
natural hyperbolic/dynamical correspondence.

The executable certificate is
[`apoly/residual_duality_tournament.py`](apoly/residual_duality_tournament.py),
with evidence in
[`evidence/residual-duality-tournament-v1.json`](evidence/residual-duality-tournament-v1.json).

> **Freeze evidence, not ontology.**
