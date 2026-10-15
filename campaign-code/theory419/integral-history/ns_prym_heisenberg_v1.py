from sage.all import *
from pathlib import Path
from random import Random
import json,gzip,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz');z=json.loads(gzip.decompress(p.read_bytes()));K=matrix(ZZ,z['anti_intersection']);Q=K/2;assert Q in MatrixSpace(ZZ,48) and Q.det()==1
ij=next((i,j)for i in range(48)for j in range(i+1,48)if abs(K[i,j])==2);i,j=ij;sg=ZZ(K[i,j]/2);a=vector(ZZ,z['anti_H1_rows'][i]);b=sg*vector(ZZ,z['anti_H1_rows'][j]);assert K[i,j]*sg==2
# ActualambientH1 marks are kept, notabstractrankmatch.
def srcmul(a,b):
 k,x,y=a;l,u,v=b;return(k+l+2*(x*v-y*u),x+u,y+v)
def target(a,b):
 x,y,z=a;u,v,w=b;return(x+u,y+v,z+w+x*v)
def emb(a):k,x,y=a;return(x,4*y,k+2*x*y)
rng=Random(41989)
for _ in range(500):
 a1=tuple(rng.randrange(-6,7)for _ in range(3));b1=tuple(rng.randrange(-6,7)for _ in range(3));assert emb(srcmul(a1,b1))==target(emb(a1),emb(b1))
out=dict(schema='Theory419ActualNSPrymHeisenbergNormalization-v1',status='PASS-CONDITIONAL-ON-ROOT-CELLULAR-PRODUCER',automatic_promotions=0,root_input=dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()),actual_anti_basis_pair=[i,j],second_sign=int(sg),ambient_H1_marks=[list(map(int,a)),list(map(int,b))],cover_intersection=2,Prym_principal_half_pairing=1,source_Heisenberg_commutator_on_cover_pair=4,source_on_Prym_half_pairing_commutator=2,our_standard_Heisenberg_commutator=1,actual_embedding='(k,x,y)->(x,4y,k+2xy) embeds theactualcover-intersectionHeisenbergpairintoourstandardHeisenbergwithindex4image; centralgeneratorpreserved,H1secondmarkmultiplied4.',guard='ChangingfromcoverintersectiontoPrymhalfpolarizationchangescentralextension. Equalrankorhalvingpairingisnotintegralmarkedidentification. Rootcellularribbonorientationrequiresindependentreviewbeforegeometricauthority.',changed_word_checks=500,remaining='Actualconfiguration-spacecoefficientrepresentationandcellulartethers, originalV/K/L/84/175comparisonand fullNSmonodromy; retainfactor4oruseexplicitisogeny/paritysubgroup.')
(D/'ns-prym-heisenberg-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualNSanti pair',i,j,'intersection2/sourcecommutator4/index4adapter')
