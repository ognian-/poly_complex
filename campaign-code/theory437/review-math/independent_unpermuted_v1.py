from sage.all import *
from itertools import product
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;K=CyclotomicField(8);z=K.gen();rt=z-z**3
R=PolynomialRing(K,6,'x');x=R.gens()
Q=-2048*rt*(x[0]**4-x[1]**4)*(x[3]**4-x[4]**4)*x[2]*x[5]*(x[2]**4*x[5]**4-2*x[0]**2*x[1]**2*x[3]**2*x[4]**2)
G=[(B,Dd,Qq,H) for B,Dd,Qq,H in product(range(8),repeat=4) if (2*(Qq+H)-B-Dd)%8==0];assert len(G)==512
ann={tuple((n*a)%8 for a in (-1,-1,2,2)) for n in (1,3,5,7)}
def eigen(alpha):
 avg=sum(z**(alpha[3]*B+alpha[4]*Dd+alpha[2]*Qq+alpha[5]*H) for B,Dd,Qq,H in G)/512
 minus=(1-z**(2*alpha[2]))/2
 result=avg*minus
 assert result==int(tuple(alpha[j]%8 for j in (3,4,2,5)) in ann)
 return result
orig=[];perm=[]
for mono,coef in Q.dict().items():
 alpha=tuple(v+1 for v in mono)
 aperm=tuple(alpha[j] for j in (0,3,2,1,4,5))
 assert alpha[3]!=alpha[4] and eigen(alpha)==0
 orig.append(dict(character=list(alpha),actual_group_average_result=str(eigen(alpha))))
 perm.append(dict(character=list(aperm),actual_group_average_result=str(eigen(aperm))))
assert sum(int(x['actual_group_average_result']) for x in perm)==4
prior=json.loads(Path('campaign-code/theory436/octic/marked-permutation-output-v1.json').read_text())
assert set(tuple(x['character']) for x in perm if x['actual_group_average_result']=='1')==set(map(tuple,prior['retained_characters']))
assert prior['coordinates_in_original_cycle_basis']==['4','0','0','0']
assert prior['permutation_determinant']==-1 and prior['source_Omega_to_old_Omega']==-1
assert (1-K(1))/2==0
out=dict(schema='Theory437IndependentUnpermutedProjector-v1',status='PASS',automatic_promotions=0,group_size=len(G),original=orig,permuted=perm,hyperplane_square_projector=0,claims=['e annihilates the unpermuted primitive orbit span in rational cohomology.','Its intersection with the old projector image is zero.','e[S]=0 in rational cohomology, since e(h^2)=0.'],not_claimed='No Chow vanishing; no 4A inference from support alone. The latter is the pinned inherited full24 comparison on the permuted receiver.')
(D/'independent-unpermuted-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','group':512,'original_kept':0,'permuted_kept':4}))
