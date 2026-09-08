# Orbit--cone strata give object-per-dimension a native toric meaning

Status: standard orbit--cone theorem with exact `A2` and `P2` incidence at
Work 2128.

For a fan `Sigma` in a rank-`n` lattice, every cone `sigma` determines a
torus orbit

\[
 O(\sigma)\cong\operatorname{Hom}(M\cap\sigma^\perp,k^*),\qquad
 \dim O(\sigma)=n-\dim\sigma.                                      \tag{2128.1}
\]

Its stabilizer subtorus has saturated cocharacter lattice

\[
 N_\sigma=N\cap\operatorname{span}_{\mathbb R}(\sigma),
 \qquad \operatorname{rank}N_\sigma=\dim\sigma.                   \tag{2128.2}
\]

Orbit closure reverses face incidence:

\[
 \overline{O(\sigma)}=V(\sigma)
   =\coprod_{\tau\supseteq\sigma}O(\tau).                          \tag{2128.3}
\]

Thus a `d`-cone simultaneously carries a dimension-`d` stabilizer object and
a dimension-`n-d` orbit object.  Object-per-dimension is not one rigid slogan
here: it is a dual rank packet joined by the ambient lattice exact sequence.

## Relative attachment dimension

For a face inclusion `tau <= sigma`, the intrinsic attachment rank is

\[
 r(\tau,\sigma)=\dim\sigma-\dim\tau.                               \tag{2128.4}
\]

The same orbit object may occur as a boundary of several higher cones; each
incidence stores its own quotient direction `N_sigma/N_tau` (with saturation
remembered).  This supplies the relative-dimension semantics anticipated by
the unified typed complex.

## Exact strata

`P2` has one two-dimensional open orbit (zero cone), three one-dimensional
orbits (rays), and three fixed points (maximal cones).  Each ray closure
contains its two adjacent fixed points.  `A2` is the corresponding one-chart
subfan with one open orbit, two divisor orbits, and one fixed point.

## Observer residual

The abstract face poset remembers dimensions and closure order.  It forgets
the actual sublattices `N_sigma`, their embeddings in `N`, characters on the
quotient, and finite index between ray-generated and saturated stabilizer
lattices.  Work 2129 isolates that last residual.

## Boundary

These are ordinary normal toric varieties.  Nonclosed field orbits, stacky
stabilizers, and derived inertia need extra typing.

> **Freeze evidence, not ontology.**  Orbit dimension, stabilizer dimension,
> and relative attachment rank coexist rather than competing for one notion
> of cell dimension.

