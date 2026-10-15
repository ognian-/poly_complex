# Theory418: an exact moving isogeny and native octic ruled surfaces

This is a receiver-local construction on the Theory295–296 family. It replaces
the old order-eight quotient jet with exact rational functions. It does not
identify the resulting cycle with a prescribed vector in the original rank24
marking. All claims below are awaiting independent campaign review.

## 1. The full algebraic branch

Write the normalized elliptic curve as

\[
 E_u:y^2=x^3+8x^2+8(1+u)x.
\]

Its actual order-three division equation is
\(3v^4+32v^3+6bv^2-b^2=0\), where \(b=8(1+u)\).
Set \(\ell=(b-3v^2)/(2v^2)\). On the stated open set this equation has the
exact rational parametrization

\[
 v=\frac8{\ell^2-3},\quad
 b=\frac{64(3+2\ell)}{(\ell^2-3)^2},\quad
 u=\frac{-\ell^4+6\ell^2+16\ell+15}{(\ell^2-3)^2}.
\]

The pair of points with x-coordinate \(v\) is a stable cyclic order-three
subgroup. A rational individual y-coordinate is unnecessary. This is the
stable-subgroup distinction retrieved in 2609.09509v2, lines587–593; its
lines520–535 also explicitly retain the twist problem in bare j-matching.
We use those guards, not that paper's global isogeny classifications.

First quotient by \((0,0)\):

\[
 X_2=x+8+b/x,\quad Y_2=y(1-b/x^2),\quad
 E_2:Y_2^2=X_2^3-16X_2^2+b_2X_2,\quad b_2=64-4b.
\]

Put \(w=v+8+b/v\), \(a_2=-16\),
\(t=6w^2+4a_2w+2b_2\), and
\(h=10w^3+8a_2w^2+6b_2w\). The normalized second quotient is

\[
 R_3(X)=X+\frac{t}{X-w}+
        \frac{4(w^3+a_2w^2+b_2w)}{(X-w)^2},\qquad
 (X,Y)\longmapsto(R_3(X),R_3'(X)Y).
\]

Its codomain has coefficients \(a_2,A_4=b_2-5t,A_6=-4a_2t-7h\).
The exact program verifies both quotient identities and the degree-six
composition \(R_6=R_3\circ X_2\) in \(\mathbb Q(\ell)(x)\).
Four changed rational specializations also agree with Sage's independently
constructed Kohel three-isogenies, including the rational maps.

The residual two-torsion maps to \((r,0)\), where

\[
 r=-2w+2b_2/w=\frac{-64(\ell+1)}{\ell^2-3},\qquad
 \lambda^2=\frac{3r-16}{8}=
 \frac{-2(\ell^2+12\ell+9)}{\ell^2-3}.
\]

Choosing the square root \(\lambda\), the target coordinates are
\(X=(R_6(x)-r)/\lambda^2\),
\(Y=R_6'(x)y/\lambda^3\). Their target parameter is exactly

\[
 u_t=\frac{\ell^4-40\ell^3-126\ell^2-216\ell-135}
                 {(\ell^2+12\ell+9)^2}.
\]

Choose \(\omega^2=-2\), \(\ell_0=-1-\omega\), and
\(\lambda_0=\omega-2\). Then \(u=u_t=0\), \(du/d\ell\ne0\), and

\[
 \frac{du_t}{du}(\ell_0)=\frac{1-2\omega}{3}.
\]

More strongly, the specialized x- and y-maps agree exactly with the earlier
literal \(\alpha=\phi-[2]\), not merely its degree or differential. On the
finite cover carrying \(d_s,d_t\), put

\[
 d_s^8(u^2-1)=4,\quad d_t^8(u_t^2-1)=4,\qquad
 s=u d_s^4,\quad t=u_t d_t^4,
\]

and choose \(d_s=d_t\) at the origin. Then
\(c_s=d_s^2,c_t=d_t^2\) satisfy the native quartic equations.
The resulting actual isogeny has the marked origin map of Theory296.
The uniqueness argument there identifies its local native parameter germ
with the k=1 branch. A slope alone would not justify that identification;
the retained actual map and its origin rigidification do.

All assertions are restricted to the characteristic-zero open set where the
displayed denominators, \(v,w,\lambda\), and both elliptic discriminants
are nonzero. No extension across a bad fiber is asserted here.

## 2. A literal divisor on the original source curves

For \(C_s:z^8=x^8+y^8+s x^4y^4\), the actual quotient map to normalized
\(E_u\) is given by weighted coordinates of weights \((1,2,3)\):

\[
 T=d_s yz^2,\quad
 X=2x^2(2x^4+(s+d_s^4)y^4),\quad
 Y=4x(z^4+d_s^2x^2y^2)(2x^4+(s+d_s^4)y^4).
\]

The affine coordinates are \((X/T^2,Y/T^3)\). The program verifies the
polynomial elliptic equation modulo the actual plane-octic and base
equations. These expressions agree with the Theory295 degree-eight map
to the genus-three curve followed by its degree-two elliptic quotient.
They therefore extend uniquely as a degree16 morphism of smooth projective
curves. The displayed rational chart need not be basepoint-free by itself.

Let \(f_s:C_s\to E_u\), \(f_t:C_t\to E_{u_t}\), and let \(\alpha\) be
the just-constructed degree-six isogeny. Define

\[
 D=\{(p,q):\alpha f_s(p)=f_t(q)\}\subset C_s\times C_t.
\]

This is a genuine effective Cartier divisor: it is the flat pullback of
the graph under a finite flat product map. Its projections have degrees
16 to \(C_s\) and 96 to \(C_t\). Each component dominates both curves.
The finite maps are generically étale in characteristic zero, so D is
generically reduced; being Cartier on a smooth surface it is
Cohen–Macaulay, hence reduced. We do not assume it is irreducible or smooth.

The companion supplies all rational-function coefficient lists, homogeneous
graph equations, the exact saturation denominator, and the native source
equations. Their biprojective saturation is the entire D. Thus this is
an explicit polynomial ideal specification, not an inferred period kernel.
An expanded minimal Gröbner basis has not been computed.

## 3. Direct pushforward and target equations

On the Fermat surface choose \(L_{00}:A=C,B=D\). On D times this line,
the original map is

\[
 [Cwx:Cwy:Czw:Dzu:Dzv:Dzw].
\]

On its dense open domain the target recovers
\(p=[X_0:X_1:X_2]\), \(q=[X_3:X_4:X_5]\), and
\([C:D]=[X_2:X_5]\). Consequently every component maps birationally
onto its image. The proper pushforward of its strict transform under the
already resolved degree64 map has **multiplicity one**, not 64.

Equivalently the target is the ruled surface S obtained by joining the two
points of each pair in D, placed in the disjoint coordinate planes of
\(\mathbb P^5\). Its ideal is specified by the two plane-octic equations
and the homogeneous graph equations, saturated by their chart denominator.
They are bihomogeneous and therefore also ordinary homogeneous equations.
The native defining polynomial is minus the sum of the two curve
polynomials, proving containment exactly.

This dense-chart closure describes the full projective image: every
component of D meets the chart, and each line fiber meets the open set
where both coordinate triples are nonzero. Saturation discards only
components introduced by clearing rational denominators. It does not
assert a smooth or irreducible target.

This is **direct construction and pushforward**. The different inverse
formula \(\tfrac1{64}p_*(q^*Z_Y+Z_{\rm exc})\), used to recover a
prespecified cohomology class, still requires its own exceptional terms.
Direct pushforward of a strict transform introduces no additional
exceptional components into the definition of this particular cycle.

## 4. Degree896 and a non-complete-intersection test

The join is the image of the projective line bundle over D associated to
the two line bundles pulled back from \(O_{C_s}(1),O_{C_t}(1)\). Their
degrees on D are \(8\cdot16=128\) and \(8\cdot96=768\).
The map to its image is generically one-to-one on every component; at either
coordinate plane its fibers remain finite because both D projections are
finite. The projective-bundle intersection formula therefore gives

\[
 \deg S=128+768=896.
\]

There is also a useful exact non-CI obstruction. D is the zero fiber of
the morphism \(\alpha f_s-f_t:C_s\times C_t\to E_{u_t}\), so \(D^2=0\).
A nonzero bihomogeneous polynomial of bidegree (a,b) vanishing on all D,
but not on the entire curve product, would make
\(O(a,b)-D\) effective. Intersecting with the two fibers gives
\(a\ge12,b\ge2\). If a+b=14, equality holds in both; the residual
effective divisor has both projection degrees zero and is therefore empty.
But \(O(12,2)^2=2\cdot12\cdot2\cdot8^2=3072\ne D^2\), a contradiction.

Because the join is invariant under independently scaling its coordinate
triples, its homogeneous ideal is bihomogeneous. Thus all its equations
of degree at most14 are generated by the two degree-eight curve equations.
If S were a scheme-theoretic complete intersection in \(\mathbb P^5\),
its three minimal generator degrees would be 8,8,d with d at least15;
its degree would be at least960, contradicting896. Hence S is not a
complete intersection. This conclusion does not require irreducibility.

For an additional invariant, adjunction on the smooth curve product gives
\(K\cdot D=40(16+96)=4480\), so \(p_a(D)=2241\).
This is arithmetic genus of the entire divisor, not a claim about the
geometric genus of each component.

## 5. Tate projection and remaining marking debt

The same construction applies to each actual Fermat line
\(L_{ab}:A=\zeta^a C,B=\zeta^bD\): substitute
\([\zeta^{-a}X_0:\zeta^{-a}X_1:X_2]\) and
\([\zeta^{-b}X_3:\zeta^{-b}X_4:X_5]\) in the source graph equations.
These are equation-level proper images with the same generic multiplicity1.
The signed rational combinations with coefficients
\(\cos(\pi(a+b-j)/2)/32\), j=0,1, therefore implement direct pushforward
of \(D\times D_j\) from Theory295. Coefficients are rational, even though
the individual geometric supports use the specified cyclotomic field.
Repeated supports must be combined with their coefficients, not counted as
independent cycles.

The factor-class part of D is
\(96[\{p_0\}\times C_t]+16[C_s\times\{q_0\}]\).
Its corresponding cone cycles cancel in each signed sum: the first depends
only on a and the second only on b, while every row and column of the
cosine coefficient matrix sums to zero. This retains the H1×H1 source
component without calling it a full original marking comparison.

Still required: an independent review of these scheme/intersection arguments;
the actual original rank24 cohomology columns and proof of the requested
marked class identity/nonzero target component; explicit elimination or
component calculations when a reduced generating basis is needed; and
special-fiber/descent/exceptional corrections for the broader inverse
construction. Literature novelty is not claimed.
