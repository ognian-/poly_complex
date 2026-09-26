# Theory281 — two independent collisions and an explicit contour wall

This extends the same Theory273/280 Mellin receiver. It is not an arbitrary
Fox-H completeness or parameter-monodromy assertion. Put α=(0,ε,δ), with
|ε|,|δ|<1/8, 5/4<Re a<2, and initially |Im L|<2π. On an upward vertical
line c=1/2 define

    H_(ε,δ)(L)= (1/(2πi))∫ Γ(s)Γ(s−ε)Γ(s−δ)Γ(a−s)e^(−sL) ds. (1)

## 1. The fixed germ crosses the entire discriminant

The vertical Stirling bound is a compact-uniform polynomial times
exp(−(2π−|Im L|)|Im s|). It also bounds finitely many parameter/L derivatives.
Thus the actual integral is jointly holomorphic even on ε=0, δ=0, ε=δ.
The left-pole discriminant does not pinch the separating contour. Its A2
three-line shape alone does not create nontrivial parameter holonomy of H.
This is an important hostile control against importing braid transport from
the bare pole arrangement. Standard analytic input is the vertical Gamma
estimate in [DLMF5.11](https://dlmf.nist.gov/5.11); all receiver conclusions below
retain the displayed contour and parameter guards.

The functional equation and a pole-free unit shift starting at c=1/4 give

    O H=0,  O=D(D+ε)(D+δ)+e^L(D+a),  D=d/dL.               (2)

For |r| small set

    F(r)=e^(rL) Σ_(n≥0) (−1)^n(a+r)_n e^(nL)
          /[(1+r)_n(1+r+ε)_n(1+r+δ)_n].                   (3)

Uniform coefficient ratios O(n⁻²) give local uniform convergence and parameter
derivatives; OF(r)=r(r+ε)(r+δ)e^(rL). Write r0=0,r1=−ε,r2=−δ.

## 2. Newton divided differences retain all confluent directions

Take B0=F[r0], B1=F[r0,r1], B2=F[r0,r1,r2]. Divided differences of a
holomorphic function extend through repeated nodes (by their Cauchy integral
formula); the same statement holds when the function itself depends on ε,δ.
Each B is a solution by continuation from distinct nodes. At the triple
collision (B0,B1,B2)=(F(0),∂rF(0),∂r²F(0)/2).

The raw solution Wronskian has leading determinant
∏_(i<j)(r_j−r_i)e^((r0+r1+r2)L). The Newton basis transformation divides
by exactly that Vandermonde. Abel's identity in (2) therefore yields

    W(B0,B1,B2)=e^(−(ε+δ)L),                              (4)

including every collision by holomorphic continuation. This is never zero.
Partial collisions give a size2 Jordan block and a separate eigenline;
the triple collision gives size3. Translation L→L+2πi is represented by
exp(2πi T) on Newton coefficients, where T is multiplication by r in
C[r]/(r(r+ε)(r+δ)); this statement uses the basis conventions explicitly.
Equivalently use the divided-difference product rule on e^(2πir)F(r).
At zero: MB0=B0, MB1=B1+hB0, MB2=B2+hB1+h²B0/2, h=2πi.
The characteristic polynomial away from collisions has roots1,e^(−hε),e^(−hδ).

For distinct nodes, the leading residues are

    c_i=Γ(a−α_i) ∏_(j≠i)Γ(α_i−α_j),
    H=Σ_i c_i F(−α_i).                                   (5)

Shift (1) to −1/2: it crosses exactly these three poles and leaves an
O(e^(Re L/2)) remainder on negative real L, with two derivatives. As in
Theory280, derivative Vandermonde isolation proves (5) for the actual germ,
not merely another solution of (2). In the Newton basis its coefficients are

    A0=c0+c1+c2, A1=−εc1−δc2, A2=δ(δ−ε)c2.               (6)

They extend holomorphically by evaluating the integral and its first two
derivatives at a fixed point and inverting (4). At ε=δ=0 they equal
Γ(a)((C²+K)/2,C,1), C=3γ+ψ(a), K=ψ1(a)+π²/2.
The factor1 versus Theory280's1/2 is exactly the divided-difference basis.
This gives a stable family over both independent parameters, not merely
over a chosen symmetric line.

## 3. A true contour wall is different from that discriminant

Fix real 0<δ<1/16 and real 1/16<ε<1/8. The upward lines c0=1/16 and
c1=1/2 enclose exactly the simple pole s=ε. The horizontal integrals vanish
in the initial L strip. Positive orientation has the RIGHT line upward, so

    H_c1−H_c0=Γ(ε)Γ(ε−δ)Γ(a−ε)e^(−εL).                  (7)

At ε=c0 the fixed straight contour is inadmissible; an indented contour must
carry its side/history. Applying (2) to (7) gives

    O H_c0=−(a−ε)Γ(ε)Γ(ε−δ)Γ(a−ε)e^((1−ε)L),             (8)

which is nonzero. Thus crossing a pole changes the actual germ and its
inhomogeneous residual; it cannot be erased by retaining only the homogeneous
ODE. Along a collision wall the sum of residues must be confluent, not one
arbitrarily selected divergent simple residue.

## 4. A native spectral client, with a different strip

Theory281's actual dihedral Laplacian supplies the Gamma ratio
Γ(z)Γ(1/2−az)/(2√πΓ(1−az)) times C_a^(−z), with strip0<Re z<1/(2a).
This is a new trace-to-Mellin receiver, established by beta integration and
Fubini ([DLMF5.12](https://dlmf.nist.gov/5.12)), not an identification with
(1). It shares the contour/residue mechanism but has its own poles and guards.
The fixed kernel mass must first be subtracted. The first positive pole
encodes different heat exponents even when kernel dimension and reduced
determinant agree. This is the substantive spectral/Fox-H link; a similar
pole diagram by itself would not supply it.
