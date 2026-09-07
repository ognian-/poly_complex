# Vertical coefficient surgery for the stable A2 extension

Status: constructed in the source's coefficient-enhanced sector. Date:
2026-09-06.

## The coefficient-enhanced laboratory

Let

\[
 \mathcal C=D^b(\operatorname{Rep}_k(A_2))
\]

carry the finite slicing from Work 1581, with the nonsplit stable object

\[
 0\longrightarrow S_2\longrightarrow M\longrightarrow S_1
 \longrightarrow0,\qquad \phi(M)=\frac12.
\tag{A2.2}
\]

The coefficient construction in Section 3.5.4 of the source permits local
summands \(L_\alpha\otimes A_\alpha\), with geometric support
\(L_\alpha\) and coefficient object \(A_\alpha\in\mathcal C\). Its total
phase adds the geometric and coefficient phases.

Take a compact integral affine torus \(B\), its zero section
\(L\subset T^*B/T^*_{\mathbb Z}B\), and normalize the geometric period so
that

\[
 \int_L\Omega=1,\qquad \phi_{\rm geo}(L)=0.
\]

Define the one-summand coefficient-enhanced object

\[
 \mathscr E_M=L\otimes M.
\tag{A2.3}
\]

There is no local twisting differential to check. The Maurer--Cartan and
non-expansion conditions are therefore vacuous in this one-summand model.

## Proposition 12 (vertical narrow model)

The reduced geometric support of \(\mathscr E_M\) is the single section
\(L\), while its microlocal coefficient is \(M\). Its total phase is

\[
 \phi_{\rm tot}(\mathscr E_M)
 =\phi_{\rm geo}(L)+\phi(M)=\frac12,
\tag{A2.4}
\]

so its phase amplitude is exactly zero. In particular it lies in every
positive-radius phase window around \(1/2\). The source coefficient-weighted
central-charge formula gives

\[
 Z(\mathscr E_M)=Z_{\mathcal C}(M)\int_L\Omega=2i.
\tag{A2.5}
\]

This closes frozen target S2 and supplies the phase and central-charge part
of S4 in the coefficient-enhanced category.

The construction deserves the name **vertical surgery**: it replaces two
geometrically separated parent sheets by one geometric sheet without
discarding the categorical object that joins them. The lost horizontal
separation is transferred to the coefficient fibre.

## Hostile split label

The result depends on the stable nonsplit coefficient object, not merely its
class or central charge. The split label \(S_1\oplus S_2\) has the same
Grothendieck class and central charge as \(M\), but its coefficient phase
support is \(\{1/4,3/4\}\), of amplitude \(1/2\). Thus coefficient
enhancement does not automatically narrow an arbitrary label; stability of
the coefficient object is essential.

## Boundary

Equation (A2.3) is an honest object of the coefficient-enhanced construction
described by the source. It is not an uncoefficiented Lagrangian surgery and
does not prove Conjecture 3.4 for the original category. Nor does the phase
calculation alone prove that the nonzero Ext class survives the passage to
microlocal coefficients. Work 1607 tests precisely that remaining point.

> **Freeze evidence, not ontology.**
