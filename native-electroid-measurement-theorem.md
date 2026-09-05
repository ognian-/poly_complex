# Native electroid boundary-measurement theorem

Status: exact native realization of the Lam concordance adapter on the guarded
four-port circular-planar Y--Delta family. Date: 2026-09-05.

For each native network \(\Gamma\), enumerate its noncrossing grove packet
\((L_\sigma)\) and apply the concordance map

\[
 \Delta_I(\Gamma)=\sum_{\sigma\dashv I}L_\sigma(\Gamma),
 \qquad I\in\binom{[8]}3.
\tag{1}

The resulting 56 coordinates obey every Grassmann--Plücker relation for
\(\operatorname{Gr}(3,8)\). They are nonnegative because (1) is a sum of
positive grove weights.  This is the actual expanded electrical boundary
measurement, not a response-minor surrogate.

For a three-leg star of conductances \(a,b,c\) with a common boundary tail,
let \(s=a+b+c\), and let \(\Delta\) be its Y--Delta replacement with edge
conductances \(ab/s,ac/s,bc/s\). The complete noncrossing grove packets and
therefore the Lam coordinate vectors satisfy

\[
 [\Delta_I(\mathrm{star})]_I
 =s[\Delta_I(\mathrm{triangle})]_I.
\tag{2}

Attaching a compulsory leaf of conductance \(s\) to the triangle multiplies
every grove by \(s\), turning (2) into literal equality. Thus the local
electrical move is projectively exact, and its normalization residual is the
same rooted-forest factor already visible in the poly/grove chart.

Across sixteen conductance/tail panels, all 94,080 Plücker equations pass.
The positivity of these Lam coordinates does not imply that raw oriented
response minors are all positive; those are coordinates in a different chart
with a separate sign convention.

The general validity of (1) is Lam's theorem.  The contribution here is the
first native execution of that theorem on project objects and an exact bridge
to the project's Y--Delta and partition packets.

> **Freeze evidence, not ontology.**
