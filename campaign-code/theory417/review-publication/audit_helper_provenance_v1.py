#!/usr/bin/env python3
"""Exact current helper/source map, syntax and dry CLI guidance checks."""
from pathlib import Path
from hashlib import sha256
import json,ast,subprocess,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
mp=D+'publication-engineering/publication-helper-final-map-v2.json';m=read(mp);initial=read(m['initial_map']['path']);assert pin(m['initial_map']['path'])==m['initial_map']
assert len(m['files'])==len(initial['files'])==33
initialpaths={r['target']['path']:r for r in initial['files']};checked=[]
for row in m['files']:
 old,new=row['historical_source'],row['final'];assert pin(old['path'])==old and pin(new['path'])==new
 assert row['initial_preparation']==initialpaths[new['path']]['target'] and old==initialpaths[new['path']]['source']
 assert row['byte_identical_to_source']==((R/old['path']).read_bytes()==(R/new['path']).read_bytes())
 ast.parse((R/new['path']).read_text(),filename=new['path']);checked.append(new)
for ref in m['new_explicit_helpers']:assert pin(ref['path'])==ref;ast.parse((R/ref['path']).read_text());checked.append(ref)
commands=[]
for args in[[sys.executable,'-B',D+'publication-engineering/assemble_authorized_inputs_v5.py','--help'],[sys.executable,'-B',D+'publication-prep/run_publication_v7.py','--help'],[sys.executable,'-B',D+'publication-engineering/finish_campaign_v7.py','missing'],[sys.executable,'-B',D+'publication-engineering/official_commitment_check_v1.py','--help']]:
 p=subprocess.run(args,cwd=R,text=True,capture_output=True);assert p.returncode==0,p.stderr
 name='entrypoint-'+str(len(commands)+1)+'-v1.json';out=O+name;(R/out).write_text(json.dumps(dict(command=args,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr),sort_keys=True,indent=2)+'\n');commands.append(pin(out))
r=dict(schema='Theory417IndependentPublicationHelperProvenanceReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,helper_map=pin(mp),helper_diff=pin(D+'publication-engineering/publication-helper-final-diff-v2.patch'),historical_sources_exact=33,current_helper_syntax_checked=len(checked),current_helpers=checked,read_only_entrypoint_receipts=commands,audit_program=pin(O+'audit_helper_provenance_v1.py'),binding_review_role_resolution='finish missing() now resolves exact contract/decisions local_binding_independent_review when available; it does not require an artificial cloned publication review.',trajectory_route='Actual finish trajectory_check calls publication_evidence_v2.trajectory_v2_check→trajectory_schema_v1.validate. Legacy current_trajectory_check in closure_receipt_views_v1 is not the admitted current route.',historical_initial_path_semantics='initial_preparation hashes document pre-adaptation versions at paths subsequently changed; final/historical_source pins are the current actual checks.',actual_publication_plan_executed=False,official_commitment_closure_executed=False,limitations=['Full authorized preparation/publish and actual serialized closure must still pass after complete continuity/root inputs.','Syntax and exact source-map preservation do not independently prove all serializer behavior; functional review receipts pin the tested changed paths.'],substantive_research_effort=0,protected_paper_to_execution_effort=0)
(R/O/'helper-provenance-review-v1.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=r['status'],historical_sources=33,current_helpers=len(checked),read_only_commands=len(commands))))
