# Theory288 independent receiver check: nearby marking and the real plane

Fresh bounded cross-lane reconstruction by the native condensed attacker.
Reviewed `theory288-hodge.md`, the necessary Theory287 compact-support map,
and Theory281's actual compact cycles/period pair. Read-only checks of the
already-pinned mirrored Griffiths and nearby-cycle passages are listed below.
This is advisory; main alone adjudicates; `automatic_promotions=0`.

## 1. Equation(6): no hidden singular-central duality

The open X is literally an open subset of the central fibre Y', not merely
an abstract affine variety with equal cohomology. Near each point of X the
displayed family is smooth over the disk: simultaneous vanishing of its
central fibre gradient forces a=q=h=0 and b^4=d^4, inconsistent with F=0.
The remaining modification centers avoid this central open. Compactness of
the finite chamber-cycle supports permits one smaller disk and a smooth
local transport neighborhood; properness of the full affine family is not
required for this compactly supported statement.

On that open, `j^* psi_f Q = Q_X` and the restriction of the natural
specialization map is the identity. Derived adjunction
`Hom(j_!Q_X,psi_f Q)=Hom(Q_X,j^*psi_f Q)` therefore identifies the composite
used in Theory287 with extension of exactly that identity, not an arbitrary
map selected by rank. Hypercohomology on proper Y' gives the same marked
nearby map as the proper-family fibre comparison. For a compactly supported
cocycle, local smooth transport followed by extension by zero is its actual
image. This proves equation(6) using Poincare duality only on smooth X and
the smooth compact fibre. No inverse central cap map or duality on Y' enters.

The action convention is also consistent. Orientation-preserving proper
pushforward of compact cycles corresponds to inverse pullback of their PD
classes. Thus rho sends eta_0 to eta_1 and eta_1 to -eta_0. Applying the same
map to a_0=x eta_0+y eta_1 gives a_1=-y eta_0+x eta_1, not the transposed
rotation. Rational nonzero (x,y) follows from the inherited specified-pair
independence. This supplies an invertible actual marking change with
determinant x²+y²; numerical x,y are unnecessary for the whole real plane.

## 2. The smooth global F^3 premise is satisfied

The numerator degree is 4+2+2+1+1=10, exactly `2d-(n+2)` with d=8,n=4.
Thus the displayed pole-two five-form is projectively homogeneous. Smoothness
for small R!=0 can be checked directly: the partial derivatives in x2,x5
force them to zero, and a nonzero critical pair in either (x0,x1) or
(x3,x4) forces T²=4. But T²=4(1-R^8), so that occurs near zero only at R=0.
The Griffiths smooth-projective pole-order premise is therefore present on
every tested fibre. The mirrored formula with ell=3 gives numerator degree
`(4+1-3)*8-4-2=10`, pole order2, and target F^3 primitive H^4.

The rho_q eigenvalue is i, not merely zeta8: x2 contributes zeta8 and dx2
contributes another zeta8. The denominator is invariant. This is a literal
global automorphism, hence the period relation p_1=i p_0 is exact. No global
extension of the other local finite actions is needed for this step or
equation(6); extra symmetry claims are not hidden premises of the obstruction.

## 3. Local period and a transport-order check

Substitution gives volume weight8, numerator weight6, denominator weight16,
and the required Jacobian factor `1/(4x0^3)`, hence R^-2. The selected root
satisfies `x0^4=R^4 a-T/2` because beta^4=-1. The Euler identity follows
from weights6 and8 and `Eul(F)=8(F-1)`; expansion yields precisely
`6PV/F+8PV/F²`, so the coefficient -3/4 is correct.

A possible analytic pitfall is to infer an O(R^4) period error from an
arbitrary smooth transport whose coordinates might move at order R. It is
avoided here at the level of the flat homology class: choose a fixed compact
Leray tube for F=0. For sufficiently small R it stays in the complement of
F_R=0, and its small transported counterpart is homologous to it there.
Integrating the rescaled rational form on this fixed tube gives directly
the stated uniform O(R^4) expansion; transport choice cannot change the
period of the flat class. This is the concrete compact-neighborhood
justification of the author's tube argument, not a global affine fibration
assumption. The leading inherited P_+ is nonzero, giving one punctured disk
with p(R)!=0, not just a sequence of nonzero sample values.

## 4. Final obstruction and strict coefficient boundary

On a smooth projective fourfold, `F²H⁴ cup F³H⁴` lands in `F⁵H⁸=0`, since
top cohomology has only type(4,4). For the actual pair its period is
`(x+i y)(s+i t)p(R)`. With x,y,s,t real, (x,y)!=(0,0), and p(R)!=0,
this vanishes exactly when s=t=0. Thus the claimed intersection of the
ACTUAL REAL nearby plane with F² is zero; no polarization, complete global
Hodge-sector classification, or limiting-filtration identification is needed.
Every nonzero rational combination is thereby excluded from (2,2), and
so from the cycle classes of algebraic surfaces on the smooth fibre.

The same argument would be invalid over complex coefficients: (-i,1)
annihilates the compact-cycle period. The packet explicitly retains that
hostile and does not infer the complex plane's full Hodge position. It also
does not infer that a period scaled by R² defines a global section of the
Deligne extension, or retract the inherited limiting-Tate assertion. No
unproved limiting-normalization claim is used in the smooth obstruction.

## 5. Validation and source scope

All four author unittest groups pass under the absolute audited command:

    /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory288_hodge.py -v

Those finite tests do not prove the smooth-open specialization statement;
the receiver-local reconstruction above supplies that review obligation.
Read-only mirrored checks: `2007.13786/source/gauss.tex`, lines163–180,
for the smooth-projective residue map, and
`2509.03700v2/source/clemens-schmid.tex`, lines310–335 and434–450,
for nearby-cycle conventions and the proper-family marked comparison.
No mirror download, update, or source theorem beyond the already-pinned
campaign scope was introduced.

Verdict: no theorem-level defect found in equation(6) or the final real-plane
obstruction, with exactly the inherited native model, compact-cycle basis,
proper-family marking and smooth-projective pole-order hypotheses retained.
