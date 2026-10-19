# Moving octic cycles: actual stabilizers, marked sheets and deformation controls

Advisory mathematics for root adjudication. Work over characteristic zero on the
same smooth branch and saturated direct ruled-image surface S as Theory418.
Theory438's actual central marking and integral period theorem are inputs. No
new rational-existence theorem is needed: Theory296 already established it.

## 1. A smaller actual moving recipe

Write a phase of G as w=(B,D,Q,H), acting on target coordinates by
(0,0,Q,B,D,H), with 2(Q+H)-B-D=0 modulo8. Let

    K = {w in G : Q even, D-B=0 modulo4, H-B even}.

This is a subgroup of order128. It fixes the **actual surface cycle S**, not
merely its cohomology class. Here is a direct check, including saturation.
The native curve quotient has weighted coordinates

    T=d*y*z²,
    X=2x²(2x⁴+(s+d⁴)y⁴),
    Y=4x(z⁴+d²x²y²)(2x⁴+(s+d⁴)y⁴),

of ordinary degrees3,6,9. Put epsilon=(-1)^(Q/2), a=zeta^(3B). For w in K,
set D-B=4d0 and H-B=2h0 modulo8. The G condition says
Q/2=d0+h0 modulo2. Literal substitution on the source and target curve gives

    (Ts,Xs,Ys) -> (epsilon Ts,Xs,Ys),
    (Tt,Xt,Yt) -> (a epsilon Tt,a² Xt,a³ Yt).

Thus both elliptic points undergo the same elliptic sign after removing
weighted projective scalars. More strongly, use the actual pinned polynomials
Nx,Dx,Ny,Dy and equations

    Fx=(lambda² Xt+r Tt²)Dx-Tt²Nx,
    Fy=lambda³Yt Ts³Dy-Tt³Ys Ny,    Hsat=Ts*Tt*Dx*Dy.

Since their Xs,Ts degrees are weighted-even, substitution sends
Fx to a²Fx, Fy to a³epsilon Fy, and Hsat to a Hsat. Both plane-octic
equations are unchanged. These are units, so the saturated ideals and their
projective ruled closures agree. The128 native and graph identities were
checked exactly. Taking reduced fundamental cycles respects this equality.
We do not assert K is the full stabilizer.

The existing recipe for p v1+q v2 has terms, for each g in G, with shifts
0,2,1,3 in Q and coefficients

    (q-p)/16384, (p-q)/16384, -(p+q)/16384, (p+q)/16384.

Every K coset represents the same actual cycle. Collecting its128 terms gives
four representatives in each nonzero shift block, with coefficients

    (q-p)/128, (p-q)/128, -(p+q)/128, (p+q)/128.       (1)

For either basis target there are16 displayed coset terms; further geometric
coincidences are allowed and are not needed. The common denominator bound is

    lcm(den((q-p)/128), den((p+q)/128)).               (2)

In particular v1 and v2 have moving coefficient bound128, and8v1 and8v2
have bound16. This improves16384 and2048 respectively. It does not prove
moving optimality or an integral representative of8vi. The actual ambient
periods still require every denominator for vi to be divisible by8. The
central optimum8 remains a separate, achieved statement.

Equation(1) is equality of rational cycles with the old recipe. Hence it
retains the already proved rational arithmetic descent. On the retained
component the basis cycles descend to F(sqrt2) and F(sqrt(-2)), respectively,
where F is Theory438's native marked branch field. An invariant cycle can
be collected by its actual Galois orbits; orbit-support descent preserves
the common denominator128, exactly as in the previously checked Stacks038B
argument. This does not descend the individual seed and does not answer
integral Chow descent. The construction over F(zeta) applies to all sheets
below; no new quadratic field claim is made for their transported bases.

## 2. Actual marking of all eight cover components

For any delta=0,...,7, direct substitution gives the polynomial identity

    f_(zeta^delta d, (-1)^delta t)(x,y,z)
      = f_(d,t)(x,zeta^delta y,z).                    (3)

The same identity holds for the plane-octic equation. Set j=1+delta modulo8.
Starting from d_t=zeta lambda d_s³(ell+1)/(ell²-3), this produces precisely
the component xi=zeta^j. Its native t parameter is multiplied by(-1)^delta.
The graph coefficients depend on ell, not on a silently retained old t.
Thus equation(3) identifies actual saturated graphs and their ruled surfaces.

At the central fibre the coordinate map is x4 -> zeta^delta x4. On the original
ABCD residue frame its matrix is M_delta=J^delta, where

    J = [[0,0,0,-1], [0,0,1,0], [-1,0,0,0], [0,-1,0,0]].

The computation uses **all four** actual residue characters and original M,
namely M_delta=M^(-1) diag(zeta^(delta alpha4)) M. Thus it includes the volume
factor and does not infer marking from the Gram matrix. J is integral and
orthogonal, J⁴=-I, J⁸=I. It transports the ambient lattice8Z⁴ and the exact
integral basis8(v1,v2) to8J^delta(v1,v2). Flat transport of this actual family
map extends the marking over each corresponding marked smooth branch.

Even delta preserve the original V1 plane and the branch t=t(s). Odd delta
carry it to J V1 and the mirrored branch t=-t(s). The eight components give
four marked sheets over each of **two** base branches, rather than eight new
Hodge branches. The complete matrices and the transported E,R columns are
recorded in component-marking-output-v1.json. The same coefficient bounds
apply to each transported basis. Arbitrary other Hodge branches, independent
monodromy descent and singular fibres remain outside this statement.

## 3. Why the displayed central supports cannot simply travel

Villaflor Loyola, arXiv1812.03964v5, Corollary8.2 identifies the tangent space
of a complete-intersection-type cycle's Hodge locus with (J_F:P_cycle)_8.
On this signed Fermat receiver J_F=(x0⁷,...,x5⁷). Therefore an actual tangent
U to a flat family of such cycles must satisfy U P_cycle=0 in the Jacobian
ring. This criterion is necessary also for a flat component family; its
failure rules out that component's transport. It does not assert sufficiency.

The retained curved tangent is

    U=x0⁴x1⁴+kappa*x3⁴x4⁴,
    kappa=(1-2(zeta+zeta³))/3.

The new exact calculation constructs each of the128 full residual residue
polynomials, with its actual phase and transposition(x1 x3), before taking
the product. All128 products are nonzero. Their individual tangent kernels
in this two-parameter slice are exactly the64 copies of t'=-s' and64 copies
of t'=s'. Since kappa is neither1 nor-1, each displayed component is obstructed.

For the **full integral** C1 and C2 combinations, the26 and28 terms cancel
these obstructions exactly. The result uses every original character block;
it is not merely an e-projection. Changing the slope to2 makes each combined
obstruction nonzero. This supplies a concrete obstruction to deforming the
chosen supports component by component. It leaves open a family with different
supports representing the same integral classes, or a deformation of the
combination as an object that is not componentwise flat.

A useful hostile control is also retained: omitting the coordinate transposition
can still give a vanishing first-order obstruction for a **different** class.
Thus a tangent pass alone cannot certify the original marking. Actual class
comparison, higher order geometry and construction data remain necessary.

## 4. The singular boundary is now a specified local receiver

At s=+/-2 with t²!=4, the target has exactly four singular points with
x2=x3=x4=x5=0. On x0=1, use the etale coordinate u=1+/-x1⁴. The exact local
hypersurface is

    u²-a⁸+b⁸+c⁸+t*b⁴*c⁴-d⁸=0.                     (4)

The Jacobian quotient has length7*49*7=2401: the u derivative removes u,
the a,d derivatives give seventh powers, and the two binary derivatives are
a degree7 regular sequence when t²!=4. Changed checks at t=0,1,3/2 reproduce
2401; at t=+/-2 the Jacobian ideal has dimension1 and the isolated assertion
fails. These are local algebra calculations, not a semistable-model theorem.

On the actual native branch,

    s²-4=q²=-(ell²-3)^4/[4(ell+1)^3(ell-3)(2ell+3)].

At a root of ell²-3 the denominator and the other exclusions are units, so
the smoothing parameter has order4. An explicit regular or semistable model
of this ramified boundary family, and the specializations of the16-term
cycles, remain the necessary next inputs. Smooth class transport cannot
replace them. The separate inverse-map resolution below is on the smooth
source and does not resolve this singular target family.

Sources: the pinned primary Villaflor paper supplies the implemented tangent
criterion; the previously executed native graph and finite-cycle descent
supply the actual receiver for the newly implemented stabilizer and sheet
adapters. No native atlas constructor or Lean verification is claimed.
