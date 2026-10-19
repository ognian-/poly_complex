"""Bounded engineering probes; no mathematical or native execution is claimed."""
from pathlib import Path
import copy, importlib.util, json, tempfile
from publish_admitted_v1 import ROOT, HERE, stage, pin, need, encode

def main():
 baseline = ROOT/'theory438-search-current-v2.json'
 need((ROOT/'search-current.json').read_bytes() == baseline.read_bytes(), 'Current alias changed since preparation')
 helper=ROOT/'campaign-code/theory439/runtime/prepare_indexed_view_v1.py'
 spec=importlib.util.spec_from_file_location('preparation439',helper)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 module.p.policy()
 frontend,wrapper=module.p.configuration_binding(baseline)
 need(frontend['path']=='apoly/current_atlas_search_417.py' and wrapper['path']=='campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py', 'Unchanged route binding failed')
 results=[dict(case='unchanged-current-policy-and-config-binding',status='PASS',native_dispatch=False)]
 template=json.loads((HERE/'admission-template-v1.json').read_bytes())
 with tempfile.TemporaryDirectory(prefix='preparation-probe-',dir=HERE) as temp:
  for name,value in [('unadmitted-template',None),('boolean-zero',False),('floating-zero',0.0),('nonzero',1)]:
   doc=copy.deepcopy(template)
   if value is not None:doc.update(root_adjudicated=True,adjudicated_by='root',automatic_promotions=value)
   path=Path(temp)/f'{name}.json';path.write_bytes(encode(doc))
   try:stage(str(path.relative_to(ROOT)),1)
   except ValueError as error:
    need(str(error)=='Explicit root publication admission required','Unexpected rejection')
    results.append(dict(case=name,status='REJECTED-AS-REQUIRED',reason=str(error)))
   else:raise ValueError('Unadmitted publication accepted')
 unbound=(HERE/'services/checked_services_template_v1.py').read_text()
 need("SPEC_SHA256 = 'UNBOUND-UNTIL-RECEIVER-SPECIFICATIONS-ARE-FROZEN'" in unbound, 'Service unexpectedly bound')
 need(not list(HERE.glob('outputs-v*')), 'Preparation produced staged publication')
 out=dict(schema='Theory439PublicationPreparationChecks-v1',status='PASS',cases=results,
  baseline=pin(str(baseline.relative_to(ROOT))),helper=pin(str(helper.relative_to(ROOT))),
  actual_native_dispatch=False,actual_service_execution=False,root_admission=False,
  positive_publication_stage_test='Pending actual root-admitted mathematics and selections',
  automatic_promotions=0)
 path=HERE/'preparation-check-output-v1.json';raw=encode(out)
 need(not path.exists() or path.read_bytes()==raw,'Freeze a new check version')
 path.write_bytes(raw);print(json.dumps(out,indent=2))
if __name__=='__main__':main()
