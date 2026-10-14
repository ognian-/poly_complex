"""Root cumulative receiver corrections, preserving immutable historical evidence."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory408/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
oldp='campaign-code/theory407/root/reviewed-record-receiver-qualifications-v2.json';old=read(oldp);atlas='atlas-deltas/theory407/reviewed-records-v1.json';historical={r['id']:r for r in read(atlas)['records']}
fox=read(D+'analytic/historical-foxh-qualification-v1.json');geo=read(D+'geometry/historical-plane-qualification-v1.json')
# Exact fresh reviews, not prospective status claims.
assert read(D+'review-geometry/advisory-packet-v1.json')['status']=='PASS-ADVISORY'
assert read(D+'review-analytic/advisory-packet-v1.json')['status'].startswith('accept receiver-local families')
rows=[]
for q in old['qualifications']:
 if q['record_id'] not in [historical_id for historical_id in historical if any(historical_id.startswith('t407-analytic-'+str(n)+'-') for n in fox['current_consumer_test_ordinals'])]:continue
 z=copy.deepcopy(q);z.update(previous_qualification=copy.deepcopy(q),previous_qualification_sha256=digest(q),qualification_revision_reason='Recover the completed Theory365 original-clock Fox-H exclusion while retaining the independent Theory407 Thorin quantifier correction.',qualification_precedence='The appended exact original-law Fox-H guard supersedes only historical shorthand that still lists that same guarded finite representation as open. All prior Thorin K/epsilon, fixed-window, source, native and receiver guards persist.')
 z['current_statement']+=' '+fox['qualification']
 z['current_guards']+=[fox['qualification'],'No new proof credit for recovered Theory365; new remainder implementation is a separate computational result.']
 z['evidence'] += [pin(D+'analytic/historical-foxh-qualification-v1.json'),fox['completed_scoped_input'],pin(D+'review-analytic/advisory-packet-v1.json')]
 rows.append(z)
assert len(rows)==6
for campaign in [406,407]:
 p=f'atlas-deltas/theory{campaign}/reviewed-records-v1.json';r=next(r for r in read(p)['records']if r['id']==f't{campaign}-geometry-19')
 rows.append(dict(record_id=r['id'],historical_record_manifest=pin(p),historical_record_sha256=digest(r),historical_statement=r['statement'],historical_guards=r['guards'],current_statement=geo['current_statement'],current_guards=r['guards']+geo['current_guards']+['Historical other-hyperplane residuals are superseded by the completed all-plane exclusion; nonplanar producers outside the old span remain.'],evidence=[pin(D+'geometry/historical-plane-qualification-v1.json'),geo['decisive_completed_input'],pin(D+'review-geometry/advisory-packet-v1.json')],root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,native_execution=False,qualification_precedence='Current complete plane exclusion qualifies the historically bounded hyperplane computations without rewriting them.'))
j=dict(schema='Theory408AdditionalHistoricalQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,prior_qualifications=pin(oldp),qualifications=rows,cumulative_revision_count=6,new_qualified_record_count=2,all24_prior_qualification_semantics_retained=True,all_historical_files_unchanged=True,implementation=pin(D+'publication-engineering/assemble_authorized_inputs_v3.py'),hostile_serializer_check=pin(H+'cumulative-qualification-serializer-check-v1.json'))
p=R/H/'historical-qualification-admission-v1.json';b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('Six cumulative FoxH/Thorin revisions; two historical plane qualifications;26 effective IDs.')
