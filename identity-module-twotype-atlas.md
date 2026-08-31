# Identity-module and 2-type atlas

Status: Work 537 publication registry. Date: 2026-08-31.

This atlas indexes the finite panels behind Theory 37.  It is a route map,
not a replacement for the sealed evidence.

## A. Charter and type-state panel

| Item | Frozen result | Artifact |
|---|---|---|
| Campaign | Works 525–537, twelve promotion gates | `apoly/identity_module_twotype_charter.py` |
| Format | candidate, structural law, and actual filler are distinct | `apoly/typed_identity_complex_format.py` |
| Hostile mutations | 24 rejected | `work-526.md` |
| Frozen boundary | v1/v2 evidence unchanged | `work-526.md` |

The v3 state diagram is

~~~text
2-skeleton identity candidate --actual attachment--> 3-cell filler
              |
              +--crossed-module semantics--> structural Peiffer law
~~~

The two arrows have different meanings.  A structural law is not an
automatically materialized topological cell.

## B. Carrier panel

| Dimension | Data | Role |
|---|---|---|
| 0 | `u,m,r` | leaf, middle, root |
| 1 | `f,g,h,x` | two forest edges, alternate route, killed loop |
| 2 | `A,B` | duplicate relators at different bases |
| candidate | `Sigma=A (^{f}B)^-1` | unfilled spherical identity |
| control | directed `n:m->r` | excluded from groupoid inversion |

The open counts are `(3,4,2,0)`.  The source boundary ranks are `(2,1)`,
with rational `(H2,H1,H0)=(1,1,1)`.

Artifacts: `evidence/identity-module-carrier-v3.json`,
`apoly/identity_module_carrier.py`.

## C. Peiffer-survival panel

| Observer | Peiffer word | `Sigma` |
|---|---:|---:|
| based edge boundary | empty | empty |
| face linearization | zero | `(1,-1)` |
| explicit crossed target | zero | `(1,-1)` |
| status in free crossed module | structural identity | nonzero kernel class |

The crossed target is `Z^2 -> Z`, `(a,b)->a+b`, with trivial action.

Artifact: `evidence/identity-module-survival-v1.json`.

## D. Nested transport panel

~~~text
source at u            after f at m       after g/direct at r
A (^{f}B)^-1    --->   A B^-1       ---> A B^-1
g^-1 f^-1 h     --->   g^-1 h       ---> h=z
~~~

Staged and direct transport agree on the carrier, candidate, and every
tested deck translate before reduction.  Basepoint changes conjugate the
residual section; orientation reversal sends `z` to `z^-1`.

Artifact: `evidence/identity-module-nested-transport-v1.json`.

## E. Fox-cover panel

For `R=Z[z,z^-1]`:

\[
d_1=(0,z-1),\qquad
d_2=\begin{pmatrix}1&1\\0&0\end{pmatrix},\qquad
\ker d_2=R(1,-1).
\]

| Carrier | cover `H3` | cover `H2=pi2` | cover `H1` |
|---|---:|---:|---:|
| open, no 3-cell | `0` | `R Sigma` | `0` |
| unit `Sigma` filler | `0` | `0` | `0` |

Seven lifted levels explicitly realize `z^k Sigma=A_k-B_k`.

Artifact: `evidence/identity-module-fox-cover-v1.json`.

## F. Polynomial 2-type panel

For one actual cell along `p(z) Sigma`:

\[
(\pi_1,\pi_2,k)=(\mathbb Z,R/(p),0),
\qquad H_3(\widetilde X)=\operatorname{ann}_R(p).
\]

| `p` | `pi2` | action reading |
|---|---|---|
| `1` or `z` | `0` | Laurent unit kills all translates |
| `2` | `R/(2)` | characteristic torsion |
| `z-1` | `Z` | trivial action |
| `z+1` | `Z` | sign action |
| `(z-1)^2` | `R/(z-1)^2` | first generalized depth |

Open `X` is homotopy equivalent to `S1 wedge S2`; the unit-filled carrier is
homotopy equivalent to `S1`.

Artifact: `evidence/identity-module-twotype-v1.json`.

## G. Specialization panel

For invertible `T`:

\[
(H_3,H_2,H_1,H_0)
=(\ker p(T),\operatorname{coker}p(T),
  \ker(T-I),\operatorname{coker}(T-I)).
\]

The frozen 48-row panel combines eight polynomials with five invertible
two-dimensional transports and one singular directed control.

| Transport | Polynomial | kernel dimension |
|---|---|---:|
| Jordan at 1 | `z-1` | 1 |
| Jordan at 1 | `(z-1)^2` | 2 |
| quarter rotation | `z^2+1` | 2 |

All eight gauge and eight orientation tests pass.  The singular transport is
not promoted to a local system.

Artifact: `evidence/identity-module-specialization-v1.json`.

## H. Observer-intersection panel

| Pair | Shared shadow | Separating observer |
|---|---|---|
| open / null cell | same 2-type | attachment state and cover `H3` |
| `1` / `z` | same 2-type | typed Laurent support |
| `2` / `2z` | same annihilator ideal | chosen cell representative |
| `z-1` / `(z-1)^2` | same root set | multiplicity and Jordan action |
| `2` / `z+1` | same ordinary homology | Laurent module and sign action |
| null / `z-1` | same ordinary `H3,H2` | cover homology and `pi2` action |

Eleven observers retain and forget different data.  Their relation is a
branching visibility diagram, not an ontology identification.

Artifact: `evidence/identity-module-adapter-intersection-v1.json`.

## I. Theorem panel

| ID | Result |
|---|---|
| IM2-1 | redundant-relator identity module |
| IM2-2 | nested identity-module transport |
| IM2-3 | polynomial filler 2-type |
| IM2-4 | flat specialization |
| IM2-5 | attachment-state separation |

Eighteen obligations support the five scoped theorems.

Artifact: `evidence/identity-module-twotype-theorem-v1.json`.

## J. Attack and reopening panel

Fifty-seven attacks are confirmed with zero in-scope theorem failure and
fifty-seven constructive reopenings.

Positive openings:

1. reverse contraction order is exact for the bare typed forest quotient;
2. multiple fillers expose a nonzero coefficient syzygy module.

Format openings:

1. v3 cannot serialize a null filler separately from absence;
2. Laurent term order remains presentation-sensitive in the seal.

Artifact: `evidence/identity-module-boundary-attacks-v1.json`.

## K. Clean-room panel

| Archives | Reconstructions | Mismatches | Campaign imports |
|---:|---:|---:|---:|
| 9 | 66 | 0 | 0 |

Artifact: `evidence/identity-module-cleanroom-v1.json`.

## L. Successor route

~~~text
one identity generator + one filler
             |
             v
rank-two identity module + several fillers
             |
             v
presentation matrix / Fitting ideals / coefficient syzygies
             |
             v
H3 generator + prospective 4-cell
             |
             v
first finite higher-resolution panel
~~~

The smallest seed is the filler row `(1,z)`, whose kernel is generated by
`(-z,1)`.  A three-duplicate-relator carrier supplies a rank-two identity
module on which a nontrivial matrix can act.

> **Freeze evidence, not ontology.**
