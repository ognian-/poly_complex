from sage.all import *
import itertools,json,pathlib,math
O=pathlib.Path(__file__).parent
K=CyclotomicField(7);z=K.gen();phi=matrix(QQ,6,6)
for i in range(5):phi[i+1,i]=1
for i in range(6):phi[i,5]=-1
I=identity_matrix(QQ,6);checks=[]
def ck(n,v):assert bool(v),n;checks.append(dict(name=n,passed=True))
ck('actual-Phi7-polynomial',phi.charpoly()==cyclotomic_polynomial(7))
ck('actual-order7',phi**7==I and sum((phi**i for i in range(7)),0*I)==0*I)
P={j:sum((z**(-j*m)*phi.change_ring(K)**m for m in range(7)),0*phi.change_ring(K))/7 for j in range(1,7)}
for j,k in itertools.product(range(1,7),repeat=2):ck('eigenprojector-'+str((j,k)),P[j]*P[k]==(P[j]if j==k else 0*phi.change_ring(K)))
ck('all6-eigenprojectors',sum(P.values(),0*phi.change_ring(K))==I)
# Complete conjugate Hodge signs, not a single complex type.
positive={1,2,3};units=range(1,7)
signs=matrix(ZZ,[[1 if(g*j)%7 in positive else-1 for j in units]for g in units]);ck('Galois-sign-rank3',signs.rank()==3)
ck('six-sign-columns-distinct',len({tuple(signs.column(j))for j in range(6)})==6)
anti=matrix(ZZ,3,6,lambda i,j:int(j==i)-int(j==5-i));ck('conjugate-balance-equivalent-opposite-counts',signs.change_ring(QQ).row_space()==anti.change_ring(QQ).row_space())
# Q(sqrt-7) type is induced only from residue/nonresidue sets.
residues={1,2,4};ck('actual-type-primitive',positive!=residues and positive!={3,5,6})
r=(1,6,3,4);source_labels=(1,1,6,6);physical=tuple((l*inverse_mod(a,7))%7 for l,a in zip(source_labels,r));ck('four-source-physical-labels',physical==(1,6,2,5))
Vr=matrix(ZZ,[[1 if (inverse_mod(a,7)*g)%7 in positive else-1 for g in units]for a in r]);ck('four-CM-types-switch-relation',Vr.row(0)+Vr.row(1)==Vr.row(2)+Vr.row(3))
counts={};bad=[]
for n in [2,4,6]:
 total=0
 for lab in itertools.product(range(1,7),repeat=n):
  balanced=all(sum(1 if (g*j)%7 in positive else-1 for j in lab)==0 for g in units)
  paired=all(lab.count(j)==lab.count(7-j)for j in [1,2,3]);ck('balance-pair-equality-'+str((n,lab)),balanced==paired)
  total+=balanced
 counts[n]=total
ck('pair-hodge-dim6',counts[2]==6);ck('four-hodge-dim90',counts[4]==90)
# Graph coefficients carry exact K action; arbitrary carrier coefficient not inferred.
for power in range(6):ck('graph-power-independent-'+str(power),matrix(QQ,[list((phi**k).list())for k in range(power+1)]).rank()==power+1)
# All-degree count is a mathematical formula derived in the written proof; bounded checks corroborate it.
formula={}
for m in [1,2,3]:
 val=0
 for a in itertools.product(range(m+1),repeat=3):
  if sum(a)==m:val+=QQ(math.factorial(2*m))/prod(math.factorial(t)**2 for t in a)
 formula[2*m]=int(val);ck('all-conjugate-count-formula-'+str(m),formula[2*m]==counts[2*m])
D=dict(schema='Theory365CM7ExactChecks-v1',checks=checks,automatic_promotions=0,actual_curve='smoothprojective C7:y²=x⁷−1; geometric automorphism x->zeta7*x',phi_companion=[[int(t)for t in row]for row in phi.rows()],CM_type=[1,2,3],quadratic_subfield_induced_types=[[1,2,4],[3,5,6]],sign_matrix=[list(map(int,row))for row in signs.rows()],sign_rank=3,physical_four_slot_labels=list(map(int,physical)),tensor_dimensions=counts,formula_counts=formula,source_surface='C7xC7 with actual Abel maps to Jac(C7)^4; pair cup coefficients remain actual rationalBetti input',actual_integral_physical_marking=False,standing_target_correspondence=False,authority='exact finite conjugate-label arithmetic and graph-polynomial checks; written actual-curve/divisor argument supplies geometry, no broad CM theorem imported')
(O/'cm7-receipt-v1.json').write_text(json.dumps(D,indent=2)+'\n');print(json.dumps(dict(checks=len(checks),dimensions=counts,primitive_type=True,all_conjugate_sign_rank=3),indent=2))
