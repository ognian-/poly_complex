from sage.all import *
from pathlib import Path
from itertools import product
import json,subprocess,sys
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from pham_cycle_constructor_v1 import execute,MARK,RECEIVER,BIG,SMALL,BI,predicted
R=D/'requests';R.mkdir(exist_ok=True)
def sign(b):return 1 if b%8==0 else -1 if b%8==7 else 0
def sig(weights):
 return [sum(w*sign(b[0]-a[0])*sign(b[1]+a[1]-a[2])*sign(b[2]+a[3]-a[4])for b,w in weights.items())for a in BIG]
def request(w,mode='integral'):
 return dict(schema='Theory432PhamCycleInput-v1',receiver=RECEIVER,mark=MARK,mode=mode,degree=str(sum(w.values())),signature=list(map(str,sig(w))))
C=matrix(ZZ,8,7,lambda b,a:sign(b-a));assert C[:7,:].det()==1 and [sum(v)for v in C.columns()]==[0]*7
U=identity_matrix(ZZ,8);U[7]=vector(ZZ,[1]*8);assert U.det()==1
assert U*C==block_matrix(ZZ,[[C[:7,:]],[zero_matrix(ZZ,1,7)]])
T=C[:7,:].tensor_product(C[:7,:]).tensor_product(C[:7,:]);assert T.det()==1
# The169 other unimodular tensor rows vanish in all Pham columns. Their
# degrees are8,64,512 and have gcd8; thus augmented Smith is1^343,8.
degrees=[8**sum(x==7 for x in b)for b in product(range(8),repeat=3)if 7 in b]
assert len(degrees)==169 and gcd(degrees)==8
rows=[]
cases=[('plane-origin',{(0,0,0):1}),('plane-edge',{(7,6,5):1}),('signed-integral',{(7,2,1):3,(4,6,0):-2,(1,1,7):5}),('rational',{(6,7,3):QQ(2)/3,(2,1,0):-QQ(5)/7})]
for name,w in cases:
 o=request(w,'rational'if name=='rational'else'integral');p=R/('pham-'+name+'-v1.json');p.write_text(json.dumps(o)+'\n')
 cp=subprocess.run(['python3',str(D/'pham_cycle_constructor_v1.py'),str(p)],capture_output=True,text=True,check=True);out=json.loads(cp.stdout)
 (D/('pham-'+name+'-output-v1.json')).write_text(cp.stdout)
 ww={tuple(t['root_labels']):QQ(t['coefficient'])for t in out['cycle_terms']}
 assert sig(ww)==sig(w) and sum(ww.values())==sum(w.values())
 rows.append(dict(name=name,terms=len(ww),full_independent_direct_signatures=True,public_exit_code=cp.returncode))
bad=[]
for name,change in [('outside-unsampled',lambda o:o['signature'].__setitem__(BI[(0,1,0,0,0)],'9')),('degree-congruence',lambda o:o.update(degree='2')),('original24',lambda o:o.update(mark='original24')),('bool',lambda o:o.update(degree=True)),('short',lambda o:o['signature'].pop()),('bad-mode',lambda o:o.update(mode='effective'))]:
 o=request({(0,0,0):1});change(o);p=R/('pham-hostile-'+name+'-v1.json');p.write_text(json.dumps(o)+'\n')
 cp=subprocess.run(['python3',str(D/'pham_cycle_constructor_v1.py'),str(p)],capture_output=True,text=True)
 assert cp.returncode==2;out=json.loads(cp.stdout);bad.append(dict(name=name,reason=out['reason']))
# Literal coordinate adapter and containment, independent of label strings.
K=CyclotomicField(16);eta=K.gen();zz=eta**2
P=PolynomialRing(K,names=('x0','x1','x2','x3','x4','x5'));x=P.gens()
z=[x[1],x[0],x[4],x[3],eta*x[5],eta*x[2]]
F=x[0]**8+x[1]**8-x[2]**8+x[3]**8+x[4]**8-x[5]**8
assert sum(v**8 for v in z)==F
for b in [(0,0,0),(7,6,5),(4,6,0)]:
 I=P.ideal([x[0]-eta*zz**b[0]*x[1],x[3]-eta*zz**b[1]*x[4],x[2]-eta*zz**b[2]*x[5]])
 assert I.reduce(F)==0 and I.dimension()==3
out=dict(schema='Theory432CompletePhamInverseValidation-v1',status='PASS-PENDING-REVIEW',source_matrix_rank=343,augmented_rank=344,augmented_smith={'1':343,'8':1},integral_kernel_rank=168,coordinate_adapter=list(map(str,z)),positive_cases=rows,hostiles=bad,actual_primitive_embedding='Source Cor1.6 with explicit separated-binary hypotheses; not inferred from Smith form',full_original24_comparison=False,automatic_promotions=0)
(D/'pham-cycle-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],positive=len(rows),hostile=len(bad))))
