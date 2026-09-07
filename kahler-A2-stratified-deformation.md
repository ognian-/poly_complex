# The universal \(A_2\) stratified deformation

Status: active notebook. Date: 2026-09-07.

## 1. Orbit and stabilizer strata

Let \(Q=(1\to2)\) and

\[
 M_u=(k\xrightarrow{u}k),\qquad
 (g_1,g_2)\cdot u=g_2ug_1^{-1}.
\tag{A2D.1}
\]

### Proposition 1 (two coarse orbits, unequal stacky strata)

The representation line has exactly two gauge orbits:

\[
 \{0\},\qquad \mathbb A^1\setminus\{0\}.
\tag{A2D.2}
\]

The zero orbit is \(S_1\oplus S_2\), and every nonzero arrow is isomorphic
to \(M_1\). Their automorphism groups are

\[
 \operatorname{Aut}(M_0)=\mathbb G_m^2,
 \qquad
 \operatorname{Aut}(M_u)=\mathbb G_m\quad(u\ne0),
\tag{A2D.3}
\]

where the latter is the diagonal subgroup. Hence the quotient stack

\[
 \mathfrak M_{(1,1)}(A_2)=[\mathbb A^1/\mathbb G_m^2]
\tag{A2D.4}
\]

has a closed split stratum with a two-dimensional stabilizer and an open
nonsplit stratum with a one-dimensional stabilizer. The coarse orbit set has
two points but does not retain this isotropy jump.

Proof. If \(u,v\ne0\), take \(g_1=1\), \(g_2=v/u\). If \(u=0\), every gauge
pair fixes it. If \(u\ne0\), the stabilizer equation \(g_2u=ug_1\) gives
\(g_1=g_2\). These are scheme equations and therefore hold over every base
field, not only on the finite panels used for reconstruction. \(\square\)

The closure of the open orbit meets the split point. This is the first
stratification the campaign will compare with cross-ratio boundary,
valuation walls, and metric compactification; none is identified yet.

## 2. The tangent complex detects the extension direction

The infinitesimal gauge action at \(u\) is the two-term complex

\[
 C_u^\bullet=\left[k^2\xrightarrow{[-u\;u]}k\right]
\tag{A2D.5}
\]

in degrees \((-1,0)\).

### Proposition 2 (stack tangent and rank jump)

There are natural identifications

\[
 H^{-1}(C_u^\bullet)\cong\operatorname{End}(M_u),
 \qquad
 H^0(C_u^\bullet)\cong\operatorname{Ext}^1(M_u,M_u).
\tag{A2D.6}
\]

At the split point their dimensions are \((2,1)\). At every nonsplit point
they are \((1,0)\). In particular, the coarse open orbit is rigid while the
closed point has one genuine normal deformation direction in addition to
its larger infinitesimal isotropy.

Proof. The standard hereditary-quiver deformation complex is
\(\bigoplus_i\operatorname{End}(V_i)\to
\bigoplus_{a:i\to j}\operatorname{Hom}(V_i,V_j)\), with differential
\((\xi_i)\mapsto(\xi_jM_a-M_a\xi_i)\). In dimension vector \((1,1)\)
this is (A2D.5). Its rank is zero at \(u=0\) and one otherwise, giving the
stated kernel and cokernel dimensions. \(\square\)

The Euler difference \(\dim\operatorname{End}-\dim\operatorname{Ext}^1=1\)
is constant across both strata. The separate ranks, not their difference,
carry the singularity.

## 3. Kodaira--Spencer is the framed extension coefficient

Let \(R=k[\varepsilon]/(\varepsilon^2)\) and pull the universal family back
along \(u=a\varepsilon\).

### Proposition 3 (first-order normal-to-Ext map)

After fixing the displayed bases at the two vertices, the Kodaira--Spencer
map at the split point is

\[
 \operatorname{KS}_0:T_0\mathbb A^1\longrightarrow
 \operatorname{Ext}^1(S_1,S_2),
 \qquad a\,\partial_u\longmapsto a\delta,
\tag{A2D.7}
\]

where \(\delta\) is the class of \(M_1\). It is an isomorphism of
one-dimensional \(k\)-spaces.

Indeed, an infinitesimal vertex gauge
\((1+\alpha\varepsilon,1+\beta\varepsilon)\) changes the arrow by

\[
 (1+\beta\varepsilon)(a\varepsilon)(1-\alpha\varepsilon)
 =a\varepsilon,
\tag{A2D.8}
\]

so the coefficient survives the tangent quotient. Addition and scalar
multiplication of coefficients agree with Baer addition and scalar action on
\(\operatorname{Ext}^1(S_1,S_2)\).

This is framed, not canonical as a scalar formula. Changing the base
coordinate by \(u'=cu+O(u^2)\) and changing the chosen generator by
\(\delta'=d\delta\) changes the displayed scalar by \(a'=c a/d\). The
underlying linear map between the normal line and the Ext line remains
well-defined for the universal family.

A hostile pair \(u=t\) and \(u=t+t^2\) has the same Kodaira--Spencer class
but different second-order families. Thus (A2D.7) is not a finite-deformation
classification.

## 4. The same framed coefficient appears at a valued wall

Let \(K=k((\pi))\), write \(u=a\pi^m\) with \(a\in(K^\circ)^\times\), and
rescale the source vertex relative to the target by an integer \(s\). The
effective arrow is

\[
 u_s=a\pi^{m-s}.
\tag{A2D.9}
\]

### Proposition 4 (Rees--Core visibility trichotomy)

The scaled max-norm model is integral exactly when \(m-s\ge0\). Within that
region:

\[
 \operatorname{in}(u_s)=
 \begin{cases}
 0,&m-s>0,\\
 \bar a,&m-s=0.
 \end{cases}
\tag{A2D.10}
\]

Thus `Core` sees the split reduction in the strict chamber and the nonsplit
class \(\bar a\bar\delta\) on the wall. If \(m-s<0\), this chosen lattice is
not preserved; it is an invalid panel, not a third reduction.

Proof. Filter the one-dimensional arrow space by valuation. Its Rees module
is \(\bigoplus_rF^r z^{-r}\), and the class of \(a\pi^{m-s}\) in the lowest
nonzero graded piece is \(\bar a\). Reduction to degree zero kills positive
valuation and retains valuation zero. The extension category over the
residue field identifies the surviving arrow with
\(\bar a\bar\delta\). \(\square\)

This is an exact comparison of two functors applied to one coefficient
ledger:

\[
 a\,t+O(t^2)\ \xleftarrow{\text{complex jet}}\ a
 \ \xrightarrow{\text{valued initial form}}\ \bar a\pi^{m-s}.
\tag{A2D.11}
\]

It does not equate differentiation with valuation. It says that after an
integral model, scale, residue map, and bases are supplied, both observers
read the leading coefficient of the same framed rank-one extension
constructor.

> **Freeze evidence, not ontology.**
