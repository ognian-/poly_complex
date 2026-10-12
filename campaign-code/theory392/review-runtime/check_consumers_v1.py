"""Read-only extraction of actual publication/closure predicates, no publication."""
from common_v1 import *
import ast,copy

def need(ok,why):
 if not ok:raise ValueError(why)
def pin2(p,prefix=None):
 if prefix is None:return pin(p)
 b=(R/p).read_bytes()[:prefix];return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
env=dict(ROOT=R,Path=Path,LEDGER='discovery-frontier/commitments-v1.jsonl',require=need,need=need,read=read,pin=pin2)
def extract(path,names):
 tree=ast.parse((R/path).read_text());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in names];assert {n.name for n in nodes}==set(names)
 exec(compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),path,'exec'),env)
extract('campaign-code/theory392/publication-prep/preflight_v2.py',['reference_path','check_refs'])
extract('campaign-code/theory392/publication-prep/assemble_records_v7.py',['qualify_trajectory_display'])
extract('campaign-code/theory392/closure-prep/finish_campaign_v4.py',['trajectory_check'])
p=str((T/'evaluation-v1.json').relative_to(R));q=str((T/'publication-qualification-v1.json').relative_to(R));evaluation=read(p);qualification=read(q)
display,runtime=env['qualify_trajectory_display'](evaluation,pin(p),qualification,pin(q));output=env['trajectory_check'](evaluation)
required={'training_effective_sample_size','canonical_mathematical_families','temporal_holdout','whole_lineage_holdout','policy_results','leakage_audit','useful_partial_constructions','bounded_no_path','comparison_limit'};need(required<=display.keys(),'Missing display fields');refs=env['check_refs'](evaluation);refs|=env['check_refs'](qualification)
freeze(T/'evaluation-display-v1.json',display)
freeze('trajectory-closure-schema-check-v1.json',dict(schema='Theory392ActualPublicationConsumerCheck-v1',status='PASS',evaluation=pin(p),qualification=pin(q),publication_implementation=pin('campaign-code/theory392/publication-prep/assemble_records_v7.py'),closure_implementation=pin('campaign-code/theory392/closure-prep/finish_campaign_v4.py'),preflight_implementation=pin('campaign-code/theory392/publication-prep/preflight_v2.py'),actual_functions=['qualify_trajectory_display','check_refs','trajectory_check'],gate_output=output,qualified_runtime=runtime,checked_current_refs=len(refs),publication_not_executed=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS',gate_output=output,checked_current_refs=len(refs))))
