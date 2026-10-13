"""Append-only current documentation repair after an observed public route failure."""
from pathlib import Path
import copy,hashlib,json,os,tempfile
R=Path(__file__).resolve().parents[3];H='campaign-code/theory393/root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def freeze(p,x):
 b=x if isinstance(x,bytes) else (json.dumps(x,indent=2,sort_keys=True)+'\n').encode();q=R/p
 assert not q.exists(),p;assert len(b)<100000000;q.write_bytes(b);return pin(p)
review='campaign-code/theory390-394/engineering/policy-route-fix/review-v1.json';seal='campaign-code/theory390-394/engineering/policy-route-fix/seal-v1.json'
assert read(review)['status']=='PASS'
for q in read(seal)['files']:assert pin(q['path'])==q,q['path']
old_config='theory393-search-current-v1.json';old_manual='theory393-search-manual-v1.md'
assert (R/'search-current.json').read_bytes()==(R/old_config).read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/old_manual).read_bytes()
new_config='theory393-search-current-v2.json';new_manual='theory393-search-manual-v2.md'
c=copy.deepcopy(read(old_config));b=c['policy_bound_native_search'];wrapper='apoly/policy_bound_search_393.py'
b.update(entrypoint=wrapper,implementation=pin(wrapper),qualified_entrypoint=pin(c['entrypoint']),review=pin(review),previous_runtime_review=b['review'],prepare='python3 '+wrapper+' prepare --directory SIBLING_DIRECTORY --config '+new_config,run='python3 '+wrapper+' run --directory SIBLING_DIRECTORY -- COMMAND')
c.update(documentation_revision='theory393-v2',immutable_configuration=new_config,immutable_manual=new_manual,manual=new_manual)
allowed=['documentation_revision','immutable_configuration','immutable_manual','manual','policy_bound_native_search']
old=read(old_config);assert {k for k in c if c[k]!=old[k]}==set(allowed) and set(c)==set(old)
m=(R/old_manual).read_text().replace('Search operator manual — Theory393 reviewed frontier','Search operator manual — Theory393 reviewed frontier, route repair v2').replace('theory393-search-current-v1.json','theory393-search-current-v2.json')
old_text='Retained Source execution uses `apoly/policy_bound_search.py` and an explicit\npolicy view. Live-root historical-policy rejection remains operative. A no-path\nresult is bounded by the pinned atlas, grammar, visible slice, model and budget.'
new_text='''Retained Source execution uses `apoly/policy_bound_search_393.py` and an explicit
policy view. Create a new nonsymlink sibling directory with
`python3 apoly/policy_bound_search_393.py prepare --directory SIBLING_DIRECTORY --config theory393-search-current-v2.json`,
then invoke `python3 apoly/policy_bound_search_393.py run --directory SIBLING_DIRECTORY -- COMMAND`.
Here `SIBLING_DIRECTORY` and `COMMAND` are placeholders for the chosen new view
and a supported search command, such as `info`. Existing views are never overwritten.
The wrapper pins the actual qualified frontend and checks the policy,
configuration, frontend and wrapper before and after execution. Live-root
historical-policy rejection remains operative. The old wrapper's rejection of
the current qualified configuration is preserved as failure evidence; it is
not the current route. The v1 mathematical publication and snapshots remain
immutable, and the [root maintenance admission](campaign-code/theory393/root/current-search-snapshots-v1.json)
limits this repair to routing and documentation. A no-path result is bounded
by the pinned atlas, grammar, visible slice, model and budget.'''
assert old_text in m;m=m.replace(old_text,new_text)
cp=freeze(new_config,c);mp=freeze(new_manual,m.encode())
admission=dict(schema='Theory393CurrentSearchSnapshotAdmission-v1',campaign=393,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,mathematical_publication=pin('theory393-scoped-math-publication-v1.json'),published_snapshots=dict(configuration=pin(old_config),manual=pin(old_manual)),current_snapshots=dict(configuration=cp,manual=mp),allowed_changed_configuration_keys=allowed,runtime_route_change_only=True,native_and_mathematical_data_unchanged=True,historical_snapshots_preserved=True,reason='Actual public validation found the old policy wrapper hardcoded an unqualified frontend that rejects the current qualified atlas. The new wrapper pins the actual configured389 frontend and preserves every before/after policy and digest guard. All mathematical, native, service, corpus, source, qualification and retrieval configuration fields remain equal.',repair_evidence=[pin(review),pin(seal)])
freeze(H+'current-search-snapshots-v1.json',admission)
# Atomic replacements preserve prior prepared views hardlinked to old aliases.
for alias,source in [('search-current.json',new_config),('search-manual.md',new_manual)]:
 fd,tmp=tempfile.mkstemp(prefix='.'+alias+'.',dir=R)
 try:
  with os.fdopen(fd,'wb') as f:f.write((R/source).read_bytes());f.flush();os.fsync(f.fileno())
  os.replace(tmp,R/alias)
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
print('ADMITTED-AND-ACTIVATED routing/docs v2; five allowed configuration fields changed, old snapshots and mathematical publication preserved.')
