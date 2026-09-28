# Singular metric fibres and the exact multi-apex response fibre

Authority: written local proofs plus exact native reconstruction. The marked-ruler
equations and triangle energy are inherited from Theory299; neither a new global
constructibility result nor an unknown-incidence inverse theorem is asserted.

## Singular marked-ruler theorem

Put u=s−1/2, v=s+1/2, q=uv+R², A=u²+R²+a, B=v²+R²+b and
M=[[u,−R],[R,v]], w=(A,B)/(2ρ). Assume R≥0, ρ>0, ρ²−a>0, ρ²−b>0.
The native equations are Mx=w and ||x||²=1. On q=0, rank M=1 and
||M||²_F=u²+v²+2R²=1. Therefore M is a rank-one partial isometry:
M*M and MM* are orthogonal projections. Consistency is exactly
(I−MM*)w=0; when consistent x₀=M*w is the minimum-norm solution.
For a unit n in ker M every solution is x=x₀+tn. Hence the complete
real native fibre is empty, one point, or two points according as
1−||x₀||² is negative, zero, or positive; the last two have
x=x₀±sqrt(1−||x₀||²)n. This includes zero-row edge cases.

The constructor independently substitutes every returned direction into both
circle equations and the unit mark spacing. Exact examples give counts 2,0,1,1:
(R,ρ,a,b,s)=(1/2,1/2,0,−1,0),
(1/2,1/2,6/25,−31/25,0),
(12/25,1,−39/25,24/25,7/50), and (0,1,0,−3,1/2).
All circle radii are positive. The second is a genuine extraneous elimination
root; the first is not. A failed rational inverse chart has now been replaced
by a complete native rank-one classifier, not by an impossibility assertion.

## Multi-apex response theorem

Glue finitely many Euclidean triangles with apices (pᵢ,hᵢ), hᵢ>0, to the
same addressed unit base. These are distinct abstract cells: three or more
incident faces need not be a planar surface. Write aᵢ=1/(2hᵢ),
wᵢ=(1−pᵢ,pᵢ). The inherited native Dirichlet energy gives hidden diagonal
A=diag(aᵢ), Bᵢ=−aᵢwᵢ and
D=Σaᵢwᵢᵀwᵢ +(Σhᵢ)/2 [[1,−1],[−1,1]]. Its addressed response is

R(z)=zI−D−Σ aᵢ²wᵢᵀwᵢ/(z−aᵢ).

At a pole a let S=a²Σ_{aᵢ=a}wᵢᵀwᵢ denote the unsigned residue. Then
m=1ᵀS1/a², Σpᵢ=1ᵀSe₂/a², Σpᵢ²=S₂₂/a². In particular no positive
pole can cancel: 1ᵀS1=a²m>0. The constant term D adds no information
beyond these moments and the recovered heights and multiplicities.

Consequently a singleton group is recovered exactly, a two-apex group is
recovered up to permutation as μ±sqrt(V/2), and an m≥3 group with
V=Σ(pᵢ−μ)²>0 has ordered fibre a sphere S^{m−2} in the hyperplane
Σ(pᵢ−μ)=0. Forgetting hidden addresses divides by S_m; it does not
remove the positive-dimensional ambiguity. If V=0 all positions equal μ.
Conversely every such moment fibre gives the same response, proving that
these are full fibres within this specified native model, not just necessary
observer conditions. No other incidence models are included.

For hᵢ=1/2, positions (−1,0,1) and (−5/7,−3/7,8/7) have sum0 and
square sum2, so their complete rational responses agree. They are not
permutations, and their addressed triangle metrics differ: only the first
has a left-apex edge of length1/2. This is an exact metric information-loss
theorem for a spectral fold, not merely equality of Betti numbers or static
response. The retained pole/moment fibre is the correct fold residual.

## Consequences and successor

Partial-isometry incidence closes the singular metric chart and connects the
native geometry to the RDIC projection language without changing integer
incidence degree. Spectral response is powerful enough to recover height
multiplicity and two-apex geometry, yet provably insufficient for three equal
heights. The successor should test addressed extra probes or controlled
perturbations that break this moment-fibre ambiguity, rather than assume
that more samples of the same response will recover missing geometry.
