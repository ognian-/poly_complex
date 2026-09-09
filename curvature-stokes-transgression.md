# Curvature correction is a discrete Stokes transgression

Status: exact finite theorem at Work 2234.

Put the current \(j(e)=1/6\) on every oriented edge of the six-fan.  Its
incidence boundary is the correction cochain

\[
(\partial j)(v)=\frac{\operatorname{out}(v)-
\operatorname{in}(v)}6.
\]

For every one of the \(2^7\) vertex subsets \(U\), exact enumeration verifies

\[
\sum_{v\in U}(\partial j)(v)
=\sum_{e\text{ exits }U}j(e)-\sum_{e\text{ enters }U}j(e).
\]

For the whole disk the right side vanishes.  For a proper subpatch it is the
boundary flux.  This is a literal finite Stokes/divergence theorem, not just
an analogy.

The correction is therefore a **relative transgression**: it can move
curvature from an interior reduction site to the boundary without changing
the global class.  This joins the metric line to fold, relative dimension,
and the project's differential/integral object-per-dimension lane.  It does
not make curvature exact on an arbitrary infinite complex; the current and
ambient disk are part of the datum.

