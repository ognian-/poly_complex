# Theory435 K3 family: explicit graph, coordinate-boundary cancellation and all smooth fibres

Baseline `5bf84d767`; advisory mathematical packet for root adjudication. The fixed
surface, product cover, reduced multiplicity and scalar 12 are inherited from
Theory398–400. The new claims are the uniform localized graph, its varying trace,
the coordinate-boundary criterion that removes the nonisogeny restriction from
the Chow identity, and its Picard-jump consequence. The finite algebra has been
checked; the geometric proof below needs independent receiver-local review.
`automatic_promotions=0`. No novelty or native composition is asserted.

## 1. Exact ground field, smooth domain and quotient maps

Work in characteristic zero with `a != 0,1,-1`, choose `c^3=a^2-1`, and put
`d=a^2-1`, `k=2(1+a^2)/d`. The maps and cycles are defined over the field generated
by `a,c`; roots of unity are only auxiliary to the proof. Let

\[
 S_a:V^2=t z(t^2-z^2)(t^2-a^2z^2)-u^6\subset\mathbf P(1,1,1,3).
\]

This is a smooth double plane: a singularity of the branch sextic would have
`u=0`, while its remaining binary sextic has six distinct projective roots.
The double-cover formula and `H^1(O_P2)=H^1(O_P2(-3))=0` show that it is a K3.
Let `P_a(t)=t(t^2-1)(t^2-a^2)`, and let the following curves mean their smooth
projective normalizations:

\[
 C_a:z_C^6=P_a(t),\qquad D:v^2=1-r^6.
\]

The rational map `f:C_a x D --> S_a` is
`(t,z_C;r,v) |-> (t,u=z_C r,V=z_C^3 v)` on the affine chart. Its invariant function
field under `h=(sigma,delta)`, with
`sigma(z_C)=zeta6 z_C`, `delta(r,v)=(zeta6^-1 r,-v)`, is `k(S_a)`.
Its degree is six. This is a field computation, not an assumption that the
affine map extends everywhere.

The quotient chain from `C_a` is

\[
 w=z_C^2,\quad b=w/t,\quad \eta=t^2-a^2/t^2,\quad
 \eta^2=b^6+2(1+a^2)b^3+d^2.
\]

Set `R=b/c`, `s=eta/d`. Then `B_a:s^2=R^6+kR^3+1`, and

\[
 p:C_a\longrightarrow E_{+,a},\quad
 T=R+R^{-1},\quad Z=s(R+1)/R^2,\qquad
 E_{+,a}:Z^2=(T+2)(T^3-3T+k).
\]

The three quotient degrees are `2,2,2`, hence `deg p=8`. The quartic discriminant
is `-27(k-2)^3(k+2)`, with `k-2=4/d`, `k+2=4a^2/d`, so it is smooth throughout
the stated base. Its origin is `(-2,0)`. The other map is

\[
 q:D\longrightarrow E_\omega,\quad(X,Y)=(r^{-2},v/r^3),\qquad
 E_\omega:Y^2=X^3-1,
\]

of degree two, with origin at infinity. Function-field maps extend uniquely to
the smooth projective curves. Write `g=p x q`, `A_a=Eplus_a x Eomega`.

## 2. The reduced cycle and uniform saturated affine graph

Resolve `f` by point blowups `pi:Y->C_a x D`; write `f,g` for the resulting
morphisms. Let `W_a` be the reduced proper image in `S_a x A_a`. The simultaneous
involution `j=h^3:(z_C,r,v)->(-z_C,-r,-v)` fixes both maps. At the generic point of
the image, `w=Xu^2` recovers `z_C^2`; then the two choices of `z_C` determine
`r=u/z_C,v=V/z_C^3`. Thus the generic multiplicity is exactly two, for every smooth
parameter, even if the elliptic curves are isogenous:

\[
 (f,g)_*[Y]=2[W_a],\qquad \deg(W_a/S_a)=3,\quad\deg(W_a/A_a)=8.
\]

The degree-eight assertion is `deg(p x q)/2=16/2`; it is independent of the
degree-six map to `S_a`. Put `w=Xu^2`. On the affine chart the proper image is the
closure of the locus given by the two elliptic equations, the equation of `S_a`,
and

\[
 V=Yu^3,\qquad ctwT=w^2+c^2t^2,\qquad
 \boxed{d t w^2Z=c(t^4-a^2)(w+ct)}.                 \tag{1}
\]

Its affine ideal is the ideal of these six equations saturated by `t*u*X`.
Here is a scheme-theoretic proof that avoids interpreting a single Groebner
basis as a universal specialization theorem. Localize at `t*u*X`; then `t,u,w`
are units. The equations uniquely eliminate `X,Y,T,Z` in favour of `t,u,V,w` and
the remaining coordinate ring is

\[
 k[t,u,V,w,(tuw)^{-1}]/(w^3-P_a(t),\;V^2-P_a(t)+u^6).       \tag{2}
\]

Conversely the formulas (1) give the inverse homomorphism; their elliptic
identities are checked symbolically. The ring is integral: `S_a` is integral and
the valuation of `P_a(t)` at a component over a simple nonzero root of `P_a` is
one, so it is not a cube in `k(S_a)` even after algebraic closure. The monic
cubic cover is therefore irreducible and the localized ring is a domain.
Contraction of its prime ideal is exactly the saturation. This proves the
actual reduced affine image, dimension two, and not just containment. It does
not assert that homogenization alone gives the correct global cycle; the
proper image above supplies that cycle.

The coefficient `d`, rather than the old numerical `3`, is essential in (1).
The universal checker obtains a nonzero residual when `3` is retained with
varying `a`. For the normalized differentials `omega+=dT/Z`,
`omegaomega=dX/Y`, one similarly obtains a varying trace:

\[
 f^*(dt\wedge du/V)=(dt/z_C^2)\wedge(dr/v),\qquad
 \frac{dt}{z_C^2}=\frac{3c^2}{2d}\frac{R\,dR}{s}.
\]

The two intermediate double-cover traces and the elliptic involution give
`p_*(dt/z_C^2)=(6c^2/d)omega+`; `q_*(dr/v)=-omegaomega`. Consequently

\[
 [W_a]_*(dt\wedge du/V)=-\frac{3c^2}{d}\omega_+\wedge\omega_\omega
                      =-\frac3c\omega_+\wedge\omega_\omega.       \tag{3}
\]

At `a=2`, `d=3` and (3) becomes the old `-c^2` formula. That fixed formula is not
the uniform formula.

## 3. Coordinate-boundary cancellation: the new geometric criterion

Let `Pi=pi1_Eplus external-product pi1_Eomega`, with
`pi1_E=Delta_E-E x 0-0 x E`, and set `C=Pi composed [W_a]`.
The crucial assertion is that the exceptional terms in the quotient composition
are killed for a geometric reason that remains true at isogeny-jump fibres.

Choose the blowups resolving `f` equivariantly under the finite group `<h>`.
Such a resolution exists in characteristic zero; enlarging a resolution by the
finite orbit of each centre preserves the property that it is a sequence of
point blowups. The refined correspondence `Gamma_f^t composed Gamma_f` is
supported on `Y x_S Y`. Its generic components are the six deck graphs, with
multiplicity one. Since `f` is a generically finite morphism of smooth surfaces,
each positive-dimensional fibre is a union of curves over finitely many points;
the only additional two-dimensional supports are `E_i x E_j`, with both curves
contracted to the same point. Equivalently, restrict to the finite-flat locus,
where the norm identity holds, then use localization for Chow groups and this
support description. Thus

\[
 \Gamma_f^t\Gamma_f=\sum_{n=0}^5\Gamma_{h^n}
                         +\sum_{i,j}m_{ij}[E_i\times E_j]       \tag{4}
\]

in rational Chow correspondences, for some rational coefficients; their values
will not be needed.

For every `f`-contracted curve `E`, its image under `g` is a point or lies in an
elliptic coordinate fibre of `A_a`. To check this without a claim about arbitrary
divisors, consider its image under `pi`.

* If `pi(E)` is a point, `g(E)` is a point because `g=(p x q)pi`.
* Otherwise let `H=pi(E)` be a curve in `C_a x D`. The complement of the chart
  where `t,z_C,r,v` are all finite is a finite union of coordinate curves. If
  `H` lies in that complement, its `g` image is a coordinate fibre or point.
* If `H` meets that chart, `f(H)` meets the affine chart `z=1` of `S_a`, since
  the displayed polynomial map is regular there. Its constant image fixes `t`.
  The map `t:C_a->P1` is finite, so the projection of the irreducible curve `H`
  to `C_a` is a point. It is again a coordinate curve. This covers the branch
  fibres `z_C=0`. Curves contracted to the two basepoints over `[t:z:u]=[0:0:1]`
  cannot meet this affine chart and were covered by the preceding case.

The action of `Pi` on an elliptic coordinate fibre is zero in **Chow**, because
`pi1_E` kills the fundamental class of `E`. This applies even to translated
coordinate fibres and even when `Hom(Eplus,Eomega)` is nonzero. Therefore pushing
(4) to `A_a x A_a` and sandwiching by `Pi` kills every exceptional term. Extra
point blowups contribute only curves with constant `g` image.

This is stronger and more local than asserting all divisors of `A_a` are killed.
The latter assertion is false at an isogeny jump: normalized isogeny graphs are
mixed divisors, and `Pi` preserves their nonzero mixed class. The present proof
never substitutes such a graph for an actual contracted curve.

## 4. Curve-motive norm and the uniform Chow identity

On `B_a` write `A=R dR/s`, `B=dR/s`. The elliptic involution sends `A` to `-B`
and `B` to `-A`; `p^*omega+=A-B` after pullback along the intermediate covers.
Their degrees give `p_*A=4omega+`, `p_*B=-4omega+`. The deck action on these
forms is `diag(zeta3^2,zeta3)`. Hence the homomorphism of elliptic Jacobians
induced by `p_*sigma^n p^*` is multiplication by

\[
 m_n=4(\zeta_3^{2n}+\zeta_3^n)
 =\begin{cases}8&3\mid n,\\-4&3\nmid n.\end{cases}
\]

Characteristic-zero homomorphisms are determined by their differential; this
does **not** require `End(Eplus)=Z`. Sandwiching correspondences of curves by
their `h1` projectors identifies them with homomorphisms of their Jacobians
up to rational coefficients: in `Pic(E x E)` the factor pullbacks are removed,
and the normalized remaining divisor is the associated homomorphism. Thus the
displayed identities hold in curve Chow motives, including CM specializations.
Also `q delta=alpha q`, where `alpha(X,Y)=(zeta3 X,Y)`, so
`q_*delta^n q^*=2alpha^n` on `h1(Eomega)`. Here `1+alpha+alpha^2=0`.

With `C_old=Pi(f,g)_*[Y]=2C`, (4) gives

\[
 C_{old}C_{old}^t
   =\sum_{n=0}^5 m_n\otimes 2\alpha^n=48\Pi.
\]

Consequently, for **every** characteristic-zero smooth parameter in this family,

\[
 \boxed{CC^t=12\Pi},\qquad
 \boxed{P=C^tC/12,\quad P^2=P}\quad\text{in rational Chow}.       \tag{5}
\]

The motive `(S_a,P)` is isomorphic to `h1(Eplus_a) tensor h1(Eomega)`, with maps
`C` and `C^t/12`. To descend the proof from adjoining `zeta6`, restriction on
rational Chow groups is injective for a finite extension: pushforward after
restriction multiplies by the degree. No integral division by 12 is claimed.

## 5. Picard jumps and relative scope

The Betti realization of `(S_a,P)` has dimension four and contains the unique
`H^(2,0)(S_a)` by (3). Its orthogonal complement in `H2(S_a,Q)` has dimension18
and is purely of type `(1,1)`; Lefschetz `(1,1)` makes it algebraic. Rational
`(1,1)` classes in `H1(Eplus) tensor H1(Eomega)` are precisely
`Hom(Eplus,Eomega)_Q` (using a polarization to identify dual factors). Hence

\[
 \rho(S_a)=18+\operatorname{rank}_{\mathbf Z}\operatorname{Hom}(E_{+,a},E_\omega).
                                                               \tag{6}
\]

If the Hom group is nonzero the curves are isogenous; since `Eomega` has CM by
`Q(sqrt(-3))`, that group has rank two. Thus the only Picard ranks in this smooth
family are18 and20. The projector (5) is cohomologically the transcendental
projector exactly at the nonisogenous fibres. At an isogenous fibre it includes
two algebraic directions as well as the rank-two transcendental part. In
particular this whole moving family cannot supply the separate Picard19 target.

The short Weierstrass model obtained from the actual quartic is

\[
 U=3+(k-2)/(T+2),\quad N=(k-2)Z/(T+2)^2,\quad
 N^2=U^3-3(2k+5)U+(k^2+14k+22),
\]

and
`j(Eplus_a)=-27(a^2-1)(9a^2-1)^3/a^2`.
At `a=2` this is `-3472875/4`, proving non-CM and nonisogeny with `Eomega`.
At the changed valid parameter `a=1/3`, `k=-5/2`, the cubic is
`N^2=U^3-27/4`, so the curves are isomorphic over an algebraic extension;
`rho(S_(1/3))=20` follows from (6), if the written geometric proof is admitted.
The generic fibre and very general complex fibres have rank18 because the
nonconstant `j` map cannot generically take a fixed CM isogeny value. Nonisogeny
is not asserted on one Zariski open containing no jumping fibres.

There is also a relative statement on a nonempty open of the smooth base
`Spec Q[a,c,1/(ac)]/(c^3-a^2+1)`. The family of proper image cycles and its
projector spread there; finite rational equivalences realizing (5) spread after
shrinking, so (5) holds in relative Chow correspondences on some nonempty open.
This is a spread argument, not a computed simultaneous resolution or an explicit
list of removed points. The independent fibrewise proof above gives (5) at
every allowed fibre, without claiming that the naive projective graph closure
specializes with no vertical correction at every base point. Specialization
of a proper closure uses its fibre cycle with scheme multiplicities, not its
reduced support (Stacks 0H4H). The affine localized construction (2) does commute
with every allowed parameter specialization by the displayed inverse formulas.

## 6. Primary-literature mechanism and comparison boundary

Kumar–Kuwata, *Elliptic K3 surfaces associated with the product of two elliptic
curves*, arXiv:1409.2931v3, §2.1, equations (2.2)–(2.4), supplies an explicit
birational transformation from the triple base change of the product Kummer
pencil to `F^(6)`. It was instantiated on the actual Weierstrass model above and
`Eomega`, at `a=2,3,1/3`. The checker reduces the substituted source equation
exactly to zero in the cubic-pencil quotient. Multiplying its `Y` coordinate
by two produces a nonzero residual. This is an executed source mechanism on
the actual elliptic-product donor, with changed inputs, not a literature label.

The output is a concrete comparison surface `F^(6)(Eplus_a,Eomega)`. No map
identifying `S_a` with one of `F^(n)`, no marked integral lattice comparison,
and no new Kummer or Inose structure on `S_a` has been constructed. Their
Theorem2.5 gives a useful future integral-lattice discriminator, while the
generic fibre table in §2.1 explicitly excludes `j_i=0`, as occurs here for
`Eomega` at every parameter. That generic table cannot be copied to this case.

The proof uses the intersection/composition and localization mechanisms in
Stacks tags0FFZ and0B5Z, applied to the actual contracted-curve supports in §3.
The relative qualification uses specialization of cycle multiplicities in
tag0H4H. Source snapshots, version, URLs and hashes are in `sources/manifest-v1.json`.
The poly-assist mirror was searched read-only; no mirror file was changed.

## 7. Reproduction, limits and next review

The callable checker is `family_checker_v1.py`; requests and JSON outputs are
under `requests/` and `receipts/`. It accepts a rational parameter, characteristic
zero, the actual-coordinate-fibre boundary policy, and only a rank-four-summand
claim. It rejects the three singular parameters, arbitrary-divisor cancellation,
and an every-fibre-transcendental request. All receipts are one mathematical
family for trajectory effective-sample-size purposes, not independent theorems.
The algebra checker is separately callable, not registered native composition.

Independent review should target (4), the coordinate-image classification, the
curve-motive scalar at CM fibres, and the Picard-rank deduction. Further required
paper work is a genuine comparison map or marked integral discriminator against
the Kummer/Inose family, followed by external-literature novelty assessment.
No claim about full semiregularity is reopened: it fails for the old simple
normalization-sheaf kernel. No integral Pham basis, 2/3-primary gluing, or new
Ext computation is supplied here.
