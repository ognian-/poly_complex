"""Root's precise current AS3 correction; preserve all immutable history."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory412/'

def read(p): return json.loads((R/p).read_text())
def pin(p):
    p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

proposal=D+'review-math-breadth/current-qualification-proposal-v1.json'
p=read(proposal)['proposals'][0]
manifest=p['frozen_record']['manifest']['path']
r=next(r for r in read(manifest)['records'] if r['id']==p['record_id'])
digest=hashlib.sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
assert digest==p['frozen_record']['record_sha256_canonical']
assert p['stale_statement_clause'] in r['statement']
assert all(g in r['guards'] for g in p['stale_guard_clauses'])
prior='campaign-code/theory411/root/reviewed-record-receiver-qualifications-v1.json'
known={x['record_id'] for x in read(prior)['qualifications']}
assert len(known)==44 and p['record_id'] not in known
qualification=('The exact six abstract operand packages are now excluded by the full polarized '
    'integral nonscalar deck requirement, in addition to the retained scalar exclusions. '
    'Historical compatibility meant only the earlier checked predicates; it did not establish '
    'actual-curve realization. Reconstruct actual crystalline operands rather than selecting '
    'among these six. All other receiver distinctions and original completion tests remain.')
q=dict(record_id=r['id'],historical_record_manifest=pin(manifest),
    historical_record_sha256=digest,historical_statement=r['statement'],
    historical_guards=r['guards'],historical_remaining_operand=r['remaining_operand'],
    historical_next_exact_test=r['next_exact_test'],
    current_statement=r['statement'].replace(p['stale_statement_clause'],p['current_qualified_statement']),
    current_guards=[g for g in r['guards'] if g not in p['stale_guard_clauses']]+[qualification],
    current_remaining_operand=p['current_residual'],retained_residual=p['current_residual'],
    current_next_exact_test='Compute the actual curve crystalline F,V, polarization and integral q0 pull/push; compare each operand with the six rejected fixed packages and locate the exact mismatch.',
    evidence=[pin(e['path']) for e in p['evidence']]+[pin(proposal),
        pin(D+'review-math-breadth/advisory-review-v1.json'),
        pin(D+'root/mathematical-adjudication-v1.md'),pin(D+'root/current-producer-precedence-v1.json')],
    root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,native_execution=False,
    local_completion_not_asserted=True,new_proof_credit=0,
    root_decision='Admit the new exact modeled-package exclusion as a current qualification. Preserve the scalar calculation and all historical fields, without rejecting the actual curve or closing its broader parent.')
j=dict(schema='Theory412HistoricalAS3QualificationAdmission-v1',root_adjudicated=True,
    adjudicated_by='root',automatic_promotions=0,prior_qualifications=pin(prior),
    prior_qualification_count=44,new_qualified_record_count=1,prospective_total_qualified_ids=45,
    qualifications=[q],historical_files_modified=False,new_proof_credit=0,native_execution=False,
    evidence=[pin(proposal),pin(D+'review-math-breadth/advisory-review-v1.json')])
f=R/D/'root/historical-qualification-admission-v1.json'
b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
assert not f.exists() or f.read_bytes()==b
f.write_bytes(b)
print('Admitted one precise AS3 current qualification; current total45')
