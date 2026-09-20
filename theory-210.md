# Theory 210 — Penultimate Green geometry and cap-stable integral cocycles

Theory210 resolves the finite Green-layer horn left by Theory209 and turns its
stable-cocycle suggestion into an exact parity-preserving tower.  The key
change is to study the penultimate Jones principal factor as a relative chain
complex, rather than asking the full native receiver to reveal its residual
class at once.

The resulting picture is unexpectedly rigid:

\[
\boxed{
H_2(F_k/F_{k+1};\mathbb Z)\cong\mathbb Z
\quad(3\le n\le8),
}
\]

where \(k=\lfloor(n-3)/2\rfloor\), and every registered \(A_2\) residue is a
primitive generator.  Fixing either Green factor leaves one \(H_1\) circle;
their two-sided incidence interaction carries the unique \(H_2\) class.  A
two-strand cap-cup tensor then transports this class isomorphically along the
odd and even towers, and the canonical integral cocycles restrict exactly.

The evidence is frozen without promoting the finite pattern to arbitrary
rank.  The remaining all-rank and strict-coherence premises are named
explicitly.

## 1. The relative Green/Rees carrier

For a Jones diagram in \(TL_n\), let the filtration depth count
nontransversal pairs.  Theory209 located the common residue in the
penultimate layer

\[
k=\left\lfloor\frac{n-3}{2}\right\rfloor,
\]

whose through-rank is three for odd \(n\) and four for even \(n\).  Theory210
forms the relative complex consisting of native vertices, edges, diamonds,
cubes, and directed theta cells meeting this layer, modulo the next ideal.

The layer is simultaneously a Green principal factor.  Its left and right
coordinates are the ballot-tuple sets \(T_{n,k}\), so its diagram vertices
are addressed by

\[
T_{n,k}\times T_{n,k}.
\]

The structural use of these coordinates follows the unique bounded normal
forms in [East's Temperley–Lieb presentation](https://arxiv.org/abs/2101.02862)
and the rank-layer, trivial-\(H\)-class, and Graham–Houghton description in
[Dolinka–East–Gray–Mitchell–Ruškuc](https://arxiv.org/abs/1404.2359).
Those source-level facts determine the carrier; the native homology is still
computed independently.

The exact relative profiles are:

| \(n\) | \((\dim C_0,\dim C_1,\dim C_2,\dim C_3)\) | \((\operatorname{rk}d_1,\operatorname{rk}d_2,\operatorname{rk}d_3)\) | \((b_0,b_1,b_2,b_3)\) |
|---:|---:|---:|---:|
| 3 | (1, 2, 2, 0) | (1, 1, 0) | (0, 0, 1, 0) |
| 4 | (1, 3, 5, 2) | (1, 2, 2) | (0, 0, 1, 0) |
| 5 | (16, 54, 83, 58) | (16, 38, 44) | (0, 0, 1, 14) |
| 6 | (25, 112, 241, 256) | (25, 87, 153) | (0, 0, 1, 103) |
| 7 | (196, 958, 2074, 2376) | (196, 762, 1311) | (0, 0, 1, 1065) |
| 8 | (400, 2412, 6710, 10350) | (400, 2012, 4697) | (0, 0, 1, 5653) |

This upgrades the former two-prime \(TL_8\) probe to an exact computation.
More importantly, every pivot of \(d_2\) and of the augmented matrix
\([d_3\mid z]\), where \(z\) is a residue, is \(\pm1\).  Thus the relevant
lattices are saturated: the conclusion is integral \(H_2\cong\mathbb Z\),
not merely rational rank one.  Every residue wholly contained in the layer
reduces to \(\pm z\).

The Graham–Houghton sandwich graphs are connected in all six clients, with
cycle ranks

\[
0,0,3,4,71,109.
\]

Their connectivity is retained as semigroup geometry and is not substituted
for the native \(H_2\) calculation.

Exact data and unit-minor certificates are in
[`theory210-rees.json`](theory210-rees.json).

## 2. One-sided circles and the collision fold

Fix either the left or the right ballot coordinate and retain only the
corresponding normalization actions, relative to the deeper ideal.  In every
client from \(TL_3\) through \(TL_8\), both reflected one-sided complexes
satisfy

\[
H_0=0,\qquad H_1\cong\mathbb Z,\qquad H_2=0.
\]

This gives a concrete factor interpretation of the two-sided class: one
circle belongs to each Green coordinate, while the native receiver folds
parallel operation occurrences and square witnesses onto common incidence
addresses.  The unique \(H_2\) class is compatible with a product of the two
circle classes after this collision fold.

That last phrase is intentionally weaker than an identification theorem.
Theory210 constructs a normalized product detector abstractly, but an
all-rank proof that the external product descends through the collision kernel
is still open.

Lexicographic unit elimination leaves exactly one critical degree-two class
in every finite client.  It also leaves the degree-three sequence

\[
0,0,14,103,1065,5653.
\]

This is a mathematically useful negative result.  The current receiver has no
four-cells, so it cannot certify strict coherence among every preferred
normalization path once \(n\ge5\).  Changing the path convention cannot remove
this obstruction; a native rank-four completion is required.  None of this
weakens the degree-two comparison.

The factor, collision, and Morse records are in
[`theory210-factor-core.json`](theory210-factor-core.json).

## 3. Primitive cocycles and the correct stabilization

For each finite relative complex, reverse integral elimination constructs a
primitive cochain \(\varphi_n\) satisfying

\[
\varphi_n(\operatorname{im}d_3)=0,
\qquad
\varphi_n(z)=1.
\]

All coefficients are \(\pm1\), with support sizes

\[
1,3,12,46,135,636
\]

for \(n=3,\ldots,8\).

The ordinary one-strand Markov closure from Theory209 remains a valid negative
experiment: its canonical gauge kills the residue and it changes the parity
core.  The correct Green-layer stabilization is instead

\[
c_n:TL_n\longrightarrow TL_{n+2},
\]

obtained by tensoring on the right with the rank-zero \(TL_2\) cap-cup block.
It preserves through-rank three or four and gives relative chain maps in the
four exact clients

\[
3\to5,qquad4\to6,qquad5\to7,qquad6\to8.
\]

Each map sends the selected primitive residue to a registered primitive
residue, sends every source native boundary into the target native boundary
lattice, and induces multiplication by \(+1\) on \(H_2\).  Stronger still,

\[
\boxed{c_n^*\varphi_{n+2}=\varphi_n}
\]

coefficient-for-coefficient in every available client.  Hence Theory210 has
two finite split integral towers:

\[
3\to5\to7,
\qquad
4\to6\to8.
\]

This does not yet constitute induction to all ranks.  It isolates the exact
missing datum: a cap-natural parameterized unit matching, equivalently a
normalized inverse cocycle family, on both parity towers.

Full maps and functionals are in
[`theory210-cocycle.json`](theory210-cocycle.json).

## 4. The conditional all-rank theorem

The finite evidence reduces arbitrary-rank generation to two combinatorial
premises:

1. the East normalizer admits a parameterized integral unit matching proving
   one-sided low-degree exactness;
2. the degree-two kernel of the occurrence-to-incidence collision fold is
   acyclic.

If these hold, every penultimate Green layer has integral
\(H_2\cong\mathbb Z\), primitively generated by its native \(A_2\) residue.
If, in addition, the matching is natural under the cap maps, the rank-three
and rank-four base cases propagate nonvanishing to every \(n\ge3\).

Strict coherent comparison requires a third, independent premise: native
four-cells killing the relative \(H_3\) defect.  Thus the updated hierarchy is

\[
\text{finite integral comparison}
\;<\;
\text{all-rank relative comparison}
\;<\;
\text{strict coherent comparison}.
\]

## 5. Consequences across the unified framework

Work2 now has four visibly separate stages: a cocycle observes a primitive
relative class; finite cap maps transport it natively; an all-rank unit
matching would realize the infinite tower; and rank-four cells would supply
strict path coherence.  Observer success is not confused with either native
realization.

Object-per-dimension gains a genuine multigrading.  Ordinary chain degree
\(q\), Jones through-rank \(r\), filtration depth \(f\), and relative
attachment rank \(a\) carry different semantics.  The relative \(H_3\)
obstruction demonstrates why collapsing them into one dimension label loses
information.

The fold line acquires an exact collision residual: parallel generator
occurrences and square witnesses are forgotten when passing to bare
incidence, while cube/theta data repair only the registered degree-three
collisions.  The lost rank-four coherence remains measurable.

Poly/factorization becomes homological and stable, not just normal-form
syntax.  Ballot-square strata now carry integral homology, primitive dual
observers, and cap transport.  ETP and EML receive guarded search schemas,
but no transfer is promoted until their own rank-drop and collision cells are
constructed natively.

Fourteen receiver- and authority-typed coordinates and seven guarded adapters
are recorded in
[`theory210-propagation.json`](theory210-propagation.json).

## 6. Formal, grammar, and atlas status

Three Lean modules prove the stable algebraic kernel:

- integral decomposition into a native boundary plus a unique residue
  coefficient;
- primitivity of the residue detected by an integral cocycle;
- reflection of native membership under a cap-natural detector;
- injectivity modulo native boundaries;
- normalization of the product of two one-sided detectors;
- separate odd/even two-step induction;
- the logical separation of \(H_2\) comparison from rank-four coherence;
- finite, source-structural, conditional-all-rank, and conjectural authority.

The default Lean build exports 162 declarations from the three Theory210
modules with only the accepted foundational axioms.  The source audit finds no
placeholders, project axioms, native-decision shortcuts, unsafe declarations,
or trivial proposition aliases.

The campaign appends 192 work receipts, six validated phases, fourteen
executable guarded schemas, fourteen first-class coordinates, six higher
atlas cells, and eight retained frontier residuals.  The grammar has 25,391
entries after the delta.  The global relation atlas has 23,952 nodes, 25,623
edges, 5,370 higher cells, 166,170 proof routes, and 4,249 residual
signatures.  Its new semantic digest is
`caac31360d070f3b8cf79c823f4986e35645611b7c7d05458c405f0b9ce5987b`.

Every scientific artifact was independently reconstructed from pinned
Theory209 parents.  No historical work was replayed and no proposal was
automatically promoted.

## 7. Ranked successor frontier

The highest-leverage successor is the recursive cap-unit matching.  The exact
restriction identities suggest that the finite echelon gauges are shadows of
a combinatorial rule in East tuple coordinates.  Discovering that rule would
turn the two finite cap towers into an all-rank theorem.

The next two priorities are complementary:

1. contract the occurrence-to-incidence collision kernel uniformly, closing
   all-rank generation;
2. construct native four-cells spanning the relative \(H_3\), closing strict
   Squier coherence rather than only degree-two comparison.

External-product descent, a direct East-normalizer shelling, a loop-retaining
Kauffman lift, Coxeter/Hecke transfer, and guarded ETP/EML factor cores remain
live orthogonal paths.  Their evidence is retained rather than frozen as
ontology.

> **Freeze evidence, not ontology.**
