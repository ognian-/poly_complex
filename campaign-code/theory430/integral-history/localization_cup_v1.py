"""Actual cubical localization, invariant de Rham integration and marked projector."""
from sage.all import *
from pathlib import Path
from itertools import combinations,product
import sys,json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
vs=list(C.VERTICES);vindex={v:i for i,v in enumerate(vs)}
def mv(dic,n):return vector(QQ,n,dic)
def cup(p,a,q,b):
 if p+q>4:return vector(QQ,0)
 ans=vector(QQ,C.CELL_COUNTS[p+q])
 for j in range(len(ans)):
  v,axes=C.decode_cell(p+q,j,C.COMPLETED)
  for left in combinations(axes,p):
   right=tuple(x for x in axes if x not in left);vv=tuple((v[i]+int(i in left))%3 for i in range(4));sg=(-1)**sum(y<x for x in left for y in right)
   ans[j]+=sg*a[C.cell_address(v,left,C.COMPLETED)]*b[C.cell_address(vv,right,C.COMPLETED)]
 return ans
boundary={k:matrix(QQ,C.CELL_COUNTS[k-1],C.CELL_COUNTS[k],{(i,j):v for j,col in enumerate(C.boundary_columns(k,C.COMPLETED))for i,v in col.items()},sparse=True)for k in range(1,5)}
axes=C.AXIS_SETS[3];T=matrix(QQ,324,84);L=matrix(QQ,84,324);du=C.top_dual(0)
for i in range(4):
 ax=tuple(j for j in range(4)if j!=i);T[:,i]=((-1)**i*mv(C.coordinate_inclusion(3,{ax:1}),324)).column();L[i,:]=((-1)**i*mv(du['torus',ax],324)).row()
for j in range(1,81):T[:,j+3]=boundary[4].column(j).column();L[j+3,:]=mv(du['boundary',j],324).row()
assert L*T==identity_matrix(QQ,84) and boundary[3]*T==0
Av=matrix(QQ,324,324,lambda i,j:QQ(1)/81 if i%4==j%4 else 0);assert Av*Av==Av and Av*T==T*(L*Av*T)
Eh=L*Av*T;old=json.load(open(R/'campaign-code/theory429/integral-history/translation-marking-output-v1.json'));K=matrix(QQ,[[QQ(x)for x in row]for row in old['K']]);expected=block_matrix([[identity_matrix(QQ,4),zero_matrix(QQ,4,80)],[K,zero_matrix(QQ,80)]])
assert Eh==expected
# Literal cochains, localization residue, and rational zero-average lifts.
compact=L[:4,:];residue=L[4:,:];Res=boundary[4].T
assert Res*compact.T==0 and Res*residue.T==matrix(QQ,81,80,lambda i,j:int(i==j+1)-int(i==0))
W=compact*Av;Beta=residue-K*W
assert W*T==block_matrix([[identity_matrix(QQ,4),zero_matrix(QQ,4,80)]])
assert Beta*Av==0 and Beta*T==block_matrix([[-K,identity_matrix(QQ,80)]])
# The integral representative differs by exact cochains from the smooth integration representative.
BetaIntegral=3*(residue-K*compact);assert BetaIntegral.denominator()==1
# Constant invariant de Rham forms integrate to 3^-degree on each matching cell.
forms={k:{ax:vector(QQ,[QQ(1)/3**k if C.decode_cell(k,a,C.COMPLETED)[1]==ax else 0 for a in range(C.CELL_COUNTS[k])])for ax in C.AXIS_SETS[k]}for k in range(5)}
checks=0
for p in range(5):
 for q in range(5-p):
  for aa,a in forms[p].items():
   for bb,b in forms[q].items():
    ans=cup(p,a,q,b)
    if set(aa)&set(bb):expect=zero_vector(QQ,len(ans))
    else:expect=(-1)**sum(y<x for x in aa for y in bb)*forms[p+q][tuple(sorted(aa+bb))]
    assert ans==expect;checks+=1
for i in range(4):assert W[i]==(-1)**i*forms[3][tuple(j for j in range(4)if j!=i)]
# Compact integer seam versus invariant deRham class differs by an explicit rational coboundary.
primitives=[]
for i in range(4):
 rhs=(compact[i]-W[i]);primitive=boundary[3].T.solve_right(rhs);assert boundary[3].T*primitive==rhs
 primitives.append([str(x)for x in primitive])
# Every literal translation is a chain action; compare induced84 and actual cochain averages.
translations=json.loads(gzip.decompress((R/'campaign-code/theory429/integral-history/translation-matrices-v1.json.gz').read_bytes()));count=0
for row in translations:
 a=row['a'];C3=matrix(QQ,324,324,{(C.cell_address(tuple((v[i]+a[i])%3 for i in range(4)),ax),j):1 for j in range(324)for v,ax in[C.decode_cell(3,j)]},sparse=True)
 F=block_matrix([[identity_matrix(QQ,4),zero_matrix(QQ,4,80)],[matrix(QQ,row['B']),matrix(QQ,row['P'])]])
 assert L*C3*T==F;count+=1
out=dict(schema='Theory430OriginalLocalizationCup-v1',status='PASS',receiver='Actual retained cubical3-skeleton U with punctures T+(Z/3)^4/3; compact H_i=PD(dx_i), S_j=boundary cube_j,root0',literal_translation_marking_checks=count,localization_residue_rank=Res.rank(),all84_pairing_identity=True,averaging_homology_matrix_equals_K_minus_j_over3=True,cohomology_residue_section='beta_j=alpha_j-sum_i K[j,i] omega_i; evaluation[-K,I80]; cohomology variance is dual to graph[I;K]',denominator=3,integral_section_after_multiply3=True,constant_deRham_integration_cup_checks=checks,constant_forms_integration='I(dx_A)(v,B)=delta_AB/3^|A|',compact_seam_to_constant_coboundary_primitives=primitives,strict_cup_scope='Exactly translation-invariant differential forms; not general smooth differential forms or a full filtered log deRham comparison.',deRham_residue_proposal='eta_j=*d(G_j-G_0) with normalized torus Green functions gives smooth closed3forms off punctures and residues delta_j-delta0; needs analytic regularization/period comparison for a full map.',guard='Exact cellular localization and compact invariant-form cup map. Root MHS theorem is an independent input. No native full filtered/log deRham map, no original C49 correspondence, no claim that rational projector is integral. Complex orientation is opposite retained real orientation; residues and top forms reverse together.',automatic_promotions=0)
(D/'localization-cup-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS localization80 full84,translation81,cup',checks,flush=True)
