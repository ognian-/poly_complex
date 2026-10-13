"""Conditional DPP projection on actual Work2 vertex partitions, with kernel guard."""
import json,itertools
from pathlib import Path
from sage.all import QQ,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
B=matrix(QQ,json.loads((R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_bytes())['full_marked_comparison']['columns'])[:,:81]
groups=[[0,1],[3,4]]+[[i]for i in range(81)if i not in {0,1,3,4}]
J=matrix(QQ,81,len(groups))
for j,g in enumerate(groups):
 for i in g:J[i,j]=1
K=J*(J.T*J).inverse()*J.T
ones=vector(QQ,[1]*81);assert B*ones==0
cases=[]
for S in [[0],[3],[0,3],[2,5]]:
 gram=K.matrix_from_rows_and_columns(S,S);assert gram.det()>0
 Kc=K-K.matrix_from_columns(S)*gram.inverse()*K.matrix_from_rows(S)
 assert Kc*Kc==Kc and Kc==Kc.T and Kc.rank()==len(groups)-len(S)
 defect=B*Kc*ones;assert defect!=0
 cases.append(dict(selected=S,conditional_rank=Kc.rank(),source_Gram_determinant=str(gram.det()),
   any_chain_partner_impossible=True,constant_kernel_defect=[[i,str(x)]for i,x in enumerate(defect)if x]))
hostile=K.matrix_from_rows_and_columns([0,1],[0,1]);assert hostile.det()==0
out=dict(schema='Theory399ConditionalPartitionDPP-v1',automatic_promotions=0,cases=cases,
 theorem='For a connected incidence B and partition-constant orthogonal projector K, conditioning on a nonempty proper subset of distinct blocks sets exactly those blocks to zero. Then Kc*1 is a nonconstant indicator, B*Kc*1 is nonzero, so no linear F can satisfy F*B=B*Kc. Conditioning none gives K; conditioning every block gives zero. Same-block duplicated selection is singular and rejected.',
 guards=['Source projection DPP Gram must be invertible.','No generic DPP incompatibility claim for other projections or boundaries.','Signed detail and nonorthogonal retained-memory maps remain distinct eligible receivers.'],
 same_block_hostile_rejected=True,whole_parent_closed=False,native_composable=False)
p=D/'conditional-partition-dpp-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS4changed conditionalDPP no-chain-partner cases and singularsameblock guard')
