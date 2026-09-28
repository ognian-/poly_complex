# Theory305 — metric-complete quotient refinement on the actual K7 carrier

Main mathematical draft, pending independent review. This uses Theory173's
addressed Work2 K7 boundary matrices as a necessary new client of Theory304;
it is not a trust replay or an arbitrary graph renamed a chain complex.

Let A:C_k->C_(k-1), B:C_(k+1)->C_k satisfy AB=0, and let G,L,H be positive
definite rational metrics on the three respective spaces. Theory304 supplies
an injective E:V->C_k with ker A contained in im E, B=EB', and AE=FA'.
Give V the pulled-back metric G_V=E^t G E and the retained lower space the
metric F^t L F. In the full middle space the symmetric Hodge energy is

    K=A^t L A + G B H^-1 B^t G,    Delta=G^-1 K.

The reduced chain has energy EXACTLY E^t K E. A vector is harmonic iff Av=0
and B^t Gv=0. Since every cycle is retained, E identifies the reduced and
original harmonic spaces, including their inner products. Thus the named
homology Hodge metric is preserved, not merely its dimension.

Nonzero spectra are not generally preserved. Choose a rational G-orthogonal
complement T, so F0=[E,T] is invertible. Write G_T=T^tGT and let K_EE,K_ET,K_TT
be the energy blocks. Since T meets ker A trivially, K_TT is positive definite.
Consequently for every real z>=0 the eliminated block D(z)=K_TT+zG_T is
invertible. Define

    S(z)=K_EE+zG_V-K_ET D(z)^-1 K_TE.                       (1)

Block elimination gives

    det(K+zG)=det(D(z))det(S(z))/det(F0)^2.                (2)

For z>0 and forcing [f,0] in these dual coordinates the solution is
x_E=S(z)^-1 f and x_T=-D(z)^-1 K_TE x_E. Thus (1), the discarded pencil,
and reconstruction maps preserve the exact observed resolvent and determinant.
The rational determinant identity extends wherever defined; at negative
poles it must be interpreted after clearing denominators, not by discarding
cancellations. No inverse at a singular spectral parameter is asserted.

The useful distinction is therefore:

* pulled-back metric: exact harmonic/Hodge geometry;
* frequency-dependent correction plus discarded pencil: full spectral memory;
* reduced constant Laplacian alone: generally loses nonzero spectrum.

## Actual twenty-facet receiver

Read the frozen addressed maps d4 (120 by20) and d5 (20 by1) from
`theory173-k7-incidence-carrier.json`. The incidence convention gives
d5=(1,...,1)^t and d4 d5=0. With empty core, quotient-kernel refinement keeps
E=d5 and only one middle coordinate.

On the boundary (no top cell), this is the genuine one-dimensional H4.
After the native top cell is included, B'=1 kills it. With unit facet metrics,
G_V=20, K_V=400 and the retained nonzero generalized eigenvalue is20, NOT1.
Erasing the metric and retaining B'=1 would therefore corrupt a visible
native-filler spectral value. With facet weights1,...,20, the analogous
value is210. Ordinary incidence rank and trace/metric weight remain separate.

The original middle space still has nineteen additional positive modes.
Their determinant is retained by D(z), not squeezed into one constant scalar.
A second core retains one addressed facet and its incident lower faces. It
has nonzero retained/eliminated coupling, exercising an actual nonconstant
Schur correction rather than only an orthogonal harmonic special case.

The companion checks chain identities, exact harmonic dimensions, pullback
metrics, determinant identities and full forced-solution reconstruction at
z=0,1,3 as applicable. Exact dense-entry accounting distinguishes the cheap
retained matrix from the cost of retaining all spectral residuals. It does
not claim that an information-preserving representation is always smaller,
or that production search became faster. No integral torsion or all-degree
chain equivalence is inferred from this rational named-degree result.

Automatic promotions remain zero. The equations (1)-(2) are elementary block
linear algebra; the project contribution is this actual Work2/fold client
and its corrected metric/authority boundary, not a new claim of priority for
Schur complements.
