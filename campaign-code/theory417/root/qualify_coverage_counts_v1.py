"""Root-only exact opening/successor count projection; mathematical rows unchanged."""
from pathlib import Path
from hashlib import sha256
import gzip,json,sys
R=Path(__file__).resolve().parents[3];H='campaign-code/theory417/root/'
sys.path.insert(0,str(R/'campaign-code/theory417/publication-engineering'))
sys.path.insert(0,str(R/'campaign-code/theory417/publication-prep'))
from derive_context_counts_v1 import derive_counts
from compact_questions_v1 import context_inventory
from finish_campaign_v7 import qualified_coverage_counts
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,j):
 b=(json.dumps(j,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
 if p.endswith('.gz'):b=gzip.compress(b,mtime=0)
 f=R/p;assert not f.exists()or f.read_bytes()==b
 if not f.exists():f.write_bytes(b)
scope=read(H+'execution-scope-v1.json');cov=read(H+'complete-receiver-coverage-v1.json.gz')
hist=context_inventory(scope);opening=read(scope['operative_binding_view']['path'])
life=read(H+'local-debt-lifecycle-v1.json');admission=read(H+'binding-completion-admission-v1.json')
c=derive_counts(hist,cov,opening,admission,life)
old={k:cov.get(k)for k in ['active_contexts','completed_input_contexts']}
corrected=dict(active_contexts=c['opening_investigated_contexts'],completed_input_contexts=c['inherited_completed_contexts'])
qc=dict(cov,**corrected)
qc.update(root_adoption_required=False,original_coverage=pin(H+'complete-receiver-coverage-v1.json.gz'),count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',inherited_completed_contexts=c['inherited_completed_contexts'],newly_completed_contexts=c['new_completed_contexts'],opening_investigation_bindings=c['opening_investigated_bindings'],opening_investigation_contexts=c['opening_investigated_contexts'],completed_local_bindings=c['successor_completed_bindings'],successor_completed_contexts=c['successor_completed_contexts'],successor_pending_bindings=c['successor_pending_bindings'],successor_pending_contexts=c['successor_active_contexts'])
put(H+'complete-receiver-coverage-v2.json.gz',qc)
q=dict(schema='Theory417CoverageCountSemanticsQualification-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='PASS',all_rows_and_mathematical_claims_unchanged=True,root_adoption_status_qualified=True,
 coverage=pin(H+'complete-receiver-coverage-v1.json.gz'),qualified_coverage=pin(H+'complete-receiver-coverage-v2.json.gz'),historical_context_inventory=scope['complete_inputs']['historical_contexts'],discussion_context_addendum=hist['discussion_context_addendum'],opening_operative_view=scope['operative_binding_view'],local_debt_lifecycle=pin(H+'local-debt-lifecycle-v1.json'),binding_completion_admission=pin(H+'binding-completion-admission-v1.json'),original_investigation_header=old,qualified_investigation_header=corrected,header_correction_required=old!=corrected,derived_counts=c,qualified_helper=pin('campaign-code/theory417/publication-engineering/finish_campaign_v7.py'))
mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts','completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts','newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts','opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts','successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
q.update({k:c[v]for k,v in mapping.items()});assert qualified_coverage_counts(q,cov,qc,hist,opening,life,admission)==c
put(H+'count-semantics-qualification-v1.json',q);print(json.dumps(c,indent=2))
