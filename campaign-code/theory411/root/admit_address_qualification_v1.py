"""Root current-field correction; immutable Theory410 records are preserved."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory411/'

def read(p):
    return json.loads((R/p).read_text())

def pin(p):
    b = (R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

proposal = D+'integral-history/historical-address-qualification-v1.json'
p = read(proposal)
manifest = 'atlas-deltas/theory410/reviewed-records-v1.json'
old = {r['id']: r for r in read(manifest)['records']}
prior = 'campaign-code/theory410/root/reviewed-record-receiver-qualifications-v1.json'
known = {r['record_id'] for r in read(prior)['qualifications']}
assert len(known) == 38
review = D+'review-math-breadth/advisory-review-v1.json'
rows = []
for rid in p['affected_current_record_ids']:
    assert rid not in known
    r = old[rid]
    missing = '175 based wedge addresses'
    assert missing in r['remaining_operand']
    residual = r['remaining_operand'].replace(missing,
        'a chosen global inverse wedge comparison compatible with the175 existing singular/Moore addresses')
    nxt = ('Use the Theory403 literal addresses and Theory404 sphere maps as completed inputs. '
           'Construct the global inverse wedge map and original attaching-cell/diagonal comparison. '
           'Other historically scoped obligations persist subject to the completed current '
           'Theory411 producer qualifications: '+residual)
    qualification = (p['completed_clause']+' '+p['narrowed_remaining']+
        ' This corrects only historical missing-address wording; it neither closes a broad parent '
        'nor supplies a native pointwise inverse. Later Theory411 selected results govern other '
        'newly completed receiver components.')
    rows.append(dict(
        record_id=rid, historical_record_manifest=pin(manifest),
        historical_record_sha256=hashlib.sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),
        historical_statement=r['statement'], historical_guards=r['guards'],
        historical_remaining_operand=r['remaining_operand'], historical_next_exact_test=r['next_exact_test'],
        current_statement=r['statement']+' '+p['completed_clause'],
        current_guards=r['guards']+[qualification], current_remaining_operand=residual,
        current_next_exact_test=nxt, retained_residual=residual,
        evidence=p['evidence']+[pin(proposal),pin(review),pin(D+'root/mathematical-adjudication-v1.md'),
                               pin(D+'root/current-producer-precedence-v1.json')],
        root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        native_execution=False, local_completion_not_asserted=True, new_proof_credit=0,
        root_decision='Correct the current missing-operand projection from exact historical evidence; retain all original mathematical history.'
    ))
j=dict(schema='Theory411HistoricalAddressQualificationAdmission-v1',root_adjudicated=True,
       adjudicated_by='root',automatic_promotions=0,prior_qualifications=pin(prior),
       prior_qualification_count=38,new_qualified_record_count=6,prospective_total_qualified_ids=44,
       qualifications=rows,historical_files_modified=False,new_proof_credit=0,
       evidence=[pin(proposal),pin(review)],native_execution=False)
path=R/D/'root/historical-qualification-admission-v1.json'
b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
assert not path.exists() or path.read_bytes()==b
path.write_bytes(b)
print('Admitted six historical address qualifications; current total44')
