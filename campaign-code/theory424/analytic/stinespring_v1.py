from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent;src=json.load(open('campaign-code/theory423/analytic/positive-port-output-v1.json'));rows=[]
spec=importlib.util.spec_from_file_location('head424','campaign-code/theory416/analytic/quantum_haar_v1.py');head=importlib.util.module_from_spec(spec);spec.loader.exec_module(head);pi0,G,_,_=head.head();K=G.base_ring()
for row in src['rows']:
 Q=matrix(QQ,[[QQ(v)for v in a]for a in row['ucp_observable_rows']]);r=Q.nrows();z=vector(K,[K(v)for v in row['reduced_stationary_state']]);edges=[(a,j,Q[a,j])for a in range(r)for j in range(81)if Q[a,j]]
 assert all(sum(Q.row(a))==1 for a in range(r))
 # Sparse V e_a=sum_j sqrt(q_aj)e_j tensor e_(a,j).
 V=[dict(output=a,original=j,environment=k,squared_amplitude=str(q))for k,(a,j,q)in enumerate(edges)]
 assert all(sum(Q[a,j]for aa,j,q in edges if aa==a)==1 for a in range(r))
 pi=z*Q;ener=vector(QQ,[4]*40+[1]*41);redener=Q*ener
 assert z*redener==pi*ener
 # Fullmatrixunit multiplicationisrestored in pi(A)=A tensor I; compression is not multiplicative.
 j=next(j for j in range(81)if any(0<Q[a,j]<1 for a in range(r)))
 defect=[Q[a,j]*(1-Q[a,j])for a in range(r)];assert any(defect)
 rows.append(dict(rank=r,choi_rank=len(edges),minimal_stinespring_dimension=81*len(edges),sparse_isometry=V,VstarV_identity_exact=True,compression_formula='V*(A tensorI)V=diag_a sum_j q_aj A_jj',full_original_matrix_representation='pi(A)=A tensorI_environment; exactmatrixunitrelationsholdbeforecompression',retained_original_PF_state=[str(x)for x in pi],reduced_state=list(map(str,z)),energy_observable='D²=diag(4^40,1^41)',compressed_energy=list(map(str,redener)),equal_energy_expectation=str(pi*ener),projector_defect=dict(j=j,diagonal=list(map(str,defect))),tail_amplification='VtensorI_tail remainsanisometry and preserves everytailobservable; actualrestrictedG/DXobservableintertwiningisinput423, notfullcableintertwining.'))
out=dict(schema='Theory424ActualHeadStinespring-v1',status='PASS-EXACT-ISOMETRY-STATE-AND-ENERGY',rows=rows,hostile='ForgettingtheenvironmentrecoversthesamepositiveKadisondefect, so thisisnotafullM81quotient. Specifyingtheoriginalcableenergywithoutanintertwinerisrejected.',remaining='Actual648verticalcablerepresentation,trace,graphdomainanddd*energycomparison; physicaliidclock; fullsourceactiondynamicsintertwining beyonddeclaredG/D² remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'stinespring-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Stinespring',[(x['rank'],x['choi_rank'],x['minimal_stinespring_dimension'])for x in rows])
