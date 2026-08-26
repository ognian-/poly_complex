# Work 138 — Integral occurrence-fold fibers through arity four

## 1. Outcome

Work 138 finds the first exact higher-dimensional bridge promised by the
operation-fold charter.

For a neutral family of labelled occurrences, a normalized quotient state is
a set partition.  At such a state, a finite family of pending binary
identifications gives an execute/skip cube precisely when every subset has a
different quotient outcome.  Exhaustively through arity four, this condition
is equivalent to saying that the pending identifications form a forest on the
current blocks.

Consequently the operational occurrence-fold complex and the independently
built partition--forest complex are related by literal signed basis
permutations

\[
U_q:C_q^{\mathrm{occ}}(m)\longrightarrow C_q(P_m)
\]

satisfying

\[
D_q^{P_m}U_q=U_{q-1}D_q^{\mathrm{occ}},
\qquad
U_q^{-1}=U_q^{\mathsf T}.
\tag{138.1}
\]

The comparison also intertwines the signed \(S_m\)-actions and singleton
insertion.  It is an integral chain isomorphism for every released instance
\(1\le m\le4\).

The most important conceptual result is not that every operation fold is a
partition forest.  It is the narrower statement:

> Partition forests are the bare geometry of independent, semantics-neutral,
> binary occurrence identifications.

They deliberately forget types, ports, placement, context, named proof
lineage, and operation semantics.  Those omissions are now measured rather
than hidden.

The release gate reports

```text
Summary: 89 passed, 0 failed; 13 attacks rejected
```

The production report digest is

```text
c439ba43876ebaadf276082b6ee63f6c2c8b2e7002b2c989a29379656089d1fd
```

and the clean-room reviewer digest is

```text
9f29e4ffe8f61be5560f670cf5afa409b1ec7547a3870d03eae42f9d5f6f19dc
```

## 2. Why a new layer was necessary

The Work-135 `OperationFold` object represents one completed quotient.  This
is the right object for a state, but not for a family of states and the cells
between them.

The distinction already appears at \(m=2\):

- one static fold can store either the separate or merged partition;
- \(P_2\) contains both states and an oriented interval between them;
- the interval has execute and skip faces;
- a pending identification is not an accepted final `MergeDecision`.

At \(m=3\), reusing final merge decisions as pending axes becomes actively
wrong.  Two pairwise decisions can describe a history of choices without
being the single final witness required for a three-member quotient class.

Work 138 therefore leaves `OperationFold` intact and adds a distinct
occurrence-complex layer.  This is an evidence-driven API boundary, not a
replacement ontology.

## 3. The operational construction

Fix \(m\) labelled use ports.  A state is a restricted-growth tuple

\[
s=(s_0,\ldots,s_{m-1}),
\]

where equal entries denote occurrences whose computation has been shared.
States are enumerated by breadth-first binary merging from

\[
(0,1,\ldots,m-1).
\]

No set-partition generator is used on this side.

At a state \(s\), a proposal \((a,b)\) joins two current classes.  For a
proposal family \(H\), Work 138 retains the complete table

\[
S\subseteq H\longmapsto s/S.
\]

The family is Boolean-independent exactly when this table has \(2^{|H|}\)
different normalized states.

An oriented \(q\)-cell is

\[
(s,h_0\wedge\cdots\wedge h_{q-1}).
\]

Its two faces in coordinate \(i\) are deletion and execution:

\[
d_i^0(s,H)=(s,H-h_i),
\qquad
d_i^1(s,H)=(s/h_i,H/h_i).
\]

With zero-based coordinates, the integral boundary is

\[
\partial(s,H)
=
\sum_i(-1)^i
\left(
\epsilon_i(s/h_i,H/h_i)-(s,H-h_i)
\right),
\tag{138.2}
\]

where \(\epsilon_i\) transports the inherited wedge order to the canonical
order after normalization.

The implementation retains both completeness and soundness:

- the BFS state set is closed under every binary merge;
- every proposal subset is enumerated;
- every retained cell has all Boolean corners;
- every omitted candidate fails the Boolean test.

## 4. The independent partition--forest construction

The reference builder shares no state enumerator with the operational side.
It recursively enumerates set partitions \(\mathcal P\) of \([m]\), then
enumerates simple graph forests \(F\) on the blocks of \(\mathcal P\).

Its integral chain groups are

\[
C_q(P_m;\mathbb Z)
=
\bigoplus_{\mathcal P\vdash[m]}
\bigoplus_{\substack{F\subseteq K_{\mathcal P}\\
F\text{ forest},\ |F|=q}}
\det_{\mathbb Z}E(F).
\tag{138.3}
\]

An edge order represents determinant-line orientation; the opposite order is
the negative of the same generator, not a second cell.

The comparison sends a state label \(a\) to the block

\[
B_a=\{i:s_i=a\}
\]

and a proposal \((a,b)\) to the block edge \((B_a,B_b)\).  This is checked as
a degreewise signed bijection, not inferred from equal ranks or homology.

## 5. Exact low-arity census

The operational enumeration and partition--forest reference agree exactly:

| \(m\) | states | all proposal families | admitted cells | chain ranks |
|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 1 | \((1)\) |
| 2 | 2 | 3 | 3 | \((2,1)\) |
| 3 | 5 | 15 | 14 | \((5,6,3)\) |
| 4 | 15 | 127 | 95 | \((15,31,33,16)\) |

The boundary data are:

| complex | boundary ranks | nonzero entries |
|---|---|---|
| \(P_1\) | \(()\) | \(()\) |
| \(P_2\) | \((1)\) | \((2)\) |
| \(P_3\) | \((4,2)\) | \((12,12)\) |
| \(P_4\) | \((14,17,16)\) | \((62,132,96)\) |

Integral Smith reduction gives

\[
\begin{aligned}
H_*(P_1;\mathbb Z)&=(\mathbb Z),\\
H_*(P_2;\mathbb Z)&=(\mathbb Z,0),\\
H_*(P_3;\mathbb Z)&=(\mathbb Z,0,\mathbb Z),\\
H_*(P_4;\mathbb Z)&=(\mathbb Z,0,\mathbb Z/2,0).
\end{aligned}
\tag{138.4}
\]

For \(P_4\), the last boundary has Smith diagonal

\[
\operatorname{diag}(1^{15},2).
\]

This calculation uses saturated integral kernels.  Rational ranks alone would
erase the main result.

## 6. A transparent order-two class

On the discrete four-block partition, isolate occurrence \(0\) and use the
three edges among \(1,2,3\).  In the canonical degree-two basis, define

\[
z=[12\wedge13]-[12\wedge23]+[13\wedge23].
\tag{138.5}
\]

This is the relabelled singleton insertion of the primitive \(P_3\) top
generator.  The implementation separately checks that the \(P_3\) chain is
closed and generates its rank-one integral kernel.

In the lexicographically ordered sixteen-tree basis of \(C_3(P_4)\), let

\[
y=(2,-1,-1,1,1,0,1,-1,-1,-1,-1,0,-1,-1,1,0).
\tag{138.6}
\]

Direct multiplication gives

\[
d_2z=0,
\qquad
d_3y=2z.
\tag{138.7}
\]

The map \(d_3\) is injective over \(\mathbb Q\).  If \(z=d_3w\) for an
integral chain \(w\), then injectivity applied to

\[
d_3y=2d_3w
\]

would force \(y=2w\).  This is impossible because \(y\) has odd entries.
Thus \([z]\) has exact order two.

Modulo two, \(y\) is supported on the twelve path-shaped spanning trees and
omits the four stars.  The complete \((z,y)\) fixture is transported through
the occurrence/partition adapter and rechecked on the operational boundary
matrices.

## 7. Orientation is load-bearing

If the contraction transport sign \(\epsilon_i\) in (138.2) is omitted, all
tests through \(m=3\) still pass.  At \(m=4\), however, the naïve product

\[
\partial^2
\]

has exactly 26 nonzero entries.  This is the first released arity at which
normalizing a contracted block can reverse the order of surviving axes.

The failure is useful evidence: the torsion is not merely set-partition
combinatorics.  It depends on coherent integral orientation transport.

## 8. Sharp controls

### Cyclic proposals

At the discrete three-occurrence state, the triangle

\[
\{01,02,12\}
\]

has eight subsets but only five quotient outcomes.  It is not a 3-cell.  This
is the sole rejected candidate at \(m=3\).

### Duplicate proof axes

Two proof-distinct proposals with the same endpoints have four subsets but
only two quotient outcomes.  The neutral partition carrier cannot retain that
lineage multiplicity.

### Missing interchange

For a selected two-axis cell, retain its four vertices and four edges but
remove its unique same-boundary 2-cell.  Exact integral homology of the
remaining four-cycle gives

\[
H_1\cong\mathbb Z.
\]

Endpoint equality therefore does not manufacture a native interchange
filler.

### Forgotten labels

The fifteen labelled partitions of four ports collapse to the five integer
partitions of \(4\) if port identity is forgotten.  Labels are part of the
carrier, not cosmetic metadata.

## 9. The typed Work-132 pilot

The frozen Work-132 scalar tree has nine operation occurrences.  Its repeated
coordinates have profile

\[
2+2+2+2+1:
\]

two occurrences each of

\[
x,\quad \log x,\quad y,\quad \log x+y,
\]

and one multiplication root.

The `add-left/add-right` pair supplies one honest contextual \(P_2\) pilot:

- the separate endpoint has nine quotient classes;
- the add-only endpoint has eight;
- both retain all thirteen source incidences;
- the oriented boundary is `merged - separate`;
- source lift and the left/right \(S_2\) context action are checked.

All sixteen statewise choices of the four pair merges validate as static
quotients.  This is useful evidence for a typed candidate of shape

\[
(P_2)^4,
\]

whose rank polynomial would be

\[
(2+t)^4=(16,32,24,8,1).
\]

It is not \(P_4\): the four axes have different semantic coordinates.  Nor is
it yet a product theorem, because the interchange cells and their context
compatibility have not been constructed.  This is exactly the kind of
promising unfrozen edge that the discovery rule asks us to retain.

## 10. The Work-44 comparison

The bounded Work-44 fiber \(X_x\) has exact chain ranks

\[
(50,111,83)
\]

and homology

\[
(\mathbb Z,0,\mathbb Z^{21}).
\]

Its \(x\)-leaf census is

| number of \(x\) leaves | terms |
|---:|---:|
| 1 | 38 |
| 2 | 10 |
| 3 | 2 |
| 4 | 0 |

Thus Work 44 contains no pure four-use \(x\) term or induced \(P_4\) carrier.
The two three-use terms remain equal to \(x\) because zero annihilates their
extra occurrences; they are not neutral copies.

There is nevertheless a useful contextual relation.  The additive-zero tower

\[
0+0+0+x\to0+0+x\to0+x\to x
\]

and multiplicative-one tower

\[
1\cdot1\cdot1\cdot x\to1\cdot1\cdot x\to1\cdot x\to x
\]

have isomorphic underlying undecorated cellular complexes.  Each has ranks

\[
(4,6,4),
\]

boundary ranks \((3,3)\), and homology

\[
(\mathbb Z,0,\mathbb Z).
\]

The add-zero and mul-one decorations are not preserved; the isomorphism is
explicitly recorded only after forgetting them.  Although this homology agrees
with \(P_3\), the chain ranks \((4,6,4)\) and \((5,6,3)\) differ, so homology
does not identify the carriers.

The only cross-carrier object constructed here is the directed augmentation
cospan

\[
P_4\longrightarrow *_x\longleftarrow X_x.
\tag{138.8}
\]

Both chain maps and all degree shapes are stored explicitly.  The direct
\(P_4\)-to-\(X_x\) map field is literally absent.  Both augmentations forget
positive-degree topology, including the order-two class.

## 11. Formal generic promotions

The Lean module `OccurrencePartitionAdapter.lean` proves, without proof
escapes:

1. signed degreewise bijections commuting with boundaries produce a finite
   based-chain isomorphism;
2. the inverse also transports boundaries and the isomorphism maps cycles to
   cycles;
3. an additive map sends an order-two element to zero in a target without
   two-torsion;
4. integral coefficient functions are two-torsion-free;
5. an equivariant bijection transports relabel identity and composition laws.

The concrete finite enumeration and Smith certificates remain executable
evidence rather than being silently upgraded to all-arity Lean theorems.

## 12. Independent review

The clean-room reviewer reconstructs the complete result without importing
the operational builder, partition--forest builder, adapter, or integral-chain
certificate module during construction.  Only after sealing its independent
evidence does it compare public artifacts.

It independently agrees on:

- every cell and signed boundary through \(m=4\);
- the \(1,3,14,95\) admitted-cell counts;
- all boundary ranks, nonzero counts, Smith data, and homology;
- every signed adapter matrix and \(S_m\)-action;
- singleton naturality;
- the order-two witness;
- the \(5/8\), \(2/4\), and 26-entry controls.

A second red-team pass identified and caused the release to tighten four
claims: explicit cospan maps replaced Boolean assertions, the tower
isomorphism became explicitly undecorated, the \(P_3\) generator check became
executable, and the missing-square homology/filler census became computed.

## 13. What is promoted

Within the released finite range:

1. Boolean occurrence-fold cells and partition forests are naturally,
   \(S_m\)-equivariantly, integrally chain-isomorphic.
2. Boolean execute/skip independence is equivalent to forest acyclicity.
3. \(P_4\) has an explicit order-two class that is the relabelled singleton
   stabilization of the \(P_3\) top generator.
4. determinant-line transport is required and first detected at \(m=4\).
5. the two selected Work-44 identity towers have isomorphic underlying
   undecorated cellular complexes.

## 14. What remains deliberately unpromoted

- No all-arity occurrence/partition theorem is claimed.
- No arbitrary typed operation family is identified with \(P_m\).
- Partition forests do not retain ports, placement, context, type, or proof
  lineage.
- The four Work-132 coordinates are not one \(P_4\) coordinate.
- The sixteen Work-132 static quotients do not yet prove \((P_2)^4\)
  interchange.
- The Work-132 explicit-copy DAG is not identified with its tree quotient.
- Work 44 contains no pure \(P_4\) subfiber.
- The Work-44 tower isomorphism does not preserve operation decorations.
- The cospan (138.8) supplies no direct cross-carrier chain map.
- Equal homology does not imply equal cellular carriers.
- No byte-for-byte Paper-3 matrix artifact was available; the formula and
  reported homology table were reconstructed independently from the pinned TeX
  source.

## 15. Discovery consequence

The result isolates a reusable piece of the prospective global theory:

\[
\boxed{
\text{quotient state}
+
\text{independent pending directions}
+
\text{orientation transport}
\Longrightarrow
\text{integral higher topology}.
}
\]

The topology does not come from the scalar value \(x\), and it does not
require different named operations.  It already appears in the geometry of
how four labelled uses may be shared.

At the same time, the contextual tests show exactly what this bare geometry
cannot see.  This gives Work 139 a clean next question: compare native Work-44
cells, declared quotient cells, and semantic Čech completions without
confusing a completion with native evidence.
