# Work 225 — Lazy corrected descent at (N=10^{12})

Status: complete.

Date: 2026-08-28.

Ninth work of the Coherent Decorated Base-Change campaign.

## 1. Why the old pointwise bad map does not glue

On one interval, the Work-206 target control maps the pending endpoint to a
midpoint and preserves the released endpoint. On adjacent indexed blocks,
their shared vertex would therefore be sent both to a release state and to
the next midpoint. The pointwise maps conflict on the literal shared
interface.

Equal local formulas are not enough for indexed descent.

## 2. A globally compatible non-strict square

The coherent alternative is

\[
s_i\longmapsto m_i,
\qquad
t_i\longmapsto t_{1,i}+t_{0,i+1}.
\tag{225.1}
\]

The second formula forces a one-block target halo. For a source vertex
(p_{i,a}), define

\[
\boxed{Q(p_{i,a})=-t_{0,i}.}
\tag{225.2}
\]

Then on vertices,

\[
GR-SF=s_i-m_i=d(-t_{0,i}),
\]

and on an edge (e_{i,a}),

\[
GR-SF=t_{0,i}-t_{0,i+1}=Qd(e_{i,a}).
\]

Thus every finite closed observation satisfies

\[
GR-SF=dQ+Qd
\]

with a nonzero (Q). Removing (Q) leaves exactly the recorded nonzero
defect ranks.

## 3. Exact overlap descent

Inside the virtual cycle with

\[
N=10^{12},
\]

take

\[
U=\{0,1\},\qquad V=\{1,2\}.
\]

Their typed halos are

\[
h(U)=\{0,1,2\},\qquad h(V)=\{1,2,3\}.
\]

The closed intersection and union are

\[
U\cap V=\{1\},\quad h(U\cap V)=\{1,2\},
\]

\[
U\cup V=\{0,1,2\},\quad h(U\cup V)=\{0,1,2,3\}.
\]

Eight chain-basis roles and nine map roles—including (Q)—satisfy literal
set intersection and union with zero failures. Coefficients agree on the
overlap, and the union square is the unique sparse gluing of the two local
squares.

Only 80 basis cells are materialized at the largest observation. The ambient
trillion-cycle is never scanned.

## 4. Load-bearing controls

Without the halo, `mt[2]` and `t0[2]` are missing, so (225.1) is not even a
defined chain map. A disjoint-copy replacement has zero overlap cells where
the interacting observation has 32; it cannot satisfy the same descent
square.

The halo and shared incidence are therefore semantic data, not optimization
bookkeeping.

## 5. Consequence

Nonzero correction cells can be virtual and local. They need not be expanded
over all indices, and they can glue exactly when their interfaces and halos
are part of the type. This supplies the indexed/descent dimension missing
from the finite factor and EML panels.

The result remains one cyclic schema, not a generic sheaf theorem or a claim
that its resolution is canonical.

The report identifier is

```text
Coh_poly/work225-indexed-corrected-descent/v1
```

with digest

```text
3e0d28e428fa9976a6e21154244e7a2c63cbc0d8f07bcbe772c23792c6e0bc13
```

Work 226 tests whether retaining correction/coherence information changes
hardware-aware extraction relative to a bounded term/e-graph baseline.
