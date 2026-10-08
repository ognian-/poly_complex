# Literal integral zigzag for the actual phase-grid carrier

Advisory for root adjudication; automatic_promotions=0. The source-premised
actual F_X homotopy comparison is in angular-native-comparison-advisory.md.
This packet supplies the previously missing native cellular-to-singular leg,
with exact finite verification in native-singular-triangulation.json and its
physical source/code pins. No numerical affine inverse is supplied.

Let a nativek-cell have originv∈{0,1,2}4 and increasing axesA=(a1,...,ak).
Its literal parametrization into the phase torus is

chi_(v,A)(t)=((v_i+1/2+sum_(j:a_j=i)t_j)/3 mod1)_i.

Its image lies in the actual three-skeleton for0≤k≤3. Increasing-axis
orientation agrees with theory348_integral.boundary. The top native
four-cell remains absent.

For each permutationp ofA form the integer lift vertices

v0=v,
vj=v+e_(p1)+...+e_(pj),1≤j≤k,

and the actual singular simplex

sigma_(v,p)(lambda)=((sum_jlambda_j(vj)_i+1/2)/3 mod1)_i.

Define J(v,A)=sum_p sign(p)sigma_(v,p). These are literal integral singular
maps, not a declaration that finite vertices alone specify arbitrary maps.
Translations by3 of every lift vertex specify the same actual map; different
winding lifts otherwise remain distinct. Canonicalizing by a simultaneous
multiple-of3 shift preserves this distinction.

The staircase simplices partition the unit cube with disjoint interiors and
permutation orientation. Every interior face appears twice with opposite
coefficient. The remaining faces are precisely the same staircase
triangulations on the upper and lower cubical faces, with the boundary
coefficient(−1)^j and its negative. Thus∂J=Jd overZ. On wrapped edges,
using liftv_i=2→3 rather than replacing the last vertex by0 retains the
actual positive path and makes the glued faces literally equal. The code
checks all1134positive-degree nativecell columns, not just a small surrogate.

Shifting a nativeorigin in axisj corresponds to translating every singular
lift vertex byej; modulo3 canonicalization is exact. Hence J commutes with
allfour generating decktranslations, checked on all1215cells×4=4860cases.
The singular map supports of distinct nativecells are disjoint in this
literal basis, so J is chain-injective. Counts are81,324,972,1944singular
simplices in degrees0,1,2,3.

Classical oriented triangulation and the simplicial/singular comparison
identify the cellular and singular homology of this regular grid complex.
These are explicit topological imports, separate from the exact finite
boundary and deck checks. Together with the source-premised genuine F_X,
the declared integral zigzag is

C_native --J--> S(|K3|) <--S(F_X)-- S(X).

Both legs induce integral homology isomorphisms, preserving meridians and
the deckaction. This supplies all84abstract topclass comparison, beyond
four ambient tori, provided the selected angular/closure/cover imports are
accepted and root verifies the literal nativegrid identification. It does
not output84explicit X cycles or their period values: inverse homology
classes exist, while their actual marked forms/effective cycle extraction
are separate obligations.

The comparison preserves the old integral deckextension and nonsplitting.
It assigns no mixedHodge weights to80attachment classes and does not
transport a full native Hilbert metric or normalized trace/domain merely
from homotopy equivalence. Original C4=0. A chain homotopy inverse may be
obtained from the declared topological comparison, but no pointwise inverse
on the physical variety or implemented inverse interface is claimed.
