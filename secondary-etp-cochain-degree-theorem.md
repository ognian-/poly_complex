# Secondary and ETP cochain-degree theorem

Status: proved for the stated linear comparison and equivariant-section
settings. Date: 2026-09-06.

The new section curvature occupies arrow degree two.  Two important older
defects have a similar shape but live in arrow degree one.

## Intertwining defect

Give every object \(X\) an endomorphism \(K_X\).  For an arrow
\(f:X\to Y\), define

\[
 (\delta K)_f=K_Yf-fK_X.
\tag{CE.1}
\]

For composable \(f,g\), direct insertion of \(gK_Yf\) proves

\[
 \boxed{(\delta K)_{gf}=(\delta K)_g f+g(\delta K)_f.}
\tag{CE.2}
\]

Applied to \(D\xrightarrow P M\xrightarrow C F\), this is exactly

\[
 \kappa_{DF}=\kappa_{MF}P+C\kappa_{DM}.
\tag{CE.3}
\]

Changing only \(K_M\) by \(H\) shifts the two pieces by \(HP\) and \(-CH\)
while leaving (CE.3) fixed.  This is a one-cochain derivation defect and its
split gauge presentation, not the two-cochain factor set of a section of
composition.

## Equivariant operation lift

For representations \(\rho_Q,\rho_2\) and a linear section \(s:Q\to F_2\),
put

\[
 c_s(g)=\rho_2(g)s-s\rho_Q(g).
\tag{CE.4}
\]

Then

\[
 \boxed{c_s(gh)=\rho_2(g)c_s(h)+c_s(g)\rho_Q(h).}
\tag{CE.5}
\]

A change \(s\mapsto s+a\) adds the corresponding degree-one coboundary.
In the Theory 82 panel, the kernel of the boundary map is integrally

\[
 \operatorname{Hom}(H\otimes H,H),
\]

so the four-dimensional section torsor is precisely a space of binary ETP
operation lifts.  The canonical \(S_0\) is equivariant.  The older sparse
section has rank-two swap and shear defects, but both are the explicit
coboundary of \(s_{\rm sparse}-S_0\); it carries no algebraic anomaly class.

This algebraic operation-lift statement remains separate from the ETP proof
section: only two of the five frozen proof-cell boundaries have native
constructors.  A bilinear operation does not manufacture a Peiffer cell or
higher proof provenance.

## Degree table

\[
\begin{array}{c|c|c}
\text{defect}&\text{degree}&\text{coefficient}\cr
K_Yf-fK_X&1&\operatorname{Hom}(X,Y)\cr
\rho_2(g)s-s\rho_Q(g)&1&\ker\delta\cong\operatorname{Hom}(H\otimes H,H)\cr
s(g)s(f)-s(gf)&2&I(f,g).
\end{array}
\]

Their Leibniz-shaped identities are instances of typed composition, not
evidence that the rows are interchangeable.  In particular the ETP torsor
does not choose a geometric operation or add an admissibility region.

> **Freeze evidence, not ontology.**
