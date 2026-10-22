# Exact graph cycles on a marked moving plane of octic fourfolds

This companion note collects the moving-family construction separately from
* A saturated nonplane cycle lattice on the Fermat octic and its arithmetic
  action*. It defines the parameter cover and all equations used by the
construction. It is an application and dependency account, not a third
novelty-certified paper. The central integral theorem is independent of this
note. All definitions and mathematical prerequisite arguments below are
included in the review package.

## 1. Equations, branch and proof dependencies

Write
\[
 X_{s,t}:x_0^8+x_1^8-x_2^8+x_3^8+x_4^8-x_5^8
           +s x_0^4x_1^4+t x_3^4x_4^4=0.
\]
The smooth base is \((s^2-4)(t^2-4)\ne0\). Fix
\(\zeta=e^{2\pi i/8}\), \(i=\zeta^2\), and
\(\omega=\zeta+\zeta^3\), so \(\omega^2=-2\).

### 1.1. A fully specified parameter cover

For a parameter \(\ell\), define
\[
 D=\ell^2-3,\quad A_0=\ell^2+12\ell+9,\quad
 M_0=(\ell-3)(2\ell+3),
\]
\[
 u=\frac{-\ell^4+6\ell^2+16\ell+15}{D^2},\qquad
 u_t=\frac{\ell^4-40\ell^3-126\ell^2-216\ell-135}{A_0^2},
\]
\[
 L_0=-2A_0/D,\quad r=-64(\ell+1)/D,\quad
 v=8/D,\quad w=8(\ell+1)^2/D.
\]
These definitions specify the previously abbreviated \(u,u_t,v,w\).
Adjoin \(d_s,d_t,\lambda\) with
\[
 d_s^8(u^2-1)=4,\quad \lambda^2=L_0,\quad
 d_t=\zeta\lambda d_s^3(\ell+1)/D,
 \qquad s=u d_s^4,\quad t=u_t d_t^4.                    \tag{M1}
\]
The resulting relation implies \(d_t^8(u_t^2-1)=4\).
Choose the local component containing
\[
 \ell_0=-1-\omega,\quad\lambda_0=\omega-2,
 \quad d_s=d_t,\quad d_s^2=1+i.
\]
The last equality chooses one of the two square roots for \(d_s\); either
choice gives the stated component after its deck identification. Work on its
connected smooth marked branch, with
\(D(\ell+1)M_0A_0v w\lambda\ne0\) and both elliptic discriminants
nonzero. Explicitly these discriminants are
\[
 \Delta_s=2^{24}(\ell-3)(\ell+3/2)^2(\ell+1)^3/D^6,
\quad
 \Delta_t=2^{23}(\ell+1)^2(\ell+3/2)^3(\ell-3)^6/A_0^6.
\]
The parameter field in the descent statement is
\(\mathcal F=\mathbf Q(\ell,q)\), where \(q=d_s^4\) and
\(q^2=4/(u^2-1)\). Then \(s=u q\),
\(t=u_tR_0q\), \(R_0=L_0^2(\ell+1)/(4M_0)\).
No elimination of \(\ell\) or choice-free global marking is asserted.

### 1.2. The actual degree-six elliptic map

The source and target are
\[
 E_u:y^2=x^3+8x^2+8(1+u)x,\quad
 E_{u_t}:Y^2=X^3+8X^2+8(1+u_t)X.
\]
Put \(b=8(1+u)\),
\[
 R_2(x)=x+8+b/x,\quad
 T_3=512(\ell+1)^2(\ell+3)/D^2,\quad
 U_3=8192(\ell+1)^4/D^3,
\]
\[
 R_3(x)=x+\frac{T_3}{x-w}+\frac{U_3}{(x-w)^2},
 \quad R_6=R_3\circ R_2.
\]
The map used throughout is
\[
 \alpha_\ell(x,y)=
 \left(\frac{R_6(x)-r}{\lambda^2},
       \frac{R_6'(x)y}{\lambda^3}\right).                 \tag{M2}
\]
Literal substitution proves target containment. The degree-two map \(R_2\)
is the quotient by \((0,0)\); \(R_3\) is the quotient by the stable pair
with intermediate coordinate \(w\). Their derivatives give the displayed
y multiplier. They preserve the origin after projective completion, have
degrees two and three, and their composite has degree six. Equality of
elliptic \(j\)-invariants is not being used as a substitute for (M2).
The normalized differential satisfies
\(\alpha_\ell^*(dX/Y)=\lambda\,dx/y\).
At the chosen origin this is the endomorphism
\(\phi-[2]\), where \(\phi^2=[-2]\). Appendix C proves the marked
branch comparison; the exact polynomial and differential identities are
checked by [the portable moving verifier](verify_v1.py).

### 1.3. Source quotient, graph ideal and ruled image

For \(C_s:z^8=x^8+y^8+s x^4y^4\), write \(d=d_s\). The degree-sixteen
map to \(E_u\) is given by weighted coordinates
\[
 T=d y z^2,\quad X=2x^2(2x^4+(s+d^4)y^4),\quad
 Y=4x(z^4+d^2x^2y^2)(2x^4+(s+d^4)y^4),                  \tag{M3}
\]
with weights \((1,2,3)\); its affine coordinates are \((X/T^2,Y/T^3)\).
Use the same formula for \(C_t\) with \(d_t\).
Write \(R_6=N_x/D_x\) and \(R_6'=N_y/D_y\) in reduced form.
Homogenize numerator and denominator of the first to weighted degree 12,
and those of the second to weighted degree 16, using
\(x^j\mapsto X^jT^{2(n-j)}\) for \(n=6,8\), respectively.
The source divisor on \(C_s\times C_t\) is the biprojective closure of
\[
 F_x=(\lambda^2X_t+rT_t^2)D_x(X_s,T_s)-T_t^2N_x(X_s,T_s)=0,
\]
\[
 F_y=\lambda^3Y_tT_s^3D_y(X_s,T_s)
            -T_t^3Y_sN_y(X_s,T_s)=0,                  \tag{M4}
\]
together with the two plane-octic equations, saturated by
\(T_sT_tD_xD_y\). Thus every map denominator and every graph polynomial
is specified in the text; the expanded coefficient arrays are also supplied
in [the graph certificate](supplement/native-source-graph-output-v1.json).

Replace \((x,y,z)\) by \((x_0,x_1,x_2)\) and the second triple by
\((x_3,x_4,x_5)\) in these equations and the saturation product. The
projective saturated ideal is \(I_D\); its reduced ruled surface is
\(S_D\). Containment is the literal identity
\(F_{s,t}=-F_{C_s}-F_{C_t}\). On the dense chart the target recovers the
source pair \([x_0:x_1:x_2],[x_3:x_4:x_5]\) and their ruling ratio, so the
direct image has generic multiplicity one on every component. The graph
pullback is Cartier, finite flat of projection degrees 16 and 96 and
generically reduced; hence it is reduced. The ruled surface has degree 896.
These are finite ideal recipes, not a claim that all expanded target
Gröbner bases have been tabulated.

### 1.4. What the prerequisites prove

Appendix A establishes the central rational Hodge exhaustion in the selected
rank-24 sector by its six Betti character orbits; it also constructs the four
actual classes and their Gram matrix. Appendix B gives the exact local Hodge
plane using the regular differential equations. Appendix C identifies (M2)
with that marked branch, using the elliptic Schwarzian and the actual central
endomorphism. Appendix D proves the cylinder pairing and boundary corrections.
Together with the explicit contraction in §2.2 these establish the class of
the moving graph. They are supplied mathematical arguments, not conclusions
inferred from computational success. The standalone octic paper supplies the
central integral dual construction used in §3.

## 2. The marked family and its reconstruction

The residual orbit lattice of the accompanying paper meets the following moving family
through a precise central marking. This section identifies the coefficients
of that existing construction and gives an equations-and-coefficients
recipe for every class in its specified rational plane. The degree 128
surface S and the moving ruled surface below are distinct geometric objects.

### 2.1. The receiver and the central marking

Consider the smooth separated family
\[
 X_{s,t}:F+s x_0^4x_1^4+t x_3^4x_4^4=0,
 \qquad
 C_s:z^8=x^8+y^8+s x^4y^4.
\]
Its central fibre is X. Work on the chosen connected smooth component
of the finite cover in the [exact moving-map specification](supplement/exact-moving-isogeny-output-v1.json).
It carries the actual degree-six elliptic isogeny whose central value is
\(\alpha=\phi-[2]\), where \(\phi^2=[-2]\). Write
\(\omega=\zeta+\zeta^3=\sqrt{-2}\). The selected parameter branch has
\(\ell_0=-1-\omega\), differential multiplier
\(\lambda_0=\omega-2\), and elliptic quotient sheet \(c_0=1+i\).
All map denominators and source and target discriminants must remain
nonzero. The finite cover and its selected branch are part of the data.

Let the family automorphism \(\rho_q\) multiply x2 by ζ, and let
the central-fibre automorphism \(\rho_x\) multiply x0 by ζ.
Use the rational family projector
\[
 e=\frac{1-\rho_q^{*2}}{1024}\sum_{g\in\mathcal H}g^*,
 \qquad
 \mathcal H=\{(B,D,Q,H)\in(\mathbf Z/8)^4:
                  2(Q+H)-B-D=0\},                     \tag{37}
\]
where \(g\) has phase vector \((0,0,Q,B,D,H)\); hence
\(|\mathcal H|=512\). In this section the upright letters
\(\mathsf A,\mathsf B,\mathsf C,\mathsf D\) denote cohomology classes,
not the coordinate polynomials of the main paper. At the central fibre let
\(a^2=\omega\) and set
\[
 W_a=V(x_2^2-a x_0x_3,\ x_5^2-a x_1x_4,
              \ x_0^4+x_3^4+i(x_1^4+x_4^4))\subset X.
\]
The specified classes are
\[
 \mathsf A=e[W_a],\quad \mathsf B=\rho_q^*\mathsf A,
 \quad \mathsf C=\rho_x^*\mathsf A,
 \quad \mathsf D=\rho_x^*\rho_q^*\mathsf A.
\]
They have Gram matrix \(32I_4\) and exhaust the rational Hodge classes
of the marked rank-24 sector at the origin, as proved in Appendix A and recorded in the
[central marking proof](appendices-v1.md#appendix-a-central-betti-characters-and-cycles) and its
[exact residue columns](supplement/theory293_hodge.py).
The previously identified plane which remains Hodge on this branch is
\[
 V_1=\operatorname{span}_{\mathbf Q}(v_1,v_2),
 \qquad v_1=\mathsf A+\mathsf C-\mathsf D,
 \quad v_2=\mathsf B+\mathsf C+\mathsf D.
\]
Here and below these symbols away from the origin mean their flat
continuations on the chosen marked branch.

There is a concrete connection to S: if σ exchanges x1 and x3, then
\(e(\sigma^*[S])=4\mathsf A\). The
[full marked comparison](appendices-v1.md#appendix-h-central-projected-comparison)
computes all 24 residue coordinates, retaining the determinant −1 of σ
on Ω and the complementary terms outside the projection. This equality
concerns the stated projection of the permuted class; it does not identify
the whole rank-eight lattice with the moving plane.

The [source-graph specification](supplement/native-source-graph-output-v1.json)
gives the two plane-octic equations, the two homogeneous equations for
the pullback of the actual elliptic isogeny graph, and their saturation
by the homogeneous map denominators. Substitution of the two target
coordinate triples gives a saturated projective ideal \(I_D\) for a
ruled surface \(S_D\subset X_{s,t}\) of degree 896. Its direct proper image has generic
multiplicity one. On this branch the relative cycle classes
\[
 Z=e[S_D],\qquad Z'=\rho_q^*Z
\]
are already known to span \(V_1\); their cones are explicit linear
sections and vanish under e. The
[relative cycle and projector proof](appendices-v1.md#appendix-e-projector-and-flat-relative-construction)
retains containment, flat continuation and the known plane statement.
The calculation that follows determines the exact original coordinates.

### 2.2. Geometric pairings determine the coefficients

At the origin the actual degree-eight quotient of C is
\[
 h:C\longrightarrow B_0,
 \quad v=\frac{z^2}{xy},\quad W=\frac{x^4}{y^4}-\frac{y^4}{x^4},
 \qquad B_0:W^2=v^8-4.
\]
Pull \(W_a\) through the resolved join cylinder. On the dense chart
\(y=y'=1\), putting \(X=x^4\), \(U=(x')^4\), its quadratic equations
fix the nonzero ruling ratio and give \(vv'=\omega\); its quartic gives
\[
 U=\frac{1+iX}{X+i},\qquad
 U-\frac1U=\frac{2i(X-1/X)}{X+1/X}.
\]
Thus the mixed adjoint divisor is the pullback of the graph of
\[
 \tau(v,W)=(\omega/v,\,2iW/v^4).                     \tag{38}
\]
The horizontal intersection has multiplicity one. Removing finitely
many points from each source curve avoids zero coordinates and the two
blowup centers; on that product the preceding computation is a proper
intersection. Chow localization shows that the difference of the global
adjoint and the graph closure is supported on vertical or horizontal
factor divisors. Those divisors have zero \(H^1\otimes H^1\) component.
This establishes the mixed comparison, including its boundary
qualification; see [Stacks], tags 0AZL and 0B5Z, and the
[complete derivation](appendices-v1.md#appendix-f-calibrated-graph-contraction).

Let \(k:B_0\to E\) be the degree-two elliptic quotient. For
\(\beta_0=v^2dv/W\), \(\beta_1=dv/W\), the chosen sheet gives
\(k^*\eta=\beta_0-c\beta_1\), \(c=1+i\). The deck involution fixes
this line and negates \(\beta_0+c\beta_1\); thus k_* doubles the
invariant line and kills the other. Literal differentiation of (38) gives
\[
 \tau^*\beta_0=-i\omega\beta_1,
 \qquad \tau^*\beta_1=i\omega\beta_0/2.
\]
On this ordered basis the actual source actions are
\(\rho_q^*=\operatorname{diag}(-i,i)\) and
\(\rho_x^*=\operatorname{diag}(\zeta,\zeta^3)\).
Their four adjoint correspondences, in the original
\((\mathsf A,\mathsf B,\mathsf C,\mathsf D)\) order, have elliptic
contraction multipliers
\[
 (\kappa_A,\kappa_B,\kappa_C,\kappa_D)
       =(\omega,-\omega,0,2).                         \tag{39}
\]

For a central map \(\alpha=m+n\phi\), put
\(\lambda=m+n\omega\), \(N=m^2+2n^2\). The polarized degree of the
difference of the actual curve maps is
\[
 \deg(k\tau_j-\alpha k)
       =2+2N-\operatorname{Tr}_{\mathbf Q(\omega)/\mathbf Q}
                      (\overline\lambda\kappa_j).
\]
Subtracting the two factor components, pulling back by \(h\times h\)
(of degree 64), and applying the proper cylinder projection formula give
\[
 (eJ\gamma,\mathsf A_j)
     =-64\operatorname{Tr}_{\mathbf Q(\omega)/\mathbf Q}
                         (\overline\lambda\kappa_j). \tag{40}
\]
Here γ is the mixed graph class and J is the resolved cylinder map.
The four-character projector is compatible with these contractions:
the middle genus-three differential is orthogonal to \(k^*H^1(E)\),
and the off-diagonal matrices above retain exactly the four specified
characters. This compatibility and the boundary localization are proved
in the linked derivation. The trace in (40) has degree two; using the
trace of \(\mathbf Q(\zeta)\) would double the answer.

The rational Hodge exhaustion stated above makes these four pairings
determine the entire projected class. Dividing (40) by the diagonal
Gram entry 32 yields
\[
 \operatorname{coord}_{\mathsf A,\mathsf B,\mathsf C,\mathsf D}
       (eJ\gamma)=(-8n,8n,0,-8m).
\]
For the actual moving map \((m,n)=(-2,1)\), therefore,
\[
 \boxed{Z=-8v_1+8v_2,
        \qquad Z'=-8v_1-8v_2.}                       \tag{41}
\]
The norm \(2048(m^2+2n^2)\) is an independent check; it does not select
the signs in (41). Flat continuation of the existing relative cycles
propagates this central equality over the chosen connected smooth
marked branch. Other sheets rotate the coordinate vectors and are
recorded in the derivation; (41) fixes the stated sheet \(c_0=1+i\).

### 2.3. A finite ideal recipe for a prescribed rational class

For \(p,q\in\mathbf Q\), inverting (41) gives
\[
 v_1=-\frac{Z+Z'}{16},\qquad v_2=\frac{Z-Z'}{16},
 \qquad
 pv_1+qv_2=\frac{q-p}{16}Z-\frac{p+q}{16}Z'.          \tag{42}
\]
Combining (42) with the projector (37) gives explicit equations for
every component of a representative. For each \(g\in\mathcal H\),
use these four ideal pullbacks and cycle coefficients:

| Ideal specification | Rational coefficient |
|---|---:|
| \(g^*I_D\) | \((q-p)/16384\) |
| \(\rho_q^*g^*I_D\) | \(-(p+q)/16384\) |
| \(\rho_q^{*2}g^*I_D\) | \(-(q-p)/16384\) |
| \(\rho_q^{*3}g^*I_D\) | \((p+q)/16384\) |

An ideal pullback means the literal substitution
\(x_j\mapsto\zeta^{w_j}x_j\) in both the seed polynomials and their
saturation denominator, followed by the same projective closure.
This is scheme inverse image under the automorphism. Saturation commutes
with that substitution, so containment and dimensions persist. There
are at most \(4\cdot512=2048\) ideal specifications; zero coefficients
may be omitted and equal ideals combined. These are finite exact ideal
recipes, not a claim to have expanded 2048 reduced Gröbner bases.

The preceding uncollected formula has denominator 16384. It can be
collected using an actual support stabilizer, rather than a class stabilizer.
Let
\[
 K=\{(B,D,Q,H)\in\mathcal H:Q\equiv0\pmod2,\quad
 D-B\equiv0\pmod4,\quad H-B\equiv0\pmod2\}.
\]
It has order 128. Thus \(\mathcal H/K\) has four elements.

Here is the scheme-theoretic check. The native degree-sixteen curve quotient
in weighted coordinates has
\[
 T=d y z^2,\quad X=2x^2(2x^4+(s+d^4)y^4),\quad
 Y=4x(z^4+d^2x^2y^2)(2x^4+(s+d^4)y^4),
\]
of ordinary degrees 3, 6, 9. For a phase in \(K\), put
\(\varepsilon=(-1)^{Q/2}\), \(a=\zeta^{3B}\). The group equation gives
\(Q/2=(D-B)/4+(H-B)/2\pmod2\). Direct substitution sends the two
elliptic points to
\[
 (T_s,X_s,Y_s)\mapsto(\varepsilon T_s,X_s,Y_s),\qquad
 (T_t,X_t,Y_t)\mapsto(a\varepsilon T_t,a^2X_t,a^3Y_t).
\]
After weighted projective scalars both undergo the same elliptic sign,
which preserves their isogeny graph. More explicitly write its cleared
equations, with the exact rational map numerators and denominators, as
\[
 F_x=(\lambda^2X_t+rT_t^2)D_x-T_t^2N_x,\qquad
 F_y=\lambda^3Y_tT_s^3D_y-T_t^3Y_sN_y.
\]
They transform by \(a^2\) and \(a^3\varepsilon\); the saturation product
\(T_sT_tD_xD_y\) transforms by \(a\). The two curve equations are fixed.
All factors are units. Hence the saturated graph ideal and its projective
ruled image are fixed as schemes, and their reduced fundamental cycle is
fixed. The [literal stabilizer certificate](supplement/stabilizer-output-v1.json)
checks these substitutions for all 128 elements. The proof needs a subgroup
of this order, not a claim that it is the full stabilizer.

Choose four representatives of \(\mathcal H/K\). For each of the four shift
blocks in the preceding table, retain those representatives and multiply
the coefficient by 128. This gives at most sixteen ideal specifications,
with coefficients
\[
 (q-p)/128,\quad -(p+q)/128,\quad -(q-p)/128,\quad (p+q)/128.
\]
The common denominator is therefore bounded by
\[
 \operatorname{lcm}\bigl(\operatorname{den}((q-p)/128),
                         \operatorname{den}((p+q)/128)\bigr). \tag{42a}
\]
For either basis target the bound is 128, and for \(8v_i\) it is 16.
These are upper bounds for actual rational cycles. The least denominator
on the moving branch remains open; §3 proves the separate sharp
central bound eight. Collecting identical cycles is equality of cycles,
so it preserves the rational descent in §4.

The [portable verifier](verify_v1.py) checks the actual stabilizer identities
and collects both integral and changed rational coefficient examples. The archived
recipe checker in the supplement preserves the earlier implementation and is not
an independent portable entry point. The numerators, denominators, saturated source-graph seed and
exact parameter equations are included in the reproducibility supplement.
The construction is an inverse only on this stated marked plane, not an
algorithm reconstructing arbitrary Hodge classes from their periods.

## 3. Original marking and sharp central denominators

Apply the actual coordinate transposition \(\sigma=(x_1\ x_3)\) before
the original projector e. Without this permutation the residual span has
zero e projection. The determinant sign of \(\sigma\) and the opposite
old volume-form convention must both be retained. The resulting integral
image under this rational projector is
\(\mathbf Z\mathsf A+\mathbf Z\mathsf B+\mathbf Z\mathsf C+\mathbf Z\mathsf D\);
this image statement alone does not make the projected classes integral.

Applying the normalized Pham formula to the original four residue columns
gives period-column lattice \((1/8)\mathbf Z^4\); restricting to \(v_1,v_2\)
gives \((1/8)\mathbf Z^2\). These are
[actual periods with phase representatives](supplement/plane-period-output-v1.json),
independently reconstructed from the full residual matrix in the
[marked comparison](supplement/marked-period-independent-v1.json).
All integral Pham translates generate the affine image in middle homology
by [DS], § 2. The degree map has quotient \(\mathbf Z\), split by \(\Pi\),
whose pairing with these four characters is zero. Thus the periods test all
integral middle cycles, not just selected algebraic classes. Torsion freeness
and integral duality give

\[
\operatorname{span}_{\mathbf Q}(\mathsf A,\mathsf B,\mathsf C,\mathsf D)
\cap H^4(X,\mathbf Z)
 =8\mathbf Z\mathsf A+8\mathbf Z\mathsf B+8\mathbf Z\mathsf C+8\mathbf Z\mathsf D.
\]

Thus the integral lattice in the specified plane is \(8\mathbf Zv_1+8\mathbf Zv_2\), with Gram matrix \(6144I_2\). Relative to \((8v_1,8v_2)\), the columns of \(Z,Z'\)
are \((-1,1)\) and \((-1,-1)\), with Smith factors 1,2. Integral local
systems carry the same lattice statement along the already proved flat
continuation on the chosen smooth marked branch.

For the stronger central realization, project the four preimage rows onto
exactly the four retained character blocks and solve against the complete
36 by 288 coefficient matrix. The
[central witness](supplement/central-integral-witness-output-v1.json)
checks all 288 coefficients: the other 28 character blocks vanish and
multiplication by eight gives integral coefficients in the actual residual
basis. This produces integral cycles of the full classes
\(8\mathsf A,8\mathsf B,8\mathsf C,8\mathsf D\), not merely their
projections. Their indicated combinations give \(C_1,C_2\) with 26 and
28 terms, each term an integer multiple of an actual permuted residual
cycle \([g^*Z_c]-2h^2\). The phases and coefficients are recorded explicitly.

If N is a common coefficient denominator for any rational algebraic cycle
of class \(pv_1+qv_2\), then its N-fold multiple has integral class. The integral lattice equality forces both \(Np/8\) and \(Nq/8\) to be integers. Conversely the
actual central cycle

\[
\frac p8 C_1+\frac q8 C_2 \tag{48}
\]

attains the bound \(\operatorname{lcm}(\operatorname{den}(p/8),\operatorname{den}(q/8))\), proving its sharpness. No flat family of these
integral residual cycles is supplied. The moving upper bounds remain
128 for each \(v_i\) and 16 for each \(8v_i\), by the actual stabilizer in §2.3; their optimality and
moving integral Chow realization remain open.

## 4. Generic descent of the actual moving recipes

The root cover in §2 is constrained. Write
\(D=\ell^2-3\), \(A_0=\ell^2+12\ell+9\),
\(M_0=(\ell-3)(2\ell+3)\), and \(L_0=\lambda^2=-2A_0/D\).
The actual origin rigidification selects

\[
d_t=\zeta\lambda d_s^3\frac{\ell+1}{D},\qquad
F=\mathbf Q(\ell,q),\quad q=d_s^4,\quad q^2=\frac4{u^2-1}.
\tag{49}
\]

The family parameters lie in F:
\(s=uq\), \(t=u_tR_0q\),
\(R_0=L_0^2(\ell+1)/(4M_0)\). This retains the native parameter branch;
it does not remove \(\ell\) or q. The selected component has degree 16
over \(\mathbf Q(\zeta)(\ell)\), and degree eight over \(F(\zeta)\).
Its deck group \(C_4\times C_2\) acts by

\[
d_s\mapsto i^a d_s,\quad\lambda\mapsto(-1)^\epsilon\lambda,
\quad d_t\mapsto i^{3a+2\epsilon}d_t. \tag{50}
\]

The [literal ideal calculation](appendices-v1.md#appendix-g-actual-deck-and-arithmetic-cycle-descent)
substitutes into the actual graph polynomials and saturation denominator.
Each transforms by a nonzero scalar or the prescribed coordinate phase,
so the equality survives saturation, closure and direct ruled image. The
projector phases absorb (50). Consequently the rational cycles
\(\mathcal C_{v_1}=-(E+R)/16\) and
\(\mathcal C_{v_2}=(E-R)/16\), where \(E=e[S_D]\),
\(R=\rho_q^*E\), are deck invariant as cycles. Arithmetic conjugation
of their exact finite ideal sums gives

\[
\begin{array}{c|rr}
 &\mathcal C_{v_1}&\mathcal C_{v_2}\\\hline
\sigma_3&-1&+1\\
\sigma_5&-1&-1\\
\sigma_7&+1&-1
\end{array}. \tag{51}
\]

Thus the respective cycles descend to \(F(\sqrt2)\) and
\(F(\sqrt{-2})\). Decompose each invariant finite rational cycle into
Galois orbits of its supports. Galois-stable closed supports descend by
[Stacks, tag 038B]; in characteristic zero their reduced structures remain
reduced under these finite separable extensions. Each integral orbit sum is
the base change of an integral cycle downstairs. This proves descent without
increasing the coefficient denominator, preserving the uncollected bound 16384 and, by §2.3, the collected bound 128. It
neither descends an individual seed surface nor replaces cycle identities
by class invariance. The [exact deck output](supplement/deck-output-v1.json)
records the saturated-ideal verification and the successful 2048-term
character checks. The archived [exact producer](supplement/moving_deck_checker_v1.py)
records how those historical terms were reconstructed; its repository-dependent
execution is not advertised as portable. The cycle-level descent proof is printed
in Appendix G. The portable verifier checks the graph polynomials and their
128-element support stabilizer directly.

These statements use the chosen smooth branch with the exclusions
\(D(\ell+1)M_0A_0\ne0\), nonzero source and target elliptic discriminants,
and \(vw\lambda\ne0\), as in the pinned parametrization. No extension
through singular fibres or identification of other marked components follows.


## References


**[Aoki]** Noboru Aoki, *Some new algebraic cycles on Fermat varieties*,
J. Math. Soc. Japan **39** (1987), 385–396.
[DOI and primary article](https://doi.org/10.2969/jmsj/03930385).
Theorem 1.1, Theorem 1.4 and Remark 2.2.

**[VL]** Roberto Villaflor Loyola, *Periods of complete intersection
algebraic cycles*, [arXiv:1812.03964v5](https://arxiv.org/abs/1812.03964v5),
30 March 2021. Theorem 1.1, Theorem 1.2, Proposition 5.1, Definition 8.1,
Corollary 8.1, Remark 3.1 and Remark 8.1.

**[MMRV]** Maximiliano Miranda, Hossein Movasati, Lucas Rufino and
Roberto Villaflor, *Lengths of Hodge characters in Fermat varieties*,
[arXiv:2609.27301v2](https://arxiv.org/abs/2609.27301v2),
§ 2.4, Propositions 2.2–2.3 and equations (11)–(12); § 2.5,
Proposition 2.4 and Theorem 2.3; §§ 3.3–3.4, Definitions 3.7–3.8
and Proposition 3.7.

**[Stacks]** The Stacks Project, *Chow Homology* and *Descent*,
[tag 0CDR](https://stacks.math.columbia.edu/tag/0CDR), Lemma 35.6.1:
Galois descent of quasi-coherent modules, used for stable ideals together
with their inclusions in the structure sheaf;
[tag 0FV9](https://stacks.math.columbia.edu/tag/0FV9) and
[tag 0FF7](https://stacks.math.columbia.edu/tag/0FF7): excess intersection
and expected-dimension base change for regular immersions;
[tag 02RF](https://stacks.math.columbia.edu/tag/02RF), Lemma 42.15.1:
proper pushforward and flat base change;
[tags 0FFZ](https://stacks.math.columbia.edu/tag/0FFZ),
[0AZL](https://stacks.math.columbia.edu/tag/0AZL) and
[0B5Z](https://stacks.math.columbia.edu/tag/0B5Z): correspondences,
proper intersections and Chow localization;
[tag 038B](https://stacks.math.columbia.edu/tag/038B): descent of
Galois-stable closed subsets.

**[DS]** Alex Degtyarev and Ichiro Shimada, *On the topology of projective
subspaces in complex Fermat varieties*, J. Math. Soc. Japan **68** (2016),
975–996. [Primary article](https://doi.org/10.2969/jmsj/06830975).
Corollary 1.6 and § 2, Theorems 2.1–2.2.

**[AMV]** Enzo Aljovin, Hossein Movasati and Roberto Villaflor Loyola,
*Integral Hodge conjecture for Fermat varieties*,
[arXiv:1711.02628v2](https://arxiv.org/abs/1711.02628v2), § 3.


**[MS]** Hossein Movasati and Emre Can Sertöz, *On reconstructing subvarieties
from their periods*, Rend. Circ. Mat. Palermo Ser. 2 **70** (2021), 1441–1457.
[Primary preprint v2](https://arxiv.org/abs/1908.03221v2), Proposition 2.2,
Corollary 2.7, Algorithm 3.1, Proposition 4.4 and Theorem 4.5.

**[DFV]** Jorge Duque Franco and Roberto Villaflor Loyola, *On fake linear
cycles inside Fermat varieties*, Algebra & Number Theory **17** (2023),
1847–1865. [Primary published article](https://msp.org/ant/2023/17-10/ant-v17-n10-p06-s.pdf),
Introduction and Theorem 1.1. The degree restriction 3, 4, 6 is essential.
