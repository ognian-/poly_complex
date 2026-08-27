# Work 151 — integral tensor/factor-graph adapter

Status: complete.

Date: 2026-08-27.

Fifth work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

The Work-144 distributivity fixture now has a literal adapter connecting its
four presentations:

\[
x(y+z),
\qquad
xy+xz\text{ as a shared DAG},
\qquad
xy+xz\text{ with fresh occurrences},
\qquad
xy+xz\text{ with an explicit COPY factor}.
\]

The common semantic object is a contracted (0/1) factor-graph tensor over
(\mathbb F_3).  The factored, shared, and explicit-copy graphs contract to
exactly the same four-port tensor on ((x,y,z,o)).  The fresh-occurrence graph
has a different five-port boundary

\[
(x_L,y,x_R,z,o).
\]

It agrees with the common tensor only after the explicit diagonal pullback

\[
x_L=x_R.
\]

This is the main discovery.  A repeated variable name is not harmless
presentation noise when occurrences are treated as independent ports.  The
diagonal—or equivalently a COPY relation—is the actual adapter that turns
two occurrences into one shared value.

The solution carriers also support integral basis maps.  The factored,
shared, diagonal-fresh, and explicit-copy carriers are pairwise rank-(27)
bijections where maps are declared.  The diagonal inclusion into the raw
fresh carrier is

\[
\mathbb Z^{27}\hookrightarrow\mathbb Z^{81}
\]

with primitive Smith factors, zero kernel, and free cokernel of rank (54).
Thus sharing versus freshness has acquired an exact, measured fiber rather
than an informal identification.

## 2. Artifacts

- `apoly/factor_graph_adapter.py` — production tensors, solution carriers,
  integral maps, fibers, compositions, and typed absences;
- `apoly/factor_graph_adapter_review.py` — independent reconstruction with
  a separate Sage rank/Smith calculation;
- `env-lean/EnvLean/FactorGraphAdapter.lean` — generic semiring relation
  equivalences and finite fresh-port counterexamples;
- `experiments/exp166_factor_graph_adapter.py` — release gate; and
- this report.

The production report is

```text
Coh_poly/work151-factor-graph-adapter/v1
a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83
```

with source SHA-256

```text
a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2
```

The independent review digests are

```text
clean     ae6632479abf84a8fc17243b3daab4abe67c3536eaac526544bf5b4201973c2e
public    876353ff673c95c58825b0aa5e7647967e4ec0d502ace81a2c86a994ecf03fe0
combined  1cb25b94a23ff842123079d40888cd3b5e9b7d6d67c10ea41e9dce2643035ad1
```

The release gate passes

```text
108 passed, 0 failed; 19 attacks rejected
```

and the Lean module compiles without proof escapes.

## 3. Local factors and contraction

Three finite relations are used:

\[
A(a,b,c)=[c=a+b],
\qquad
M(a,b,c)=[c=ab],
\qquad
\Delta(x,l,r)=[x=l=r].
\]

Here brackets are (0/1) indicators and all values lie in (\mathbb F_3).
The four relevant boundary tensors are

\[
T_F(x,y,z,o)
=
\sum_s A(y,z,s)M(x,s,o),
\tag{151.1}
\]

\[
T_S(x,y,z,o)
=
\sum_{p,q}M(x,y,p)M(x,z,q)A(p,q,o),
\tag{151.2}
\]

\[
T_R(x_L,y,x_R,z,o)
=
\sum_{p,q}M(x_L,y,p)M(x_R,z,q)A(p,q,o),
\tag{151.3}
\]

and

\[
T_C(x,y,z,o)
=
\sum_{l,r,p,q}
\Delta(x,l,r)M(l,y,p)M(r,z,q)A(p,q,o).
\tag{151.4}
\]

Exhaustive contraction gives

\[
T_F=T_S=T_C=T_R|_{x_L=x_R}
\tag{151.5}
\]

on all (3^4=81) common boundary entries, with zero mismatches.  Every
tensor entry is binary and every supported boundary point has one internal
witness.

The exact sizes are:

| view | boundary entries | support | full solutions |
|---|---:|---:|---:|
| factored | 81 | 27 | 27 |
| distributed shared | 81 | 27 | 27 |
| distributed fresh, raw | 243 | 81 | 81 |
| distributed fresh, diagonal | 81 | 27 | 27 |
| explicit copy | 81 | 27 | 27 |

Equation (151.5) is equality of declared boundary tensors.  It does not say
that the raw circuits or their internal factor graphs are identical.

## 4. Integral carrier maps

Each supported complete assignment is made a basis vector of a free
integral module.  The principal maps are

\[
C_F\xrightarrow{A}C_S\xrightarrow{B}C_C,
\tag{151.6}
\]

where

\[
(x,y,z,s,o)
\mapsto
(x,y,z,xy,xz,o)
\tag{151.7}
\]

and

\[
(x,y,z,p,q,o)
\mapsto
(x,y,z,x,x,p,q,o).
\tag{151.8}
\]

Both maps, their direct composite, and the shared/diagonal-fresh maps are
integral permutation maps of rank (27).  Their Smith factors are all one.
All four projections to the common supported boundary are also bijective.

The composite equation

\[
B\circ A=A_{F\to C}
\tag{151.9}
\]

holds on every basis vector, and the projection triangles commute.  The
coefficient equation is literally

\[
\operatorname{id}_{\mathbb Z}\circ
\operatorname{id}_{\mathbb Z}
=\operatorname{id}_{\mathbb Z}.
\]

No higher comparison cell is inferred from these equations.

## 5. The occurrence-defect fiber

On a raw fresh assignment define

\[
\delta=x_R-x_L\in\mathbb F_3.
\]

The (81) solutions split evenly:

```text
delta=0   27
delta=1   27
delta=2   27
```

The zero fiber is exactly the diagonal carrier and exactly the image of the
shared carrier.  Its integral inclusion has data

```text
shape             81 x 27
rank                   27
kernel rank             0
cokernel rank          54
Smith nonzero      1^27
target fibers      0^54, 1^27
```

Two tempting coercions fail sharply.  Replacing the two fresh ports by the
left input produces the wrong common output on (36) of the (81) raw
solutions; choosing the right input also fails on (36).  Both become exact
on the zero fiber.  Work 151 therefore declares a diagonal span, not a total
raw-fresh-to-shared arrow.

## 6. Typed factorization roles

The adapter records several adjacent uses of “factorization” without
identifying them:

| role | participates here? | interpretation |
|---|---:|---|
| polynomial distributivity | yes | evaluation over (\mathbb F_3) |
| circuit/DAG refactoring | yes | solution-carrier maps |
| tensor factor graph | yes | (0/1) contraction |
| existential gate relation | yes | witness projection |
| AC bracketing paths | no | no supplied map |
| R0–R1–R2 compiler stages | no | different representation factorization |
| ordered quadratic roots | no | different relation fibers |
| one-operation ETP | no | no two-operation interpretation supplied |

This satisfies the governing rule for ETP: an ETP object participates only
through a declared semantic interpretation.  Work 144's collapse of both
arithmetic operations to its selected one-operation control fails (18) of
(27) distributivity valuations, so there is no ETP arrow in this fixture.

## 7. Formal surface

The Lean file defines four relations over an arbitrary commutative semiring:

- `Factored`;
- `DistributedShared`;
- `DistributedFresh` with separate left and right ports; and
- `ExplicitCopy`.

It proves

\[
\operatorname{Factored}
\leftrightarrow
\operatorname{DistributedShared},
\]

\[
\operatorname{DistributedShared}
\leftrightarrow
\operatorname{DistributedFresh}|_{x_L=x_R},
\]

and

\[
\operatorname{DistributedShared}
\leftrightarrow
\operatorname{ExplicitCopy}.
\]

It also gives concrete (\mathbb Z/3\mathbb Z) counterexamples to both naive
left- and right-port projections.  Thus the generic theorem promotes the
typed relation equivalences, while the Python census measures one exact
finite carrier realization.

## 8. Independent review and attacks

The clean reviewer reconstructs the tensors and assignments independently
from the production module.  It builds the (81\times27) diagonal matrix in
Sage and recomputes rank, Smith data, defect fibers, projection failures,
and composition.  Twenty public comparisons pass.

Focused attacks reject:

- erasing the diagonal restriction;
- declaring the diagonal inclusion surjective;
- hiding either projection's (36) failures;
- declaring a raw fresh total adapter;
- breaking composition;
- inventing a higher comparison cell;
- adding an interpretation-free ETP arrow;
- attaching the unrelated quadratic relation; and
- promoting a global factorization ontology.

## 9. Consequence for the unified direction

This fixture exposes a compact pattern that can recur beyond arithmetic:

\[
\boxed{
\text{arranged local relations}
\xrightarrow{\text{contraction}}
\text{boundary semantics},
\qquad
\text{sharing}
=
\text{fresh ports pulled back along a diagonal}.
}
\]

It binds the main polynomial line to circuit geometry, tensor networks,
copy structure, and typed relation semantics through actual maps.  More
importantly, it identifies an object with topological potential: the
interface/solution fiber of a representation change.  Work 152 can now ask
whether a Work2 operation also admits a coefficient-compatible boundary
semantics and a nonzero map of this kind, without forcing the two sectors
to share an ontology.
