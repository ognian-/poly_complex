"""Bounded actual-byte comparison; no mathematical or canonical-checker replay."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent
checks=[];pins={}
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 r=dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest());pins[r['path']]=r;return r
def read(p):
 pin(p);return json.loads((ROOT/p).read_bytes())
def check(name,ok):checks.append(dict(name=name,passed=bool(ok)))
stagepath='campaign-code/theory430/publication-engineering/closure-stage-v1.json'
s=read(stagepath);prior=read('campaign-code/theory430/review-publication/closure-stage-review-v2.json')
check('same-reviewed-stage',prior['status']=='PASS-STAGED-ONLY' and prior['stage']==pin(stagepath))
for r in s['outputs']:
 check('actual-output:'+r['destination'],pin(r['destination'])==r['expected'])
check('all-new-physical-outputs-under100MB',all(r['expected']['bytes']<100_000_000 for r in s['outputs']))
alias=(ROOT/'discovery-frontier/commitments-current-v1.json').read_bytes()
check('exact-new-ledger-alias',alias==s['new_alias'].encode())
manifest=read(s['closing_manifest']['path']);old=read(s['base_manifest']['path'])
check('manifest13-exact-prefix',manifest['version']==13 and manifest['segments'][:-1]==old['segments'] and manifest['logical']['events']==4965)
check('old-legacy-ledger-unchanged',pin(old['segments'][0]['path'])=={k:old['segments'][0][k]for k in ['path','bytes','sha256']})
suc=read(s['successor']['path'])
check('431-unopened-batch-active',suc['campaign']=='Theory431' and suc['campaign_opened'] is False and suc['successor_opened'] is False and suc['goal_complete'] is False and suc['enclosing_goal_still_active'] is True and suc['completed_campaigns']==[428,429,430] and suc['remaining_authorized_campaigns']==[431,432,433])
check('89tests63parents2272bindings-preserved',suc['counts']['tests']==89 and suc['counts']['parents']==63 and suc['counts']['pending_bindings']==2272)
check('discovery-lifecycle-current',suc['counts']['current_discoveries']==1484 and suc['counts']['discovery_consumer_pairs']==8953 and suc['counts']['active_pending_questions']==1481 and suc['counts']['active_pending_question_consumers']==8945 and suc['counts']['completed_scoped_questions']==3 and suc['counts']['completed_question_consumers']==8)
a=read(s['root_admission']['path'])
for key,destination in [('new_configuration','search-current.json'),('new_manual','search-manual.md')]:
 check('active-alias:'+destination,pin(a[key]['path'])==a[key] and (ROOT/destination).read_bytes()==(ROOT/a[key]['path']).read_bytes())
cp='campaign-code/theory430/root/canonical-closure-install-v1.json';canonical=None
if (ROOT/cp).is_file() and (ROOT/cp).stat().st_size:
 canonical=read(cp);check('actual-canonical-root-receipt',canonical['status']=='INSTALLED-CANONICAL-CLOSURE-PASS' and canonical['canonical_closure']['status']=='PASS' and canonical['canonical_closure']['attempted']==63)
result=dict(schema='Theory430IndependentActualClosureInstallReview-v1',status='PASS-ACTUAL-BYTES' if all(r['passed']for r in checks) else 'FAIL',implementation=pin(__file__),checks=len(checks),rows=checks,inputs=list(pins.values()),canonical_receipt=pin(cp) if canonical else None,canonical_receipt_pending=canonical is None,authority='Exact installed-byte, ledger, successor and alias comparison only. Prepared review remains staged-only; actual canonical closure is asserted only if its nonempty root receipt was consumed.',no_expensive_checker_replay=True,automatic_promotions=0)
out=OWN/'actual-install-review-v1.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status=result['status'],checks=len(checks),canonical_receipt_pending=result['canonical_receipt_pending'],output=pin(out))))
