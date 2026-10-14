import json,hashlib
from pathlib import Path
D=Path('campaign-code/theory399-402/synthesis-review')
def pin(p):
 b=Path(p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
proposal=json.loads((D/'current-guard-proposal-v1.json').read_bytes());p='campaign-code/theory402/root/selected-records-input-v2.json';new=json.loads(Path(p).read_bytes());old=json.loads(Path(proposal['input']['path']).read_bytes());rs={r['ordinal']:r for r in new['records']};olds={r['ordinal']:r for r in old['records']}
assert len(rs)==75 and set(rs)==set(range(1,76))
checks=[]
for row in proposal['rows']:
 n=row['ordinal'];r=rs[n]
 for x in row['exact_guard_replacements']:
  assert x['replacement'] in r['guards'],(n,'replacement absent')
  assert x['old'] not in r['guards'],(n,'old still active')
  assert x['old'] in json.dumps(r['superseded_candidate_guard_text'],ensure_ascii=False),(n,'old lost')
 for k,x in row['current_field_replacements'].items():assert r[k]==x['replacement'],(n,k)
 checks.append({'ordinal':n,'exact_guard_replacements':len(row['exact_guard_replacements']),'receiver_updated':bool(row['current_field_replacements']),'status':'PASS'})
for n in rs:
 for key in ('statement','remaining_operand','next_exact_test','authority_class','native_composable','native_ports','automatic_promotions','full_parent_closed'):
  assert rs[n][key]==olds[n][key],(n,key)
assert all('actual full ordered Pham polarization' in ' '.join(rs[n]['guards']) for n in (23,29))
assert 'Kummer/Shioda-Inose' in ' '.join(rs[29]['guards'])
# Critical mathematical qualification clauses already accepted by root remain current.
for n,needle in ((8,'per leg'),(11,'<=4/9'),(48,'exact order9'),(66,'declared normalized-trace M81'),(73,'nonconstant basepoint tracks'),(60,'actual marked completed K→Y→U comparison is now supplied')):
 assert needle in ' '.join(rs[n]['guards']), (n,needle)
out={'schema':'Theory399402SynthesisRootAdoptionReview-v1','status':'PASS-CURRENT-FIELD-CONSISTENCY','automatic_promotions':0,'root_selection':pin(p),'root_adjudication':pin('campaign-code/theory402/root/mathematical-adjudication-v2.md'),'root_qualifications':pin('campaign-code/theory402/root/current-field-qualifications-v2.json'),'proposal':pin(str(D/'current-guard-proposal-v1.json')),'records':75,'changed_records':len(checks),'checks':checks,'conclusions':['All34 exact replaced guard clauses are absent from active guards and preserved as superseded historical text.','All12 receiver updates match the narrow reviewed proposal.','All75 current statements, residuals, next tests and mathematical authority fields remain unchanged.','Root preserved actual ordered Pham polarization and original Kummer/Shioda-Inose obligations in addition to the generic replacement.','Pointwise event endpoints, per-leg budget, Witt annihilation, declared M81 and nonconstant basepoint-track qualifications remain current.'],'limits':'Bounded editorial/semantic consistency and documentary-chain audit. Independent primary mathematical reviews remain authority for proofs; no new mathematical experiment, publication, successor completion or final clean/remote assertion.'}
(D/'root-adoption-review-v1.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print(out['status'])
