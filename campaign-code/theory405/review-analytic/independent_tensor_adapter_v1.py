"""Supplemental review of the frozen restricted original-tensor ideal adapter."""
from sage.all import ZZ,QQ,matrix,identity_matrix
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;M=Path('campaign-code/theory405/root/marking')
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def checkpin(x):
 p=pin(x['path']);assert p['bytes']==x['bytes']and p['sha256']==x['sha256']
def write(name,x):
 p=D/name;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
data=read(M/'decomposition-data-v2.json');cor=read(M/'original-correspondence-period-bound-v1.json')
C=matrix(QQ,data['C']);Ct=matrix(QQ,cor['C_transpose_original_sixteen_by_four']);Pi=matrix(QQ,data['transcendental_projector'])
S=matrix(ZZ,cor['W_Gram']);I=identity_matrix(QQ,4);sigma=identity_matrix(ZZ,2).tensor_product(matrix(ZZ,[[0,-1],[1,-1]]))
old=read('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json');K=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles'])
sigK=K.transpose().solve_right(matrix(ZZ,old['sigma_matrix'])*K.transpose())
assert C*sigK==sigma*C
# Exact maps and their inverse on the transverse slot.
for E in [I,sigma,QQ(2)/3*I-QQ(5)/7*sigma,matrix(QQ,4,lambda i,j:int(i==j==0))]:
 B=Ct*S*E.transpose();assert Pi*B==B and (C*B).transpose()*S/12==E
 assert Ct*S*((C*B).transpose()*S/12).transpose()==B
q=read(M/'tensor-service-candidate-v1.json')
for dep in [q['entrypoint'],q['proof'],q['tests']]+q['dependencies']:checkpin(dep)
controls=[]
for t in read(M/'tensor-service-validation-v1.json')['cases']:
 checkpin(t['input']);checkpin(t['output']);o=read(t['output']['path'])
 if o['status']=='checked':
  B=matrix(QQ,read(t['input']['path'])['tensor']);E=matrix(QQ,o['geometric_endomorphism'])
  assert Pi*B==B and E==(C*B).transpose()*S/12
  a,b=E[0,0],E[1,0]
  assert E==a*I+b*sigma
  original_residual=B-Ct*S*E.transpose();assert original_residual==0
  assert o['full_original_tensor_residual_zero'] and not o['full_original_H4_adapter']
  assert o['geometric_constructor_response']['full_marked_residual_zero']
  for term in o['signed_ideal_cycles']:
   assert term['dimension']==2 and term['multiplicity']==1 and term['ideal_generators']
  controls.append(dict(case=t['case'],disposition='ACCEPT',original64_coordinate_residual_zero=True,a=str(a),b=str(b),signed_ideal_terms=len(o['signed_ideal_cycles'])))
 else:controls.append(dict(case=t['case'],disposition='REJECTION-RETAINED',reason=o['reason']))
write('tensor-adapter-review-v1.json',dict(schema='Theory405RestrictedOriginalTensorReview-v1',automatic_promotions=0,
 status='ADVISORY-ACCEPT',implementation=pin(M/'original_tensor_ideal_service_v1.py'),candidate=pin(M/'tensor-service-candidate-v1.json'),
 proof=pin(M/'compiler-composition-derivations-v1.md'),controls=controls,
 derived_formula='A raw tensor B acts by B^t N. On Ct(w)/12, E=B^t N Ct/12=(CB)^t S/12. Its inverse on PiB=B is B=Ct S E^t.',
 necessity='NS(K)_Q is type(1,1) and W_Q has no rational(1,1), so a rational Hodge tensor in this isolated Kunneth slot must have PiB=B.',
 Hodge_criterion='After the actual C comparison, End_Hdg(W)=Q(zeta3) gives E=aI+bSigma. This uses the fixed nonCM/nonisogenous receiver.',
 sigma_equivariance_independently_checked=True,
 full_original64_residual_independently_checked_on_all_accepted_controls=True,
 native_composable=False,full_original134_adapter=False,named_divisor_comparison=False,
 unchanged=['Named divisor-to-Pham matrix','Full compact gluing','Compatible family marking','Special-CM receiver requires changed Hodge criterion'],
 literature_verification=dict(url='https://dlmf.nist.gov/23.6',equations=['23.6.16','23.6.17'],meaning='Elliptic half-period/root relation confirms the period normalization. Explicit receiver paths fix the signs and primitive-cycle interpretation.'),
 independent_runtime_replay=False,review_scope='Mathematical formula, dependency pins and exact recorded-control arithmetic. Fresh runtime role owns CLI and parser replay.'))
write('advisory-packet-v2.json',dict(schema='Theory405SkepticalMarkingAnalyticAdvisory-v2',automatic_promotions=0,status='COMPLETE',
 previous=pin(D/'advisory-packet-v1.json'),previous_seal=pin(D/'seal-v1.json'),
 supplement=pin(D/'tensor-adapter-review-v1.json'),
 disposition='Accept previous guarded records and operative decomposition v2; also accept the restricted original64 tensor-to-ideal adapter with its fixed receiver and exact residual.',
 substantive_rejections=0,low_severity_wording_qualifications=2,
 missing_operand_update='Actual elliptic C matrix and restricted original K tensor W ideal composition are supplied. Named divisor comparison, full original134 input and family marking remain.',
 authority='Advisory; root remains sole authoritative adjudicator; automatic promotions zero.'))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v2.json']
write('seal-v2.json',dict(schema='Theory405SkepticalReviewSeal-v2',automatic_promotions=0,previous=pin(D/'seal-v1.json'),files=files,count=len(files),status='SEALED'))
print(json.dumps(dict(status='PASS',cases=len(controls),original64_residual_checks=sum(x.get('original64_coordinate_residual_zero',False)for x in controls),files=len(files))))
