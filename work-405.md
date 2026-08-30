# Work 405 — Symbolic Moser–Fold Coherence

Status: complete. Date: 2026-08-30.

The E6 identity is the first member of two exact symbolic lanes.  For

```text
f_t=x^a+y^b+t*x^(a-1)*y^s,
q=partial_t f_t,
```

if `2s>=b`, a one-axis reduction gives

```text
U q=A f_x+B f_y,
U=1-((a-1)s/(ab))*t^2*x^(a-2)*y^(2s-b).
```

If instead `b=2s+1` and `a>=3`, one additional reduction through `f_x`
closes a two-axis loop:

```text
U=1+((a-1)^2 s/(a^2 b))*t^3*x^(a-3)*y^(3s-b).
```

In both lanes `U(0)=1`.  Thus

```text
V_t=-(A/U) partial_x-(B/U) partial_y
```

is holomorphic near the origin and its parameter ODE gives a local analytic
right-equivalence.  The identities pass every one of the 158 bounded schema
instances.  They promote all four semiquasihomogeneous Work-392 fixtures:
E6, E8-like, 4–5, and 5–5.  Only E6 currently has a closed coordinate
formula.  The quartic-modal control remains obstructed already at first
order because `x^2y^2` survives modulo `(x^3,y^3)`.

The representation comparisons form a typed **adapter star**, not a forced
hypercube.  Six cells attach exactly: coordinate/twisted/fold, flat metric,
local Milnor fiber, localized matrix factorization, constraint/poly/EML, and
the dimension-three folded-groupoid associator.  The join facet retains its
Sebastiani–Thom theorem edge; the MF/periodic-HKR and complex-EML facets stay
open; and the occurrence-fold comparison remains conditional on a genuine
occurrence map with contractible kernel.

This gives object-per-dimension a concrete but non-ontological role:

```text
dimension 0  typed chart objects
dimension 1  adapters
dimension 2  equations, naturality squares, homotopies
dimension 3  composition coherence
```

Five syzygy/obstruction certificates are emitted as external typed proof
cells with occurrence addresses.  None is silently admitted to the frozen
ETP signature.

Two former boundaries are locally resolved: coordinate realization now holds
for four symbolic families, and primary finite Milnor fibers/sector germs are
literal for E6.  Global parameter continuation, complete rapid-decay
thimbles, Laplace comparison, curved periodic HKR, positive characteristic,
nonisolated carriers, and unmatched old facets remain precisely delimited.

```text
report  Coh_poly/work405-symbolic-moser-fold-coherence/v1
digest  5e60853e3179ccb9b688c4742cb9e3b447903c6d615f08e2ed926b5c97d82c7c
source  5119aadda037f343275a71d53c9f92ba732d8d00763839f80b69c123200e4a7d
```

> **Freeze evidence, not ontology.**
