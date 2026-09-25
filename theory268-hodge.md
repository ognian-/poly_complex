# Theory268 — a semistable model on the actual octic line interiors

This is a local algebraic/étale geometric construction, not a global octic
resolution or a Chow nonvanishing theorem. Work over characteristic zero,
with the necessary roots of unity. All modifications preserve the punctured
R-family. The actual named receiver is Theory267's signed ramified split
octic, not the earlier quadric control.

## A uniform local construction

For an integer m≥1 consider

\[
 X_m=\{UV-z^{2m}-w^{2m}+R^{2m}C(\eta)=0\}.
\]

Assume C and its derivative have no common zero on the chosen smooth
one-dimensional parameter open. Blow up the transverse origin with weights
(m,m,1,1,1) on (U,V,z,w,R), leaving η unchanged. This is the weighted
projective modification (normalized weighted Rees construction); take the
strict transform of X_m, not the full total transform.

On the z-chart, put z=s, w=sa, R=sb, U=s^m u, V=s^m v. The strict transform is

\[
 uv-1-a^{2m}+b^{2m}C(\eta)=0,\qquad R=sb.
\]

It is smooth: a critical point would have u=v=a=0 and
b^{2m}C=0, contradicting the equation. The divisor b=0 is smooth by the same
argument, and the equation is independent of s. Consequently R=0 is reduced
simple normal crossings. The w-chart is identical with z and w exchanged.

On the R-chart, R=s and the equation is

\[
 uv-a^{2m}-b^{2m}+C(\eta)=0.
\]

Its only possible critical points require u=v=a=b=C=C'=0. The hypothesis
excludes them. The central divisor s=0 is therefore smooth. Crucially this
argument includes a *simple zero* of C: the η derivative is then nonzero.
One must not freeze η before testing smoothness of the total central divisor.

## The two quotient charts and their native toric repair

On the U-chart take a cover with U=t^m, V=t^m v, z=ta, w=tb, R=tc.
The equation solves for v=a^{2m}+b^{2m}-c^{2m}C(η). Thus the chart is

\[
 (\mathbf A^4_{t,a,b,c}/\mu_m)\times U_\eta,
 \quad\xi(t,a,b,c)=(\xi t,\xi^{-1}a,\xi^{-1}b,\xi^{-1}c),
 \quad R=tc.
\]

The V-chart has the same form. All nonidentity group elements have no
eigenvalue 1 on these four coordinates, so the quotient action is free off
the origin. The two quotient singular sections are disjoint and outside the
three weight-one charts.

The quotient cone is the positive orthant in

\[
 N=\mathbf Z^4+\tfrac1m(1,-1,-1,-1)\mathbf Z.
\]

Let v_m=e_t and v_k=(k,m-k,m-k,m-k)/m for 1≤k<m. Insert these rays by star
subdivision in descending order k=m−1,…,1. At the stage whose remaining
cone is (v_(k+1),e_a,e_b,e_c),

\[
 v_k=\frac{k}{k+1}v_{k+1}
       +\frac1{k+1}(e_a+e_b+e_c).
\]

Its normalized index is k+1. Subdivision yields three cones of index 1 and
one of index k. Induction ends in **3m−2 unimodular maximal cones**. This is
an all-m proof, not extrapolation from an enumerated fan. The original R
character is (1,0,0,1): its pairing with each v_k is 1, and with the standard
rays is 0 or 1. All new rays are primitive (their integral character height
is 1), and every resolved chart has R a product of distinct regular
coordinates. Hence the central divisor stays reduced SNC.

There is also an explicit projectivity certificate. Give the standard rays
height zero and set h(v_k)=−k(m−k). The supporting integral linear forms are

\[
 \ell_0=-m(m-1)x_t,
 \qquad
 \ell_{k,l}=-(m-k)(m-k-1)x_t-k(k+1)x_l,
\]

where 1≤k<m and l is one of a,b,c. The side cone is
(v_k,v_(k+1),e_i,e_j), with {i,j,l}={a,b,c}. Integrality in the quotient
dual lattice follows because the two nonzero coefficients differ by
m(2k+1−m). At every new ray v_j,

\[
 h(v_j)-\ell_{k,l}(v_j)=(j-k)(j-k-1)\ge0,
 \qquad h(v_j)-\ell_0(v_j)=j(j-1)\ge0.
\]

Equality identifies precisely the displayed cones; inequalities at standard
rays are immediate. Thus h=max ℓ is integral, convex and strictly bends
across adjacent maximal cones, certifying this projective toric subdivision.
No unsupported claim that arbitrary locally projective subdivisions glue
projectively is needed. The modifications are identities away from the two
disjoint quotient sections, so they glue on this local model. To retain
projectivity, not just properness, note that h is zero on every old proper
face. Its relatively ample toric Cartier divisor is supported on exceptional
rays. Each such support is closed in the glued model: extend the divisor by
zero from its quotient chart and add the two extensions. The associated line
bundle is relatively ample on those charts and on the identity complement,
hence relatively ample globally over this local model. Properness also
glues. This gives a projectivity witness for the repair and its composition
with the weighted blowup. For m=1 no quotient repair is required.

## Application, support, and exact remaining debt

Theory267 supplies this model étale-locally on each of the sixteen actual
singular line interiors, with m=4 and C(η)=1+η^8. The roots of C are simple.
The construction therefore resolves those interiors **including all 128
coefficient-zero points**, without further ramification of R. Each quotient
chart uses three new rays and ten unimodular cones. This repairs a concrete
part of the actual ambient-family receiver; it is not merely its singular
stratum count or a toy family with matching dimensions.

There is a common algebraic chart, so this need not be only sixteen unrelated
formal constructions. On x1=1, x4=η≠0 and x0x3≠0, keep the ramified base
R^8=1−t^2/4 with t+2 invertible. Define
A=x0^4+t/2 and Bq=x3^4−(t/2)η^4, and U=A+iBq, V=A−iBq. The map to the
universal X4 on that base is étale: the inverse quartic equations have
derivatives 4x0^3 and 4x3^3 invertible. Pulling back the single projective
modification above gives one projective semistable modification on this
open containing all sixteen interiors. Projectivity and the stated SNC
property survive this étale base change. This does not extend across the
excluded endpoints.

The eight endpoints are outside the coordinate hypothesis: a vanishing
quartic block is not an étale coordinate there. This document does not give
their charts, a global projective octic model glued through the endpoints,
or the multiplicities and class of the particular joined higher-cycle
boundary on that global model. Nor does it identify the resulting exceptional
support with its contracted coarse Chow image. The kernel issue from
Theory267 remains real. Those are now smaller, explicit next obligations.

Hostile controls: C=η² leaves a critical point on the R-chart at η=0;
forgetting the quotient lattice gives the wrong unimodularity test;
forgetting R's character loses central multiplicities; declaring the endpoint
quartic invertible falsely extends the covered open. Exact arithmetic
receipts and independent source/projectivity review accompany this proof.
