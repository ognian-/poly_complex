# Theory280 — controlled triple-Gamma confluence with the actual Mellin germ

Main analytic argument for independent review. This resolves one named
Wave37 collision-family proposal, not arbitrary Fox-H packet continuation.
Discovery combines the manually proposed split-pole family with the exact
Theory273 logarithmic-cover receiver; search did not originate the proof.

Fix 5/4<Re(a)<2, |ε|<1/8, and on upward c=1/2 put

  Θ_ε(s)=Γ(s-ε)Γ(s)Γ(s+ε)Γ(a-s),
  H_ε(L)=(1/(2πi))∫ Θ_ε(s)e^(-sL) ds.                    (1)

## 1. Uniform contour and differential equation

On compact parameter sets and |Im L|<2π, Stirling's vertical estimate gives
an integrable polynomial times exp(-(2π-|Im L|)|Im s|), also after finitely
many L or ε derivatives (logarithmic factors do not defeat the exponential).
The pole families stay uniformly separated from c. Thus (1) is jointly
holomorphic in a,ε,L and even in ε; its ε→0 limit is the SAME inherited
triple-Gamma germ, with differentiated locally uniform convergence.

The functional equation gives

  s(s²-ε²)Θ_ε(s)=(a-s-1)Θ_ε(s+1).

Move the contour to c=1/4. Both c and c+1 are strictly between the left
pole families and the right a-family by our parameter guard, so the same
pole-free contour argument as Theory273 proves

  O_ε H_ε=0,  O_ε=D³-ε²D+e^L(D+a), D=d/dL.               (2)

This guard matters: an unqualified unit contour shift could cross a right
pole. The source normalization check is [DLMF 16.21](https://dlmf.nist.gov/16.21);
the uniform estimate is [DLMF 5.11](https://dlmf.nist.gov/5.11). The family
and its same-germ matching below are proved here, not imported from a
simple-pole formula at coincident parameters.

## 2. A stable basis through the collision

Define, for r,ε near zero,

  F_(r,ε)(L)=e^(rL) Σ_(n≥0) (-1)^n(a+r)_n e^(nL)
          /[(1+r-ε)_n(1+r)_n(1+r+ε)_n].                 (3)

The coefficient ratio is O(n^-2), uniformly on compact parameters avoiding
denominator poles. The series and all needed derivatives converge locally
uniformly; it is entire in L. Coefficient comparison gives
O_ε F_(r,ε)=r(r²-ε²)e^(rL). Therefore F_(0,ε),F_(ε,ε),F_(-ε,ε)
are solutions. The raw basis collapses at ε=0. Instead use

  B0=F_(0,ε),
  B1=(F_(ε,ε)-F_(-ε,ε))/(2ε),
  B2=(F_(ε,ε)+F_(-ε,ε)-2F_(0,ε))/ε².                    (4)

All three extend holomorphically and evenly across ε=0; their limits are
Theory273's F0,F1,F2 (r derivatives at zero). Their Wronskian is exactly2
for every ε in the disk. Indeed the raw exponents 0,ε,-ε give Wronskian
2ε³ as Re L→-∞, the change of basis has determinant ε^-3, and (2) has
zero D² coefficient, making the Wronskian constant. The estimate survives
complex ε by |Re ε|<1/8. Continuity handles ε=0.

## 3. Matching the actual integral, not just its equation

For ε≠0 the three leading residues give

  c0=Γ(a)Γ(-ε)Γ(ε),
  c+=Γ(a+ε)Γ(-2ε)Γ(-ε),
  c-=Γ(a-ε)Γ(ε)Γ(2ε),
  Hhat_ε=c0 F_(0,ε)+c+ F_(ε,ε)+c- F_(-ε,ε).            (5)

To prove (5), shift the original upward contour to -1/2, crossing exactly
the three poles -ε,0,ε. The left integral is O(e^(x/2)) on real L=x→-∞,
with its L derivatives. The right side has the same leading exponential
residues, and the remaining terms are O(e^((1-|Re ε|)x)). The difference
solves (2). Express it in the raw basis and apply its leading derivative
Vandermonde matrix: since |Re ε|<1/8<1/2, a nonzero coefficient cannot
produce this exponentially smaller remainder. All coefficients vanish.
Thus (5) is the entire-L continuation of the ACTUAL integral germ.

Its coefficients in the stable basis are

  A0=c0+c++c-,  A1=ε(c+-c-),  A2=(ε²/2)(c++c-).        (6)

They extend holomorphically through ε=0. One proof, avoiding cancellation
of approximate divergent numbers, evaluates H_ε and its first two derivatives
at a fixed point of the initial strip and inverts the stable Wronskian2
matrix. Holomorphic parameter dependence proves removability and locally
uniform convergence of the continuation on compact L sets. Matching the
inherited initial germ gives at ε=0

  (A0,A1,A2)=Γ(a)((C²+K)/2,C,1/2),
  C=3 EulerGamma+ψ(a),  K=ψ1(a)+π²/2.                    (7)

These are exactly Theory273's coefficients, not a new arbitrary solution.
The separately shifted left-contour germ is Hhat_ε minus its three leading
residues; it does not in general obey the same homogeneous equation.

## 4. Semisimple sheets coalesce to the native unipotent response

Put h=2πi, c=cosh(hε), s=sinh(hε)/ε (holomorphic at zero). Translation
M:L→L+h acts by

  M B0=B0,
  M B1=s B0+c B1+(ε²s/2)B2,
  M B2=2(c-1)/ε² B0+2s B1+c B2.                         (8)

The coefficients are holomorphic at ε=0. There they become respectively
B0, B1+hB0, B2+2hB1+h²B0. For ε≠0 the eigenvalues are1,e^(hε),e^(-hε),
distinct in this disk; at zero the single length-three unipotent block is
recovered. Applying the limit to the SAME solution (7) yields

  (M-1)² Hhat_0 = h² Γ(a) F0,
  (M-1)³ Hhat_0 =0.                                     (9)

The second response is nonconstant in L, not merely the constant response
of the leading contour-transfer polynomial. At ε≠0 the cubic polynomial
(M-1)(M-e^(hε))(M-e^(-hε)) annihilates the solution; replacing it by
(M-1)³ before confluence is false. Gamma has no zeros and the three residue
coefficients are nonzero, so the generic orbit spans the three solutions.

## 5. Consequences and limits

Multiplicity three is recovered as a confluent second divided difference,
with its full germ and stable Wronskian retained. Raw eigenline compression
loses the derivative basis and its nilpotent extension data. This is a useful
factorization/fold/EML/Fox-H comparison: local exponentials carry sheets,
gamma factors carry poles, and the global contour identifies the actual
solution. It is neither a finite EML formula for Γ nor a generic singularity
classification, group Laplacian, or tube-algebra realization.

Exact companions verify recurrence, basis transforms and monodromy algebra.
Any numerical integral/series comparison is labelled diagnostic. Analytic
continuation and uniform convergence rely on the argument above and an
independent review, not those finite checks.
