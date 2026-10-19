#!/usr/bin/env python3
"""Independent bounded 435 runtime probes; no authoritative edits or replay."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import importlib.util
import json
import tempfile

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

svc=load('independent_services435','campaign-code/theory435/publication/services/checked_services_v1.py')
front=load('independent_front435','campaign-code/theory435/publication/frontend-staging/apoly/reviewed_frontier_qualified_435.py')
closure=load('independent_closure435','campaign-code/theory435/closure-engineering/stage_closure_v1.py')
checks=[]
def accept(label,fn):
    fn();checks.append(dict(control=label,status='PASS'))
def reject(label,fn):
    try: fn()
    except (ValueError,TypeError,KeyError,SyntaxError):
        checks.append(dict(control=label,status='REJECTED-AS-REQUIRED'));return
    raise AssertionError('Accepted hostile '+label)

def canonical(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pin(root,path,value):
    raw=canonical(value);(root/path).write_bytes(raw)
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def fixture(root,overlay_change=None):
    evidence=pin(root,'evidence.json',{'exact_operand':'fixture; not mathematical evidence'})
    row=dict(id='t435-test-record',statement='historical statement',actual_receiver='historical actual',
        original_receiver='historical original',guards=['historical finite bound'],
        remaining_operand='historical residual',next_exact_test='historical test',
        record_kind='pending-question',parents=['parent'],automatic_promotions=0,
        semantic_executable=False,full_parent_closed=False,native_ports=0,evidence=[evidence])
    record_hash=sha256(canonical(row)).hexdigest()
    rec=pin(root,'records.json',dict(schema='ReviewedFrontierRecords-v1',records=[row]))
    admission=pin(root,'admission.json',dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',
        automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',decisions=[dict(id=row['id'],record_sha256=record_hash)]))
    manifest=pin(root,'manifest.json',dict(schema='ReviewedFrontierManifest-v1',automatic_promotions=0,libraries=[dict(records=rec,admission=admission)]))
    qual=dict(record_id=row['id'],historical_record_sha256=record_hash,current_statement='current statement',
        current_guards=['current exact guard'],native_execution=False,automatic_promotions=0,evidence=[evidence])
    qref=pin(root,'qualifications.json',dict(schema='ReviewedRecordReceiverQualifications-v1',adjudicated_by='root',
        root_adjudicated=True,automatic_promotions=0,qualifications=[qual]))
    overlay=dict(schema='ReviewedRecordQualificationOverlay-v1',adjudicated_by='root',root_adjudicated=True,
        automatic_promotions=0,replaces_record_ids=[row['id']],qualifications=[dict(qual,current_original_receiver='explicit original only')])
    if overlay_change:overlay_change(overlay)
    overref=pin(root,'overlay.json',overlay)
    cfg=dict(reviewed_frontier=dict(automatic_promotions=0,native_execution=False,entrypoint='apoly/reviewed_frontier_qualified_435.py',
        manifest=manifest,operator_dependencies=[],current_receiver_qualifications=qref,qualification_overlays=[overref],
        required_qualification_record_ids=[row['id']]))
    return cfg, row

with tempfile.TemporaryDirectory(prefix='poly435-independent-') as tmp:
    root=Path(tmp)
    cfg,row=fixture(root)
    owner=front.QualifiedReviewedFrontier(cfg,root=root)
    got=owner.get(row['id'])['record']
    assert got['actual_receiver']=='historical actual' and got['original_receiver']=='explicit original only'
    assert got['historical_original_receiver']=='historical original' and 'historical_actual_receiver' not in got
    assert got['historical_guards']==['historical finite bound'] and got['guards']==['current exact guard']
    assert owner.get('parent')['found'] is False and owner.query('parent')['matches'][0]['exact_address'] is True
    assert got['native_ports']==0 and got['semantic_executable'] is False and got['full_parent_closed'] is False
    checks.append(dict(control='explicit receiver projection, retained historical guards, literal get versus parent query',status='PASS'))
    reject('Boolean query limit',lambda:owner.query('parent',True))
    reject('Oversized query',lambda:owner.query('x'*4097))
    raw=(root/'evidence.json').read_bytes();(root/'evidence.json').write_bytes(raw+b' ')
    reject('Evidence drift',owner.verify)
    (root/'evidence.json').write_bytes(raw)
    reject('Restoration does not unpoison owner',owner.info)
    owner.close()
    for label,change in [
        ('Unacknowledged overlay replacement',lambda d:d.update(replaces_record_ids=[])),
        ('Stale historical row hash',lambda d:d['qualifications'][0].update(historical_record_sha256='0'*64)),
        ('Native execution claim',lambda d:d['qualifications'][0].update(native_execution=True)),
        ('Empty explicit actual receiver',lambda d:d['qualifications'][0].update(current_actual_receiver='')),
        ('Incomplete local closure binding',lambda d:d['qualifications'][0].update(current_local_status='completed-local-test',completed_local_bindings=[])),
    ]:
        cfg,_=fixture(root,change);reject(label,lambda:front.QualifiedReviewedFrontier(cfg,root=root))

for s in ['x0^4-a*x1^4+3*x2^2/7','a^8*x0^2*x1^2*x2^4','-(x0*x1)+x2*x3']:
    accept('Polynomial allowlist accepts '+s,lambda s=s:svc.polynomial_guard(s))
for s in ['__import__("os")','x0.real','[x0][0]','x0**x1','(x0+x1)**2','x0**9',
          'x0/0','x0/-1','x0/(1+1)','True','1.0','1j','x6','lambda: x0','x0%2',
          'x0**8*x1','a**1000','x0 if a else x1']:
    reject('Polynomial disallowed '+s,lambda s=s:svc.polynomial_guard(s))
reject('Duplicate input key',lambda:svc.strict('{"a":1,"a":2}'))
reject('Nonfinite input',lambda:svc.strict('{"a":NaN}'))

plan=json.loads((ROOT/'campaign-code/theory435/closure-engineering/root-plan-template-v1.json').read_text())
reject('Unapproved closure template',lambda:closure.validate_plan(plan))
opening=[json.loads(line) for line in (ROOT/'campaign-code/theory435/continuity/registration-events-v1.jsonl').read_text().splitlines()]
items={e['commitment_id']:e for e in opening}
for cid in plan['new_question']['related_parent_ids']:items.setdefault(cid,{'commitment_id':cid})
events,receipts=closure.make_events(plan,items,6042)
assert [e['sequence'] for e in events]==list(range(6042,6048))
assert [e['event'] for e in events]==['register','change','attempt','attempt','attempt','attempt']
assert events[3]['completion_test_addressed']==items[closure.OCTIC]['completion_test']
assert events[3]['residual_commitment_ids']==[closure.ORBIT]
assert {r['commitment_id'] for r in receipts}==set(closure.ATTEMPT_IDS)
assert [e['outcome'] for e in events[2:]]==['partial','closed','partial','partial']
checks.append(dict(control='Closure event ordering, exact completion predicate, residual handoff and four attempt receipts',status='PASS'))

result=dict(schema='Theory435IndependentRuntimeProbes-v1',status='PASS',checks=checks,
    controls=len(checks),historical_replay_run=False,installed_backend_checked=False,
    authority='Bounded independent runtime checks only; mathematical results separately reviewed.',
    authoritative_files_mutated=False,automatic_promotions=0)
(HERE/'independent-runtime-probes-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status='PASS',controls=len(checks)),indent=2))
