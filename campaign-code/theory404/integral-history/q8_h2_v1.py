from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
p=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));o=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));R=matrix(ZZ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);K=R.right_kernel_matrix();assert K.nrows()==9
qs=sorted({r['left']for r in o['actual_Q8_pair_words']});acts={};cs=[]
for g in qs:
 a=p['all120actions'][g];A1,A2=matrix(ZZ,a['C1']),matrix(ZZ,a['C2']);assert R*A2==A1*R
 T=K.transpose().solve_right(A2*K.transpose());assert all(x in ZZ for x in T.list());T=matrix(ZZ,T);assert abs(T.det())==1;acts[g]=T
for g in qs:
 for h in qs:assert acts[g]*acts[h]==acts[o['quotient_multiplication'][g][h]]
I=identity_matrix(ZZ,9);rel=block_matrix([[acts[g]-I for g in qs]]);coinv=rel.smith_form()[0]; inv=matrix(ZZ,[r for g in qs for r in (acts[g]-I).rows()]).right_kernel_matrix();norm=sum(acts.values(),matrix.zero(ZZ,9));assert all(norm*acts[g]==norm for g in qs)
Nm=inv.transpose().solve_right(norm);assert all(x in ZZ for x in Nm.list());Nm=matrix(ZZ,Nm);hat0=Nm.smith_form()[0]
enc=lambda A:[[int(x)for x in r]for r in A.rows()]
out={'schema':'Theory404ActualQ8H2Operand-v1','H2_original_basis':enc(K),'rank':9,'Q8_actions':{str(g):enc(T)for g,T in acts.items()},'all64_composition_checks':True,'coinvariant_smith':[int(abs(x))for x in coinv.diagonal()],'invariant_basis':enc(inv),'norm_in_invariants':enc(Nm),'Tate_H0_smith':[int(abs(x))for x in hat0.diagonal()],'source_mechanism':'Mayer Vietoris graph of free groups produces actual aspherical two-complex; use original relation disks, not odd H1 as substitute.','guards':['Integral H2(N) quotient action and norm quotient; coefficient-one periodic/bar filtration transgression not computed.','No Q8 strict action on the original nonabelian group is asserted.'],'automatic_promotions':0}
(D/'q8-h2-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS rank',9,'invariants',inv.nrows(),'coinv',out['coinvariant_smith'],'Tate0',out['Tate_H0_smith'])
