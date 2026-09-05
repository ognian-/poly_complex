# Primitive DVR relation compactification theorem

Status: proved for a discrete valuation ring, with a persistent-gauge guard.
Date: 2026-09-05.

Let \(R=k[[t]]\), \(K=k((t))\), and let
\(\Omega=(q_I)\) be the ordered bordered-minor packet of a symmetric block
form over \(R\). Assume its generic silent gauge is zero, equivalently
\(\Omega_K\ne0\). Put

\[
 \delta=\min_I\nu_t(q_I),
 \qquad
 \Omega^{\rm prim}=t^{-\delta}\Omega.
 \tag{1}
\]

Then every coordinate of \(\Omega^{\rm prim}\) lies in \(R\), at least one is
a unit, and its special fibre is a nonzero Plücker vector. It is the unique
special point of the projective closure of the generic boundary relation.
The Plücker and Lagrangian equations survive because they are homogeneous
integral equations. The orders \(\nu_t(q_I)\), with infinity allowed for a
zero coordinate, obey the tropical Plücker relations and hence form the
valuated-matroid shadow of the generic relation.

This construction does **not** say that the raw special behaviour equals the
flat limit. For

\[
 A=t^2,\qquad B=t,\qquad D=0,
 \tag{2}
\]

the generic response is \(j=-u\), the raw special relation is \(j=0\), and
eliminating the interior variable before saturation gives

\[
 t(j+u)=0.
 \tag{3}
\]

Specializing (3) without saturation loses every constraint, whereas
saturating by \(t\) gives \(j+u=0\), the primitive flat limit. Thus the raw
special relation, unsaturated elimination, and saturated closure are three
different typed objects.

The common order is determinant/Fitting thickness, not nullity. The family
\(A=t^r,B=0\) has one-dimensional special silent gauge for every \(r>0\), but
\(\delta=r\). If a silent gauge is already present over \(K\), all bordered
coordinates vanish identically and (1) is unavailable: quotient that
persistent gauge, retaining its determinant line, before taking a primitive
packet.

> **Freeze evidence, not ontology.**
