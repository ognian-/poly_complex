"""Fresh atlas paper: conditional volume sampling versus the chain guard."""
from pathlib import Path
from itertools import combinations
import json,hashlib
from sage.all import QQ,matrix
D=Path(__file__).parent;ROOT=D.parents[2]
def enc(A):return[[str(x)for x in r]for r in A.rows()]
def main():
 src=ROOT.parent/'poly-assist/sources/arxiv/2609.20556v1/source/conditional_dpp.tex';lines=src.read_text().splitlines();assert 'K-K(:,S)'in '\n'.join(lines[281:302])
 z=json.loads((ROOT/'campaign-code/theory391/root/experiments/positive-c-input-v1.json').read_text());p=matrix(QQ,z['projection']);B=matrix(QQ,z['boundary']);n=p.ncols();K=matrix.identity(QQ,n)-p.transpose()*(p*p.transpose()).inverse()*p
 assert K*K==K and K.transpose()==K and K*B==B*K
 rows=[]
 for s in range(n):
  if not K[s,s]:continue
  T=K-K.column(s).column()*K.row(s).row()/K[s,s];assert T*T==T and T.transpose()==T and not T.row(s)
  rank=T.rank();weights=[(list(S),T.matrix_from_rows_and_columns(S,S).det())for S in combinations(range(n),rank)];assert all(w>=0 for S,w in weights)and sum(w for S,w in weights)==1
  rows.append(dict(selected_actual_cell=s,cell_degree=z['degrees'][s],conditional_projection=enc(T),rank=int(rank),conditional_projection_DPP_weights=[dict(subset=S,weight=str(w))for S,w in weights if w],chain_commutator=enc(B*T-T*B),chain_commutator_rank=int((B*T-T*B).rank())))
 assert any(r['chain_commutator_rank']for r in rows)
 out=dict(schema='Theory393ConditionalDPPChain-v1',automatic_promotions=0,source=dict(path=str(src.relative_to(ROOT.parent)),sha256=hashlib.sha256(src.read_bytes()).hexdigest(),lines=[282,302]),receiver='Actual six-cell Theory180 level0 gasket complex and point quotient, stored as Theory391 positive-c input',base_kernel_projection=enc(K),base_chain_commutator_zero=True,rows=rows,discovery='The source Schur conditioning identity produces an exact positive projection DPP, but conditioning one actual cell breaks commutation with the actual boundary. Positivity and correct conditional-volume weights do not certify a chain-compatible retained choice.',authority='Exact receiver-local computation plus the independently checked Schur projection identity; the paper does not claim the false chain compatibility.',next_probe='Choose invariant observation subspaces or whole differential singular pairs before conditioning, and compare the induced distribution of retained positive sections with the full-complex metric repair. A conditional sampler ranks choices only; exact chain/cup guards decide admissibility.')
 (D/'experiments/conditional-dpp-chain-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['selected_actual_cell'],r['cell_degree'],r['chain_commutator_rank'])for r in rows],flush=True)
if __name__=='__main__':main()
