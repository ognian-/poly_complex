"""Append calibrated helpers; retain all disabled scaffold bytes as history."""
from pathlib import Path
from hashlib import sha256
import ast,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,text):
 p=D/name;assert not p.exists(),name;p.write_text(text);return pin(p)
def main():
 s=(D/'campaign_config_v2.py').read_text().replace('Disabled Theory433 calibration; actual packets and root decisions still required.','Theory433 actual packet calibration; mathematical/publication admission remains separate.')
 files={
 'root':{'records':'root/proposed-records-v1.json','per_test':'root/per-test-results-v1.json','literal':'root/literal-results-v1.json','source':'root/source-consumer-results-v1.json','discovery':'root/discovery-consumer-results-v1.json','discussion':'root/discussion-consumer-results-v1.json','coverage':'root/coverage-v1.json','seal':'root/packet-validation-v1.json'},
 'analytic':{'records':'analytic/proposed-records-v1.json','per_test':'analytic/per-test-results-v1.json','literal':'analytic/literal-results-v1.json.gz','source':'analytic/source-consumer-results-v1.json.gz','discovery':'analytic/discovery-consumer-results-v1.json.gz','discussion':'analytic/discussion-consumer-results-v1.json','coverage':'analytic/coverage-v1.json','seal':'analytic/advisory-packet-v1.json'},
 'geometry':{'records':'geometry/proposed-records-v1.json','per_test':'geometry/per-test-passes-v1.json.gz','literal':'geometry/literal-binding-passes-v1.json.gz','source':'geometry/source-consumer-passes-v1.json.gz','discovery':'geometry/discovery-consumer-passes-v1.json.gz','discussion':'geometry/discussion-consumer-passes-v1.json.gz','coverage':'geometry/continuity-coverage-v1.json','seal':'geometry/sealed-manifest-v1.json'},
 'integral-history':{'records':'integral-history/mathematical-family-records-v1.json','per_test':'integral-history/per-test-results-v1.json','literal':'integral-history/literal-bindings-v1.json.gz','source':'integral-history/source-consumer-passes-v1.json.gz','discovery':'integral-history/discovery-consumer-passes-v1.json.gz','discussion':'integral-history/discussion-consumer-passes-v1.json.gz','seal':'integral-history/artifact-integrity-v1.json'}}
 sources=['root/source-execution-v1.json','analytic/source-read-receipts-v1.json','integral-history/source-to-execution-v1.json','geometry/source-execution-manifest-v1.json']
 values=dict(FILES=files,DISCOVERIES=['root/new-discovery-questions-v1.json','analytic/new-discovery-questions-v1.json','integral-history/new-discoveries-v1.json','geometry/new-persistent-questions-v1.json','publication-engineering/runtime-pending-questions-v1.json'],SOURCES=sources,SOURCE_MANIFEST_ROLES={p:p.split('/')[0]for p in sources},LANE_ADVISORIES=['analytic/advisory-v1.md','geometry/advisory-packet-v1.json','integral-history/advisory-packet-v1.json'],WORK_GROUP_START=43203,WORK_TITLES={'root':'Octic excess loci, actual C49 rational factors and literal ID retrieval','analytic':'Actual DGR theta basis, guarded analytic domains and finite arithmetic components','geometry':'Polarized theta descent, geometric supports and retained original comparisons','integral-history':'Gysin comparison, Work2 branches and original integral interfaces'},EXPECTED_NEW_SERVICES=10)
 s=s.replace('records=None','records=37').replace('CALIBRATION_COMPLETE=False','CALIBRATION_COMPLETE=True')
 for k,v in values.items():s=s.replace(k+'=None',k+'='+repr(v))
 for n in range(values['WORK_GROUP_START'],values['WORK_GROUP_START']+4):assert not(R/f'work-{n}.md').exists()
 outputs=[put('campaign_config_v3.py',s)]
 mapping={'prepare_root_inputs_v2.py':'prepare_root_inputs_v3.py','prepare_source_inputs_v1.py':'prepare_source_inputs_v3.py','prepare_final_manifest_v2.py':'prepare_final_manifest_v3.py','assemble_continuity_v1.py':'assemble_continuity_v3.py','input_contract_v1.py':'input_contract_v3.py','prepare_templates_v1.py':'prepare_templates_v3.py','publish_admitted_v1.py':'publish_admitted_v3.py','close_segmented_v1.py':'close_segmented_v3.py','historical_qualifications_v1.py':'historical_qualifications_v3.py'}
 historical={name:pin(D/name)for name in ['campaign_config_v1.py','campaign_config_v2.py',*mapping]}
 for source,target in mapping.items():
  s=(D/source).read_text().replace('campaign_config_v1','campaign_config_v3')
  for a,b in mapping.items():s=s.replace(a,b).replace(a[:-3]+' import',b[:-3]+' import')
  if target=='publish_admitted_v3.py':
   s=s.replace('With the retained428 frontends','With the admitted433 frontends')
   s=s.replace("'apoly/reviewed_frontier_qualified_427.py']","'apoly/reviewed_frontier_qualified_427.py','apoly/reviewed_frontier_qualified_428.py','apoly/reviewed_frontier_qualified_433.py']")
   s=s.replace("'apoly/current_atlas_search_qualified_427.py']","'apoly/current_atlas_search_qualified_427.py','apoly/current_atlas_search_qualified_428.py','apoly/current_atlas_search_qualified_433.py']")
   s=s.replace("pin('theory432-work-evidence-manifest-v1.json')","pin(baseline['current_written_work_evidence_manifest'])")
   s=s.replace("pin('theory432-discovery-backlog-v1.json')","s.observe(scope['current_accepted_discovery_backlog'])")
   needle=" need(a['implementation']==pin(OWN+'publish_admitted_v3.py'),'Publication implementation changed')"
   s=s.replace(needle,needle+"\n need(a['reviewed_search_frontend']['path']=='apoly/reviewed_frontier_qualified_433.py'and a['combined_search_frontend']['path']=='apoly/current_atlas_search_qualified_433.py','Explicit admitted433 retrieval frontends required')")
   needle=" manual=put('theory433-search-manual-v1.md',text.encode(),True)"
   s=s.replace(needle," need(all('{'+k+'}'not in text for k in ['total','scoped','pending','new_records','new_services','services']),'Unsubstituted current manual count placeholder')\n"+needle)
  ast.parse(s);outputs.append(put(target,s))
 put('runtime-pending-questions-v1.json',json.dumps(dict(schema='Theory433RuntimePendingQuestions-v1',questions=[],reason='Root packet already carries the exact-ID retrieval successor question; engineering adds no duplicate research question.',automatic_promotions=0),sort_keys=True)+'\n')
 for name,p in historical.items():assert pin(D/name)==p
 out=dict(schema='Theory433CalibratedHelperAppend-v3',historical_scaffold=historical,outputs=outputs,root_adjudicated=False,normalization_performed=False,canonical_mutation=False,automatic_promotions=0)
 print(json.dumps(put('calibrated-helper-append-v3.json',json.dumps(out,sort_keys=True,indent=2)+'\n')))
if __name__=='__main__':main()
