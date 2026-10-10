"""Additional pure gate controls; reuse frozen fixture, no inventory replay."""
from pathlib import Path
from copy import deepcopy
import json

OWN=Path(__file__).resolve().parent
prefix=(OWN/'publication-late-backlog-engineering-test-v2.py').read_text().split('\nf=fixture();')[0]
ns={'__file__':str(OWN/'publication-late-backlog-engineering-test-v2.py')}
exec(compile(prefix,'frozen-late-engineering-fixture-prefix','exec'),ns)
M,fixture,run,actual_pin=map(ns.get,('M','fixture','run','actual_pin'))
checks=[]

def reject_full(label,change):
    f=fixture(); fullpin=f[5]['full_source293']; full=json.loads(f[0][fullpin['path']]); change(full)
    f[0][fullpin['path']]=M.data(full); fullpin.update(M.pin(fullpin['path'],f[0][fullpin['path']]))
    f[0][f[6]['path']]=M.data(f[5]); f[6].update(M.pin(f[6]['path'],f[0][f[6]['path']]))
    f[7]['closed_owners_receipt']=deepcopy(f[6]); f[7]['full_source293']=deepcopy(fullpin)
    f[0][f[8]['path']]=M.data(f[7]); f[8].update(M.pin(f[8]['path'],f[0][f[8]['path']]))
    try:run(f)
    except ValueError:checks.append(label)
    else:raise AssertionError('Forbidden source receipt accepted: '+label)

reject_full('Reject exact-pinned incomplete full293 count',lambda o:o.update(request_count=292))
reject_full('Reject exact-pinned unclosed full293 owners',lambda o:o.update(all_actual_owners_closed=False))
reject_full('Reject exact-pinned pending full293 request',lambda o:o.update(pending_request_ids=['SYNTHETIC-pending']))
reject_full('Reject exact-pinned duplicate full293 request',lambda o:o['requests'][-1].update(request_id=o['requests'][0]['request_id']))

def reject_admission(label,change):
    d=deepcopy(ns['descriptor']); a=deepcopy(ns['admission']); change(d,a)
    store={}; dp=M.pin('SYNTHETIC/descriptor.json',M.data(d)); store[dp['path']]=M.data(d)
    a['descriptor']=dp; a['accepted_lead_digests']={q['id']:M.digest(q) for q in d['questions']}
    a['accepted_lead_digests_utf8']={q['id']:M.digest(q,False) for q in d['questions']}
    ap=M.pin('SYNTHETIC/admission.json',M.data(a)); store[ap['path']]=M.data(a)
    def reader(path):return store[path] if path in store else ns['read_actual'](path)
    try:M.validate_admission(d,dp,a,ap,reader)
    except ValueError:checks.append(label)
    else:raise AssertionError('Forbidden admission accepted: '+label)

reject_admission('Reject exact-pinned nonroot admission',lambda d,a:a.update(adjudicated_by='other'))
reject_admission('Reject exact-pinned missing receiver variance guard',lambda d,a:d['questions'][0]['parent_bindings'][0]['guards'].pop('variance'))
reject_admission('Reject exact-pinned promoted late question',lambda d,a:d['questions'][0].update(authority_class='proved-receiver-local'))
result=dict(schema='Theory368LateBacklogBoundaryControls-v1',status='PASS-synthetic-gate-controls-only',
    helper=actual_pin('campaign-code/theory368/postchange/publication-late-backlog-extension-v2.py'),
    frozen_fixture=actual_pin('campaign-code/theory368/postchange/publication-late-backlog-engineering-test-v2.py'),
    checks=checks,check_groups=len(checks),actual_Source_instances=0,actual_atlas_materialization=False,
    actual_closed_owner_claim=False,automatic_promotions=0)
dest=OWN/'publication-late-backlog-boundary-receipt-v1.json'
with dest.open('xb') as f:f.write(M.data(result))
print(json.dumps(dict(status=result['status'],receipt=actual_pin(str(dest.relative_to(ns['ROOT']))))))
