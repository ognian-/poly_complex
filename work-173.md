# Work 173 — integral staircase carrier equivalence

Status: complete.

Date: 2026-08-27.

Fifth work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 172 showed cellwise that the signed staircase sum respects native
boundaries.  Work 173 assembles those local sums into complete finite
simplicial carriers and obtains the stronger result that was still missing:

\[
C_*(K)
\mathop{\longrightarrow}^{T}
C_*(\operatorname{St}(K))
\mathop{\longrightarrow}^{R}
C_*(K)
\tag{173.1}
\]

is an integral deformation retraction on each of the nine released fixtures.
Explicit integer matrices satisfy

\[
RT=1,
\qquad
dR=Rd,
\qquad
dH+Hd=1-TR.
\tag{173.2}
\]

This is not a comparison by matching Betti numbers.  Each simplicial face is
tagged by the unique smallest declared native carrier containing it, every
matrix equation is checked over \(\mathbb Z\), and the independent review
reconstructs the subdivision without importing the production module.

The most informative positive result is literal torsion transport.  The
transparent neutral \(P_4\) cycle remains a nonboundary class of exact order
two after subdivision.  The most informative boundary is that the mechanically
transported colored releases land on the target retract, not on every
simplicial chain generator.  They are typed chain maps, but they are not yet
direct simplicial maps.

In compact terms: P4 torsion survives exactly, while every typed release keeps
its declared source, target, and chain-level scope.

## 2. Carrier-preserving subdivision

For a native Boolean cell \(c\), every permutation of its axes supplies an
oriented top simplex.  Every face of that simplex is assigned to the smallest
native face of \(c\) containing all of its vertices.  Thus a diagonal remains
inside its square, an exterior edge receives its actual native edge token, and
parallel colored cells are never identified merely because their endpoint
states agree.

Let \(\sigma(c)\) denote the Work-172 signed staircase chain.  The global map
is

\[
T(c)=\sigma(c).
\tag{173.3}
\]

The construction found zero ambiguous minimal carriers in all nine fixtures.
It also recovered the exact native boundary matrices, including all seven
nontrivial orientation transports already detected in neutral \(P_4\).

The complete census is:

| carrier | native ranks | simplicial ranks | top simplices | all simplices |
|---|---|---|---:|---:|
| factor \(Q_4\) | \((16,32,24,8,1)\) | \((16,65,110,84,24)\) | 168 | 299 |
| \(P_1\) | \((1)\) | \((1)\) | 1 | 1 |
| \(P_2\) | \((2,1)\) | \((2,1)\) | 3 | 3 |
| \(P_3\) | \((5,6,3)\) | \((5,9,6)\) | 17 | 20 |
| neutral \(P_4\) | \((15,31,33,16)\) | \((15,80,162,96)\) | 208 | 353 |
| disjoint four-color cube | \((16,32,24,8,1)\) | \((16,65,110,84,24)\) | 168 | 299 |
| coupled color triangle | \((5,9,3)\) | \((5,12,6)\) | 20 | 23 |
| coarse colored \(P_4\) | \((15,60,63,16)\) | \((15,139,222,96)\) | 297 | 472 |
| fine colored \(P_4\) | \((15,70,84,24)\) | \((15,178,312,144)\) | 397 | 649 |

The equality of both rows for factor \(Q_4\) and the disjoint four-color cube
is deliberately only a census equality.  Their tokens and semantic sources
remain distinct.

## 3. Retraction and homotopy

The retraction is built inductively inside declared carriers.  On vertices it
is the native vertex map.  Once \(R\) is known below degree \(q\), the image of
a simplicial \(q\)-simplex is an integral solution of

\[
dR(\sigma)=R(d\sigma)
\tag{173.4}
\]

inside the native closure of its support cell.  Smith reduction is used only
to solve this exact lattice equation.  It neither rationalizes coefficients
nor merges carriers.

The same procedure constructs \(H\) recursively by solving

\[
dH(\sigma)
=
(1-TR)(\sigma)-H(d\sigma)
\tag{173.5}
\]

inside the simplicial closure of the same carrier.  All solutions are
integral.  Direct review checks 106 subdivision, retraction, strict-inverse,
and homotopy equations with no failure.

The selected Smith fills are not canonical.  Their value here is evidence of
existence together with exact replayable matrices.  Work 173 therefore
promotes an integral deformation retraction for the released finite carriers,
not a preferred or functorial inverse.

## 4. Exact integral homology

The native and subdivided homology tables agree in all nine cases:

| carrier | integral homology |
|---|---|
| factor \(Q_4\) | \((\mathbb Z,0,0,0,0)\) |
| \(P_1\) | \((\mathbb Z)\) |
| \(P_2\) | \((\mathbb Z,0)\) |
| \(P_3\) | \((\mathbb Z,0,\mathbb Z)\) |
| neutral \(P_4\) | \((\mathbb Z,0,\mathbb Z/2,0)\) |
| disjoint four-color cube | \((\mathbb Z,0,0,0,0)\) |
| coupled color triangle | \((\mathbb Z,\mathbb Z^2,0)\) |
| coarse colored \(P_4\) | \((\mathbb Z,\mathbb Z^5,\mathbb Z^6,0)\) |
| fine colored \(P_4\) | \((\mathbb Z,\mathbb Z^6,\mathbb Z^{10},0)\) |

This simultaneously keeps three phenomena apart: the contractible literal
cubes, the free cycles created by missing joint colored cells, and the
orientation-sensitive torsion in neutral \(P_4\).

## 5. Literal neutral \(P_4\) torsion

In the native occurrence basis, let \(z\) be the three-entry cycle at indices
\(30,31,32\), with coefficients \((1,-1,1)\), and let \(y\) be the frozen
thirteen-entry filler.  Work 138 established

\[
dz=0,
\qquad
dy=2z,
\qquad
[z]\ne0.
\tag{173.6}
\]

The transported chains have respectively 6 and 78 nonzero coefficients, and
the executable matrices verify

\[
d(Tz)=0,
\qquad
d(Ty)=2Tz,
\qquad
R(Tz)=z,
\qquad
R(Ty)=y.
\tag{173.7}
\]

If \(Tz\) were a boundary, applying the chain map \(R\) would make \(z\) a
native boundary.  Hence \([Tz]\) has exact order two.  Smith reduction of the
subdivided complex independently returns \(H_2\) torsion \((2)\).

The rational harmonic sector still sees no such class.  This is retained as a
hard boundary for the metric/Hodge work: rational nullity cannot certify
integral torsion.

## 6. Typed release transport

Let \(F:C_*(K_{\mathrm{color}})\to C_*(P_4)\) be either frozen
colored-to-neutral release.  Work 173 constructs

\[
F_{\operatorname{St}}
=
T_{P_4}\,F\,R_{\mathrm{color}}.
\tag{173.8}
\]

Both instances satisfy the chain law and the two strict squares

\[
F_{\operatorname{St}}T_{\mathrm{color}}=T_{P_4}F,
\qquad
R_{P_4}F_{\operatorname{St}}=FR_{\mathrm{color}}.
\tag{173.9}
\]

Their degreewise ranks remain

```text
(15, 31, 33, 16).
```

The Work-160 connecting data therefore transfers through explicit typed
release maps: both connecting classes have exact order two, neither neutral
torsion class has a colored homology lift, and neither colored-to-neutral map
has a chain section.  The positive fine-to-coarse chain split remains a
separate control.

Equation (173.8) does not yet give a direct simplicial basis map.  Its image is
the target subdivision retract, whose ranks are the native ranks, rather than
all \((15,80,162,96)\) simplicial generators.  Freezing that limitation avoids
mistaking a transported chain equivalence for a combinatorial simplicial
release.

## 7. Independent reconstruction

The clean review imports no Work-173 production code.  It independently:

- rebuilds the nine native carriers and their incidences;
- enumerates every staircase simplex and its smallest native support;
- reconstructs all simplicial boundaries and integral homology tables;
- verifies all 22 positive-degree subdivision chain squares;
- recovers the 6-entry cycle and 78-entry filler in subdivided \(P_4\); and
- rechecks all six native colored-release chain squares.

It then imports the public artifact and directly multiplies every stored
matrix in the 106 deformation equations.

| review layer | digest |
|---|---|
| clean | df1101b4c4bea2f2ff6e5c5aff3480af3b3e6e596664abf290cc25e15a577efa |
| public | 5bf94573f84b26add8cf61e61720e8d06476e8beafbac5922f6d0fd81fffdd99 |
| combined | 565db3bfd06d0b1d0246026b7321fdefd77957bb67a28dc56e6ca003467b35a0 |

| frozen source | SHA-256 |
|---|---|
| production | b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c |
| review | 92dd1293d2a4014f5896e8455717f397d3e3b8eaf6de025dbb22de62915f5ade |
| gate | 2fc9cf97d332c79c5d5045b9200b40c30a62d4c42bac9698b452f3505c192874 |

Production identifier:

    Coh_poly/work173-staircase-chain-equivalence/v1

Production digest:

    75e24935ce85b040e618e3455f5ef090a769bb854237e243bcbe91318c4adab1

Release result:

    RESULT: 86 passed, 0 failed; 20 attacks rejected

No predecessor experiment is replayed.

## 8. Retained boundary

Work 173 does not claim:

- that equal subdivision ranks identify differently tokenized carriers;
- a canonical or natural choice of the Smith-filled retraction and homotopy;
- a direct simplicial colored-to-neutral basis map;
- surjectivity of equation (173.8) onto all target simplicial chains;
- transport of a connecting class without a literal native chain map;
- visibility of integral torsion in rational Hodge data;
- a simplicial homeomorphism or PL-subdivision theorem for arbitrary cells;
- a full route, witnessed Čech, or formal Čech complex;
- metric, indexed-family, EML, ETP, factorization, or HDAG compatibility; or
- a global ontology of computational cell complexes.

## 9. Next step

Work 174 should use the now-separated carrier and route tokens to build three
comparison objects side by side:

1. the full formal Čech complex of all routes with a common endpoint;
2. the witnessed complex whose cells retain a literal joint source; and
3. the independent state carrier just proved chain-equivalent to its
   staircase subdivision.

The key experiment is whether the forgetful maps among these objects explain
which route coherences are semantic, which are source-witnessed, and why full
Čech contractibility must not be confused with neutral \(P_4\) topology.
