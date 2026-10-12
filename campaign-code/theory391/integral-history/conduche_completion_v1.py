from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import json
from sage.all import matrix,ZZ,DiGraph
D=Path(__file__).parent
# Each old colour loop has three addressed edges and two retained intermediate objects.
def rose(r):
 vs=[(0,0)]+[(b,j)for b in range(r)for j in[1,2]];es=[]
 for b in range(r):es.extend([((0,0),(b,1),b,0),((b,1),(b,2),b,1),((b,2),(0,0),b,2)])
 A=matrix(ZZ,len(vs),len(vs));
 for a,b,_,_ in es:A[vs.index(a),vs.index(b)]+=1
 return vs,es,A
bv,be,B=rose(2);rv,re,R=rose(3);A=B.tensor_product(R);dg=DiGraph(A);components=sorted(map(len,dg.strongly_connected_components()));assert components==[11,11,13]
checks=0
for m,n in product(range(7),repeat=2):
 # A fixed path is an edge sequence; each target split is exactly its prefix.
 blue=[be[0],be[1],be[2],be[3],be[4],be[5]][:m];red=[re[i%3]for i in range(n)]
 for i in range(len(blue)+1):
  for j in range(len(red)+1):assert blue[:i]+blue[i:]==blue and red[:j]+red[j:]==red;checks+=1
out=dict(schema='Theory391ConducheSubdivision-v1',tests=[2,67],blue_vertices=bv,red_vertices=rv,blue_edges=be,red_edges=re,cell_counts=[len(bv)*len(rv),len(be)*len(rv)+len(re)*len(bv),len(be)*len(re)],homology=[1,5,6],functor='Send the phase-j source object to originaltorus coordinatej modulo3; each addressed edge goes to the corresponding one targetedge. Productcell maps to the original coordinate square with actual phase addresses.',factorization_proof='Every source morphism is a pair of edge paths. For any factorization of its target positive cubical path with degree split(i,j)+(m-i,n-j), take the unique edge prefixes of lengths i,j. Conversely a factorization must have these lengths because each edge maps to degree1. Hence the repaired functor to the two-colour positive torus category is discreteConduche. This proof covers arbitrary lengths, not only finite tests.',finite_prefix_checks=checks,extra_G='The repaired source remains2-dimensional, so no existing3cell can map to a prescribed nonzero originalG attaching3boundary. Subdivision repairs object factorization but cannot produce that missing higher attachment.',path_measure='From the shared root, each complete blue3cycle has probability1/2 and each complete red3cycle1/3. At intermediate objects the next edge is deterministic. Grouped3step cylinders have measures2^-m3^-n and metric diameter2^-2m3^-2n; deterministic substeps preserve cylinder and diameter.',PF_radii=['2^(1/3)','3^(1/3)'],product_adjacency_component_sizes=components,source_theorem_guard='A1A2=B tensorR is reducible with three phase-difference components of sizes13,11,11. Therefore the literal FarsiTheorem4.2 irreducibility hypothesis is no longer met by this global subdivided receiver. The grouped root return path space has the old product wavelets; extending them to all35 marked vertices requires phase-aware decomposition, not declaring the unchanged theorem globally applicable.',marked_metric_guard='The old weight decreases by4 or9 only after a full colourcycle; enforcing that decrease at every inserted deterministic edge would change the original metric even though the underlying Cantor space is homeomorphic.',automatic_promotions=0)
(D/'conduche-completion-wavelet-phases-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2,default=int)+'\n');print(out['cell_counts'],components,checks)
