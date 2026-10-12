from sage.all import *
from pathlib import Path
import json,hashlib
P=Path(__file__).parent; G=P.parent/'geometry'; C=P.parent/'review-cm11'
def get(path):return json.loads(path.read_bytes())
def pin(path):
    b=path.read_bytes();return {'path':str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
old=get(C/'independent-cm11-review-v1.json'); stale=[]
for name,digest in old['input_sha256'].items():
    p=Path(name);actual=hashlib.sha256(p.read_bytes()).hexdigest()
    if actual!=digest:stale.append({'historical_document':str(C/'independent-cm11-review-v1.json'),'historical_json_pointer':'/input_sha256/'+name.replace('~','~0').replace('/','~1'),'historical_expected_sha256':digest,'current_input':pin(p),'historical_pin_matches_current_file':False})
assert len(stale)==1
d=get(G/'CM11-kernel-quotient-v1.json'); cur=get(G/'CM11-universal-fixed-degree-v1.json')
L=matrix(QQ,d['divisor_lattice_basis']); W=matrix(QQ,d['curve_pairing_lattice_basis']); dual=matrix(QQ,cur['full_dual_basis']); A=matrix(ZZ,cur['dual_frobenius']); fixed=matrix(QQ,cur['full_fixed_dual_basis'])
assert L*dual.transpose()==1 and A**5==1
integral_fixed=(A-1).left_kernel().basis_matrix(); rebuilt=integral_fixed*dual
assert rebuilt.row_module(ZZ)==fixed.row_module(ZZ)
assert gcd(list(fixed.column(0)))==5 and abs((W*dual.inverse()).det())==3**20*11**10
K=CyclotomicField(11); z=K.gen(); terms=[-(z**(5*3**j)+z**(-5*3**j)) for j in range(5)]; assert sum(terms)==1
out={'schema':'Theory389CM11CurrentIntegrationSupersession-v1','automatic_promotions':0,'historical_review_immutable':True,'stale_fields':stale,'stale_path_bytes_sha256_triples':[],'current_reconstruction':{'current_universal_file':pin(G/'CM11-universal-fixed-degree-v1.json'),'full_dual_pairing_identity':True,'fixed_dual_lattice_reconstructed':True,'theta_degree_ideal_generator':5,'whole_curve_dual_index':'3^20*11^10','elementary_orbit_sum':True},'supersession_scope':'This current integration receipt supersedes only reliance on the old review input_sha256 map as a digest of the revised universal JSON. The old independent splitting-matrix arithmetic, maximal-order/NS proof and elementary orbit proof remain separately sealed historical evidence; their result is accepted as an input, not replayed here.','mathematical_integration':'Integral arithmetic-Frobenius-invariant numerical functionals have degree in 5Z; the F3 Abel curve makes the ideal exactly 5Z. F243 nonfixed signed degree1 and rational C/5 are retained. No Chow descent, characteristic-zero NS identification, or CM15 H1 map follows.'}
(P/'cm11-current-integration-supersession-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS current CM11 integration; one stale historical map field, no stale triples')
