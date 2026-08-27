# Work 183 — the factor semantic-state functor

Status: complete.

Date: 2026-08-28.

Third work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 183 constructs the first literal sector instance of the Work-182
theorem.  The four-coordinate factor-normalization cube is no longer only a
table of sixteen corners along one seed.  It becomes a typed finite functor

\[
X_{\mathrm{fac}}:J(A_4)\longrightarrow\mathsf{FinMap}_{\mathrm{fac}},
\tag{183.1}
\]

where (A_4) is the four-event antichain and the target consists of exact
finite affine-defect state sets and deterministic maps.

The construction ranges over all

\[
(\mathbb Z/3)^4
\tag{183.2}
\]

defect vectors on the four Work-170 named bases.  It therefore tests
noninjective normalization maps on non-singleton objects rather than merely
repackaging one route.

## 2. State objects and cover maps

Fix a section anchor

\[
a=(a_0,a_1,a_2,a_3)\in(\mathbb Z/3)^4.
\tag{183.3}
\]

At an ideal (I\subseteq\{0,1,2,3\}), define

\[
X_a(I)=\{d\in(\mathbb Z/3)^4:d_i=a_i\text{ for }i\in I\}.
\tag{183.4}
\]

For an enabled coordinate (e\notin I), the cover update is

\[
n^a_{I,e}(d)_i=
\begin{cases}
a_e,&i=e,\\
d_i,&i\ne e.
\end{cases}
\tag{183.5}
\]

Each ideal has its own type token.  The sixteen objects contain 256 state
occurrences in total:

\[
\sum_{I\subseteq[4]}3^{4-|I|}=4^4=256.
\tag{183.6}
\]

There are 32 typed cover maps and 24 enabled-pair diamonds.  All diamonds
commute exactly because distinct normalizations modify distinct coordinates.
The Work-182 extension then gives all 81 inclusion maps and all 256
composition triples:

| layer | checks | failures |
|---|---:|---:|
| local diamonds | 24 | 0 |
| ideal intervals | 81 | 0 |
| identity/composition triples | 256 | 0 |

## 3. Exact factor coordinates and semantic release

The code uses Work 159's literal bijection

\[
R_{\mathrm{fresh}}\cong S_{\mathrm{named}}\times\mathbb F_3
\tag{183.7}
\]

at every coordinate.  Encoding and decoding all 81 defect vectors contributes
162 roundtrip checks with no failure.

Every state code is reconstructed as four raw factor rows and released again
through `factor_forward`.  Across all 256 object-state occurrences, the named
support trace is unchanged:

\[
\rho\,n^a_{I,e}=\rho.
\tag{183.8}
\]

Thus the release is a natural constant observable on the state diagram.  This
does not make normalization invertible: each pending coordinate has three
possible defects and its cover map collapses them to one anchor value.

## 4. Recovery of the Work-170 seed

The original seed has defect vector

\[
(1,2,1,2).
\tag{183.9}
\]

All 24 event orders are evaluated through the new maps.  Their 96
intermediate updates agree with the corresponding active-coordinate corners,
all reach code zero, and all retain one released named trace.  The new
functor therefore contains the Work-170 route cell as a literal trajectory,
rather than replacing it with a different calibration.

## 5. Face restriction

For each coordinate, Work 183 fixes it either at its seed value or at the
zero section and varies the other three coordinates.  These eight faces
give:

| check | cases | failures |
|---|---:|---:|
| face objects | 64 | 0 |
| face cover maps | 96 | 0 |
| released face states | 512 | 0 |

This is a semantic restriction statement: the fixed coordinate remains fixed
under every remaining cover map.  It agrees with the Work-170 lower/upper
face interpretation on the chosen seed.

## 6. Reindexing is a strict diagram isomorphism

All 24 coordinate permutations act simultaneously on:

* ideals and event tokens;
* defect vectors;
* the four named bases;
* object type tokens; and
* normalization arrows.

The resulting components are bijections and all squares commute:

| layer | checks | failures |
|---|---:|---:|
| object components | 384 | 0 |
| naturality squares | 768 | 0 |
| released state values | 6,144 | 0 |

A coordinate merge is noninjective on the 81 vectors and is not admitted as
reindexing.  It may later be studied as a quotient or sharing-like fold, but
not silently promoted to an isomorphism.

## 7. Translation requires the translated section

For every vector (v\in(\mathbb Z/3)^4), translation gives components

\[
t_v:X_0(I)\longrightarrow X_v(I),
\qquad d\longmapsto d+v.
\tag{183.10}
\]

The correct naturality law is

\[
t_v\,n^0_{I,e}=n^v_{I,e}\,t_v.
\tag{183.11}
\]

All 81 anchors, 1,296 object components, 2,592 cover squares, and 20,736
release comparisons pass.  Every component is bijective.

The fixed-zero control instead asks translation to commute with normalization
back to zero.  It fails for all 80 nonzero vectors, across 2,336 typed/domain
or value squares.  This sharpens Work 175's conclusion:

\[
\boxed{\text{translation covariance belongs to the update together with its
section anchor}.}
\tag{183.12}
\]

## 8. Earned theorem instances

The factor sector now supplies four literal instances:

1. cover diamonds extend to every ideal inclusion;
2. the named polynomial-support release is a natural constant observable;
3. coordinate permutations are strict diagram isomorphisms; and
4. affine translation is natural only with the translated section.

These are semantic state laws, not merely equal endpoint counts.

## 9. Retained boundaries

Work 183 does not assert:

* that these four selected bases exhaust factorization behavior;
* that a raw factor graph chooses its own normalization or contraction plan;
* invertibility of normalization from release constancy;
* that nonbijective coordinate maps are reindexings;
* bare translation naturality with a fixed zero section;
* unique factorization from the state functor; or
* identity of the factor target with the future EML target.

## 10. Verification

The release gate freshly reconstructs the zero-section diagram, checks all
diamonds, intervals, and composition triples, verifies exact seed and face
behavior, and checks every reindexing and translation component.  Ten focused
mutations plus a corrupt seal are rejected.  No predecessor experiment is
replayed.

The executable report has identifier

```text
Coh_poly/work183-factor-semantic-state/v1
```

and digest

```text
1623bdd17f9a199b150c571fec090a5004b07bb858184f339df794be22060b2f
```

The next work constructs the guarded safe-real EML functor and classifies its
sharing fold.
