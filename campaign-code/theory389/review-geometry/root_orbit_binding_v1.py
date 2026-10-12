from sage.all import *
from pathlib import Path
import json,hashlib
P=Path(__file__).parent; R=P.parent/'root'
def pin(p):
    b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
old=json.loads((P/'root-orbit-divisor-lemma-review-v1.json').read_text());root=json.loads((R/'orbit-norm-exact-v1.json').read_text())
whole={}
for n in [3,5,15]:
    K=CyclotomicField(n);z=K.gen();whole[str(n)]=str(sum(-(z**(2**j)+z**(-2**j)) for j in range(4)))
assert whole==root['whole_C15_nonprimitive_hostile']=={'3':'4','5':'2','15':'-1'}
for a,b in zip(old['exact_cyclotomic_checks'],root['cyclotomic_comparisons']):
    assert a['n']==b['n'] and a['q']==b['q'] and a['m']==b['m'] and str(a['orbit_divisor_scalar'])==b['primitive_cyclotomic_norm']
out={'schema':'Theory389RootOrbitNormCandidateIndependentReview-v1','record_id':'t389-orbit-norm-integral-pairing-mechanism','reviewed_statement':old['reviewed_statement'],'retained_residual':old['remaining_residual'],'current_guards':old['guards'],'authority':old['authority'],'root_files_reviewed':[pin(R/'orbit-norm-derivation-v1.md'),pin(R/'orbit-norm-exact-v1.json'),pin(R/'orbit_norm_v1.py')],'independent_evidence':[pin(P/'root-orbit-divisor-lemma-review-v1.json'),pin(P/'cm11-current-integration-supersession-v1.json'),pin(P/'independent-operands-v1.json')],'whole_C15_nonprimitive_hostile_independently_recomputed':whole,'adjudication':'Valid bounded reusable lemma and actual CM11/Rees shared module mechanism; root manual adoption required. No CM15/CM19 geometric receiver instantiation or new benchmark result.','automatic_promotions':0,'root_adoption_required':True}
(P/'root-orbit-norm-candidate-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS root orbit-norm candidate; primitive and whole-C15 hostiles independently agree')
