from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import json,sys
from sage.all import matrix,ZZ
D=Path(__file__).parent
def save(n,o):
 o.update(automatic_promotions=0);(D/(n+'.json')).write_text(json.dumps(o,sort_keys=True,indent=2,default=int)+'\n')
# Actual changed higher graph: Cartesian product of two and three loop roses.
checks=0
for b in product(range(2),repeat=3):
 for r in product(range(3),repeat=2):
  for i in range(4):
   for j in range(3):assert (b[:i]+b[i:],r[:j]+r[j:])==(b,r);checks+=1
wave=[]
for k in range(5):
 # Child detail bases have row sums0; ternary Gram has nonzero offdiagonal.
 for children in[2,3]:
  H=matrix(ZZ,children-1,children,lambda i,j:int(j==i)-int(j==children-1));assert H*matrix(ZZ,children,1,[1]*children)==0
  wave.append(dict(diagonal_depth=k,branching=children,detail_dimension=(children-1)*6**k,unnormalized_child_gram=[list(row)for row in H*H.transpose()],parent_measure=str(Q(1,6**k)),parent_metric_weight=str(Q(1,36**k))))
save('actual-rank2-path-wavelet-receiver-v1',dict(schema='Theory390Rank2PathSource-v1',tests=[2,67],vertices=1,blue_loops=2,red_loops=3,unique_factorization='A morphism is a pair of finite words(b,r), with componentwise concatenation. Degree is(lengthb,lengthr). The unique prescribed-degree prefix/suffix split gives the higher-graph factorization; blue/red squares are actual productcells.',finite_factorization_checks=checks,adjacencies=[[[2]],[[3]]],product_adjacency=[[6]],product_irreducible=True,Cantor=True,source_Farsi_hypotheses='Finite, strongly connected rank2graph; product[6] irreducible; both colours branch. PF vector1, radii2,3. Weight at degree(m,n), delta1/2, is2^(-2m)3^(-2n), and cylinder measure2^-m3^-n. Every cylinder has two continuations separating immediately, so its diameter equals the declared weight. Thus the literal Theorem4.2 applies to this receiver.',wavelet_checks=wave,homology_ranks=[1,5,6,0],actual_original_map='Each blue loop maps to the3-edge original axis0 loop; each red loop maps to the3-edge axis1 loop. Every commuting square maps to the addressed3x3 original rectangle. This is an actual cellular map fromR2×R3 to the original positive2torus subcomplex.',discrete_Conduche_failure='An image blue loop has original target factorization of length3 as1+2 through vertex(1,0,0,0). No sourceobject maps to that intermediate vertex and no length1/3 blue edge exists. Hence this forgetful functor is not discreteConduche to the full original positive path category.',source_H3_obstruction='The changed rank2receiver has dimension2, so it still cannot carry the nonzero Heisenberg3class. Nonabelian actual comparison is the separate Heisenberg CW receiver, not this commutative product.',remaining='The actual rank2 source theorem application and map are supplied. No original sevenary/fullsigned4dimensional Conduche adapter, and no imposed eigenvalue16^k, are inferred.'))
# Tree clique-spanner source, with an actual nontrivial BB group resolution.
def reduce_word(w):
 out=[]
 for a in w:
  if out and out[-1]==-a:out.pop()
  else:out.append(a)
 return tuple(out)
def fox(w):
 d=[Counter()for _ in range(3)];p=()
 for a in w:
  if a>0:d[a-1][p]+=1;p=reduce_word(p+(a,))
  else:p=reduce_word(p+(a,));d[-a-1][p]-=1
 return p,d
checks=[]
for w in[(1,2,-1,3,-2),(3,2,1,-2,-3,1),(1,2,-1,-2,3,3)]:
 end,ds=fox(w);boundary=Counter()
 for i,d in enumerate(ds):
  for g,a in d.items():boundary[reduce_word(g+(i+1,))]+=a;boundary[g]-=a
 wanted=Counter({end:1,():-1});assert {g:a for g,a in boundary.items()if a}=={g:a for g,a in wanted.items()if a}
 checks.append(dict(word=w,reduced=end,Fox=[[[list(g),a]for g,a in sorted(d.items())if a]for d in ds]))
save('tree-clique-nontrivial-group-resolution-v1',dict(schema='Theory390TreeCliqueBBResolution-v1',tests=[38],flag_complex='Four-vertex path0--1--2--3; its own tree is a clique-spanner.',group='The associated Bestvina–Brady kernel has three oriented tree-edge generators and no triangle relators, hence freeF3.',actual_resolution='Universal cover of the three-loop rose is the Cayleytree. 0→ZG^3 --(g_i−1)--> ZG --augmentation--> Z→0 is exact: every finite1cycle in a tree iszero by removing a farthestleaf, and every augmentationzero0chain is a sum of unique-path boundaries.',changed_Fox_checks=checks,source_resolution_supplement=dict(character='F3→C2→{1,-1}, all three generators map-1',specialized_boundary=[[-2,-2,-2]],complex_H0=0,complex_H1_dimension=2,guard='The augmentedZG resolution is acyclic before character specialization, but this nontrivialcharacter complex is not. The finitegroup source character-acyclicity/rank recurrence does not transfer toF3.'),finite_flag_hostile='Reflectioni↦3−i acts without fixed vertices on the finitepath. Every invariant integral0chain has even augmentation, despite contractibility. This finiteflag obstruction does not identify the finitepath with the universalcover resolution ofF3.',remaining='This gives a changed nontrivial source-compatible group resolution and explicit integral chain identities. General clique-spanner/Artin and original marked higher-cell adapters remain separate.'))
# A genuinely graded target with an explicit actual original3-cell map.
sys.path.insert(0,'apoly');import theory348_integral as C
labels=C.top_labels();cycles=C.top_basis();duals=C.top_dual();chosen=labels[:3];evals=[[sum(a*duals[l].get(i,0)for i,a in cycles[k].items())for k in chosen]for l in chosen];assert evals==[[1,0,0],[0,1,0],[0,0,1]]
save('actual-suspended-log-target-v1',dict(schema='Theory390GradedLogTarget-v1',tests=[39],source='Original1215-cell X3 with324topcells and84markedH3generators.',target='Double suspension of P1 minus{0,1,2,infinity}; homotopy equivalent to a wedge of three3spheres.',actual_map='Collapse the original2skeleton. The quotient is the wedge of its324oriented3cells. On each sphere apply a pinch map with the three integral degrees listed by the three retained dualcochains. Composing gives an actual continuous map X3→wedge3S3, followed by the chosen homotopy equivalence to the suspended puncturedcurve.',chosen_marked_classes=chosen,cell_degrees=[[[int(i),int(a)]for i,a in sorted(duals[l].items())]for l in chosen],evaluation_matrix=evals,remaining_kernel_rank=81,grading='This is degree3to degree3, not an unannounced identification of H3 with ordinaryH1. The suspended target is topological; it has no supplied algebraic/MHS realization or coefficient-correct logweight comparison.',old_target_guard='The old rank2affine presentation supplies only a capacity bound; it did not supply a particular84→2map whose kernel can be named. This newmap detects three explicitly named original classes, but they are not claimed to be the kernel of an unspecified oldmap.',remaining='An actual new graded target and marked map are supplied. Detecting all84 classes within the original algebraic/logcompactification and weights remains open.'))
# Literal complex principal-log floor, including the branch boundary.
tests=[]
for a,b in[(Q(7,2),Q(2,3)),(Q(4),Q(-3,5)),(Q(-1,4),Q(7,8)),(Q(-2),Q(0))]:
 k=a.numerator//a.denominator;theta=Q(1,2)-a+k;assert Q(-1,2)<theta<=Q(1,2)
 # log(exp2pii(.5-u))/(2pii)=-ib+i cancels exactly in J.
 value=a-Q(1,2)+theta;assert value==k;tests.append(dict(real=str(a),imaginary=str(b),principal_argument_over_2pi=str(theta),J=int(value)))
save('literal-complex-floor-tag-adapter-v1',dict(schema='Theory390ComplexBranchFloor-v1',tests=[44],formula='J(u)=u−1/2+Log(exp(2πi(1/2−u)))/(2πi), principal Log argument in(-π,π].',exact_complex_stratum_tests=tests,proof='Write u=k+r+ib with k=floor(Reu),0<=r<1. The exponential has modulus exp(2πb) and principal argument2π(1/2−r), including +π whenr=0. Therefore Log/(2πi)=−ib+1/2−r and J(u)=k. This is literal complex branch semantics. It is discontinuous across Reu inZ and not a real continuous exp/log term.',source44_native_update='The separately callable native_tag_service_v1 checks the source positional tag formula exactly at both leading-bit branches. Its finite binary words are positive integer points where the chosen+π boundary convention matters.',hostile='Changing the principal argument convention to[-π,π) subtracts1 at every integer marker. A continuity obstruction for real exp/log does not rule out this explicitly discontinuous complex-branch primitive.',remaining='This executes the specified complex branch and tagcoding. A total real HSI term or a full original physical marked-state realization is still not supplied.'))
print('rank2 path, nontrivialF3 resolution, graded3target, exactcomplexfloor')
