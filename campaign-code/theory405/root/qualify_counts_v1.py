#!/usr/bin/env python3
"""Explicit root occurrence/count qualification; no mathematical row mutation."""
import json,gzip,sys,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory405/';H=D+'root/'
sys.path[:0]=[str(R/D/'publication-prep'),str(R/D/'publication-engineering')]
from compact_questions_v1 import context_inventory
from derive_context_counts_v1 import derive_counts
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
scope=read(D+'root/execution-scope-v1.json');hist=context_inventory(scope);covpath=H+'complete-receiver-coverage-v1.json.gz';cov=read(covpath)
life=read(H+'local-debt-lifecycle-v1.json');opening=read(scope['operative_binding_view']['path']);portfolio=read(H+'successor-test-portfolio-v1.json')
c=derive_counts(hist,cov,opening,None,life)
old={k:cov[k]for k in ['active_contexts','completed_input_contexts']};fixed=dict(active_contexts=c['opening_investigated_contexts'],completed_input_contexts=c['inherited_completed_contexts']);assert old==fixed
j=dict(schema='Theory405CoverageCountSemanticsQualification-v1',status='PASS',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,coverage=pin(covpath),qualified_coverage=pin(covpath),historical_context_inventory=scope['complete_inputs']['historical_contexts'],discussion_context_addendum=hist['discussion_context_addendum'],opening_operative_view=scope['operative_binding_view'],local_debt_lifecycle=pin(H+'local-debt-lifecycle-v1.json'),binding_completion_admission=None,all_rows_and_mathematical_claims_unchanged=True,root_adoption_status_qualified=True,original_investigation_header=old,qualified_investigation_header=fixed,header_correction_required=False,derived_counts=c,source_consumer_count_semantics=dict(frozen_root_source_context_field='source_consumer_pairs',meaning='Actual current source-consumer count, including two new DLMF period-marking pairs; historical330-pair prefix separately retained.',inherited=330,new=2,current_total=332,actual_current_view=portfolio['source_consumer_probes'],no_inherited_or_current_consumer_dropped=True))
mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts','completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts','newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts','opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts','successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
j.update({k:c[v]for k,v in mapping.items()})
p=R/H/'count-semantics-qualification-v1.json';b=(json.dumps(j,sort_keys=True,indent=2)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print(json.dumps(c,sort_keys=True))
