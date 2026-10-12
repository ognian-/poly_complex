from pathlib import Path
from fractions import Fraction as F
import json,hashlib
from sage.all import matrix,QQ,identity_matrix
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
idx=lambda i,a,j,b:(3*i+a)*9+(3*j+b)
pinch=matrix(QQ,81);depol=matrix(QQ,81)
for i in range(3):
 for j in range(3):
  for a in range(3):
   for b in range(3):
    if i==j:
     pinch[idx(i,a,j,b),idx(i,a,j,b)]=1
     for k in range(3):depol[idx(k,a,k,b),idx(i,a,j,b)]=QQ(1)/3
assert pinch*pinch==pinch and depol*depol==depol
assert pinch.rank()==27 and depol.rank()==9
# Diagonal first-factor traceless mode separates the two exact receivers.
w=matrix(QQ,81,1);w[idx(0,0,0,0),0]=1;w[idx(1,0,1,0),0]=-1
assert pinch*w==w and depol*w==0
sources=[('campaign-code/theory361/root-crossed-carrier-proof.md',75,131),('campaign-code/theory380/analytic/primary-proofs-v1.md',46,74),('campaign-code/theory385/review-analytic/source_supplements_v1.py',62,85),('campaign-code/theory375/analytic/contact-complete-coefficients-proof-v1.md',1,80)]
anchors=[dict(pin=pin(path),start_line=a,end_line=b,excerpt='\n'.join((ROOT/path).read_text().splitlines()[a-1:b]))for path,a,b in sources]
(P/'receiver-audit-v1.json').write_text(json.dumps(dict(status='exact-receiver-difference-and-historical-recovery',anchors=anchors,actual_branch_pinching_rank=27,actual_branch_centered_rank=54,different_depolarizer_rank=9,different_depolarizer_centered_rank=72,separating_mode='(E00-E11) tensor E00 is fixed by the actual cyclic pinching and killed by depolarization',full_original_fixed_algebra='C[C3^4] dimension81, before ancilla',current_qualification='Theory385 rank9/72 calculation is mathematically valid for a separately declared depolarizer, not the literal original smooth branch restriction. Historical evidence retained; no change to genuinely off-first-diagonal corner calculations.',contact_full_coefficients='Theory375 is first origin; stale385 P3/P4-as-missing statements superseded on the SAME fixed contact receiver. General source geometric assumptions remain.',automatic_promotions=0),indent=2)+'\n')
print('PASS',pinch.rank(),depol.rank())
# The inherited corner coordinates are the branch-position eigenbasis of
# diag(a,b,b), NOT the Fourier basis used for the new386 centered path.
V=matrix(QQ,3,3);V[1,0]=V[2,1]=V[0,2]=1;U=V.tensor_product(identity_matrix(QQ,2))
corner_results=[]
for sid,edges in [('t384-angular',[(0,3),(1,2)]),('t385-angular',[(2,5)])]:
 X=matrix(QQ,6)
 for i,j in edges:X[i,j]=X[j,i]=1
 E=sum((U**k*X*U**(-k) for k in range(3)),matrix(QQ,6))/3
 assert E!=0
 corner_results.append(dict(service_id=sid,original_cyclic_expectation_of_perturbation=[list(map(str,row))for row in E.rows()],squared_Frobenius_norm=str(sum(z*z for z in E.list())),same_reference_claim_rejected=True,arithmetic_valid_on_separately_declared_depolarizing_receiver=True))
registry=json.load(open(ROOT/'atlas-deltas/theory385/checked-source-services-v1.json'));rows={x['id']:x for x in registry['services']}
fields={'t384-angular':['reference','corner_relative_entropy','corner_normalized_production','corner_ratio','noncommuting_BKM_hessian','corner_is_genuinely_noncommuting'],'t385-angular':['reference','noncommuting_pair','commutator_entry_abs','corner_ratio','corner_difference']}
for row in corner_results:
 old=rows[row['service_id']];row.update(immutable_service_registry=pin('atlas-deltas/theory385/checked-source-services-v1.json'),implementation=old['implementation'],input_schema=old['input_schema'],output_schema=old['output_schema'],fields_needing_current_receiver_qualification=fields[row['service_id']],unchanged_valid_fields='scalar/angular expectation and finite amplitude bounds; matrix logarithm arithmetic on separately declared depolarizing reference',recommended_current_overlay='Before any public execution, present/attach a mandatory receiver qualification: ancillary fields are a depolarizing-model calculation, not a same-reference original cyclic-pinching construction. Retain immutable implementation and historical evidence. A wrapper must not claim the old E81 label as original authority.')
(P/'inherited-service-receiver-qualifications-v1.json').write_text(json.dumps(dict(status='advisory-current-overlay-required',services=corner_results,unaffected_services=[dict(id='t383-angular',reason='only scalar/commuting original angular witness'),dict(id='t385-entropy',reason='commuting branch-position diagonal family is averaged correctly by cyclic E3'),dict(id='t385-sector',reason='E+exp(-lambda z)(I-E) remains valid when E is explicitly the actual cyclic pinching; full changed-clock theorem is independent of depolarization')],written_records=['t384-analytic-original-angular-noncommuting-corner','t385-analytic-actual-angular-tight-crossing'],source_supplement_fields=['source_supplements_v1.py corners(): rank9/72 and18diagonal-centered','source_supplements_v1.py deficit(): actual-reference label for inherited branch-basis corner'],broad_parent_not_closed=True,automatic_promotions=0),indent=2)+'\n')
p=P/'receiver-audit-v1.json';x=json.load(open(p));x['current_qualification']='Theory385 rank9/72 calculation is valid for a separately declared depolarizer, not the original cyclic restriction. Inherited384/385 ancillary corners are written in branch-position coordinates and their actual cyclic expectation is NONZERO; their same-reference original claim must be qualified. New386 path uses explicitly Fourier coordinates and is genuinely centered.';p.write_text(json.dumps(x,indent=2)+'\n')
