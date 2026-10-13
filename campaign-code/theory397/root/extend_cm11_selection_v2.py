"""Root's explicit additive mathematical selection; no atlas writes."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[3]
H='campaign-code/theory397/root/'
D='campaign-code/theory397/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
a=json.loads((R/(H+'selected-records-input-v1.json')).read_bytes())
r=a['records'][30]
assert r['ordinal']==31
ad=pin(H+'cm11-literal-adjudication-v1.md')
review=pin(D+'literal-discharge-review/advisory-v1.json')
paths=[H+'cm11-literal-adjudication-v1.md',D+'literal-discharge-review/advisory-v1.json',D+'literal-discharge-review/independent-full-predicate-review-v1.md',D+'literal-discharge-review/independent-reconstruction-v1.json',D+'public-review/cm11-literal-discharge-proof-v1.md',D+'public-review/cm11-reduced-stabilizer-reconstruction-v1.json','campaign-code/theory380/geometry/primary-proofs-v1.md']
r['evidence'] += [pin(p) for p in paths]
r['title']='CM11 ordinary-prime stabilizer certificate and guarded crystalline candidate'
r['actual_receiver']='Actual A_p=Jac(y^2=x^11-1) at p=23,67 with rational principal theta and coefficient prime ell0=3; separately the C11/F3 deRham marking and candidate over W(F243).'
r['statement']='At p=23,67, actual normalized Frobenius is dense in the full reduced Lefschetz torus. The exact even relation kernel is zero; the rational principal theta gives its common stabilizer. Divisor-generated Tate spaces and complementary pairings give numerical=homological on every power, with common faithful prime ell0=3. This completes the literal CM11 good-prime/saturated-stabilizer facet. Separately a polarized integral3-adic normal-form candidate matches the actual deRham F matrix and Weil polynomial; its geometric eigenbasis/unit cocycle remains unconstructed.'
r['guards'] += ['The completed ordinary-prime certificate uses actual p23/67 reductions, rational cycles and coefficient ell distinct from p; no integral cycle saturation, finite-level lifting, characteristic-zero marked CM15 or prescribed cubic/KS correspondence follows.', 'The full integral even kernel is zero because no nonzero normalized character takes a root-of-unity value; the index-two ambient even lattice is retained explicitly. The principal theta, not rationally vanishing torsion translates, supplies the nonempty stabilizer certificate.']
r['parents'].append('hodge-kuga-satake-tensor')
r['consumes_record_ids'].append('t380-CM11-all-power-Tate-pair-generation')
r['independent_review_depth']='Two independent arithmetic reconstructions and full literal-predicate proofs accept the p23/67 good-prime certificate; the characteristic3 normal form remains a candidate.'
r['reviewed_verdict']=r['statement']
r['current_guard_adjudication']=ad
r['completed_literal_bindings']=[dict(commitment_id=c,facet_id='369-frontier-CM11-good-prime-saturated-stabilizer') for c in ['compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor']]
r['ordinary_prime_written_proof']=pin(D+'literal-discharge-review/independent-full-predicate-review-v1.md')
r['remaining_operand'] += ' Consume the completed ordinary p23/67 certificate as an input; changed reductions and prescribed characteristic-zero target correspondences require their own producer checks.'
r['next_exact_test']=r['remaining_operand']
a['fresh_reviews'].append(review)
a['additive_root_adjudication']=ad
a['previous_selection']=pin(H+'selected-records-input-v1.json')
freeze(H+'selected-records-input-v2.json',a)
print(json.dumps(pin(H+'selected-records-input-v2.json')))
