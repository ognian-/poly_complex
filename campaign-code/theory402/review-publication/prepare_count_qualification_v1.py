"""Read-only count qualification plan; root alone may --apply --root-adjudicated."""
from pathlib import Path
from hashlib import sha256
import argparse,gzip,json,sys,runpy,os,tempfile
R=Path(__file__).resolve().parents[3];D='campaign-code/theory402/root/'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from derive_context_counts_v1 import derive_counts

def need(ok,msg):
 if not ok:raise ValueError(msg)
def read(p):
 raw=(R/p).read_bytes();return json.loads(gzip.decompress(raw)if p.endswith('.gz')else raw)
def pin(p,raw=None):
 raw=(R/p).read_bytes()if raw is None else raw;return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--apply',action='store_true');p.add_argument('--root-adjudicated',action='store_true');a=p.parse_args();need(not a.apply or a.root_adjudicated,'Root adjudication required')
 scope=read('campaign-code/theory402/execution-scope-v1.json');roles=read(D+'input-versions-v1.json');contract=read(D+'publication-contract-v1.json');decisions=read(contract['root_publication_decisions']['path'])
 need(roles['root_adjudicated']is True and contract['root_adjudicated']is True and decisions['root_adjudicated']is True,'Root roles/contract/decisions required')
 cov=read(D+'complete-receiver-coverage-v1.json.gz');need(cov['root_adjudicated']is True,'Root coverage required')
 hist=read(scope['complete_inputs']['historical_contexts']['path']);opening=read(scope['operative_binding_view']['path']);life=read(roles['inputs']['local_debt_lifecycle']['path']);ar=decisions['binding_completion_admission'];admission=read(ar['path'])if ar else None
 c=derive_counts(hist,cov,opening,admission,life)
 old={k:cov[k]for k in ('active_contexts','completed_input_contexts')};header=dict(active_contexts=c['opening_investigated_contexts'],completed_input_contexts=c['inherited_completed_contexts'])
 qualified=dict(cov);qualified.update(header);qualified.update(root_adoption_required=False,original_coverage=pin(D+'complete-receiver-coverage-v1.json.gz'),count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',inherited_completed_contexts=c['inherited_completed_contexts'],newly_completed_contexts=c['new_completed_contexts'],opening_investigation_bindings=c['opening_investigated_bindings'],opening_investigation_contexts=c['opening_investigated_contexts'],completed_local_bindings=c['successor_completed_bindings'],successor_completed_contexts=c['successor_completed_contexts'],successor_pending_bindings=c['successor_pending_bindings'],successor_pending_contexts=c['successor_active_contexts'])
 qpath=D+'complete-receiver-coverage-v2.json.gz';raw=gzip.compress((json.dumps(qualified,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode(),mtime=0)
 q=dict(schema='Theory402CoverageCountSemanticsQualification-v2',status='PASS',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,all_rows_and_mathematical_claims_unchanged=True,root_adoption_status_qualified=True,coverage=pin(D+'complete-receiver-coverage-v1.json.gz'),qualified_coverage=pin(qpath,raw),historical_context_inventory=scope['complete_inputs']['historical_contexts'],opening_operative_view=scope['operative_binding_view'],local_debt_lifecycle=roles['inputs']['local_debt_lifecycle'],binding_completion_admission=ar,original_investigation_header=old,qualified_investigation_header=header,header_correction_required=old!=header,authority='Explicit occurrence-versus-binding count projection. If the original opening header is already correct, no correction is claimed. All mathematical rows remain unchanged.',implementation=pin(str(Path(__file__).resolve().relative_to(R))))
 mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts','completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts','newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts','opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts','successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
 q.update({k:c[v]for k,v in mapping.items()})
 mod=runpy.run_path(str(R/'campaign-code/theory402/publication-engineering/finish_campaign_v9.py'));need(mod['qualified_coverage_counts'](q,cov,qualified,hist,opening,life,admission)==c,'Closure count check differs')
 for ref in [q['coverage'],q['historical_context_inventory'],q['opening_operative_view'],q['local_debt_lifecycle'],ar]:
  if ref:need(pin(ref['path'])==ref,'Changed count source pin')
 outputs={qpath:raw,D+'count-semantics-qualification-v1.json':(json.dumps(q,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()}
 for path,data in outputs.items():need(len(data)<100_000_000 and (not(R/path).exists()or(R/path).read_bytes()==data),'Count artifact cap or immutability failed')
 if a.apply:
  for path,data in outputs.items():
   dst=R/path
   if dst.exists():continue
   fd,tmp=tempfile.mkstemp(prefix='.'+dst.name+'.',dir=dst.parent)
   try:
    with os.fdopen(fd,'wb')as f:f.write(data);f.flush();os.fsync(f.fileno())
    os.link(tmp,dst)
   finally:os.unlink(tmp)
 print(json.dumps(dict(status='ROOT-ADOPTED'if a.apply else'PREVIEW-ONLY',counts=c,header_correction_required=old!=header,outputs=[pin(p,b)for p,b in outputs.items()],automatic_promotions=0,mathematical_rows_changed=False),indent=2))
if __name__=='__main__':main()
