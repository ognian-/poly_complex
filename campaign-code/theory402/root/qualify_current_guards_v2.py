"""Apply root-reviewed exact current-guard corrections; preserve v1 verbatim."""
from pathlib import Path
from hashlib import sha256
import copy, json

R=Path(__file__).resolve().parents[3]
H=R/'campaign-code/theory402/root'
P=R/'campaign-code/theory399-402/synthesis-review/current-guard-proposal-v1.json'
def read(p):return json.loads(p.read_bytes())
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
    assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n')

old=read(H/'selected-records-input-v1.json');proposal=read(P)
assert proposal['input']==pin(H/'selected-records-input-v1.json')
assert proposal['automatic_promotions']==0 and proposal['all_75_current_records_read']is True
rows={r['ordinal']:r for r in old['records']}
out=copy.deepcopy(old);new={r['ordinal']:r for r in out['records']}
qualified=[];removed=0
for p in proposal['rows']:
    n=p['ordinal'];before=rows[n];after=new[n]
    assert p['record_id']==before['id']
    replacements={}
    for q in p['exact_guard_replacements']:
        assert before['guards'][q['index']]==q['old']
        assert q['old']not in replacements
        replacements[q['old']]=q['replacement'];removed+=1
    after['guards']=list(dict.fromkeys(replacements.get(g,g)for g in before['guards']))
    after['superseded_candidate_guard_text']=list(dict.fromkeys(before['superseded_candidate_guard_text']+list(replacements)))
    for k,q in p['current_field_replacements'].items():
        assert before[k]==q['old'];after[k]=q['replacement']
    if n in (23,29):
        after['guards'].append('The actual full ordered Pham polarization comparison remains required. In record29 the original marked Kummer/Shioda-Inose comparison also remains a separate obligation; the primitive anti-lattice does not provide it.')
    qualified.append(dict(ordinal=n,record_id=after['id'],exact_guard_replacements=p['exact_guard_replacements'],current_field_replacements=p['current_field_replacements']))
assert removed==34 and len(qualified)==19
qpath=H/'current-field-qualifications-v2.json'
write(qpath,dict(schema='Theory402RootCurrentFieldQualifications-v2',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,previous_revision=pin(H/'current-field-qualifications-v1.json'),selected_predecessor=pin(H/'selected-records-input-v1.json'),independent_proposal=pin(P),original_candidates_unchanged=True,full_parent_closures=0,records=qualified,authority='Root read every exact old/replacement clause against the reviewed mathematics. Superseded missing-input assertions remain historical; current receiver and guards retain actual unresolved original predicates. No mathematical computation, original literal question or evidence is changed.'))
oldmath=H/'mathematical-adjudication-v1.md';newmath=H/'mathematical-adjudication-v2.md'
assert not newmath.exists()
text=oldmath.read_text().replace('`current-field-qualifications-v1.json`','`current-field-qualifications-v2.json` and its preserved v1 base',1)
text+='\nCurrent-field revision: the independent final consistency audit found 34 stale inherited guard clauses and 12 receiver descriptions in 19 records. Root adopts their exact qualified replacements, preserves every old clause under `superseded_candidate_guard_text`, and keeps the untouched v1 candidate and selection evidence. This removes obsolete claims that complete plane elimination, ordered K3 descent, the Cech gauge, actual cones, CM11 Z5 equality or K-to-open comparison are still missing. It retains nonplane, Pham/polarization/gluing, physical-state, integral/Z2 and prescribed-operation obligations. No new computation or whole-parent closure is inferred.\n'
newmath.write_text(text)
for r in out['records']:
    r['evidence']=[pin(newmath)if e==pin(oldmath)else pin(qpath)if e==pin(H/'current-field-qualifications-v1.json')else e for e in r['evidence']]
    r['written_proof']=pin(newmath);r['current_guard_adjudication']=pin(qpath);r['current_field_qualification']=pin(qpath)
    r['current_guard_consistency_review']=pin(P)
out.update(previous_revision=pin(H/'selected-records-input-v1.json'),root_decisions=pin(newmath),current_qualifications=pin(qpath),current_guard_consistency_review=pin(P))
write(H/'selected-records-input-v2.json',out)
print(json.dumps(pin(H/'selected-records-input-v2.json')))
