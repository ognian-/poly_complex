"""Engineering-only continuity checks and append-only advisory seal."""
from collections import Counter
from pathlib import Path
import json
from prepare_v1 import ROOT,OUT,read,pin,freeze,require
from read_inventory_v1 import Adapter

def main():
 desc_path=OUT/'adapter-input-v2.json';desc=json.loads(desc_path.read_text());adapter=Adapter(desc)
 counts=adapter.counts();stage=read(pin(str((OUT/'stage-assignment-v1.json').relative_to(ROOT))))
 cap=read(desc['capture']);goal=read(cap['campaign_goal']);require(goal['goal']['status']=='active','Standalone goal not active')
 require('Theory386' in goal['goal']['objective'] and 'Theory387' in goal['goal']['objective'],'Wrong scope objective')
 lanes={lane:adapter.counts(lane) for lane in ('analytic','geometry','integral-history')}
 require(sum(x['operative_bindings'] for x in lanes.values())==2298 and sum(x['literal_source_actions'] for x in lanes.values())==46,'Lane partition')
 require([x['ordinal'] for x in stage['tests']]==list(range(50)),'Missing ordered test')
 whole=read(pin(str((OUT/'complete-binding-stage-index-v1.json').relative_to(ROOT))))
 require(len({(r['commitment_id'],r['facet_id']) for r in whole['rows']})==2298,'Binding duplication')
 require(sum(len(r['additive_source_qualification_indices']) for r in whole['rows'])==165,'Lost source qualifications')
 require(set(i for r in whole['rows'] for i in r['additive_source_qualification_indices'])==set(range(165)),'Duplicated source qualification')
 controls=[]
 bad=dict(desc,campaign=387,previous_campaign=386)
 try:Adapter(bad)
 except ValueError:controls.append('reject different campaign387')
 else:raise ValueError('Wrong campaign accepted')
 # Exact pin rejection is exercised directly, without editing any evidence file.
 bad=dict(desc['bundle'],sha256='0'*64)
 try:adapter.reader.load(bad)
 except ValueError:controls.append('reject changed bundle digest')
 else:raise ValueError('Changed pin accepted')
 verified=adapter.verify()
 testlanes=dict(Counter(t['primary_research_role'] for t in stage['tests']))
 report=dict(schema='Theory386ContinuityEngineeringChecks-v1',status='PASS',descriptor=pin(str(desc_path.relative_to(ROOT))),counts=counts,stage_counts=stage['counts'],test_lane_counts=testlanes,lane_assignment_counts=lanes,verified_input_documents=verified,hostile_controls=controls,all_generated_artifacts_under100MB=True,largest_owned_artifact=max(p.stat().st_size for p in OUT.rglob('*') if p.is_file()),mathematical_checks_run=0,source_reads=0,search_queries=0,atlas_mutations=0,ledger_mutations=0,automatic_promotions=0)
 freeze('engineering-checks-v1.json',report)
 artifacts=[pin(str(p.relative_to(ROOT))) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='seal-v1.json' and '__pycache__' not in p.parts]
 require(all(p['bytes']<100_000_000 for p in artifacts),'Own artifactcap')
 seal=freeze('seal-v1.json',dict(schema='Theory386ContinuityPreparationSeal-v1',status='SEALED-ADVISORY-NO-RESEARCH-EXECUTION',campaign=386,successor_campaign=387,baseline=cap['repository_commit'],current_descriptor=pin(str(desc_path.relative_to(ROOT))),current_capture=desc['capture'],campaign_goal=cap['campaign_goal'],artifacts=artifacts,artifacts_count=len(artifacts),root_adjudicated=False,automatic_promotions=0,scope_opened_by_this_package=False))
 print(json.dumps(dict(seal=seal,counts=counts,test_lane_counts=testlanes,stage_counts=stage['counts']),sort_keys=True))
if __name__=='__main__':main()
