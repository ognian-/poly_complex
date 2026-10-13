from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
mul=lambda g,h:(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
inv=lambda g:(-g[0],-g[1],-g[2]+g[0]*g[1])
I=(0,0,0);X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
comm=lambda a,b:mul(mul(mul(a,b),inv(a)),inv(b))
assert comm(X,Y)==Z and comm(X,Z)==comm(Y,Z)==I
# Original addressed circuit: three steps axis0, three axis2, reversed three axis0, reversedthree axis2. The missing RAAG edge(0,3) is exactly these ordered loops.
vertices=[];v=[0,0,0,0]
for axis,sg in[(0,1),(2,1),(0,-1),(2,-1)]:
 for _ in range(3):old=tuple(v);v[axis]=(v[axis]+sg)%3;vertices.append(dict(source=old,target=tuple(v),axis=axis,orientation=sg))
assert tuple(v)==(0,0,0,0)
# Heisenberg image detects kernelword integralcentralcharge1, even thoughabelianization/allordinaryperiodssee0.
assign={0:X,1:I,3:Y,4:I};relator_checks={str(e):comm(assign[e[0]],assign[e[1]])for e in[(0,1),(1,3),(3,4)]};assert all(x==I for x in relator_checks.values())
word=[(0,1),(3,1),(0,-1),(3,-1)];image=I
for a,sg in word:image=mul(image,assign[a]if sg==1 else inv(assign[a]))
assert image==Z
out=dict(schema='Theory395OriginalNonabelianCircuit-v1',tests=[37,38],original_ordered_circuit_edges=vertices,RAAG_word='a0 a3 a0^-1 a3^-1',actual_Heisenberg_image=image,source_relators=relator_checks,exact_kernel_obstruction='The original torus supplies the3x3square filling ofthis12edgecommutator. Any lift of that original2cell through the RAAG map with these four boundarylabels would imply[a0,a3]=1 inRAAG. Its actualHeisenberg image isZ!=1, so this named original attachingcell has no suchlift. Period/abelianization observers miss the retained centralcharge.',all_original_maps_to_N='For any continuous map from the original periodic3 T4 three-skeleton X to the aspherical Heisenberg nilmanifold N, the induced pi1 image is abelian because pi1X=Z4. Every abelian subgroup of the integralHeisenberg group has rank atmost2: two horizontal projections must have zero determinant, and the remaining central directionadds atmost1. The map factors up tohomotopy throughK(H,1) for that subgroup H, whoseH3 is0. Hence every H3(X,Z)->H3(N,Z) iszero, including all84 originalmarkedclasses. This strengthens the prior S3-only degreeobstruction to this actualoriginalcarrier.',positive_changed_source='The actual N graphmap from394 hasnonzero degree because its source has the nonabelianHeisenberg pi1. A source admitting x,y,z with[x,y]=z central can carry that geometry. An arbitrary nonabelianpi1 alone is insufficient; RAAGpathSalvetti has dimension2 and noH3.',guard='The universal statement is for maps to this asphericalN and this originalT4 three-skeleton. It doesnot exclude other3targets, correspondences, noncontinuousreceivers or explicitchangedsourceattachments.',next='Find an original eligible nonabelian3dimensional receiver and its actual central relators, or construct a correspondence retaining the source84classes without a forbidden continuous degree map.',automatic_promotions=0)
(D/'original-nonabelian-comparison-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('actual12edgecircuit centralcharge1; all originalX->N H3mapszero')
